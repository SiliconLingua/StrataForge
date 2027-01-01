# StrataForge Taxonomy / 分类体系

> Bilingual document. English first, Chinese follows in each section.

This document is generated from `scripts/skill_data.py`; it cannot drift from the Skill set.

## 1. Three-level classification / 三级分类

- Level 1 (category): frontend / backend / fullstack — 前端 / 后端 / 全栈.
- Level 2 (language): language ecosystems inside each category — 各层下的语言生态.
- Level 3 (process): nine software-engineering phases — 九个软件工程流程阶段.

## 2. Process phases / 流程阶段

| # | id | EN | ZH |
|---|---|---|---|
| 1 | requirements-analysis | Requirements Analysis | 需求分析 |
| 2 | architecture-design | Architecture Design | 架构设计 |
| 3 | implementation | Implementation | 编码实现 |
| 4 | code-review | Code Review | 代码评审 |
| 5 | testing | Testing | 测试验证 |
| 6 | debugging | Debugging | 调试排错 |
| 7 | refactoring | Refactoring | 重构演进 |
| 8 | security | Security | 安全加固 |
| 9 | delivery-ops | Delivery and Operations | 交付运维 |

## 3. Category × language matrix / 大类 × 语言矩阵

| Category | Languages | Skill dirs | Skill files |
|---|---|---|---|
| frontend | typescript, javascript, css | 27 | 54 |
| backend | java, go, python, rust, csharp | 45 | 90 |
| fullstack | typescript, python, java | 27 | 54 |

Total: 99 Skill directories, 198 bilingual files, 3 categories, 8 languages, 9 processes.

## 4. Directory shape / 目录形态

```text
skills/<category>/<language>/<process>/SKILL.en.md
skills/<category>/<language>/<process>/SKILL.zh.md
```

## 5. Pain point coverage / 痛点覆盖

| ID | EN | ZH | Skills |
|---|---|---|---|
| PP-01 | Phantom APIs and hallucinated packages (slopsquatting) | 虚构 API 与幻觉依赖包（slopsquatting） | 22 |
| PP-02 | Partial context and lost architectural intent | 上下文残缺与架构意图丢失 | 22 |
| PP-03 | Over-broad refactors and unreviewable diffs | 越界重构与不可评审的巨型 diff | 44 |
| PP-04 | Change-detector tests and expectations copied from output | 变更探测型测试与照抄实现输出的断言 | 11 |
| PP-05 | Review fatigue and the 'looks correct' bias | 评审疲劳与「看起来没问题」偏差 | 22 |
| PP-06 | License and provenance contamination | 许可证与来源污染 | 33 |
| PP-07 | Secrets and PII leaking into prompts | 密钥与个人信息泄漏进提示词 | 11 |
| PP-08 | Indirect prompt injection via repo, issues, deps or tool output | 经由仓库、Issue、依赖或工具输出的间接提示注入 | 11 |
| PP-09 | Non-determinism and irreproducible builds | 非确定性与不可复现构建 | 33 |
| PP-10 | Accessibility, performance and compatibility regressions | 可访问性、性能与兼容性回归 | 22 |
| PP-11 | Deprecated, private or version-mismatched APIs | 已弃用、私有或版本错配的 API | 44 |
| PP-12 | Debugging generated code you do not understand | 调试自己并不理解的生成代码 | 22 |
| PP-13 | Happy-path code without error handling or observability | 只有正常路径、缺少错误处理与可观测性 | 44 |
| PP-14 | Verification tax and expertise degradation | 验证税与专业能力退化 | 33 |
| PP-15 | Cross-layer contract and schema drift | 跨层契约与 Schema 漂移 | 22 |
| PP-16 | Language-idiom violations and type/escape hatch abuse | 语言惯例违背与类型／逃生舱滥用 | 55 |

## 6. Language guardrail keys / 语言护栏要点

| Language | EN keywords | Trap count | Guard count |
|---|---|---|---|
| typescript | structural typing, strict, narrowing, async, hydration, npm lockfile | 8 | 8 |
| javascript | coercion, prototypes, event loop, ESM/CJS, npm, lint as type system | 8 | 8 |
| css | cascade, specificity, semantics, a11y, layout thrash, baseline compatibility | 8 | 8 |
| java | JVM, checked exceptions, nullness, Spring proxies, Maven Central, deprecation | 8 | 8 |
| go | explicit errors, goroutines, context, implicit interfaces, gofmt, go.sum | 8 | 8 |
| python | dynamic typing, GIL, mutable defaults, PyPI, virtualenv, gradual typing | 8 | 8 |
| rust | ownership, borrow checker, lifetimes, unsafe, async runtime, Cargo.lock | 8 | 8 |
| csharp | nullable reference types, async/await, LINQ deferred, DI lifetimes, NuGet | 8 | 8 |

## 7. Maxim coverage / 准则覆盖

| ID | EN | ZH | Skills |
|---|---|---|---|
| M-01 | Treat AI output as untrusted code until it clears the same deterministic gates as human code. | 在通过与人工代码相同的确定性门禁之前，一律把 AI 输出视为不可信代码。 | 44 |
| M-02 | Keep generated changes small enough to actually review, around 200 lines; reject giant diffs. | 让生成变更小到能被真正评审（约 200 行），拒绝巨型 diff。 | 22 |
| M-03 | Prefer the boring, legible implementation over the clever one you cannot debug. | 宁可选无聊但可读的实现，也不要选自己调不动的聪明实现。 | 22 |
| M-04 | Verify every imported package against the real registry before installing it. | 安装前，把每一个导入包与真实注册表逐一核对。 | 22 |
| M-05 | Pin dependencies with lockfiles and require human approval for every new one. | 用锁文件固定依赖，新增依赖必须人工批准。 | 22 |
| M-06 | Write tests that assert the contract, not a copy of the implementation's current output. | 测试要断言契约，而不是照抄实现当前的输出。 | 11 |
| M-07 | Push tests down the pyramid: small, hermetic, deterministic and fast. | 把测试压向金字塔底层：小、封闭、确定、快速。 | 11 |
| M-08 | Never let the model that wrote the code be the only thing that judges the code. | 绝不让写代码的模型成为唯一的裁判。 | 22 |
| M-09 | Do not put secrets, tokens or sensitive data into prompts. | 不要把密钥、令牌或敏感数据写进提示词。 | 11 |
| M-10 | Treat the repository, issues, dependencies and tool output as untrusted input to the agent. | 把仓库、Issue、依赖与工具输出都当作智能体的不可信输入。 | 11 |
| M-11 | Require human approval for identity, credentials, infrastructure and auth/authz changes. | 身份、凭据、基础设施与鉴权变更必须人工批准。 | 11 |
| M-12 | Optimise only against measurements, never against the model's intuition about hot paths. | 只依据测量结果优化，不依据模型对热路径的直觉。 | 22 |
| M-13 | Delete generated dead code and duplication; do not let near-misses accumulate. | 删除生成的死代码与重复代码，不让「差不多」持续堆积。 | 22 |
| M-14 | Make deprecation and migration deliberate work rather than a future promise. | 把弃用与迁移当作明确排期的工作，而不是留给未来。 | 22 |
| M-15 | Require Signed-off-by / DCO and license-compatible provenance for generated contributions. | 生成贡献必须带 Signed-off-by / DCO 与许可证兼容的来源证明。 | 11 |
| M-16 | Budget explicitly for a verification tax; generation speed is not delivery speed. | 显式为「验证税」留预算：生成速度不等于交付速度。 | 11 |
| M-17 | Prefer explicit errors, timeouts, retries and structured logs, metrics and traces over happy-path code. | 优先显式错误、超时、重试与结构化日志／指标／追踪，而不是只有正常路径。 | 22 |
| M-18 | Validate generated UI against platform guidelines and accessibility, not merely 'it renders'. | 按平台规范与可访问性校验生成 UI，而不只是「能渲染」。 | 0 |
| M-19 | Give the agent explicit, versioned architecture and constraint docs; treat lost intent as a defect. | 给智能体显式且带版本的结构与约束文档；把意图丢失当作缺陷。 | 22 |
| M-20 | Do not accept AI explanations as proof; re-derive correctness from the specification. | 不要把 AI 的解释当作证明，要从规格重新推导正确性。 | 33 |
| M-21 | Use simple algorithms and data structures until a measured need justifies complexity. | 保持简单的算法与数据结构，直到测量结果表明需要复杂化。 | 22 |
| M-22 | Keep a human learning loop: understand before you merge, especially in unfamiliar domains. | 保留人的学习闭环：尤其在陌生领域，先理解再合并。 | 22 |

## 8. Safety invariants / 安全不变量

- Every Skill: `safety_level: bounded`, `human_gate: required`, `license: Apache-2.0`.
- 每个 Skill 均为 `safety_level: bounded`、`human_gate: required`、`license: Apache-2.0`。
- No secrets, destructive commands, privilege escalation or instruction-override text.
- 不含密钥、破坏性命令、提权或指令覆盖式文本。
