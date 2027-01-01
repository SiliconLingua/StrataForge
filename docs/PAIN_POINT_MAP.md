# Pain Point Map / 痛点映射

> Bilingual document: English and Chinese for every section. 中英双语逐节对照。

Angle (1): the real pain points of AI-assisted development in industry, and the customised Skill built for each one. Pain points are not generic slogans: each one is tied to a documented observation, a set of maxims, a lifecycle phase and a concrete set of Skill directories.

角度（1）：行业 AI 辅助开发的真实痛点，以及为每类痛点定制的 Skill。痛点不是泛泛口号：每一个都绑定了可查证的观测事实、一组工程准则、一个生命周期阶段，以及一组具体的 Skill 目录。

## 1. Pain point registry / 痛点登记表

| ID | EN | ZH | Evidence | Coverage (Skills) |
|---|---|---|---|---|
| PP-01 | Phantom APIs and hallucinated packages (slopsquatting) | 虚构 API 与幻觉依赖包（slopsquatting） | S05, S06 | 22 |
| PP-02 | Partial context and lost architectural intent | 上下文残缺与架构意图丢失 | S03, S17 | 22 |
| PP-03 | Over-broad refactors and unreviewable diffs | 越界重构与不可评审的巨型 diff | S14, S25 | 44 |
| PP-04 | Change-detector tests and expectations copied from output | 变更探测型测试与照抄实现输出的断言 | S16, S19 | 11 |
| PP-05 | Review fatigue and the 'looks correct' bias | 评审疲劳与「看起来没问题」偏差 | S02, S08 | 22 |
| PP-06 | License and provenance contamination | 许可证与来源污染 | S21, S27 | 33 |
| PP-07 | Secrets and PII leaking into prompts | 密钥与个人信息泄漏进提示词 | S17, S23 | 11 |
| PP-08 | Indirect prompt injection via repo, issues, deps or tool output | 经由仓库、Issue、依赖或工具输出的间接提示注入 | S22, S24 | 11 |
| PP-09 | Non-determinism and irreproducible builds | 非确定性与不可复现构建 | S21, S05 | 33 |
| PP-10 | Accessibility, performance and compatibility regressions | 可访问性、性能与兼容性回归 | S20, S24 | 22 |
| PP-11 | Deprecated, private or version-mismatched APIs | 已弃用、私有或版本错配的 API | S20, S14 | 44 |
| PP-12 | Debugging generated code you do not understand | 调试自己并不理解的生成代码 | S01, S11 | 22 |
| PP-13 | Happy-path code without error handling or observability | 只有正常路径、缺少错误处理与可观测性 | S26, S07 | 44 |
| PP-14 | Verification tax and expertise degradation | 验证税与专业能力退化 | S07, S28 | 33 |
| PP-15 | Cross-layer contract and schema drift | 跨层契约与 Schema 漂移 | S15, S03 | 22 |
| PP-16 | Language-idiom violations and type/escape hatch abuse | 语言惯例违背与类型／逃生舱滥用 | S12, S24 | 55 |

## 2. Customisation: pain point to phase to Skill / 定制化链路：痛点 → 阶段 → Skill

A pain point is answered by the phase that owns it. The Skill for that phase then fixes the workflow, the do/don't rules, the verification checklist and the human gate. Language and category profiles add the ecosystem-specific layer, so the same pain point produces a different, concrete Skill in each leaf directory.

痛点由「拥有它的流程阶段」承接。该阶段的 Skill 会固定工作流程、应当／不应做、验证清单与人工门禁；语言与大类画像再叠加生态专属层，因此同一痛点在每个叶子目录里会落成不同且具体的 Skill。

| Pain | Owning phases | Customised guardrail (EN) | 定制护栏（中文） | Example Skill |
|---|---|---|---|---|
| PP-01 | implementation, security | Produce a small, idiomatic, reviewable diff that follows existing conventions and passes deterministic local gates. / Apply defence in depth with deterministic scanners and human approval, treating all repository and too | 产出一个小、符合语言惯例、可评审且通过确定性本地门禁的 diff。 / 以确定性扫描器与人工批准实现纵深防御，并把所有仓库与工具文本视为不可信输入。 | `frontend-typescript-implementation` |
| PP-02 | requirements-analysis, architecture-design | Turn an ambiguous request into a testable, bounded contract with explicit non-goals before any code is generated. / Choose the simplest design that preserves existing architectural intent, with explicit boundaries, failu | 在生成任何代码之前，把模糊诉求转成可测试、有边界、带显式非目标的契约。 / 选择能保持既有架构意图的最简设计，并写清边界、失效模式与回滚方案。 | `frontend-typescript-requirements-analysis` |
| PP-03 | architecture-design, implementation, code-review, refactoring | Choose the simplest design that preserves existing architectural intent, with explicit boundaries, failure modes and a rollback story. / Produce a small, idiomatic, reviewable diff that follows existing conventions and p | 选择能保持既有架构意图的最简设计，并写清边界、失效模式与回滚方案。 / 产出一个小、符合语言惯例、可评审且通过确定性本地门禁的 diff。 / 以独立确定性检查评审生成变更的设计、正确性与可理解性，而不是依据模型自己的解释。 / 在测试保护下以小的「行为不变」步骤改善结构，删除生成的重复，而不是重塑整个系统。 | `frontend-typescript-architecture-design` |
| PP-04 | testing | Build small, hermetic, deterministic tests whose expected values come from the specification, and run them as an independent oracle. | 构建小、封闭、确定的测试：期望值来自规格，并把测试作为独立裁判运行。 | `frontend-typescript-testing` |
| PP-05 | code-review, debugging | Review generated changes for design, correctness and comprehension with independent deterministic checks, not against the model's own explanation. / Reproduce the failure deterministically, re-derive the root cause from  | 以独立确定性检查评审生成变更的设计、正确性与可理解性，而不是依据模型自己的解释。 / 确定性复现故障，从证据重新推导根因，并修最小根因而非最响的症状。 | `frontend-typescript-code-review` |
| PP-06 | code-review, security, delivery-ops | Review generated changes for design, correctness and comprehension with independent deterministic checks, not against the model's own explanation. / Apply defence in depth with deterministic scanners and human approval,  | 以独立确定性检查评审生成变更的设计、正确性与可理解性，而不是依据模型自己的解释。 / 以确定性扫描器与人工批准实现纵深防御，并把所有仓库与工具文本视为不可信输入。 / 通过可复现流水线交付经过验证的小变更，并具备来源证明、可观测性与演练过的回滚。 | `frontend-typescript-code-review` |
| PP-07 | security | Apply defence in depth with deterministic scanners and human approval, treating all repository and tool text as untrusted input. | 以确定性扫描器与人工批准实现纵深防御，并把所有仓库与工具文本视为不可信输入。 | `frontend-typescript-security` |
| PP-08 | security | Apply defence in depth with deterministic scanners and human approval, treating all repository and tool text as untrusted input. | 以确定性扫描器与人工批准实现纵深防御，并把所有仓库与工具文本视为不可信输入。 | `frontend-typescript-security` |
| PP-09 | architecture-design, testing, delivery-ops | Choose the simplest design that preserves existing architectural intent, with explicit boundaries, failure modes and a rollback story. / Build small, hermetic, deterministic tests whose expected values come from the spec | 选择能保持既有架构意图的最简设计，并写清边界、失效模式与回滚方案。 / 构建小、封闭、确定的测试：期望值来自规格，并把测试作为独立裁判运行。 / 通过可复现流水线交付经过验证的小变更，并具备来源证明、可观测性与演练过的回滚。 | `frontend-typescript-architecture-design` |
| PP-10 | testing, delivery-ops | Build small, hermetic, deterministic tests whose expected values come from the specification, and run them as an independent oracle. / Ship small verified changes through reproducible pipelines with provenance, observabi | 构建小、封闭、确定的测试：期望值来自规格，并把测试作为独立裁判运行。 / 通过可复现流水线交付经过验证的小变更，并具备来源证明、可观测性与演练过的回滚。 | `frontend-typescript-testing` |
| PP-11 | implementation, code-review, refactoring, security | Produce a small, idiomatic, reviewable diff that follows existing conventions and passes deterministic local gates. / Review generated changes for design, correctness and comprehension with independent deterministic chec | 产出一个小、符合语言惯例、可评审且通过确定性本地门禁的 diff。 / 以独立确定性检查评审生成变更的设计、正确性与可理解性，而不是依据模型自己的解释。 / 在测试保护下以小的「行为不变」步骤改善结构，删除生成的重复，而不是重塑整个系统。 / 以确定性扫描器与人工批准实现纵深防御，并把所有仓库与工具文本视为不可信输入。 | `frontend-typescript-implementation` |
| PP-12 | testing, debugging | Build small, hermetic, deterministic tests whose expected values come from the specification, and run them as an independent oracle. / Reproduce the failure deterministically, re-derive the root cause from evidence, and  | 构建小、封闭、确定的测试：期望值来自规格，并把测试作为独立裁判运行。 / 确定性复现故障，从证据重新推导根因，并修最小根因而非最响的症状。 | `frontend-typescript-testing` |
| PP-13 | implementation, debugging, refactoring, delivery-ops | Produce a small, idiomatic, reviewable diff that follows existing conventions and passes deterministic local gates. / Reproduce the failure deterministically, re-derive the root cause from evidence, and fix the smallest  | 产出一个小、符合语言惯例、可评审且通过确定性本地门禁的 diff。 / 确定性复现故障，从证据重新推导根因，并修最小根因而非最响的症状。 / 在测试保护下以小的「行为不变」步骤改善结构，删除生成的重复，而不是重塑整个系统。 / 通过可复现流水线交付经过验证的小变更，并具备来源证明、可观测性与演练过的回滚。 | `frontend-typescript-implementation` |
| PP-14 | requirements-analysis, code-review, delivery-ops | Turn an ambiguous request into a testable, bounded contract with explicit non-goals before any code is generated. / Review generated changes for design, correctness and comprehension with independent deterministic checks | 在生成任何代码之前，把模糊诉求转成可测试、有边界、带显式非目标的契约。 / 以独立确定性检查评审生成变更的设计、正确性与可理解性，而不是依据模型自己的解释。 / 通过可复现流水线交付经过验证的小变更，并具备来源证明、可观测性与演练过的回滚。 | `frontend-typescript-requirements-analysis` |
| PP-15 | requirements-analysis, architecture-design | Turn an ambiguous request into a testable, bounded contract with explicit non-goals before any code is generated. / Choose the simplest design that preserves existing architectural intent, with explicit boundaries, failu | 在生成任何代码之前，把模糊诉求转成可测试、有边界、带显式非目标的契约。 / 选择能保持既有架构意图的最简设计，并写清边界、失效模式与回滚方案。 | `frontend-typescript-requirements-analysis` |
| PP-16 | requirements-analysis, implementation, debugging, refactoring, security | Turn an ambiguous request into a testable, bounded contract with explicit non-goals before any code is generated. / Produce a small, idiomatic, reviewable diff that follows existing conventions and passes deterministic l | 在生成任何代码之前，把模糊诉求转成可测试、有边界、带显式非目标的契约。 / 产出一个小、符合语言惯例、可评审且通过确定性本地门禁的 diff。 / 确定性复现故障，从证据重新推导根因，并修最小根因而非最响的症状。 / 在测试保护下以小的「行为不变」步骤改善结构，删除生成的重复，而不是重塑整个系统。 / 以确定性扫描器与人工批准实现纵深防御，并把所有仓库与工具文本视为不可信输入。 | `frontend-typescript-requirements-analysis` |

## 3. Phase to pain points and maxims / 阶段 → 痛点与准则

| Phase | Pain points | Maxims | Human gate (EN) | 人工门禁（中文） | Skills |
|---|---|---|---|---|---|
| requirements-analysis | PP-02, PP-14, PP-16, PP-15 | M-19, M-20, M-12 | A human owner approves the requirement record and its non-goals before design or coding begins. | 由人工负责人在设计或编码开始前批准需求记录及其非目标。 | 11 |
| architecture-design | PP-02, PP-03, PP-09, PP-15 | M-19, M-21, M-14 | A human architect approves the ADR, the dependency set and the compatibility window. | 由人工架构师批准 ADR、依赖集合与兼容窗口。 | 11 |
| implementation | PP-01, PP-03, PP-11, PP-13, PP-16 | M-01, M-03, M-04, M-13, M-17 | A human reviewer approves the diff; any auth/authz, credential or infrastructure change needs an explicit second approval. | 由人工评审批准 diff；涉及鉴权、凭据或基础设施的变更需二次显式批准。 | 11 |
| code-review | PP-03, PP-05, PP-06, PP-11, PP-14 | M-02, M-08, M-20, M-22 | Approval is human-only; deterministic CI gates are mandatory and AI review is advisory. | 批准权仅归人工；确定性 CI 门禁为强制，AI 评审仅为建议。 | 11 |
| testing | PP-04, PP-09, PP-10, PP-12 | M-06, M-07, M-08, M-01 | A human confirms expected values against the specification; CI, not the AI, decides pass/fail. | 由人工对照规格确认期望值；通过与否由 CI 判定，而非 AI。 | 11 |
| debugging | PP-12, PP-05, PP-13, PP-16 | M-03, M-20, M-22, M-12 | A human engineer confirms the diagnosis is understood before the fix is merged. | 由人工工程师确认已理解诊断，再合并修复。 | 11 |
| refactoring | PP-03, PP-13, PP-16, PP-11 | M-02, M-13, M-14, M-21 | A human approves the step list and reviews each behaviour-preserving diff. | 由人工批准步骤清单，并逐个评审行为不变的 diff。 | 11 |
| security | PP-01, PP-06, PP-07, PP-08, PP-11, PP-16 | M-01, M-04, M-05, M-09, M-10, M-11 | Security-sensitive changes require explicit human approval; the agent runs with least privilege and no autonomous privileged actions. | 安全敏感变更需人工显式批准；智能体以最小权限运行，不得自主执行特权操作。 | 11 |
| delivery-ops | PP-09, PP-13, PP-14, PP-06, PP-10 | M-05, M-15, M-16, M-17, M-01 | Release approval, staged rollout and rollback are human-controlled; the agent only prepares evidence. | 发布批准、分阶段放量与回滚由人工控制；智能体只准备证据。 | 11 |

## 4. Full coverage list / 全覆盖清单

Every one of the 99 Skills declares its pain points in front matter; every pain point appears in at least one Skill; every Skill declares the maxims and sources it enforces. The machine-readable counterpart is `skills.index.json`.

99 个 Skill 全部在 front matter 中声明痛点；每个痛点至少出现在一个 Skill 中；每个 Skill 都声明其强制执行的准则与来源。机器可读对应物为 `skills.index.json`。

| Category | Language | Processes | Skill dirs |
|---|---|---|---|
| frontend | typescript | 9 | 9 |
| frontend | javascript | 9 | 9 |
| frontend | css | 9 | 9 |
| backend | java | 9 | 9 |
| backend | go | 9 | 9 |
| backend | python | 9 | 9 |
| backend | rust | 9 | 9 |
| backend | csharp | 9 | 9 |
| fullstack | typescript | 9 | 9 |
| fullstack | python | 9 | 9 |
| fullstack | java | 9 | 9 |

## 5. Safety-bound customisation / 有界定制

Customisation never widens permissions. Each customised Skill still carries the same bounded safety envelope: read-only deterministic checks, human gate required, no secrets, no destructive commands, no instruction override and no autonomous merge or deployment.

定制化不扩大权限。每个定制 Skill 都带有相同的有界安全包络：只读确定性检查、必须人工门禁、无密钥、无破坏性命令、无指令覆盖、不自主合并或部署。
