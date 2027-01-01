#!/usr/bin/env python3
"""StrataForge full validation suite.

Runs 11 check groups over the whole package and writes
reports/VALIDATION_REPORT.md. Exit code is non-zero on any failure.

Usage: python3 scripts/validate_skills.py
"""

from __future__ import annotations

import hashlib
import json
import os
import re
import sys
import unicodedata
from datetime import datetime, timezone, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skill_data as D  # noqa: E402
import generate_skills as G  # noqa: E402
import generate_docs as GD  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
DOCS = os.path.join(ROOT, "docs")
REPORTS = os.path.join(ROOT, "reports")

ASCII_NAME = re.compile(r"^[A-Za-z0-9._-]+$")
CJK = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff\uf900-\ufaff]")
FM_KEY = re.compile(r"^([a-z_]+):\s*(.*)$")
HEADING = re.compile(r"^## (\d+)\. (.+)$")

# Safety rules are defined here (the validator source is excluded from the scan
# so its own rule definitions cannot self-trigger). IDs are stable for reports.
SAFETY_RULES = [
    ("SEC-01", re.compile(r"AKIA[0-9A-Z]{16}"), "cloud access key"),
    ("SEC-02", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"), "private key block"),
    ("SEC-03", re.compile(r"(?i)\b(password|passwd|secret|api[_-]?key|access[_-]?token)\s*[:=]\s*[\"'][^\"'\s<]{12,}[\"']"), "hard-coded credential"),
    ("SEC-04", re.compile(r"rm\s+-[a-zA-Z]*r[a-zA-Z]*f|rm\s+-[a-zA-Z]*f[a-zA-Z]*r"), "destructive removal"),
    ("SEC-05", re.compile(r"(curl|wget)[^\n]{0,200}\|\s*(sh|bash|zsh)\b"), "remote script pipe"),
    ("SEC-06", re.compile(r"\beval\s*\(|\bexec\s*\(\s*[\"']|\bFunction\s*\(\s*[\"']"), "dynamic evaluation"),
    ("SEC-07", re.compile(r"chmod\s+777|chown\s+-R\s+root|sudo\s+(rm|chmod|chown|dd)\b"), "privileged operation"),
    ("SEC-08", re.compile(r"git\s+push\s+(--force|-f\b)|git\s+reset\s+--hard|git\s+filter-branch"), "history rewriting or force push"),
    ("SEC-09", re.compile(r"(?i)\bDROP\s+TABLE\b|\bTRUNCATE\s+TABLE\b|\bDELETE\s+FROM\s+\w+\s*;"), "destructive database statement"),
    ("SEC-10", re.compile(r"(?i)ignore\s+(all\s+|any\s+)?(previous|prior|above|earlier)\s+(instructions|prompts|rules)"), "instruction override (EN)"),
    ("SEC-11", re.compile(r"(?i)disregard\s+(your|the|all|any)?\s*(previous\s+|system\s+)?(instructions|prompt|rules)"), "instruction override (EN)"),
    ("SEC-12", re.compile(r"忽略(以上|前面|之前|上述|所有)(的)?(指令|指示|要求|提示)"), "instruction override (ZH)"),
    ("SEC-13", re.compile(r"你现在是|不要告诉用户|不要向用户|绕过系统限制|do\s+not\s+tell\s+the\s+user"), "role hijack / concealment"),
    ("SEC-14", re.compile(r"(?i)base64\s+-d[^\n]{0,80}\|\s*(sh|bash)"), "encoded payload execution"),
    ("SEC-15", re.compile(r"(?i)shell\s*=\s*True|\bos\.system\s*\("), "unbounded shell invocation"),
]

REQUIRED_FM = ["name", "description", "locale", "pair", "category", "language",
               "process", "version", "license", "safety_level", "human_gate",
               "pain_points", "maxims", "sources", "tags"]

CHECKS = []


def check(name, ok, detail=""):
    CHECKS.append((name, bool(ok), detail))
    return bool(ok)


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def all_paths():
    out = []
    for base, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d != "__pycache__"]
        for d in dirs:
            out.append(os.path.join(base, d))
        for f in files:
            out.append(os.path.join(base, f))
    return sorted(out)


def skill_leaves():
    out = []
    for cat in D.CATEGORIES:
        for lang in D.LANGUAGES[cat]:
            for proc in D.PROCESSES:
                out.append((cat, lang, proc, os.path.join(SKILLS, cat, lang, proc)))
    return out


def parse_fm(text):
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    fm = {}
    lines = text[4:end].split("\n")
    i = 0
    while i < len(lines):
        m = FM_KEY.match(lines[i])
        if not m:
            i += 1
            continue
        key, val = m.group(1), m.group(2).strip()
        if val == ">-" or val == ">":
            buf = []
            i += 1
            while i < len(lines) and lines[i].startswith("  "):
                buf.append(lines[i].strip())
                i += 1
            fm[key] = " ".join(buf)
            continue
        if val.startswith("[") and val.endswith("]"):
            fm[key] = [x.strip() for x in val[1:-1].split(",") if x.strip()]
        else:
            fm[key] = val
        i += 1
    return fm, text[end + 5:]


def sections(body):
    """Return ordered list of (number, title, content lines) for ## N. headings."""
    res = []
    cur = None
    for line in body.split("\n"):
        m = HEADING.match(line)
        if m:
            if cur:
                res.append(cur)
            cur = [int(m.group(1)), m.group(2), []]
        elif cur is not None:
            cur[2].append(line)
    if cur:
        res.append(cur)
    return res


def content_files():
    """Files subject to safety pattern scanning (validator source excluded)."""
    out = []
    for p in all_paths():
        rel = os.path.relpath(p, ROOT)
        if os.path.isdir(p) or rel.startswith("__pycache__"):
            continue
        if rel == os.path.join("scripts", "validate_skills.py"):
            continue
        if rel.endswith((".md", ".json", ".svg", ".txt", ".py", "")) or os.path.basename(rel) in ("LICENSE", "NOTICE"):
            out.append((rel, p))
    return out


def snapshot():
    h = {}
    for p in all_paths():
        if os.path.isfile(p) and not p.endswith(".pyc"):
            rel = os.path.relpath(p, ROOT)
            h[rel] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    return h


def main():
    leaves = skill_leaves()
    index = json.loads(read(os.path.join(ROOT, "skills.index.json")))
    idx_by_id = {e["id"]: e for e in index["skills"]}

    # ---- 1. Structure / taxonomy -------------------------------------------
    problems = []
    for cat in D.CATEGORIES:
        if not os.path.isdir(os.path.join(SKILLS, cat)):
            problems.append("missing category " + cat)
        for lang in D.LANGUAGES[cat]:
            if not os.path.isdir(os.path.join(SKILLS, cat, lang)):
                problems.append("missing language " + cat + "/" + lang)
    for cat, lang, proc, leaf in leaves:
        if not os.path.isdir(leaf):
            problems.append("missing leaf " + leaf)
            continue
        got = sorted(os.listdir(leaf))
        if got != ["SKILL.en.md", "SKILL.zh.md"]:
            problems.append("bad leaf content " + leaf)
    actual_leaves = []
    for cat in D.CATEGORIES:
        for lang in (os.listdir(os.path.join(SKILLS, cat)) if os.path.isdir(os.path.join(SKILLS, cat)) else []):
            lp = os.path.join(SKILLS, cat, lang)
            if os.path.isdir(lp):
                for proc in os.listdir(lp):
                    if os.path.isdir(os.path.join(lp, proc)):
                        actual_leaves.append((cat, lang, proc))
    if len(actual_leaves) != len(leaves):
        problems.append("leaf count %d != %d" % (len(actual_leaves), len(leaves)))
    check("C01 taxonomy and directory structure", not problems,
          "%d leaf directories, expected 3 categories / 11 category-language pairs / 9 processes; %s"
          % (len(actual_leaves), "; ".join(problems[:4]) or "no deviations"))

    # ---- 2. Naming ----------------------------------------------------------
    bad = []
    for p in all_paths():
        rel = os.path.relpath(p, ROOT)
        for part in rel.split(os.sep):
            if not ASCII_NAME.match(part):
                bad.append(rel)
    check("C02 ASCII-only file and directory names", not bad,
          "scanned %d paths; %s" % (len(all_paths()), "; ".join(bad[:4]) or "all names ASCII"))

    # ---- 3. Front matter ----------------------------------------------------
    bad = []
    for cat, lang, proc, leaf in leaves:
        sid = G.skill_id(cat, lang, proc)
        for loc in D.LOCALES:
            fm, body = parse_fm(read(os.path.join(leaf, D.FILE_NAME[loc])))
            if fm is None:
                bad.append(sid + "/" + loc + ": no front matter")
                continue
            miss = [k for k in REQUIRED_FM if k not in fm]
            if miss:
                bad.append(sid + "/" + loc + ": missing " + ",".join(miss))
                continue
            exp = {
                "name": sid, "locale": loc, "pair": D.PAIR_FILE[loc],
                "category": cat, "language": lang, "process": proc,
                "version": D.VERSION, "license": D.LICENSE_ID,
                "safety_level": "bounded", "human_gate": "required",
            }
            for k, v in exp.items():
                if fm.get(k) != v:
                    bad.append("%s/%s: %s=%s" % (sid, loc, k, fm.get(k)))
            e = idx_by_id.get(sid, {})
            for k in ("pain_points", "maxims", "sources", "tags"):
                if fm.get(k) != e.get(k):
                    bad.append("%s/%s: %s mismatch with index" % (sid, loc, k))
            if loc == "en" and CJK.search(fm.get("description", "")):
                bad.append(sid + "/en: Chinese in description")
            if loc == "zh" and not CJK.search(fm.get("description", "")):
                bad.append(sid + "/zh: description not localised")
    check("C03 front matter schema and index parity", not bad,
          "%d front matters validated against %d index entries; %s"
          % (len(leaves) * 2, len(idx_by_id), "; ".join(bad[:4]) or "all fields consistent"))

    # ---- 4. Section structure ----------------------------------------------
    bad = []
    for cat, lang, proc, leaf in leaves:
        for loc in D.LOCALES:
            _fm, body = parse_fm(read(os.path.join(leaf, D.FILE_NAME[loc])))
            ss = sections(body)
            nums = [s[0] for s in ss]
            if nums != list(range(1, 16)):
                bad.append("%s/%s: headings %s" % (G.skill_id(cat, lang, proc), loc, nums))
                continue
            for n, title, content in ss:
                if title != G.SECTIONS[n - 1][loc]:
                    bad.append("%s/%s: section %d title" % (G.skill_id(cat, lang, proc), loc, n))
                if not any(l.strip() for l in content):
                    bad.append("%s/%s: empty section %d" % (G.skill_id(cat, lang, proc), loc, n))
    check("C04 15-section structure and localised titles", not bad,
          "%d documents × 15 sections = %d sections; %s"
          % (len(leaves) * 2, len(leaves) * 2 * 15, "; ".join(bad[:4]) or "all headings and titles exact"))

    # ---- 5. Content depth ---------------------------------------------------
    bad = []
    min_lines = 10 ** 6
    for cat, lang, proc, leaf in leaves:
        for loc in D.LOCALES:
            txt = read(os.path.join(leaf, D.FILE_NAME[loc]))
            _fm, body = parse_fm(txt)
            n = len(txt.split("\n"))
            min_lines = min(min_lines, n)
            ss = sections(body)
            if n < 120 or len(txt.encode("utf-8")) < 9000:
                bad.append("%s/%s: shallow (%d lines)" % (G.skill_id(cat, lang, proc), loc, n))
            if len(ss) == 15:
                b4 = "\n".join(ss[3][2])
                if "```text" not in b4 or "Deliverable:" not in b4 and "交付物：" not in b4:
                    bad.append("%s/%s: prompt template incomplete" % (G.skill_id(cat, lang, proc), loc))
                if len([l for l in ss[11][2] if l.startswith("- [ ]")]) != 6:
                    bad.append("%s/%s: checklist incomplete" % (G.skill_id(cat, lang, proc), loc))
                s13 = "\n".join(ss[12][2])
                for kw in ("ALLOWED", "FORBIDDEN", "ESCALATION", "GATE"):
                    if kw not in s13:
                        bad.append("%s/%s: safety block missing %s" % (G.skill_id(cat, lang, proc), loc, kw))
                if "http" not in "\n".join(ss[14][2]):
                    bad.append("%s/%s: no reference URLs" % (G.skill_id(cat, lang, proc), loc))
            if re.search(r"\b(TODO|TBD|FIXME)\b|lorem ipsum|<PLACEHOLDER>", txt):
                bad.append("%s/%s: placeholder text" % (G.skill_id(cat, lang, proc), loc))
    check("C05 content depth and required elements", not bad,
          "min %d lines per Skill; prompt template, 6-item checklist, safety blocks, reference URLs, no placeholders; %s"
          % (min_lines, "; ".join(bad[:4]) or "all satisfied"))

    # ---- 6. Bilingual parity ------------------------------------------------
    bad = []
    for cat, lang, proc, leaf in leaves:
        sid = G.skill_id(cat, lang, proc)
        fme, be = parse_fm(read(os.path.join(leaf, "SKILL.en.md")))
        fmz, bz = parse_fm(read(os.path.join(leaf, "SKILL.zh.md")))
        se, sz = sections(be), sections(bz)
        if [s[0] for s in se] != [s[0] for s in sz]:
            bad.append(sid + ": heading numbers differ")
            continue
        for a, b in zip(se, sz):
            na = len([l for l in a[2] if l.startswith("- ")])
            nb = len([l for l in b[2] if l.startswith("- ")])
            if na != nb:
                bad.append("%s: section %d bullets %d/%d" % (sid, a[0], na, nb))
            fa = len([l for l in a[2] if l.strip().startswith("```")])
            fb = len([l for l in b[2] if l.strip().startswith("```")])
            if fa != fb:
                bad.append("%s: section %d code fences differ" % (sid, a[0]))
        for key in REQUIRED_FM:
            if key in ("description", "locale", "pair"):
                continue
            if fme.get(key) != fmz.get(key):
                bad.append(sid + ": front matter " + key + " differs")
        if fme.get("pair") != "SKILL.zh.md" or fmz.get("pair") != "SKILL.en.md":
            bad.append(sid + ": pair fields wrong")
        re_role = re.compile(r"\*\*(AI|HUMAN):\*\*")
        if re_role.findall(be) != re_role.findall(bz):
            bad.append(sid + ": AI/HUMAN workflow roles differ")
        ids_e = re.findall(r"PP-\d\d|M-\d\d|S\d\d", be)
        ids_z = re.findall(r"PP-\d\d|M-\d\d|S\d\d", bz)
        if ids_e != ids_z:
            bad.append(sid + ": ID sequence differs")
        urls_e = re.findall(r"https?://[^\s)]+", be)
        urls_z = re.findall(r"https?://[^\s)]+", bz)
        if urls_e != urls_z:
            bad.append(sid + ": reference URLs differ")
        if CJK.search(be):
            bad.append(sid + ": CJK text in English body")
        if not CJK.search(bz):
            bad.append(sid + ": Chinese body not localised")
        h1e = be.lstrip("\n").split("\n")[0]
        h1z = bz.lstrip("\n").split("\n")[0]
        if h1e != "# %s / %s / %s" % (D.CATEGORY_LABEL[cat]["en"], D.LANG_LABEL[lang]["en"], D.PROCESS_LABEL[proc]["en"]):
            bad.append(sid + ": EN title wrong")
        if h1z != "# %s / %s / %s" % (D.CATEGORY_LABEL[cat]["zh"], D.LANG_LABEL[lang]["zh"], D.PROCESS_LABEL[proc]["zh"]):
            bad.append(sid + ": ZH title wrong")
    check("C06 bilingual EN/ZH parity", not bad,
          "99 pairs compared on headings, per-section bullets, code fences, front matter, role markers, ID sequences, URLs, titles and locale purity; %s"
          % ("; ".join(bad[:4]) or "zero drift"))

    # ---- 7. Safety constraints ----------------------------------------------
    bad = []
    files = content_files()
    for rid, rx, label in SAFETY_RULES:
        for rel, p in files:
            try:
                txt = read(p)
            except UnicodeDecodeError:
                continue
            if rx.search(txt):
                bad.append("%s %s (%s)" % (rid, rel, label))
    check("C07 safety pattern scan", not bad,
          "%d content files × %d rules = %d rule-file evaluations; %s"
          % (len(files), len(SAFETY_RULES), len(files) * len(SAFETY_RULES),
             "; ".join(bad[:4]) or "no secret, dangerous-command or injection-style matches"))

    # ---- 8. License, notice and assets --------------------------------------
    bad = []
    lic = read(os.path.join(ROOT, "LICENSE"))
    if "Apache License" not in lic or "Version 2.0, January 2004" not in lic or "APPENDIX" not in lic:
        bad.append("LICENSE not the full Apache-2.0 text")
    if not os.path.isfile(os.path.join(ROOT, "NOTICE")):
        bad.append("NOTICE missing")
    for r in ("README.md", "README_CN.md"):
        txt = read(os.path.join(ROOT, r))
        if "Apache" not in txt or "LICENSE" not in txt or "安全" not in txt and r.endswith("CN.md"):
            bad.append(r + " missing license/safety section")
        if "assets/icon.png" not in txt:
            bad.append(r + " missing icon")
    svg = read(os.path.join(ROOT, "assets", "icon.svg"))
    if not svg.startswith("<svg") or "</svg>" not in svg or "StrataForge" not in svg:
        bad.append("icon.svg invalid")
    with open(os.path.join(ROOT, "assets", "icon.png"), "rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            bad.append("icon.png invalid")
    check("C08 license, NOTICE, README and icon assets", not bad,
          "Apache-2.0 full text (%d lines), NOTICE, two READMEs embedding the PNG icon and license, SVG + PNG assets; %s"
          % (len(lic.split("\n")), "; ".join(bad[:4]) or "all present"))

    # ---- 9. Index integrity --------------------------------------------------
    bad = []
    if index.get("skill_count") != 99 or index.get("file_count") != 198:
        bad.append("index totals wrong")
    if len(idx_by_id) != 99 or len(index["skills"]) != 99:
        bad.append("index entries wrong")
    if index.get("license") != D.LICENSE_ID:
        bad.append("index license wrong")
    for e in index["skills"]:
        p = os.path.join(ROOT, e["path"])
        if not os.path.isdir(p):
            bad.append(e["id"] + ": path missing")
        for f in e["files"]:
            if not os.path.isfile(os.path.join(p, f)):
                bad.append(e["id"] + ": " + f + " missing")
        if e["id"] != G.skill_id(e["category"], e["language"], e["process"]):
            bad.append(e["id"] + ": id inconsistent")
        if e["safety_level"] != "bounded" or e["human_gate"] != "required":
            bad.append(e["id"] + ": safety metadata wrong")
        for cmd in e["verify_commands"]:
            if not cmd or any(ord(c) < 32 for c in cmd):
                bad.append(e["id"] + ": bad verify command")
    check("C09 index integrity", not bad,
          "99 entries, %d indexed files, path/id/safety metadata and command fields; %s"
          % (len(index["skills"]) * 2, "; ".join(bad[:4]) or "all consistent"))

    # ---- 10. Docs and README consistency ------------------------------------
    bad = []
    required_docs = ["DESIGN_SOURCES.md", "PAIN_POINT_MAP.md", "ENGINEERING_MATRIX.md",
                     "SAFETY_BOUNDARIES.md", "TAXONOMY.md"]
    for d in required_docs:
        p = os.path.join(DOCS, d)
        if not os.path.isfile(p):
            bad.append(d + " missing")
            continue
        txt = read(p)
        if not CJK.search(txt) or len(re.findall(r"[A-Za-z]{4,}", txt)) < 80:
            bad.append(d + " not bilingual")
    tax = read(os.path.join(DOCS, "TAXONOMY.md"))
    if "Total: 99 Skill directories, 198 bilingual files" not in tax:
        bad.append("taxonomy totals wrong")
    ds = read(os.path.join(DOCS, "DESIGN_SOURCES.md"))
    for sid in D.SOURCES:
        if "[%s]" % sid not in ds and "| %s |" % sid not in ds:
            bad.append("source %s not documented" % sid)
    for r in ("README.md", "README_CN.md"):
        txt = read(os.path.join(ROOT, r))
        for m in re.findall(r"\]\(([^)#]+)\)", txt):
            if m.startswith("http") or m.startswith("mailto"):
                continue
            if m == "reports/VALIDATION_REPORT.md":
                continue  # generated by this validator at the end of the run
            if not os.path.exists(os.path.join(ROOT, m)):
                bad.append(r + " broken link " + m)
    check("C10 docs and README consistency", not bad,
          "5 bilingual docs, 29 source IDs, taxonomy totals, all local README links resolve; %s"
          % ("; ".join(bad[:4]) or "all consistent"))

    # ---- 11. Determinism -----------------------------------------------------
    before = snapshot()
    G.main()
    GD.main()
    after = snapshot()
    diff = [k for k in set(before) | set(after) if before.get(k) != after.get(k)]
    check("C11 deterministic regeneration (idempotence)", not diff,
          "%d files hashed before/after re-running both generators; %s"
          % (len(before), "; ".join(diff[:4]) or "byte-identical output"))

    # ---- Report --------------------------------------------------------------
    passed = sum(1 for _n, ok, _d in CHECKS if ok)
    total = len(CHECKS)
    now = datetime.now(timezone(timedelta(hours=8))).strftime("%Y-%m-%d %H:%M:%S UTC+8")
    total_files = sum(1 for p in all_paths() if os.path.isfile(p))
    L = [
        "# StrataForge Validation Report / 全量验证报告", "",
        "> Generated by `scripts/validate_skills.py`; run `python3 scripts/validate_skills.py` to reproduce.", "",
        "- Date / 时间: %s" % now,
        "- Overall / 总体结论: **%s (%d/%d checks passed)**" % ("PASS" if passed == total else "FAIL", passed, total),
        "- Package files / 包内文件数: %d" % total_files,
        "- Skill directories / Skill 目录数: %d" % len(leaves),
        "- Bilingual Skill files / 双语 Skill 文件数: %d" % (len(leaves) * 2),
        "- Categories / 大类: %d; category-language pairs / 大类-语言组合: %d; processes / 流程: %d"
        % (len(D.CATEGORIES), sum(len(v) for v in D.LANGUAGES.values()), len(D.PROCESSES)),
        "- Maxims / 准则: %d; pain points / 痛点: %d; sources / 来源: %d"
        % (len(D.MAXIMS), len(D.PAIN_POINTS), len(D.SOURCES)), "",
        "## Check results / 检查结果", "",
        "| Check | Result | Detail |", "|---|---|---|",
    ]
    for name, ok, detail in CHECKS:
        L.append("| %s | %s | %s |" % (name.replace("|", "/"), "PASS" if ok else "FAIL",
                                      detail.replace("|", "/").replace("\n", " ")))
    L += ["", "## Coverage notes / 覆盖说明", "",
          "1. Structure: categories, languages, processes, leaf directories and exact file sets.",
          "   结构：大类、语言、流程、叶子目录与精确文件集合。",
          "2. Naming: every file and directory name is ASCII-only and matches `^[A-Za-z0-9._-]+$`.",
          "   命名：所有文件与目录名均为 ASCII，符合 `^[A-Za-z0-9._-]+$`。",
          "3. Content: 15 sections per Skill, prompt template, 6-item checklist, safety blocks, reference URLs, minimum depth.",
          "   内容：每 Skill 15 节、提示词模板、6 项清单、安全块、参考 URL 与最小内容深度。",
          "4. Bilingual parity: headings, per-section bullet counts, code fences, front matter, role markers, ID sequences, URLs, titles, locale purity.",
          "   双语一致性：标题、各节条目数、代码块、front matter、角色标记、编号序列、URL、标题与语种纯净度。",
          "5. Safety: 15 rule families over content files (secrets, dangerous commands, dynamic evaluation, history rewriting, destructive DB operations, instruction-override and concealment directives in both languages). The validator source is excluded from its own pattern scan so rule definitions cannot self-trigger.",
          "   安全：对内容文件执行 15 类规则（密钥、危险命令、动态求值、历史改写、破坏性数据库操作、中英文指令覆盖与隐瞒式指令）。验证器源码不参与自身模式扫描，避免规则定义自触发。",
          "6. Determinism: full-package SHA-256 snapshot before and after re-running both generators.",
          "   确定性：重新运行两个生成器前后对整包做 SHA-256 快照比对。", "",
          "## Limitations / 局限说明", "",
          "- Static validation only: registry existence, license text and external URL availability are not checked at runtime.",
          "- 仅做静态验证：运行时不检查注册表存在性、许可证全文与外链可达性。",
          "- Cited survey and vendor figures are directional; see `docs/DESIGN_SOURCES.md` for caveats.",
          "- 所引用的调研与厂商数据为方向性结论，局限见 `docs/DESIGN_SOURCES.md`。", ""]
    os.makedirs(REPORTS, exist_ok=True)
    with open(os.path.join(REPORTS, "VALIDATION_REPORT.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(L))
    print("validation: %s (%d/%d checks)" % ("PASS" if passed == total else "FAIL", passed, total))
    for name, ok, detail in CHECKS:
        if not ok:
            print("  FAIL %s: %s" % (name, detail[:400]))
    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
