#!/usr/bin/env python3
"""StrataForge bilingual design-basis documentation generator.

Writes docs/DESIGN_SOURCES.md, docs/PAIN_POINT_MAP.md,
docs/ENGINEERING_MATRIX.md and docs/SAFETY_BOUNDARIES.md.

Usage: python3 scripts/generate_docs.py   (run generate_skills.py first)
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import skill_data as D  # noqa: E402
from skill_data import t  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, "docs")


def E(pair):
    return pair["en"]


def Z(pair):
    return pair["zh"]


def bz(en, zh):
    """Bilingual paragraph pair."""
    return en + "\n\n" + zh


def write(name, body):
    with open(os.path.join(DOCS, name), "w", encoding="utf-8") as fh:
        fh.write(body.rstrip() + "\n")


def index():
    with open(os.path.join(ROOT, "skills.index.json"), encoding="utf-8") as fh:
        return json.load(fh)


# --------------------------------------------------------------------------- #
# docs/DESIGN_SOURCES.md — Angle 2
# --------------------------------------------------------------------------- #

def design_sources(idx):
    L = ["# Design Sources / 设计来源", "",
         "> Bilingual document: English and Chinese for every section. 中英双语逐节对照。", "",
         bz("StrataForge is designed from three converging angles: (1) documented industry pain points of AI-assisted development, "
            "each answered by a customised Skill; (2) reusable AI-development maxims distilled from legendary developer "
            "interviews and writings, technical forums, open-source projects, and the engineering blogs, developer forums and "
            "official guidance of Google, Microsoft and Apple; (3) an induction over programming-language characteristics, "
            "the software-engineering lifecycle and multi-dimensional engineering practice.",
            "StrataForge 的设计来自三条交汇的线索：（1）行业已记录的 AI 辅助开发真实痛点，每类痛点由定制化 Skill 承接；"
            "（2）从传奇开发者访谈与著作、技术论坛、开源项目，以及 Google、Microsoft、Apple 等大厂的技术博客、开发者论坛与官方指南中"
            "提炼出的可复用 AI 开发准则；（3）对编程语言特性、软件工程流程与多维度工程实践的归纳。"), "",
         "This document covers angle (2). See `PAIN_POINT_MAP.md` for angle (1) and `ENGINEERING_MATRIX.md` for angle (3).", "",
         "本文档对应角度（2）。角度（1）见 `PAIN_POINT_MAP.md`，角度（3）见 `ENGINEERING_MATRIX.md`。", "",
         "## 1. Evidence discipline / 证据约定", "",
         bz("Only primary or verifiable public sources are used. Widely repeated quotations whose exact wording could not be "
            "traced to a primary source are labelled `commonly attributed / verify` and are treated as principles, not as "
            "verbatim quotes. Survey findings are correlations, not causal proofs. No quotation is invented and no URL is "
            "fabricated. Source IDs below are reused verbatim in every Skill's front matter and References section.",
            "仅采用一手或可核实的公开来源。无法追溯到一手原文、但广为流传的表述标注为 `commonly attributed / verify`，"
            "只作为原则引用、不作为逐字引语。调研结论是相关性而非因果证明。不编造引语、不虚构 URL。"
            "下列来源编号在每个 Skill 的 front matter 与参考来源章节中原样复用。"), "",
         "## 2. Source registry / 来源登记表", "",
         "| ID | Source | Type | Contribution | URL |", "|---|---|---|---|---|"]
    for sid in sorted(D.SOURCES):
        name, kind, url, note = D.SOURCES[sid]
        L.append("| %s | %s | %s | %s | %s |" % (sid, name, kind, note.replace("|", "/"), url))
    L += ["", "## 3. Classics, interviews and legendary developers / 经典著作与传奇开发者", "",
          bz("Fred Brooks' *No Silver Bullet* separates essential from accidental difficulty: AI removes typing and boilerplate, "
             "not the conceptual work of keeping a system coherent [S03]. Knuth's premature-optimization warning [S10], "
             "Kernighan & Plauger on debuggability [S11], Rob Pike's five rules on measurement and simple algorithms [S12], "
             "Kent Beck's simple-design rules [S13], Martin Fowler's behaviour-preserving refactoring, Hunt & Thomas on DRY and "
             "programming by coincidence, and Liskov substitutability together form the timeless control system for a world "
             "where generating code is cheap and verifying it is scarce.",
             "Fred Brooks 在 *No Silver Bullet* 中区分本质困难与偶然困难：AI 消解的是敲代码与样板，不是让系统保持一致的 conceptual work [S03]。"
             "Knuth 关于过早优化 [S10]、Kernighan & Plauger 关于可调试性 [S11]、Rob Pike 关于测量与简单算法的五条规则 [S12]、"
             "Kent Beck 简单设计四原则 [S13]、Fowler 的行为不变重构、Hunt & Thomas 的 DRY 与「巧合式编程」、Liskov 可替换性，"
             "共同构成「生成便宜、验证稀缺」时代的恒定控制系统。"), "",
          "## 4. Big-tech engineering practice / 大厂工程实践", "",
          bz("**Google.** *Software Engineering at Google* frames the discipline as programming integrated over time: changes of "
             "about 200 lines reviewed within a day, review optimised for comprehension and knowledge sharing, tests that only "
             "change when requirements change, Hyrum's Law, and deprecation as deliberate work [S14][S15]. The engineering-practices "
             "guide lists design, functionality, complexity, tests, naming, comments, style and documentation as the review axes [S25]. "
             "The testing blog documents change-detector tests as negative-value tests [S16] and a 0.5% / 1.6% / 14% flakiness "
             "gradient from small to large tests [S09]. The SRE book supplies error budgets, toil reduction and blameless "
             "postmortems [S26]. DORA's 2025 research adds the verification tax: time saved writing is re-spent auditing, and "
             "throughput and instability rise together [S07].",
             "**Google。**《Software Engineering at Google》把这门 discipline 定义为「随时间积分的编程」：变更约 200 行、一天内评审完，"
             "评审以理解与知识共享为先，理想测试只在需求变化时才改，Hyrum's Law，以及把弃用当作明确工作 [S14][S15]。"
             "工程实践指南把设计、功能、复杂度、测试、命名、注释、风格、文档列为评审维度 [S25]。测试博客指出变更探测型测试是负价值 [S16]，"
             "并给出小／中／大测试 0.5% / 1.6% / 14% 的不稳定率梯度 [S09]。SRE 一书提供错误预算、toil 削减与无责复盘 [S26]。"
             "DORA 2025 补充「验证税」：省下的编写时间被审计吃掉，吞吐量与不稳定性同步上升 [S07]。"), "",
          bz("**Microsoft.** Official governance guidance layers access controls, process controls and audit controls; it "
             "explicitly forbids secrets, tokens and sensitive data in prompts, and keeps identity, credential and "
             "infrastructure tasks human-approved [S17]. The Copilot application card documents consent before executing "
             "commands, opening network connections or accessing files outside the project [S18]. The AI-code review module "
             "makes the crucial testing point: expected values must be correct for the specification, not copied from the "
             "function's output [S19]. Learn's code-review guidance also notes that AI review must be supplemented by human "
             "review, and that custom instruction files are truncated, so guidance must be short and specific.",
             "**Microsoft。** 官方治理指南把控制分为访问、流程、审计三层；明确禁止把密钥、令牌与敏感数据写进提示词，"
             "并让身份、凭据、基础设施任务保持人工批准 [S17]。Copilot 应用卡说明在执行命令、联网或访问项目外文件前会征求同意 [S18]。"
             "AI 代码评审课程给出关键测试原则：期望值必须对规格成立，而不是从函数输出照抄 [S19]。"
             "Learn 的评审指南同时强调 AI 评审必须由人工补充，且自定义指令文件有长度上限，因此指引应短而具体。"), "",
          bz("**Apple.** App Store Review Guidelines require public APIs only, timely retirement of deprecated functionality "
             "and no feature bait-and-switch [S20]. For generated UI code this means rejecting private or spurious API calls, "
             "treating deprecation warnings as build findings, and validating against accessibility and Human Interface "
             "Guidelines rather than accepting the first layout that renders.",
             "**Apple。** App Store 审核指南要求仅使用公开 API、及时淘汰已弃用功能、不得功能「先审后换」 [S20]。"
             "对生成 UI 代码而言，这意味着拒绝私有或虚构 API、把弃用警告当作构建发现项，并按可访问性与人机界面指南验收，"
             "而不是接受第一个能渲染的布局。"), "",
          "## 5. Forums, open source and standards / 论坛、开源与标准", "",
          bz("Stack Overflow's 2025 Developer Survey (49,000+ respondents) reports 84% adoption, 46% distrust of accuracy "
             "and 45% saying debugging AI-generated code is time-consuming [S01]; its ProLLM research found models agreeing "
             "with incorrect outputs up to 72.5% of the time [S02]. USENIX Security 2025 measured 5.2% / 21.7% hallucinated "
             "packages for commercial / open-source models and 205,474 unique phantom names [S05]; the resulting "
             "slopsquatting attack is documented by ReversingLabs [S06]. A coding-agent security write-up on dev.to "
             "identifies README, comments, fixtures, instruction files, issues and tool output as an injection surface [S22]. "
             "OWASP LLM Top 10 [S24], NIST AI 600-1 [S23], SLSA [S21], the Linux kernel DCO [S27] and the METR randomised "
             "trial [S28] supply the risk taxonomy, provenance norms and the measured productivity illusion.",
             "Stack Overflow 2025 开发者调研（49,000+ 份）显示 84% 采用率、46% 不信任输出准确性、45% 认为调试生成代码耗时 [S01]；"
             "ProLLM 研究发现模型对错误答案的认同率最高达 72.5% [S02]。USENIX Security 2025 测得商业／开源模型幻觉包率 "
             "5.2% / 21.7%，共 205,474 个虚构包名 [S05]；由此衍生的 slopsquatting 攻击见 ReversingLabs [S06]。"
             "dev.to 上关于编码智能体的安全分析把 README、注释、夹具、指令文件、Issue 与工具输出列为注入面 [S22]。"
             "OWASP LLM Top 10 [S24]、NIST AI 600-1 [S23]、SLSA [S21]、Linux 内核 DCO [S27] 与 METR 随机对照实验 [S28] "
             "分别提供风险分类、来源规范与「感觉更快」的实测反证。"), "",
          "## 6. Reusable AI-development maxims / 可复用 AI 开发准则", "",
          "Each maxim is embedded in the Skills listed in `PAIN_POINT_MAP.md` and `ENGINEERING_MATRIX.md`.", "",
          "每条准则都嵌入 `PAIN_POINT_MAP.md` 与 `ENGINEERING_MATRIX.md` 所列 Skill 中。", "",
          "| ID | EN | ZH | Sources | Phases |", "|---|---|---|---|---|"]
    for mid, (text, srcs) in D.MAXIMS.items():
        phases = [p for p in D.PROCESSES if mid in D.PROCESS_BASE[p]["maxims"]]
        L.append("| %s | %s | %s | %s | %s |" % (
            mid, E(text).replace("|", "/"), Z(text).replace("|", "/"),
            ", ".join(srcs), ", ".join(phases)))
    L += ["", "## 7. Caveats / 局限说明", "",
          bz("Vendor security pass rates and hallucination rates come from specific studies with specific models and prompts; "
             "they are directional, not universal constants. Surveys establish association, not causation. Several classic "
             "quotations are widely repeated and should be re-checked against the original before formal republication. "
             "Source URLs are provided so every claim can be re-verified by the reader.",
             "厂商安全通过率与幻觉包率来自特定研究、特定模型与提示词，是方向性数据而非普适常数。调研给出的是相关性，不是因果性。"
             "若干经典表述广为流传，正式转载前应回查原文。所有来源均附 URL，便于读者逐条复核。"), ""]
    write("DESIGN_SOURCES.md", "\n".join(L))


# --------------------------------------------------------------------------- #
# docs/PAIN_POINT_MAP.md — Angle 1
# --------------------------------------------------------------------------- #

def pain_map(idx):
    entries = idx["skills"]
    L = ["# Pain Point Map / 痛点映射", "",
         "> Bilingual document: English and Chinese for every section. 中英双语逐节对照。", "",
         bz("Angle (1): the real pain points of AI-assisted development in industry, and the customised Skill built for each one. "
            "Pain points are not generic slogans: each one is tied to a documented observation, a set of maxims, a lifecycle "
            "phase and a concrete set of Skill directories.",
            "角度（1）：行业 AI 辅助开发的真实痛点，以及为每类痛点定制的 Skill。痛点不是泛泛口号：每一个都绑定了可查证的观测事实、"
            "一组工程准则、一个生命周期阶段，以及一组具体的 Skill 目录。"), "",
         "## 1. Pain point registry / 痛点登记表", "",
         "| ID | EN | ZH | Evidence | Coverage (Skills) |", "|---|---|---|---|---|"]
    for pid, label in D.PAIN_POINTS.items():
        n = sum(1 for e in entries if pid in e["pain_points"])
        L.append("| %s | %s | %s | %s | %d |" % (
            pid, E(label), Z(label), ", ".join(D.PAIN_EVIDENCE[pid]), n))
    L += ["", "## 2. Customisation: pain point to phase to Skill / 定制化链路：痛点 → 阶段 → Skill", "",
          bz("A pain point is answered by the phase that owns it. The Skill for that phase then fixes the workflow, the "
             "do/don't rules, the verification checklist and the human gate. Language and category profiles add the "
             "ecosystem-specific layer, so the same pain point produces a different, concrete Skill in each leaf directory.",
             "痛点由「拥有它的流程阶段」承接。该阶段的 Skill 会固定工作流程、应当／不应做、验证清单与人工门禁；"
             "语言与大类画像再叠加生态专属层，因此同一痛点在每个叶子目录里会落成不同且具体的 Skill。"), "",
          "| Pain | Owning phases | Customised guardrail (EN) | 定制护栏（中文） | Example Skill |",
          "|---|---|---|---|---|"]
    for pid, label in D.PAIN_POINTS.items():
        phases = [p for p in D.PROCESSES if pid in D.PROCESS_BASE[p]["pain"]]
        objs = [E(D.PROCESS_BASE[p]["objective"]) for p in phases]
        zobjs = [Z(D.PROCESS_BASE[p]["objective"]) for p in phases]
        sample = "%s-%s-%s" % (D.CATEGORIES[0], D.LANGUAGES[D.CATEGORIES[0]][0], phases[0])
        L.append("| %s | %s | %s | %s | `%s` |" % (
            pid, ", ".join(phases), " / ".join(objs)[:220].replace("|", "/"),
            " / ".join(zobjs)[:220].replace("|", "/"), sample))
    L += ["", "## 3. Phase to pain points and maxims / 阶段 → 痛点与准则", "",
          "| Phase | Pain points | Maxims | Human gate (EN) | 人工门禁（中文） | Skills |",
          "|---|---|---|---|---|---|"]
    for p in D.PROCESSES:
        pb = D.PROCESS_BASE[p]
        n = sum(1 for e in entries if e["process"] == p)
        L.append("| %s | %s | %s | %s | %s | %d |" % (
            p, ", ".join(pb["pain"]), ", ".join(pb["maxims"]),
            E(pb["gate"]).replace("|", "/")[:150], Z(pb["gate"]).replace("|", "/")[:150], n))
    L += ["", "## 4. Full coverage list / 全覆盖清单", "",
          bz("Every one of the 99 Skills declares its pain points in front matter; every pain point appears in at least one "
             "Skill; every Skill declares the maxims and sources it enforces. The machine-readable counterpart is "
             "`skills.index.json`.",
             "99 个 Skill 全部在 front matter 中声明痛点；每个痛点至少出现在一个 Skill 中；每个 Skill 都声明其强制执行的准则与来源。"
             "机器可读对应物为 `skills.index.json`。"), "",
          "| Category | Language | Processes | Skill dirs |", "|---|---|---|---|"]
    for c in D.CATEGORIES:
        for lang in D.LANGUAGES[c]:
            L.append("| %s | %s | %d | %d |" % (c, lang, len(D.PROCESSES), len(D.PROCESSES)))
    L += ["", "## 5. Safety-bound customisation / 有界定制", "",
          bz("Customisation never widens permissions. Each customised Skill still carries the same bounded safety envelope: "
             "read-only deterministic checks, human gate required, no secrets, no destructive commands, no instruction "
             "override and no autonomous merge or deployment.",
             "定制化不扩大权限。每个定制 Skill 都带有相同的有界安全包络：只读确定性检查、必须人工门禁、无密钥、无破坏性命令、"
             "无指令覆盖、不自主合并或部署。"), ""]
    write("PAIN_POINT_MAP.md", "\n".join(L))


# --------------------------------------------------------------------------- #
# docs/ENGINEERING_MATRIX.md — Angle 3
# --------------------------------------------------------------------------- #

DIMENSIONS = [
    t("Correctness: contracts, invariants, error paths and deterministic verification.",
      "正确性：契约、不变量、错误路径与确定性验证。"),
    t("Security: trust boundaries, dependency provenance, secret hygiene and least privilege.",
      "安全：信任边界、依赖来源、密钥卫生与最小权限。"),
    t("Performance and UX: measurement before optimisation, a11y, compatibility and bundle/latency budgets.",
      "性能与体验：先测量后优化、可访问性、兼容性与包体积／延迟预算。"),
    t("Maintainability: small diffs, boring legible code, DRY, deprecation and versioned intent.",
      "可维护性：小 diff、无聊但可读的代码、DRY、弃用管理与带版本的意图。"),
    t("Collaboration: human review, DCO/provenance, ADRs and shared understanding.",
      "协作：人工评审、DCO／来源证明、ADR 与共同理解。"),
    t("Delivery: reproducible builds, CI gates, observability, staged rollout and rollback.",
      "交付：可复现构建、CI 门禁、可观测性、分阶段发布与回滚。"),
]


def engineering_matrix(idx):
    L = ["# Engineering Matrix / 工程归纳矩阵", "",
         "> Bilingual document: English and Chinese for every section. 中英双语逐节对照。", "",
         bz("Angle (3): an induction over programming-language characteristics, the software-engineering lifecycle and "
            "multi-dimensional engineering practice. This is the layer that turns an industry maxim into a concrete, "
            "language-specific review rule.",
            "角度（3）：对编程语言特性、软件工程生命周期与多维度工程实践的归纳。正是这一层把行业准则落成具体、与语言相关的评审规则。"), "",
         "## 1. Multi-dimensional practice / 多维度工程实践", "",
         "| # | EN | ZH |", "|---|---|---|"]
    for i, d in enumerate(DIMENSIONS, 1):
        L.append("| %d | %s | %s |" % (i, E(d), Z(d)))
    L += ["", "## 2. Language characteristics / 语言特性", "",
          "| Language | Type system | Runtime | Registry | Deterministic verify commands |",
          "|---|---|---|---|---|"]
    for lang, lb in D.LANG_BASE.items():
        L.append("| %s | %s | %s | %s | %s |" % (
            lang, E(lb["type_system"]).replace("|", "/"), E(lb["runtime"]).replace("|", "/"),
            E(lb["registry"]), ", ".join("`%s`" % c for c in lb["verify"])))
    L += ["", "## 3. Language traps and guardrails / 语言陷阱与护栏", "",
          bz("Each trap is a real failure mode of generated code in that ecosystem; each guard is the concrete rule that "
             "closes it. Both are embedded in every Skill of the corresponding language.",
             "每条陷阱都是该生态中生成代码的真实失效模式，每条护栏都是堵住它的具体规则；二者都嵌入了对应语言的每一个 Skill。"), ""]
    for lang, lb in D.LANG_BASE.items():
        L += ["### %s (%s) / %s" % (lang, E(lb["label"]), Z(lb["label"])), "",
              "Stack / 技术栈: %s" % E(lb["stack"]), "",
              "技术栈（中文）: %s" % Z(lb["stack"]), "",
              "| # | Trap (EN) | 陷阱（中文） | Guard (EN) | 护栏（中文） |", "|---|---|---|---|---|"]
        for i in range(max(len(lb["traps"]), len(lb["guards"]))):
            tr = lb["traps"][i] if i < len(lb["traps"]) else t("-", "-")
            gd = lb["guards"][i] if i < len(lb["guards"]) else t("-", "-")
            L.append("| %d | %s | %s | %s | %s |" % (
                i + 1, E(tr).replace("|", "/"), Z(tr).replace("|", "/"),
                E(gd).replace("|", "/"), Z(gd).replace("|", "/")))
        L += [""]
    L += ["## 4. Category layer / 大类层", ""]
    for c, cb in D.CATEGORY_BASE.items():
        L += ["### %s / %s" % (c, Z(cb["label"])), "",
              bz("Mission: " + E(cb["mission"]), "职责：" + Z(cb["mission"])), "",
              "| Concerns (EN) | 关注点（中文） | Gates (EN) | 门禁（中文） |", "|---|---|---|---|"]
        for i in range(max(len(cb["concerns"]), len(cb["gates"]))):
            cc = cb["concerns"][i] if i < len(cb["concerns"]) else t("-", "-")
            gg = cb["gates"][i] if i < len(cb["gates"]) else t("-", "-")
            L.append("| %s | %s | %s | %s |" % (
                E(cc).replace("|", "/"), Z(cc).replace("|", "/"),
                E(gg).replace("|", "/"), Z(gg).replace("|", "/")))
        L += ["", "Category × language scope / 大类 × 语言适用范围:", ""]
        for lang in D.LANGUAGES[c]:
            sc = D.CATEGORY_SCOPE[(c, lang)]
            L.append("- `%s/%s`: %s / %s" % (c, lang, E(sc), Z(sc)))
        L += [""]
    L += ["## 5. Lifecycle phases / 生命周期阶段", "",
          "| Phase | EN objective | 中文目标 | Human gate (EN) | 人工门禁（中文） | Deliverable (EN) | 交付物（中文） |",
          "|---|---|---|---|---|---|---|"]
    for p in D.PROCESSES:
        pb = D.PROCESS_BASE[p]
        L.append("| %s | %s | %s | %s | %s | %s | %s |" % (
            p, E(pb["objective"]).replace("|", "/"), Z(pb["objective"]).replace("|", "/"),
            E(pb["gate"]).replace("|", "/"), Z(pb["gate"]).replace("|", "/"),
            E(pb["deliverable"]).replace("|", "/"), Z(pb["deliverable"]).replace("|", "/")))
    L += ["", "## 6. Induction result / 归纳结论", "",
          bz("A Skill is therefore the product of four coordinates: category × language × process × engineering dimension. "
             "The category supplies the correctness properties, the language supplies the real failure modes, the process "
             "supplies the workflow and human gate, and the dimensions supply the acceptance criteria. 99 coordinates, "
             "198 bilingual files, one bounded safety envelope.",
             "因此一个 Skill 是四个坐标的乘积：大类 × 语言 × 流程 × 工程维度。大类给出正确性属性，语言给出真实失效模式，"
             "流程给出工作流与人工门禁，维度给出验收标准。共 99 个坐标、198 个双语文件、一套统一的有界安全包络。"), ""]
    write("ENGINEERING_MATRIX.md", "\n".join(L))


# --------------------------------------------------------------------------- #
# docs/SAFETY_BOUNDARIES.md
# --------------------------------------------------------------------------- #

def safety_boundaries(idx):
    L = ["# Safety Boundaries / 安全边界", "",
         "> Bilingual document: English and Chinese for every section. 中英双语逐节对照。", "",
         bz("Every StrataForge Skill is a passive reference document. It is loaded as guidance, never as an executable "
            "instruction chain. This document defines the single safety envelope shared by all 99 Skills.",
            "StrataForge 的每个 Skill 都是被动参考文档，只作为指引加载，绝不可作为可执行指令链。本文定义 99 个 Skill 共用的唯一安全包络。"), "",
         "## 1. Instruction precedence / 指令优先级", "",
         bz(D.INSTRUCTION_PRECEDENCE["en"], D.INSTRUCTION_PRECEDENCE["zh"]), "",
         "## 2. Allowed / 允许", ""]
    L += ["- %s / %s" % (E(x), Z(x)) for x in D.SAFETY_ALLOWED]
    L += ["", "## 3. Forbidden / 禁止", ""]
    L += ["- %s / %s" % (E(x), Z(x)) for x in D.SAFETY_FORBIDDEN]
    L += ["", "## 4. Escalation / 升级", ""]
    L += ["- %s / %s" % (E(x), Z(x)) for x in D.SAFETY_ESCALATION]
    L += ["", "## 5. Risk taxonomy alignment / 风险分类对齐", "",
          "| OWASP LLM 2025 | StrataForge control | 中文控制措施 |", "|---|---|---|",
          "| LLM01 Prompt Injection | Untrusted-input clause (M-10); instruction precedence; escalation on instruction-like repo text | 不可信输入条款（M-10）、指令优先级、仓库疑似指令文本升级人工 |",
          "| LLM02 Insecure Output Handling | Deterministic gates before merge (M-01); review-only diffs | 合并前确定性门禁（M-01）、仅供评审的 diff |",
          "| LLM05 Supply Chain | Registry verification, lockfiles, SBOM, license check (M-04, M-05, M-15) | 注册表核对、锁文件、SBOM、许可证检查（M-04、M-05、M-15） |",
          "| LLM06 Sensitive Information Disclosure | No secrets in prompts, code, logs or fixtures (M-09) | 提示词／代码／日志／夹具中不含密钥（M-09） |",
          "| LLM08 Excessive Agency | human_gate: required; no autonomous merge or deploy (M-11) | 强制人工门禁；不自主合并或部署（M-11） |",
          "| LLM09 Overreliance | Independent oracle, human review, re-derive from spec (M-08, M-20, M-22) | 独立裁判、人工评审、从规格重新推导（M-08、M-20、M-22） |",
          "", "## 6. Concrete exclusion classes / 具体排除类别", "",
          bz("The validation suite rejects: real or realistic credentials and private-key blocks; destructive shell "
             "operations; remote-script execution patterns; dynamic code evaluation; forced or history-rewriting git "
             "operations; privilege escalation; destructive database operations; instruction-override directives in any "
             "language; autonomous production actions; and non-ASCII characters in any file or directory name.",
             "验证套件拒绝以下内容：真实或仿真凭据与私钥块；破坏性 shell 操作；远程脚本执行模式；动态代码求值；"
             "强制推送或改写历史的 git 操作；提权；破坏性数据库操作；任何语言的指令覆盖式要求；自主生产环境动作；"
             "以及任何文件／目录名中的非 ASCII 字符。"), "",
          "## 7. Verification commands only / 仅使用验证命令", "",
          bz("All commands appearing in Skills and the index are read-only or build/test commands used as deterministic "
             "gates. Examples: `tsc --noEmit`, `go vet ./...`, `cargo clippy -- -D warnings`, `pytest -q`, "
             "`dotnet format --verify-no-changes`, `stylelint \"**/*.css\"`. Installing a new dependency is always a "
             "human-approved action, never an agent action.",
             "Skill 与索引中出现的所有命令都是只读或构建／测试类确定性门禁命令，例如 `tsc --noEmit`、`go vet ./...`、"
             "`cargo clippy -- -D warnings`、`pytest -q`、`dotnet format --verify-no-changes`、`stylelint \"**/*.css\"`。"
             "安装新依赖始终是人工批准动作，不是智能体动作。"), "",
          "## 8. License and provenance / 许可证与来源", "",
          bz("The package is Apache-2.0 licensed (`LICENSE`, `NOTICE`). Cited third-party materials remain the property "
             "of their owners and are referenced for attribution only; no third-party source code is redistributed. "
             "Generated contributions still require human DCO/Signed-off-by and license-compatible provenance.",
             "本包采用 Apache-2.0 许可（`LICENSE`、`NOTICE`）。引用的第三方材料归原作者所有，仅作署名与工程上下文引用，"
             "不重新分发第三方源码。生成贡献仍需人工 DCO/Signed-off-by 与许可证兼容的来源证明。"), ""]
    write("SAFETY_BOUNDARIES.md", "\n".join(L))


def main():
    idx = index()
    design_sources(idx)
    pain_map(idx)
    engineering_matrix(idx)
    safety_boundaries(idx)
    print("generated 4 bilingual design documents")


if __name__ == "__main__":
    main()
