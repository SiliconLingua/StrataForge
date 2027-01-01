# Design Sources / 设计来源

> Bilingual document: English and Chinese for every section. 中英双语逐节对照。

StrataForge is designed from three converging angles: (1) documented industry pain points of AI-assisted development, each answered by a customised Skill; (2) reusable AI-development maxims distilled from legendary developer interviews and writings, technical forums, open-source projects, and the engineering blogs, developer forums and official guidance of Google, Microsoft and Apple; (3) an induction over programming-language characteristics, the software-engineering lifecycle and multi-dimensional engineering practice.

StrataForge 的设计来自三条交汇的线索：（1）行业已记录的 AI 辅助开发真实痛点，每类痛点由定制化 Skill 承接；（2）从传奇开发者访谈与著作、技术论坛、开源项目，以及 Google、Microsoft、Apple 等大厂的技术博客、开发者论坛与官方指南中提炼出的可复用 AI 开发准则；（3）对编程语言特性、软件工程流程与多维度工程实践的归纳。

This document covers angle (2). See `PAIN_POINT_MAP.md` for angle (1) and `ENGINEERING_MATRIX.md` for angle (3).

本文档对应角度（2）。角度（1）见 `PAIN_POINT_MAP.md`，角度（3）见 `ENGINEERING_MATRIX.md`。

## 1. Evidence discipline / 证据约定

Only primary or verifiable public sources are used. Widely repeated quotations whose exact wording could not be traced to a primary source are labelled `commonly attributed / verify` and are treated as principles, not as verbatim quotes. Survey findings are correlations, not causal proofs. No quotation is invented and no URL is fabricated. Source IDs below are reused verbatim in every Skill's front matter and References section.

仅采用一手或可核实的公开来源。无法追溯到一手原文、但广为流传的表述标注为 `commonly attributed / verify`，只作为原则引用、不作为逐字引语。调研结论是相关性而非因果证明。不编造引语、不虚构 URL。下列来源编号在每个 Skill 的 front matter 与参考来源章节中原样复用。

## 2. Source registry / 来源登记表

| ID | Source | Type | Contribution | URL |
|---|---|---|---|---|
| S01 | Stack Overflow 2025 Developer Survey (press release) | survey | 84% adoption, 46% distrust accuracy, 45% report debugging AI code is time-consuming. | https://stackoverflow.co/company/press/archive/stack-overflow-2025-developer-survey/ |
| S02 | Stack Overflow, Why community-validated data matters more than ever | survey | Trust in AI accuracy fell to 29%; models agreed with incorrect outputs up to 72.5%. | https://stackoverflow.co/internal/resources/why-community-validated-data-matters-more-than-ever |
| S03 | Fred Brooks, No Silver Bullet (1986) | paper | Essential vs accidental difficulty; no single tool yields an order-of-magnitude gain. | https://www.cs.unc.edu/techreports/86-020.pdf |
| S04 | Veracode, 2026 GenAI Code Security Report | report | Average security pass rate ~56% while syntax correctness approached 100%; directional, single-vendor. | https://www.veracode.com/blog/2026-security-year-in-review |
| S05 | Spracklen et al., We Have a Package for You! (USENIX Security 2025) | paper | 576k samples, 16 models; 5.2% commercial / 21.7% open-source hallucinated packages; 205,474 unique names. | https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen |
| S06 | ReversingLabs, Slopsquatting glossary | reference | Hallucination is the model behaviour; slopsquatting is the supply-chain attack exploiting it. | https://www.reversinglabs.com/glossary/slopsquatting |
| S07 | Google Cloud DORA, Balancing AI tensions / 2025 report | report | Verification tax: time saved writing is re-spent auditing; throughput and instability rise together. | https://dora.dev/insights/balancing-ai-tensions |
| S08 | Veracode, AI and SAST: better together | blog | A probabilistic check cannot be a compliance attestation or a security gate. | https://www.veracode.com/blog/ai-and-sast-better-together-agentic-workflow |
| S09 | Google Testing Blog, Test Sizes | blog | 0.5% small / 1.6% medium / 14% large tests were flaky over a week. | https://testing.googleblog.com/2010/12/test-sizes.html |
| S10 | Donald Knuth, Structured Programming with go to Statements (1974) | paper | Premature optimization; commonly attributed wording, verify against the original. | https://coursys.sfu.ca/2026sp-cmpt-473-e1/pages/Performance |
| S11 | Kernighan & Plauger, The Elements of Programming Style | book | Debugging is twice as hard as writing; commonly attributed wording, verify before publication. | https://en.wikiquote.org/wiki/Brian_Kernighan |
| S12 | Rob Pike, Notes on Programming in C (5 Rules) | blog | Measure before optimising; fancy algorithms are buggier; data dominates. | http://doc.cat-v.org/bell_labs/pikestyle |
| S13 | Kent Beck, Simple Design rules (XP) | book | Passes tests, reveals intention, no duplication, fewest elements; secondary source. | https://www.ithome.com.tw/node/97462 |
| S14 | Software Engineering at Google, Ch. 9 Code Review (Abseil) | book | Small changes ~200 lines; review within a day; comprehension and knowledge sharing first. | https://abseil.io/resources/swe-book/html/ch09.html |
| S15 | Software Engineering at Google, Ch. 12 Unit Testing (Abseil) | book | The ideal test only changes when requirements change. | https://abseil.io/resources/swe-book/html/ch12.html |
| S16 | Google Testing Blog, Prefer Testing Public APIs | blog | Change-detector tests provide negative value. | https://testing.googleblog.com/2015/01/testing-on-toilet-prefer-testing-public.html |
| S17 | Microsoft Learn, Apply governance and security with Copilot | official-doc | No secrets in prompts; identity, credential and infrastructure tasks stay human-approved. | https://learn.microsoft.com/en-us/training/modules/manage-azure-boards-using-github-copilot/11-apply-governance-security/ |
| S18 | Microsoft, Copilot code application card (Responsible AI) | official-doc | Consent before executing commands, network connections, or file access outside the project. | https://learn.microsoft.com/zh-hk/copilot/code/responsible-ai/copilot-code-application-card |
| S19 | Microsoft Learn, Review AI-generated Python code | official-doc | Expected values must be correct for the specification, not copied from the function output. | https://learn.microsoft.com/en-ie/training/modules/audit-ai-generated-python-code/5-how-to-code-review/ |
| S20 | Apple, App Store Review Guidelines | official-doc | Public APIs only; retire deprecated functionality; no feature bait-and-switch. | https://developer.apple.com/cn/app-store/review/guidelines/ |
| S21 | SLSA v1.0 specification | standard | Incrementally adoptable supply-chain integrity; provenance is not transitive. | https://marklodato-slsa.netlify.app/spec/v1.0-rc1/onepage |
| S22 | Prompt injection in coding agents (dev.to engineering forum) | forum | README, comments, fixtures, AGENTS.md / CLAUDE.md, issues and tool output are an attack surface. | https://dev.to/drew_60e8126e2de2f177050e/prompt-injection-in-coding-agents-repos-issues-and-web-pages-as-attack-surface-44kn |
| S23 | NIST AI 600-1, Generative AI Profile | standard | Risk taxonomy for generative AI, including confabulation and data privacy. | https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf |
| S24 | OWASP Top 10 for LLM Applications 2025 | standard | LLM01 prompt injection, LLM02 insecure output handling, LLM05 supply chain, LLM08 excessive agency, LLM09 overreliance. | https://genai.owasp.org/llm-top-10/ |
| S25 | Google Engineering Practices, Code Review Developer Guide | official-doc | Review design, functionality, complexity, tests, naming, comments, style and documentation. | https://google.github.io/eng-practices/review/ |
| S26 | Google SRE Book (Beyer et al.) | book | Error budgets, toil reduction, blameless postmortems, SLO-aware automation. | https://sre.google/sre-book/table-of-contents/ |
| S27 | Linux kernel, Submitting patches and Developer Certificate of Origin | oss | Signed-off-by / DCO: a human certifies origin and license compatibility. | https://www.kernel.org/doc/html/latest/process/submitting-patches.html |
| S28 | METR, Early-2025 AI-experienced OSS developer study | report | Experienced OSS developers took 19% longer with AI while believing they were faster; randomized controlled trial. | https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/ |
| S29 | OWASP, Code Review Guide | standard | Security-focused review checklist for input validation, authn/authz and error handling. | https://owasp.org/www-pdf-archive/OWASP_Code_Review_Guide_v2.pdf |

## 3. Classics, interviews and legendary developers / 经典著作与传奇开发者

Fred Brooks' *No Silver Bullet* separates essential from accidental difficulty: AI removes typing and boilerplate, not the conceptual work of keeping a system coherent [S03]. Knuth's premature-optimization warning [S10], Kernighan & Plauger on debuggability [S11], Rob Pike's five rules on measurement and simple algorithms [S12], Kent Beck's simple-design rules [S13], Martin Fowler's behaviour-preserving refactoring, Hunt & Thomas on DRY and programming by coincidence, and Liskov substitutability together form the timeless control system for a world where generating code is cheap and verifying it is scarce.

Fred Brooks 在 *No Silver Bullet* 中区分本质困难与偶然困难：AI 消解的是敲代码与样板，不是让系统保持一致的 conceptual work [S03]。Knuth 关于过早优化 [S10]、Kernighan & Plauger 关于可调试性 [S11]、Rob Pike 关于测量与简单算法的五条规则 [S12]、Kent Beck 简单设计四原则 [S13]、Fowler 的行为不变重构、Hunt & Thomas 的 DRY 与「巧合式编程」、Liskov 可替换性，共同构成「生成便宜、验证稀缺」时代的恒定控制系统。

## 4. Big-tech engineering practice / 大厂工程实践

**Google.** *Software Engineering at Google* frames the discipline as programming integrated over time: changes of about 200 lines reviewed within a day, review optimised for comprehension and knowledge sharing, tests that only change when requirements change, Hyrum's Law, and deprecation as deliberate work [S14][S15]. The engineering-practices guide lists design, functionality, complexity, tests, naming, comments, style and documentation as the review axes [S25]. The testing blog documents change-detector tests as negative-value tests [S16] and a 0.5% / 1.6% / 14% flakiness gradient from small to large tests [S09]. The SRE book supplies error budgets, toil reduction and blameless postmortems [S26]. DORA's 2025 research adds the verification tax: time saved writing is re-spent auditing, and throughput and instability rise together [S07].

**Google。**《Software Engineering at Google》把这门 discipline 定义为「随时间积分的编程」：变更约 200 行、一天内评审完，评审以理解与知识共享为先，理想测试只在需求变化时才改，Hyrum's Law，以及把弃用当作明确工作 [S14][S15]。工程实践指南把设计、功能、复杂度、测试、命名、注释、风格、文档列为评审维度 [S25]。测试博客指出变更探测型测试是负价值 [S16]，并给出小／中／大测试 0.5% / 1.6% / 14% 的不稳定率梯度 [S09]。SRE 一书提供错误预算、toil 削减与无责复盘 [S26]。DORA 2025 补充「验证税」：省下的编写时间被审计吃掉，吞吐量与不稳定性同步上升 [S07]。

**Microsoft.** Official governance guidance layers access controls, process controls and audit controls; it explicitly forbids secrets, tokens and sensitive data in prompts, and keeps identity, credential and infrastructure tasks human-approved [S17]. The Copilot application card documents consent before executing commands, opening network connections or accessing files outside the project [S18]. The AI-code review module makes the crucial testing point: expected values must be correct for the specification, not copied from the function's output [S19]. Learn's code-review guidance also notes that AI review must be supplemented by human review, and that custom instruction files are truncated, so guidance must be short and specific.

**Microsoft。** 官方治理指南把控制分为访问、流程、审计三层；明确禁止把密钥、令牌与敏感数据写进提示词，并让身份、凭据、基础设施任务保持人工批准 [S17]。Copilot 应用卡说明在执行命令、联网或访问项目外文件前会征求同意 [S18]。AI 代码评审课程给出关键测试原则：期望值必须对规格成立，而不是从函数输出照抄 [S19]。Learn 的评审指南同时强调 AI 评审必须由人工补充，且自定义指令文件有长度上限，因此指引应短而具体。

**Apple.** App Store Review Guidelines require public APIs only, timely retirement of deprecated functionality and no feature bait-and-switch [S20]. For generated UI code this means rejecting private or spurious API calls, treating deprecation warnings as build findings, and validating against accessibility and Human Interface Guidelines rather than accepting the first layout that renders.

**Apple。** App Store 审核指南要求仅使用公开 API、及时淘汰已弃用功能、不得功能「先审后换」 [S20]。对生成 UI 代码而言，这意味着拒绝私有或虚构 API、把弃用警告当作构建发现项，并按可访问性与人机界面指南验收，而不是接受第一个能渲染的布局。

## 5. Forums, open source and standards / 论坛、开源与标准

Stack Overflow's 2025 Developer Survey (49,000+ respondents) reports 84% adoption, 46% distrust of accuracy and 45% saying debugging AI-generated code is time-consuming [S01]; its ProLLM research found models agreeing with incorrect outputs up to 72.5% of the time [S02]. USENIX Security 2025 measured 5.2% / 21.7% hallucinated packages for commercial / open-source models and 205,474 unique phantom names [S05]; the resulting slopsquatting attack is documented by ReversingLabs [S06]. A coding-agent security write-up on dev.to identifies README, comments, fixtures, instruction files, issues and tool output as an injection surface [S22]. OWASP LLM Top 10 [S24], NIST AI 600-1 [S23], SLSA [S21], the Linux kernel DCO [S27] and the METR randomised trial [S28] supply the risk taxonomy, provenance norms and the measured productivity illusion.

Stack Overflow 2025 开发者调研（49,000+ 份）显示 84% 采用率、46% 不信任输出准确性、45% 认为调试生成代码耗时 [S01]；ProLLM 研究发现模型对错误答案的认同率最高达 72.5% [S02]。USENIX Security 2025 测得商业／开源模型幻觉包率 5.2% / 21.7%，共 205,474 个虚构包名 [S05]；由此衍生的 slopsquatting 攻击见 ReversingLabs [S06]。dev.to 上关于编码智能体的安全分析把 README、注释、夹具、指令文件、Issue 与工具输出列为注入面 [S22]。OWASP LLM Top 10 [S24]、NIST AI 600-1 [S23]、SLSA [S21]、Linux 内核 DCO [S27] 与 METR 随机对照实验 [S28] 分别提供风险分类、来源规范与「感觉更快」的实测反证。

## 6. Reusable AI-development maxims / 可复用 AI 开发准则

Each maxim is embedded in the Skills listed in `PAIN_POINT_MAP.md` and `ENGINEERING_MATRIX.md`.

每条准则都嵌入 `PAIN_POINT_MAP.md` 与 `ENGINEERING_MATRIX.md` 所列 Skill 中。

| ID | EN | ZH | Sources | Phases |
|---|---|---|---|---|
| M-01 | Treat AI output as untrusted code until it clears the same deterministic gates as human code. | 在通过与人工代码相同的确定性门禁之前，一律把 AI 输出视为不可信代码。 | S04, S08 | implementation, testing, security, delivery-ops |
| M-02 | Keep generated changes small enough to actually review, around 200 lines; reject giant diffs. | 让生成变更小到能被真正评审（约 200 行），拒绝巨型 diff。 | S14, S25 | code-review, refactoring |
| M-03 | Prefer the boring, legible implementation over the clever one you cannot debug. | 宁可选无聊但可读的实现，也不要选自己调不动的聪明实现。 | S11, S12 | implementation, debugging |
| M-04 | Verify every imported package against the real registry before installing it. | 安装前，把每一个导入包与真实注册表逐一核对。 | S05, S06 | implementation, security |
| M-05 | Pin dependencies with lockfiles and require human approval for every new one. | 用锁文件固定依赖，新增依赖必须人工批准。 | S21, S05 | security, delivery-ops |
| M-06 | Write tests that assert the contract, not a copy of the implementation's current output. | 测试要断言契约，而不是照抄实现当前的输出。 | S16, S19 | testing |
| M-07 | Push tests down the pyramid: small, hermetic, deterministic and fast. | 把测试压向金字塔底层：小、封闭、确定、快速。 | S09, S15 | testing |
| M-08 | Never let the model that wrote the code be the only thing that judges the code. | 绝不让写代码的模型成为唯一的裁判。 | S02, S08 | code-review, testing |
| M-09 | Do not put secrets, tokens or sensitive data into prompts. | 不要把密钥、令牌或敏感数据写进提示词。 | S17, S23 | security |
| M-10 | Treat the repository, issues, dependencies and tool output as untrusted input to the agent. | 把仓库、Issue、依赖与工具输出都当作智能体的不可信输入。 | S22, S24 | security |
| M-11 | Require human approval for identity, credentials, infrastructure and auth/authz changes. | 身份、凭据、基础设施与鉴权变更必须人工批准。 | S17, S24 | security |
| M-12 | Optimise only against measurements, never against the model's intuition about hot paths. | 只依据测量结果优化，不依据模型对热路径的直觉。 | S10, S12 | requirements-analysis, debugging |
| M-13 | Delete generated dead code and duplication; do not let near-misses accumulate. | 删除生成的死代码与重复代码，不让「差不多」持续堆积。 | S13, S14 | implementation, refactoring |
| M-14 | Make deprecation and migration deliberate work rather than a future promise. | 把弃用与迁移当作明确排期的工作，而不是留给未来。 | S14, S20 | architecture-design, refactoring |
| M-15 | Require Signed-off-by / DCO and license-compatible provenance for generated contributions. | 生成贡献必须带 Signed-off-by / DCO 与许可证兼容的来源证明。 | S21, S27 | delivery-ops |
| M-16 | Budget explicitly for a verification tax; generation speed is not delivery speed. | 显式为「验证税」留预算：生成速度不等于交付速度。 | S07, S28 | delivery-ops |
| M-17 | Prefer explicit errors, timeouts, retries and structured logs, metrics and traces over happy-path code. | 优先显式错误、超时、重试与结构化日志／指标／追踪，而不是只有正常路径。 | S26, S07 | implementation, delivery-ops |
| M-18 | Validate generated UI against platform guidelines and accessibility, not merely 'it renders'. | 按平台规范与可访问性校验生成 UI，而不只是「能渲染」。 | S20, S24 |  |
| M-19 | Give the agent explicit, versioned architecture and constraint docs; treat lost intent as a defect. | 给智能体显式且带版本的结构与约束文档；把意图丢失当作缺陷。 | S03, S17 | requirements-analysis, architecture-design |
| M-20 | Do not accept AI explanations as proof; re-derive correctness from the specification. | 不要把 AI 的解释当作证明，要从规格重新推导正确性。 | S02, S19 | requirements-analysis, code-review, debugging |
| M-21 | Use simple algorithms and data structures until a measured need justifies complexity. | 保持简单的算法与数据结构，直到测量结果表明需要复杂化。 | S12, S13 | architecture-design, refactoring |
| M-22 | Keep a human learning loop: understand before you merge, especially in unfamiliar domains. | 保留人的学习闭环：尤其在陌生领域，先理解再合并。 | S01, S07 | code-review, debugging |

## 7. Caveats / 局限说明

Vendor security pass rates and hallucination rates come from specific studies with specific models and prompts; they are directional, not universal constants. Surveys establish association, not causation. Several classic quotations are widely repeated and should be re-checked against the original before formal republication. Source URLs are provided so every claim can be re-verified by the reader.

厂商安全通过率与幻觉包率来自特定研究、特定模型与提示词，是方向性数据而非普适常数。调研给出的是相关性，不是因果性。若干经典表述广为流传，正式转载前应回查原文。所有来源均附 URL，便于读者逐条复核。
