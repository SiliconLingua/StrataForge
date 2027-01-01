# Engineering Matrix / 工程归纳矩阵

> Bilingual document: English and Chinese for every section. 中英双语逐节对照。

Angle (3): an induction over programming-language characteristics, the software-engineering lifecycle and multi-dimensional engineering practice. This is the layer that turns an industry maxim into a concrete, language-specific review rule.

角度（3）：对编程语言特性、软件工程生命周期与多维度工程实践的归纳。正是这一层把行业准则落成具体、与语言相关的评审规则。

## 1. Multi-dimensional practice / 多维度工程实践

| # | EN | ZH |
|---|---|---|
| 1 | Correctness: contracts, invariants, error paths and deterministic verification. | 正确性：契约、不变量、错误路径与确定性验证。 |
| 2 | Security: trust boundaries, dependency provenance, secret hygiene and least privilege. | 安全：信任边界、依赖来源、密钥卫生与最小权限。 |
| 3 | Performance and UX: measurement before optimisation, a11y, compatibility and bundle/latency budgets. | 性能与体验：先测量后优化、可访问性、兼容性与包体积／延迟预算。 |
| 4 | Maintainability: small diffs, boring legible code, DRY, deprecation and versioned intent. | 可维护性：小 diff、无聊但可读的代码、DRY、弃用管理与带版本的意图。 |
| 5 | Collaboration: human review, DCO/provenance, ADRs and shared understanding. | 协作：人工评审、DCO／来源证明、ADR 与共同理解。 |
| 6 | Delivery: reproducible builds, CI gates, observability, staged rollout and rollback. | 交付：可复现构建、CI 门禁、可观测性、分阶段发布与回滚。 |

## 2. Language characteristics / 语言特性

| Language | Type system | Runtime | Registry | Deterministic verify commands |
|---|---|---|---|---|
| typescript | Structural, gradual, erased at runtime; generics and narrowing are compile-time only | Node.js, browser, Deno; event-loop async with microtask ordering | npm registry with package-lock.json / pnpm-lock.yaml | `tsc --noEmit`, `eslint .`, `vitest run`, `npm ci` |
| javascript | Dynamic, prototype-based, coercive equality; type checking is opt-in via JSDoc or TS | Browser and Node.js event loop, single-threaded with async I/O | npm registry with package-lock.json | `node --check src/index.js`, `eslint .`, `npm test`, `npm ci` |
| css | Declarative, cascade- and specificity-driven, globally scoped by default | Browser rendering engine: style, layout, paint, composite | npm registry for tooling; platform docs for CSS feature support | `stylelint "**/*.css"`, `npx axe --help`, `npm run build`, `npm ci` |
| java | Static nominal typing, checked exceptions, generics with type erasure | JVM with GC, JIT, thread pools and virtual threads | Maven Central; versions pinned in pom.xml / Gradle version catalog | `mvn -q -DskipTests compile`, `mvn -q test`, `mvn -q dependency:tree`, `./gradlew test --offline` |
| go | Static, structural-ish implicit interface satisfaction, explicit error values | Compiled binary with goroutines, channels and a scheduler; GC | Go module proxy with go.sum and go.mod | `gofmt -l .`, `go vet ./...`, `go test ./...`, `go build ./...` |
| python | Dynamic with gradual typing (type hints are not enforced at runtime) | CPython interpreter with GIL; asyncio for I/O concurrency | PyPI with requirements lock / poetry.lock / uv.lock | `python -m compileall -q .`, `ruff check .`, `mypy --strict src`, `pytest -q` |
| rust | Static affine/ownership type system with lifetimes and trait bounds | Compiled to native code; ownership and borrow checking at compile time; no GC | crates.io with Cargo.lock and checksum verification | `cargo fmt --check`, `cargo clippy -- -D warnings`, `cargo test`, `cargo build --locked` |
| csharp | Static with nullable reference types as an opt-in analysis layer | .NET CLR with GC, thread pool and async/await state machines | NuGet with packages.lock.json and central package management | `dotnet format --verify-no-changes`, `dotnet build --no-restore`, `dotnet test --no-build`, `dotnet list package --vulnerable` |

## 3. Language traps and guardrails / 语言陷阱与护栏

Each trap is a real failure mode of generated code in that ecosystem; each guard is the concrete rule that closes it. Both are embedded in every Skill of the corresponding language.

每条陷阱都是该生态中生成代码的真实失效模式，每条护栏都是堵住它的具体规则；二者都嵌入了对应语言的每一个 Skill。

### typescript (TypeScript) / TypeScript

Stack / 技术栈: React / Vue / Next.js / NestJS, Vite, tsc, ESLint, Vitest / Jest, pnpm

技术栈（中文）: React / Vue / Next.js / NestJS、Vite、tsc、ESLint、Vitest / Jest、pnpm

| # | Trap (EN) | 陷阱（中文） | Guard (EN) | 护栏（中文） |
|---|---|---|---|---|
| 1 | Structural typing lets an accidental object literal satisfy an interface; verify intent, not just assignability. | 结构化类型让「碰巧形状相同」的对象字面量也能满足接口；要校验意图而不只是可赋值性。 | Prefer `unknown` plus narrowing over `any`; treat type escapes as review findings. | 优先 `unknown` + 收窄，而不是 `any`；把类型逃生舱当作评审发现项。 |
| 2 | Generated `any` / `as any` / `@ts-ignore` erases the very safety the type system was chosen for. | 生成的 `any` / `as any` / `@ts-ignore` 会把选类型系统的初衷直接抹掉。 | Enable `strict`, `noUncheckedIndexedAccess` and `no-floating-promises` in lint. | 开启 `strict`、`noUncheckedIndexedAccess` 与 lint 的 `no-floating-promises`。 |
| 3 | Floating promises and unhandled rejections pass compilation and fail in production. | 游离 Promise 与未处理拒绝能通过编译，却在生产环境炸开。 | Validate external data at the boundary with an explicit runtime schema. | 在边界处用显式运行时 Schema 校验外部数据。 |
| 4 | Non-deterministic render values (Date.now, Math.random, locale) break SSR hydration. | 渲染中使用 Date.now、Math.random、区域设置等非确定值会破坏 SSR 水合。 | Require `npm ci` (or the pnpm equivalent) in CI so the lockfile is authoritative. | CI 中要求 `npm ci`（或 pnpm 等价命令），让锁文件成为唯一事实来源。 |
| 5 | Types disappear at runtime, so generated Zod / schema validation cannot be assumed from an interface. | 类型在运行时消失，不能因为定义了 interface 就假定已有 Zod／Schema 校验。 | Keep generated diffs under a strict line budget and split large changes into reviewable commits. | 给生成 diff 设置严格行数上限，把大改动拆成可评审的提交。 |
| 6 | npm is the highest-exposure ecosystem for hallucinated package names; every new import is a supply-chain decision. | npm 是幻觉包名风险最高的生态；每一个新增 import 都是一次供应链决策。 | Check `tsc --noEmit` and the fast unit tier before any merge, regardless of AI confidence. | 无论 AI 多自信，合并前都要跑 `tsc --noEmit` 与快速单测层。 |
| 7 | `enum`, namespace and decorator emit differ across tsconfig/target combinations and bundlers. | `enum`、namespace、装饰器在不同 tsconfig / target 与打包器下的产物并不一致。 | Use `import type` for type-only imports to avoid accidental runtime side effects. | 纯类型导入使用 `import type`，避免意外的运行时副作用。 |
| 8 | Barrel files and circular imports hide real dependency direction and slow incremental builds. | 桶文件与循环 import 会掩盖真实依赖方向并拖慢增量构建。 | Pin the compiler, formatter and test runner in the toolchain for reproducible results. | 固定编译器、格式化器与测试运行器版本以保证可复现。 |

### javascript (JavaScript) / JavaScript

Stack / 技术栈: React / Vanilla DOM / Express, Vite, ESLint, Jest / Vitest, npm

技术栈（中文）: React / 原生 DOM / Express、Vite、ESLint、Jest / Vitest、npm

| # | Trap (EN) | 陷阱（中文） | Guard (EN) | 护栏（中文） |
|---|---|---|---|---|
| 1 | Implicit coercion (`==`, falsy checks) makes generated conditionals quietly wrong for 0 and empty strings. | 隐式转换（`==`、假值判断）会让生成的条件在 0 与空字符串上悄悄出错。 | Enable `strict` ESLint rules and JSDoc type checking where TS migration is not possible. | 无法迁移 TS 时，启用严格 ESLint 规则与 JSDoc 类型检查。 |
| 2 | Missing `await` produces a Promise used as a value instead of the resolved result. | 漏写 `await` 会把 Promise 当值用，而不是拿到 resolve 后的结果。 | Use `===`, explicit nullish checks and `??` instead of `//` for defaults. | 使用 `===`、显式空值判断，默认值用 `??` 而非 `//`。 |
| 3 | Monkey-patching prototypes or globals creates action-at-a-distance that review cannot see in the diff. | 修改原型或全局对象造成「隔空影响」，在 diff 里根本看不出来。 | Lint for floating promises and unhandled rejections; lint is the type system here. | 用 lint 检查游离 Promise 与未处理拒绝；在这里 lint 就是类型系统。 |
| 4 | ESM / CommonJS interop and `require` inside ESM break at runtime, not at authoring time. | ESM / CommonJS 互操作与 ESM 中的 `require` 在运行时才暴露问题。 | Verify every new package name against the registry before adding it to the manifest. | 新增包名写入清单前，先与注册表核对存在性。 |
| 5 | Generated `eval` or dynamic `Function` construction is an injection surface, not a convenience. | 生成的 `eval` 或动态 `Function` 构造是注入面，不是便利写法。 | Prefer small pure functions with explicit inputs so generated code is testable hermetically. | 优先输入显式的纯函数，让生成代码可做封闭测试。 |
| 6 | Unbounded `Promise.all` over user input is a self-inflicted denial of service. | 对用户输入无上限地 `Promise.all` 等于自己制造拒绝服务。 | Keep a lockfile and require human approval for dependency additions. | 保留锁文件，新增依赖必须人工批准。 |
| 7 | `this` binding in callbacks and extracted methods differs from class method intuition. | 回调与被提取方法中的 `this` 绑定，与类方法的直觉并不一致。 | Avoid dynamic code evaluation; if a use case seems to need it, escalate to a human. | 避免动态执行代码；若确实看似需要，升级给人工处理。 |
| 8 | Phantom npm names are common in generated code; a plausible-looking import is not evidence of existence. | 生成代码里虚构 npm 包名很常见；看起来合理的 import 不等于包真实存在。 | Run the formatter and fast unit tier as deterministic CI gates. | 把格式化与快速单测作为 CI 的确定性门禁。 |

### css (CSS / HTML) / CSS / HTML

Stack / 技术栈: HTML semantics, CSS cascade layers, CSS Modules / BEM, Sass, PostCSS, Stylelint, axe / Lighthouse

技术栈（中文）: HTML 语义、CSS 层叠层、CSS Modules / BEM、Sass、PostCSS、Stylelint、axe / Lighthouse

| # | Trap (EN) | 陷阱（中文） | Guard (EN) | 护栏（中文） |
|---|---|---|---|---|
| 1 | Specificity and source order make generated utility-class soup silently override existing rules. | 特异性与源码顺序会让生成的工具类堆砌悄悄覆盖已有规则。 | Define a deterministic cascade strategy (`@layer`, CSS Modules or BEM) and lint for `!important`. | 定义确定的层叠策略（`@layer`、CSS Modules 或 BEM），并用 lint 拦截 `!important`。 |
| 2 | `!important` in generated CSS is usually a symptom of an unmodelled cascade, not a fix. | 生成 CSS 里的 `!important` 通常是层叠未被建模的症状，而不是修复。 | Use semantic HTML and verify heading order, landmarks, labels and visible focus. | 使用语义化 HTML，并校验标题层级、地标、标签与可见焦点。 |
| 3 | Reading layout then writing layout in a JS loop forces synchronous reflow. | 在 JS 循环里先读布局再写布局会触发强制同步重排。 | Run axe or Lighthouse accessibility checks; rendering is not acceptance. | 运行 axe 或 Lighthouse 可访问性检查；能渲染不等于验收通过。 |
| 4 | Generated `div` soup drops landmark roles, heading order and keyboard focus visibility. | 生成的 `div` 堆砌会丢掉地标角色、标题层级与键盘焦点可见性。 | Check Baseline / caniuse compatibility before adopting a generated property. | 采用生成的新属性前，先核对 Baseline / caniuse 兼容性。 |
| 5 | Fixed pixel typography and fixed hit targets break dynamic type, zoom and small screens. | 固定像素字号与点击区域会破坏动态字体、缩放与小屏适配。 | Prefer transform/opacity animation and measure layout cost with browser devtools. | 优先 transform/opacity 动画，并用浏览器开发者工具测量布局开销。 |
| 6 | Colour-only status cues and low contrast pass visual review but fail accessibility audits. | 仅靠颜色表达状态、对比度不足，能过肉眼评审却过不了可访问性审计。 | Treat design tokens as the single source of truth; reject generated hard-coded colour values. | 把设计令牌作为唯一事实来源，拒绝生成的硬编码色值。 |
| 7 | Vendor-prefixed or newly shipped properties without a baseline check break older browsers. | 未经基线检查就使用带前缀或新上线属性，会在旧浏览器上失效。 | Keep styles scoped to the component so generated rules cannot leak globally. | 把样式限定在组件作用域内，避免生成规则全局泄漏。 |
| 8 | Animation of layout properties (width/top) is expensive; transform/opacity are composited. | 对布局属性（width/top）做动画代价高；transform/opacity 走合成层。 | Pin the PostCSS / Sass toolchain and commit the generated CSS diff for review. | 固定 PostCSS / Sass 工具链，并把生成的 CSS diff 提交评审。 |

### java (Java / JVM) / Java / JVM

Stack / 技术栈: Spring Boot, Maven / Gradle, JUnit 5, SpotBugs / Checkstyle, JSpecify nullness

技术栈（中文）: Spring Boot、Maven / Gradle、JUnit 5、SpotBugs / Checkstyle、JSpecify 空值注解

| # | Trap (EN) | 陷阱（中文） | Guard (EN) | 护栏（中文） |
|---|---|---|---|---|
| 1 | Generated code catches `Exception` broadly or swallows checked exceptions, hiding failure. | 生成代码宽泛捕获 `Exception` 或吞掉受检异常，把故障藏起来。 | Catch the narrowest typed exception and propagate with a cause; never swallow silently. | 捕获最窄的具类型异常并保留 cause 传播，绝不静默吞掉。 |
| 2 | Spring AOP proxies mean self-invocation bypasses `@Transactional` and other advice. | Spring AOP 代理下，自调用会绕过 `@Transactional` 等通知。 | Enable nullness annotations (JSpecify / `@NonNull`) and treat generated null derefs as errors. | 启用空值注解（JSpecify / `@NonNull`），把生成的空解引用当错误处理。 |
| 3 | Type erasure makes generated generic casts look correct while failing at runtime. | 类型擦除会让生成的泛型强转看起来正确，却在运行时失败。 | Verify proxy/AOP assumptions with an integration test, not by reading the annotation. | 用集成测试验证代理／AOP 假设，而不是只看注解。 |
| 4 | Unannotated nullness plus `Optional` misuse produces NPEs that static checks cannot flag. | 缺少空值注解再加上 `Optional` 误用，会产生静态检查抓不到的 NPE。 | Pin the JDK LTS, build tool and plugin versions; prefer offline reproducible builds. | 固定 JDK LTS、构建工具与插件版本，优先可离线复现构建。 |
| 5 | Unpinned Maven / Gradle plugin versions make builds non-reproducible. | Maven / Gradle 插件版本不固定会导致构建不可复现。 | Verify every new Maven coordinate and its license before adding it to the manifest. | 新增 Maven 坐标前核对存在性与许可证。 |
| 6 | Generated JDBC code concatenates SQL or misses transaction boundaries and connection closing. | 生成的 JDBC 代码拼接 SQL，或遗漏事务边界与连接关闭。 | Require parameterized queries and explicit transaction boundaries in generated data access code. | 生成的数据访问代码必须使用参数化查询与显式事务边界。 |
| 7 | Blocking calls inside reactive / virtual-thread pipelines negate the chosen concurrency model. | 在响应式／虚拟线程管线里做阻塞调用，会抵消所选并发模型。 | Run formatter, Checkstyle/SpotBugs, SAST and the unit tier as merge gates. | 把格式化、Checkstyle/SpotBugs、SAST 与单测层设为合并门禁。 |
| 8 | Deprecated JDK or framework APIs linger because training corpora lag the current LTS. | 训练语料落后于当前 LTS，生成的 JDK／框架 API 常已弃用。 | Treat deprecation warnings as build findings with an explicit migration owner. | 把弃用警告当作构建发现项，并指定迁移负责人。 |

### go (Go) / Go

Stack / 技术栈: net/http, standard library, go modules, gofmt / goimports, go vet, testing package

技术栈（中文）: net/http、标准库、go modules、gofmt / goimports、go vet、testing 包

| # | Trap (EN) | 陷阱（中文） | Guard (EN) | 护栏（中文） |
|---|---|---|---|---|
| 1 | `_ = err` and unchecked errors turn generated code into silent partial failures. | `_ = err` 与未检查错误会让生成代码变成静默的部分失败。 | Check and wrap errors with `fmt.Errorf("...: %w")`; never discard an error value. | 检查并用 `fmt.Errorf("...: %w")` 包装错误，绝不丢弃错误值。 |
| 2 | Goroutines spawned without a `context.Context` cancellation path leak under load. | 没有 `context.Context` 取消路径的 goroutine 在负载下会泄漏。 | Give every goroutine an owner, a cancellation path and a bounded lifetime. | 为每个 goroutine 明确归属方、取消路径与有界生命周期。 |
| 3 | Interface satisfaction is implicit, so generated 'implements X' claims need a compile-time assertion. | 接口是隐式满足的，生成的「实现了 X」说法需要编译期断言来确认。 | Add `var _ Interface = (*Type)(nil)` assertions for generated implementations. | 为生成的实现补 `var _ Interface = (*Type)(nil)` 断言。 |
| 4 | Unformatted generated code is not merge-ready; gofmt is a gate, not a suggestion. | 未格式化的生成代码不具备合并条件；gofmt 是门禁而非建议。 | Run `gofmt`, `go vet` and `go test -race` on generated packages before review. | 评审前对生成的包运行 `gofmt`、`go vet` 与 `go test -race`。 |
| 5 | Missing `defer` cleanup on files, rows and locks leaks resources on the error path. | 文件、rows、锁漏写 `defer` 清理会在错误路径上泄漏资源。 | Verify module paths and checksums via `go.sum`; human-approve new dependencies. | 通过 `go.sum` 核对 module 路径与校验和，新增依赖人工批准。 |
| 6 | Data races on shared maps or captured loop variables pass casual review. | 共享 map 或循环变量捕获导致的数据竞争，能轻易混过粗略评审。 | Keep interfaces small and defined at the consumer side. | 保持接口小巧，并在消费方定义。 |
| 7 | Hallucinated module paths resolve only if someone has registered a plausible-looking name. | 虚构 module 路径只要有人抢注看起来合理的名字，就会真的被解析。 | Prefer the standard library and simple concrete code until measurement demands complexity. | 优先标准库与简单具体代码，直到测量结果要求复杂化。 |
| 8 | Generated generic code often over-abstracts where a small concrete function was sufficient. | 生成的泛型代码常在「一个小的具体函数就够」的地方过度抽象。 | Pin the Go toolchain version in go.mod for reproducible builds. | 在 go.mod 中固定 Go 工具链版本以保证可复现。 |

### python (Python) / Python

Stack / 技术栈: FastAPI / Django / Flask, pytest, mypy / pyright, ruff, venv / poetry / uv

技术栈（中文）: FastAPI / Django / Flask、pytest、mypy / pyright、ruff、venv / poetry / uv

| # | Trap (EN) | 陷阱（中文） | Guard (EN) | 护栏（中文） |
|---|---|---|---|---|
| 1 | Mutable default arguments (`def f(x=[])`) are a classic generated bug that survives happy-path tests. | 可变默认参数（`def f(x=[])`）是生成代码里的经典缺陷，正常路径测试还测不出来。 | Use `None` sentinels instead of mutable defaults; lint for the pattern. | 用 `None` 哨兵替代可变默认值，并用 lint 拦截该模式。 |
| 2 | `# type: ignore` and bare `Any` defeat gradual typing where it matters most. | `# type: ignore` 与裸 `Any` 会在最需要类型的地方瓦解渐进式类型。 | Run mypy/pyright in strict-ish mode; treat new type ignores as review findings. | 以接近严格模式运行 mypy/pyright，把新增 type ignore 当作评审发现项。 |
| 3 | Generated threading rarely speeds CPU-bound work because of the GIL. | 受 GIL 限制，生成的 threading 代码通常无法加速 CPU 密集任务。 | Catch specific exceptions and preserve the traceback with explicit logging. | 捕获具体异常，并显式记录日志保留 traceback。 |
| 4 | Bare `except:` and swallowed exceptions hide partial failures and KeyboardInterrupt. | 裸 `except:` 与吞异常会掩盖部分失败，连 KeyboardInterrupt 一起吃掉。 | Verify every PyPI name, version and license before installing into a locked virtualenv. | 在锁定的虚拟环境安装前，核对每个 PyPI 名称、版本与许可证。 |
| 5 | PyPI is the original slopsquatting target; hallucinated names collide across ecosystems. | PyPI 是 slopsquatting 最早的目标；幻觉包名还会跨生态撞名。 | Prefer `asyncio` for I/O and multiprocessing for CPU work; measure the distinction. | I/O 用 `asyncio`、CPU 用 multiprocessing，并用测量区分二者。 |
| 6 | Unpinned or globally installed dependencies make 'works on my machine' the default. | 依赖未固定或装在全局环境，「我机器上是好的」就成了默认状态。 | Use parameterised queries and structured logging, never f-string interpolation into executable strings. | 使用参数化查询与结构化日志，绝不把 f-string 插值进可执行字符串。 |
| 7 | Async functions called without `await` return a coroutine and silently do nothing. | async 函数漏 `await` 会返回协程对象，然后什么都不发生。 | Keep tests small, hermetic and deterministic; avoid sleeping and real network calls. | 保持测试小而封闭、确定；避免 sleep 与真实网络调用。 |
| 8 | Generated f-strings into SQL / shell / log lines create injection and log-forging surfaces. | 把生成的 f-string 拼进 SQL／shell／日志，会造出注入与日志伪造面。 | Pin the interpreter and lock the environment for reproducible CI. | 固定解释器版本并锁定环境，保证 CI 可复现。 |

### rust (Rust) / Rust

Stack / 技术栈: Cargo, clippy, rustfmt, tokio / async-std, criterion, cargo-audit

技术栈（中文）: Cargo、clippy、rustfmt、tokio / async-std、criterion、cargo-audit

| # | Trap (EN) | 陷阱（中文） | Guard (EN) | 护栏（中文） |
|---|---|---|---|---|
| 1 | Generated code papers over borrow errors with blanket `.clone()` calls, hiding the real ownership design. | 生成代码用无差别 `.clone()` 掩盖借用错误，把真正的所有权设计藏起来。 | Make ownership explicit; treat new clones as a design question, not a compiler fix. | 把所有权设计写清楚；新增 clone 是设计问题，不是编译器修复手段。 |
| 2 | `unsafe` blocks without a safety comment are review-blocking, not a shortcut. | 没有安全注释的 `unsafe` 块应阻断评审，而不是当作捷径。 | Require a `// SAFETY:` comment and human approval for every `unsafe` block. | 每个 `unsafe` 块都要求 `// SAFETY:` 注释并人工批准。 |
| 3 | Over-complex lifetime annotations usually mean the data model should be changed. | 过度复杂的生命周期标注通常意味着该改数据模型。 | Name the async runtime and keep blocking work on an explicit blocking pool. | 明确所用 async 运行时，把阻塞工作放到显式阻塞线程池。 |
| 4 | Blocking calls inside async tasks stall the executor and defeat the chosen runtime. | 在 async 任务里做阻塞调用会卡住执行器，抵消所选运行时的意义。 | Return `Result` with a typed error; reserve panics for unrecoverable invariants. | 返回带具类型错误的 `Result`；panic 只留给不可恢复的不变量破坏。 |
| 5 | Every `unwrap()` / `expect()` in library code is a hidden panic path in production. | 库代码里每个 `unwrap()` / `expect()` 都是生产环境的隐藏 panic 路径。 | Run `cargo fmt --check`, `clippy -D warnings`, `test` and `build --locked` as gates. | 把 `cargo fmt --check`、`clippy -D warnings`、`test`、`build --locked` 设为门禁。 |
| 6 | Generated `Arc<Mutex<...>>` everywhere is often a design smell from fighting the borrow checker. | 到处 `Arc<Mutex<...>>` 往往是与借用检查器硬碰硬留下的设计异味。 | Verify crate existence, version, license and checksums before adding to Cargo.toml. | 写入 Cargo.toml 前核对 crate 存在性、版本、许可证与校验和。 |
| 7 | Trait-bound errors are verbose; an AI 'fix' may add invented traits or cargo features. | trait 约束报错很冗长，AI 的「修复」可能添加虚构 trait 或 cargo feature。 | Prefer owned types and simple signatures over lifetime gymnastics. | 优先所有权明确的类型与简单签名，少做生命周期杂技。 |
| 8 | Unverified crate names and unpinned features expand the supply-chain surface. | 未核对的 crate 名与未固定的 feature 会扩大供应链面。 | Keep feature flags minimal and pinned to avoid silent behaviour changes. | feature flag 保持最少并固定，避免行为悄悄变化。 |

### csharp (C# / .NET) / C# / .NET

Stack / 技术栈: ASP.NET Core, EF Core, NuGet, xUnit / NUnit, Roslyn analyzers, dotnet format

技术栈（中文）: ASP.NET Core、EF Core、NuGet、xUnit / NUnit、Roslyn 分析器、dotnet format

| # | Trap (EN) | 陷阱（中文） | Guard (EN) | 护栏（中文） |
|---|---|---|---|---|
| 1 | Generated null-forgiving `!` operators silence the analyzer without fixing nullability. | 生成的 null-forgiving `!` 只是让分析器闭嘴，并没有修好空值问题。 | Enable nullable reference types and treat new `!` as a review finding. | 启用 nullable reference types，把新增 `!` 当作评审发现项。 |
| 2 | `async void` and `.Result` / `.Wait()` introduce unobservable exceptions and deadlocks. | `async void` 与 `.Result` / `.Wait()` 会带来不可观察异常与死锁。 | Return `Task`/`Task<T>` consistently and await all the way; ban `async void` outside event handlers. | 统一返回 `Task`/`Task<T>` 并一路 await；除事件处理器外禁用 `async void`。 |
| 3 | LINQ queries are deferred; multiple enumeration and captured variables change behaviour after generation. | LINQ 查询是延迟执行的；多次枚举与变量捕获会在生成后改变行为。 | Materialise LINQ intentionally (`ToList`/`ToArray`) when enumeration cost or timing matters. | 当枚举成本或时机重要时，有意识地物化 LINQ（`ToList`/`ToArray`）。 |
| 4 | DI lifetime mistakes (Singleton capturing Scoped) produce state leaks across requests. | DI 生命周期配错（Singleton 捕获 Scoped）会造成跨请求状态泄漏。 | Declare DI lifetimes explicitly and test for captive dependencies. | 显式声明 DI 生命周期，并测试是否存在被俘获依赖。 |
| 5 | EF Core generated queries can trigger N+1 selects or client-side evaluation silently. | 生成的 EF Core 查询可能悄悄触发 N+1 查询或客户端求值。 | Inspect generated SQL / query plans for N+1 patterns before approving data access code. | 批准数据访问代码前，检查生成的 SQL／查询计划是否有 N+1。 |
| 6 | Unverified NuGet package ids and floating versions widen the supply-chain surface. | 未核对的 NuGet 包 Id 与浮动版本会扩大供应链面。 | Verify NuGet ids, versions and licenses; keep a lock file and human approval for additions. | 核对 NuGet Id、版本与许可证；保留锁文件，新增依赖人工批准。 |
| 7 | Generated `dynamic` or reflection-heavy code bypasses compile-time guarantees. | 生成的 `dynamic` 或重反射代码会绕过编译期保证。 | Run `dotnet format`, analyzers, SAST and the unit tier as deterministic gates. | 把 `dotnet format`、分析器、SAST 与单测层作为确定性门禁。 |
| 8 | Missing `ConfigureAwait` awareness in library code couples correctness to the host synchronization context. | 库代码缺少 `ConfigureAwait` 意识，会让正确性依赖宿主同步上下文。 | Pin the SDK via global.json for reproducible builds. | 用 global.json 固定 SDK 版本，保证构建可复现。 |

## 4. Category layer / 大类层

### frontend / 前端

Mission: Deliver user-visible behaviour in a browser or client runtime, where rendering, interaction, accessibility and bundle cost are first-class correctness properties.

职责：在浏览器／客户端运行时交付用户可见行为；渲染、交互、可访问性与包体积在这里都是一等正确性属性。

| Concerns (EN) | 关注点（中文） | Gates (EN) | 门禁（中文） |
|---|---|---|---|
| Rendering correctness across browsers, viewport sizes and SSR/CSR boundaries. | 跨浏览器、视口尺寸与 SSR/CSR 边界的渲染正确性。 | Accessibility audit (axe / Lighthouse) on the changed surface. | 对变更界面做可访问性审计（axe / Lighthouse）。 |
| Accessibility: semantics, keyboard navigation, focus, contrast and screen-reader labels. | 可访问性：语义、键盘导航、焦点、对比度与读屏标签。 | Browser/baseline compatibility check for newly used platform features. | 对新增平台特性做浏览器／Baseline 兼容性核对。 |
| Client performance: bundle size, hydration cost, layout thrash and Core Web Vitals. | 客户端性能：包体积、水合成本、强制重排与核心网页指标。 | Bundle-size and render-performance comparison against the previous build. | 与上一构建对比包体积与渲染性能。 |
| Client-side input handling and output encoding to prevent DOM XSS. | 客户端输入处理与输出编码，防止 DOM XSS。 | Human sign-off on visible behaviour and design-system conformance. | 由人工确认可见行为与设计系统一致性。 |
| Feature flags, progressive enhancement and graceful degradation. | 特性开关、渐进增强与优雅降级。 | - | - |
| Design-system tokens and visual consistency against the existing component library. | 设计系统令牌，以及与既有组件库的视觉一致性。 | - | - |

Category × language scope / 大类 × 语言适用范围:

- `frontend/typescript`: Browser/client components, SSR hydration boundaries and typed props/state with a bundler in the loop. / 浏览器／客户端组件、SSR 水合边界、带类型的 props/state，并把打包器纳入考量。
- `frontend/javascript`: Runtime DOM behaviour and framework-free or legacy client code where lint carries the safety burden. / 运行时 DOM 行为、无框架或遗留客户端代码，安全负担主要由 lint 承担。
- `frontend/css`: Cascade, semantics, layout and accessibility as the primary implementation surface. / 以层叠、语义、布局与可访问性作为主要实现面。

### backend / 后端

Mission: Deliver server-side correctness where data integrity, concurrency, failure semantics and operational visibility dominate.

职责：交付服务端正确性：数据完整性、并发、失败语义与运维可观测性在这里压倒一切。

| Concerns (EN) | 关注点（中文） | Gates (EN) | 门禁（中文） |
|---|---|---|---|
| Data integrity: transactions, idempotency, constraints and migration safety. | 数据完整性：事务、幂等、约束与迁移安全。 | Integration/contract test against a real or containerised dependency. | 针对真实或容器化依赖的集成／契约测试。 |
| Concurrency, cancellation, timeouts, retries and backpressure. | 并发、取消、超时、重试与背压。 | Migration rehearsal on representative data plus a documented rollback path. | 在代表性数据上演练迁移，并写明回滚路径。 |
| Authentication, authorization, tenant isolation and input validation at the trust boundary. | 信任边界上的认证、授权、租户隔离与输入校验。 | SAST, dependency and secret-scanning results attached to the change. | 变更附带 SAST、依赖与密钥扫描结果。 |
| Structured errors, logs, metrics, traces and SLO-aware alerting. | 结构化错误、日志、指标、追踪与 SLO 感知告警。 | Human approval for auth/authz, schema and infrastructure changes. | 鉴权、Schema 与基础设施变更需人工批准。 |
| Schema evolution, backwards compatibility and rollback of data changes. | Schema 演进、向后兼容与数据变更回滚。 | - | - |
| Resource lifecycle: connections, pools, file handles and graceful shutdown. | 资源生命周期：连接、池、文件句柄与优雅关闭。 | - | - |

Category × language scope / 大类 × 语言适用范围:

- `backend/java`: JVM services, Spring wiring, transactional data access and build reproducibility. / JVM 服务、Spring 装配、事务型数据访问与构建可复现。
- `backend/go`: Concurrent services with explicit error values, context cancellation and small interfaces. / 并发服务：显式错误值、context 取消与小型接口。
- `backend/python`: Service/API code with gradual typing, locked environments and async or process-based concurrency. / 服务／API 代码：渐进式类型、锁定环境与 async／多进程并发。
- `backend/rust`: Performance- and safety-critical services where ownership and unsafe review dominate. / 性能与安全关键服务，所有权设计与 unsafe 评审是重点。
- `backend/csharp`: ASP.NET Core services, DI lifetimes, EF Core queries and NuGet governance. / ASP.NET Core 服务、DI 生命周期、EF Core 查询与 NuGet 治理。

### fullstack / 全栈

Mission: Keep the end-to-end contract coherent across client, server and data boundaries, where drift between layers is the dominant failure mode.

职责：维持客户端、服务端与数据边界之间的端到端契约一致；跨层漂移是这里最主要的失效模式。

| Concerns (EN) | 关注点（中文） | Gates (EN) | 门禁（中文） |
|---|---|---|---|
| A single source of truth for API contracts, schemas and shared types. | API 契约、Schema 与共享类型的唯一事实来源。 | Contract/schema diff reviewed by owners of both sides of the boundary. | 契约／Schema 差异由边界双方负责人共同评审。 |
| Boundary validation in both directions; never trust client-side checks alone. | 双向边界校验；绝不仅依赖客户端检查。 | One thin end-to-end smoke path plus deep unit and contract tests at each layer. | 一条精简端到端冒烟路径，加上各层扎实的单测与契约测试。 |
| End-to-end traceability of one user action through all layers. | 一次用户操作在各层之间的端到端可追踪性。 | Rollout and rollback order documented and rehearsed. | 发布与回滚顺序有文档且经过演练。 |
| Versioned rollout order: schema, server, then client, with compatible windows. | 带兼容窗口的版本化发布顺序：Schema → 服务端 → 客户端。 | Human sign-off on cross-layer behaviour and compatibility window. | 跨层行为与兼容窗口需人工确认。 |
| Consistent error semantics, auth context propagation and i18n across layers. | 跨层一致的错误语义、认证上下文传递与国际化。 | - | - |
| Deployment topology, environment parity and end-to-end test scoping. | 部署拓扑、环境一致性与端到端测试范围。 | - | - |

Category × language scope / 大类 × 语言适用范围:

- `fullstack/typescript`: Shared types and contracts across client and server, SSR/CSR boundaries and end-to-end deployment. / 跨客户端与服务端的共享类型与契约、SSR/CSR 边界及端到端部署。
- `fullstack/python`: Server-rendered or API-plus-client stacks where schema and template/serialisation contracts must stay aligned. / 服务端渲染或 API + 客户端技术栈，重点是 Schema 与模板／序列化契约保持一致。
- `fullstack/java`: Enterprise multi-tier stacks where DTO/entity boundaries, API versioning and release ordering dominate. / 企业级多层技术栈，重点是 DTO/Entity 边界、API 版本化与发布顺序。

## 5. Lifecycle phases / 生命周期阶段

| Phase | EN objective | 中文目标 | Human gate (EN) | 人工门禁（中文） | Deliverable (EN) | 交付物（中文） |
|---|---|---|---|---|---|---|
| requirements-analysis | Turn an ambiguous request into a testable, bounded contract with explicit non-goals before any code is generated. | 在生成任何代码之前，把模糊诉求转成可测试、有边界、带显式非目标的契约。 | A human owner approves the requirement record and its non-goals before design or coding begins. | 由人工负责人在设计或编码开始前批准需求记录及其非目标。 | A versioned requirement record with acceptance examples, assumptions and non-goals. | 带验收样例、假设与非目标的版本化需求记录。 |
| architecture-design | Choose the simplest design that preserves existing architectural intent, with explicit boundaries, failure modes and a rollback story. | 选择能保持既有架构意图的最简设计，并写清边界、失效模式与回滚方案。 | A human architect approves the ADR, the dependency set and the compatibility window. | 由人工架构师批准 ADR、依赖集合与兼容窗口。 | An ADR plus a staged, small-diff implementation plan. | 一份 ADR，加上分阶段、小 diff 的实施计划。 |
| implementation | Produce a small, idiomatic, reviewable diff that follows existing conventions and passes deterministic local gates. | 产出一个小、符合语言惯例、可评审且通过确定性本地门禁的 diff。 | A human reviewer approves the diff; any auth/authz, credential or infrastructure change needs an explicit second approval. | 由人工评审批准 diff；涉及鉴权、凭据或基础设施的变更需二次显式批准。 | A small, idiomatic, verified diff plus its local gate results. | 一个小而符合惯例、经过核实的 diff，附本地门禁结果。 |
| code-review | Review generated changes for design, correctness and comprehension with independent deterministic checks, not against the model's own explanation. | 以独立确定性检查评审生成变更的设计、正确性与可理解性，而不是依据模型自己的解释。 | Approval is human-only; deterministic CI gates are mandatory and AI review is advisory. | 批准权仅归人工；确定性 CI 门禁为强制，AI 评审仅为建议。 | A human-authored review record with accepted findings, splits and residual risks. | 由人工撰写的评审记录，含已采纳发现项、拆分要求与残余风险。 |
| testing | Build small, hermetic, deterministic tests whose expected values come from the specification, and run them as an independent oracle. | 构建小、封闭、确定的测试：期望值来自规格，并把测试作为独立裁判运行。 | A human confirms expected values against the specification; CI, not the AI, decides pass/fail. | 由人工对照规格确认期望值；通过与否由 CI 判定，而非 AI。 | A small, hermetic, contract-based test tier with repeatability results. | 小而封闭、基于契约的测试层，附重复性结果。 |
| debugging | Reproduce the failure deterministically, re-derive the root cause from evidence, and fix the smallest cause rather than the loudest symptom. | 确定性复现故障，从证据重新推导根因，并修最小根因而非最响的症状。 | A human engineer confirms the diagnosis is understood before the fix is merged. | 由人工工程师确认已理解诊断，再合并修复。 | A minimal fix, a regression test, and a root-cause record. | 最小修复、一条回归测试，以及根因记录。 |
| refactoring | Improve structure in small behaviour-preserving steps behind tests, deleting generated duplication rather than reshaping the system. | 在测试保护下以小的「行为不变」步骤改善结构，删除生成的重复，而不是重塑整个系统。 | A human approves the step list and reviews each behaviour-preserving diff. | 由人工批准步骤清单，并逐个评审行为不变的 diff。 | A sequence of small verified diffs plus an updated deprecation plan. | 一串经过验证的小 diff，加上更新后的弃用计划。 |
| security | Apply defence in depth with deterministic scanners and human approval, treating all repository and tool text as untrusted input. | 以确定性扫描器与人工批准实现纵深防御，并把所有仓库与工具文本视为不可信输入。 | Security-sensitive changes require explicit human approval; the agent runs with least privilege and no autonomous privileged actions. | 安全敏感变更需人工显式批准；智能体以最小权限运行，不得自主执行特权操作。 | A threat-model note, deterministic scan results, verified dependency list and residual-risk record. | 威胁模型说明、确定性扫描结果、已核实依赖清单与残余风险记录。 |
| delivery-ops | Ship small verified changes through reproducible pipelines with provenance, observability and a rehearsed rollback. | 通过可复现流水线交付经过验证的小变更，并具备来源证明、可观测性与演练过的回滚。 | Release approval, staged rollout and rollback are human-controlled; the agent only prepares evidence. | 发布批准、分阶段放量与回滚由人工控制；智能体只准备证据。 | A reproducible build, provenance bundle, verified observability signals and a rollback record. | 可复现构建、来源证明包、已核实的可观测信号与回滚记录。 |

## 6. Induction result / 归纳结论

A Skill is therefore the product of four coordinates: category × language × process × engineering dimension. The category supplies the correctness properties, the language supplies the real failure modes, the process supplies the workflow and human gate, and the dimensions supply the acceptance criteria. 99 coordinates, 198 bilingual files, one bounded safety envelope.

因此一个 Skill 是四个坐标的乘积：大类 × 语言 × 流程 × 工程维度。大类给出正确性属性，语言给出真实失效模式，流程给出工作流与人工门禁，维度给出验收标准。共 99 个坐标、198 个双语文件、一套统一的有界安全包络。
