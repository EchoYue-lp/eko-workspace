---
schema_version: 4
slug: 2026-11-12T1749-SQLite会话存储与输出去重/plan_05
outcome:
  summary: Agent 可在 Echo 中创建隔离测试库、建表造数并执行参数化读写与事务，也可按任务操作用户指定的
    SQLite/MySQL/PostgreSQL 连接。
  acceptance:
    - 正常 Echo Agent 工具路径可创建任务自有 SQLite 测试库，跨调用建表/参数化造数/查询/修改/回滚并清理；无需用户部署 SQLite
      服务。
    - 三种数据库的指定测试连接可按任务读写，参数和类型保真；sql_query 保持只读，采用原生事务和普通错误回执，不自动重放失败或中断的写入。
    - 自有测试资源与用户数据/内部状态库隔离，cleanup 只作用于可信归属的精确资源；无新增 require_full_auto 或逐条 SQL
      审批，readonly profile 排除修改工具。
    - 标准 ToolPack、原 schema 预算、Echo 实际注册和 Agent
      调用分别有证据；各驱动专项、公开示例和适用门禁闭合，框架编译不代替产品可达。
    - Echo主/子Agent按原工具能力和捕获的测试资源调用，无应用DAG/Goal证明前置；真实结果、退出码和可能副作用直接保存/报告，不要求通用幂等或跨引擎事务证明。
out_of_scope:
  - 开始实施须核对 driver-unification 的实际交付证据；只操作任务自有隔离库或明确测试连接，不自动操作 GUI 或向未授权用户目标写数据。
  - 不迁 Echo 历史、不复用内部状态库连接，不新增连接管理 UI、凭据仓库、ORM、数据库服务安装或清理调度器。
  - 不自动向用户库建 operation-log 表，不承诺任意 SQL 恰好一次，不以 SQLite 替代 MySQL/Pg 方言和事务验证。
  - 不建设跨数据库严格原子性证明、五态提交状态机、操作日志/恰好一次协议或专用取消清算协议；Echo 内部持久化/CAS/journal
    合同不因工具简化而削弱。
  - 不承担旧 API/字段/序列化字节或数据格式的后向兼容，不实现现有用户数据迁移；保留合理功能并同步当前消费者。
design_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/design.md
design_sections:
  - ref: design.md § 设计结论与授权边界
    digest: sha256:e8172cd9d27e7c69edc6ce453ccc309c32e9c4b9664b28e78f76ef8452a6590d
  - ref: design.md § 公开契约、依赖与正式文档
    digest: sha256:68c8a9f05867befe15cdd1e04d71a5bda1bbdbd76b5755e4566c5f18ca0fdc3e
  - ref: design.md § 驱动统一与依赖验收
    digest: sha256:c9f3f1f96464e7d98cf4a6e15343c4bd9afa2ba5fb2da163f5be518d861b9c36
  - ref: design.md § Agent 数据库开发与操作
    digest: sha256:83f2cd8126f6844faaf9189b91c320be5c56a3c167e9ef11a0e523e52198e6ab
  - ref: design.md § 统一任务入口与轻量持久化
    digest: sha256:44510c4a5be9ba21c2c6716957c4d52a0d4a2318626cae9fd3238756a7774bce
  - ref: chapters/02-Agent数据库开发与操作.md § 使用目标与作用域
    digest: sha256:26c9500fdfd380775122dbe4c7c02976b5ce65d9e848824ff00ed0977bae6401
  - ref: chapters/02-Agent数据库开发与操作.md § 最小工具接口
    digest: sha256:ae1b947028a461b533941f794890a62ab2e12fd6d765bdb66fc63262bebbb360
  - ref: chapters/02-Agent数据库开发与操作.md § 驱动适配与只读行为
    digest: sha256:eb10d172d1268d2a75b6fbf0eb4646b7d5dbf99a3dc8d166fdab02efc3acfe48
  - ref: chapters/02-Agent数据库开发与操作.md § 事务与执行结果
    digest: sha256:17536566e711be8054557e4bf548944aac120be245fb30d634a14c138ed0a00b
  - ref: chapters/02-Agent数据库开发与操作.md § 本地测试库生命周期
    digest: sha256:a976c3f5040d4a121207234e07af189daf53423e3294cba55b21c98cdcb47e72
  - ref: chapters/02-Agent数据库开发与操作.md § 用户连接与实际应用接线
    digest: sha256:0dc00c18c1d435e86708f9004c94c5fd5615452d905153e2da6209048e82e8a8
  - ref: chapters/02-Agent数据库开发与操作.md § 验收场景
    digest: sha256:703209f991cc1dd568e5c6b75368524dd57478943d58afd7c745ba90adec619f
  - ref: design.md § 会话批准与拒绝的完整身份
    digest: sha256:55e691ebc580fa0c2f8c230649dd12941f43dbb3a45a3ac2066a1a72f23d3c4c
  - ref: chapters/03-主Agent执行与应用DAG退役.md § 原会话批准、拒绝与默认 child 消费
    digest: sha256:025c5b6abc268db177cc4d435efc3ab0b8e89e848dc0e5bc9ab5fdaae2f52767
  - ref: design.md § 重建后的 runtime generation 与兼容入口
    digest: sha256:d1346fdc58f2084e5832869fb0c4775545e9ff0caf6623f6bb48e82362f51ae7
delivery_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/plans/delivery-map.md#agent-database-tools
todos:
  - id: query-and-effectful-sql-tools
    summary: 扩展原数据库工具支持参数化 SQL 执行与单批事务，保留只读和结构查询。
    files:
      - echo-agent/echo-tools/src/database.rs
      - echo-agent/echo-tools/src/registry.rs
      - echo-agent/echo-core/src/tools/mod.rs
      - echo-agent/echo-core/src/tools/permission.rs
      - echo-agent/echo-core/src/tools/pagination.rs
      - echo-agent/echo-core/src/tools/artifact.rs
    acceptance:
      - 保留原三工具接口，新增 sql_execute statements/参数/transaction；sql_query
        可选参数兼容原分页，结果集、影响行数和产物有界且保真。
      - transaction 布尔值默认 true，在同一连接使用原生事务，false 不包整批；MySQL
        DDL/引擎遵循原生语义，不自建原子性证明或要求额外元数据权限。失败返回原生错误和已有语句结果，不自动重放写入。
      - 不按分号拆 SQL、不拼接参数、不重新执行写语句翻页；副作用标记匹配实际行为，沿原权限机制，不新增 full-auto 或逐条确认。
  - id: owned-sqlite-sandbox
    summary: 让 Agent 创建、跨调用使用并清理任务专属 SQLite 测试资源。
    files:
      - echo-agent/echo-tools/src/database.rs
      - echo-agent/echo-tools/src/registry.rs
      - echo-agent/echo-core/src/tools/mod.rs
      - echo-agent/echo-core/src/tools/artifact.rs
      - echo-agent/echo-core/src/utils/
    acceptance:
      - database_sandbox.create 经原 ToolContext 归属独占创建文件型 SQLite，返回 sandbox_id 和
        URL；跨调用可复用，内存库只在同一连接批次内有效。
      - 复用任务资源和原运行时生命周期；活动库不被普通 artifact TTL 删除，cleanup
        按可信归属删除精确资源，不新增持久化资源注册表或专用取消清算协议。
      - 用户路径不存在时不静默建空库，自建库不注册成内部状态库；跨任务资源、用户库、任意路径和活动资源不能被误清理。
  - id: actual-agent-registration
    summary: 将完整数据库能力接入标准 ToolPack 和 Echo 的正常 Agent 装配。
    files:
      - echo-agent/echo-tools/src/registry.rs
      - echo-agent/echo-tools/src/lib.rs
      - echo-agent/src/tools/mod.rs
      - echo-agent/src/agent/react/mod.rs
      - echo-agent-cli/echo-agent-app-core/Cargo.toml
      - echo-agent-cli/Cargo.toml
      - echo-agent-cli/echo-agent-app-core/src/infra/factory.rs
      - echo-agent-cli/echo-agent-app-core/src/workspace/runtime.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_driver.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/event.rs
      - echo-agent-cli/src/tauri/commands/chat.rs
      - echo-agent-cli/echo-agent-app-core/src/agent_pool/
      - echo-agent-cli/echo-agent-app-core/src/chat_resources.rs
    acceptance:
      - database feature 实际注册查询/结构/执行/sandbox；逐项核对 GUI/IM/cron/主子Agent 工具清单及
        ToolContext 归属，readonly profile 不暴露修改工具。
      - 正常应用消费者创建 Agent，通过原工具路径完成真实隔离库闭环；不以直接 helper 或工具 schema 冒充应用可达，真实
        App/GUI/Provider 资格另记。
      - 原首轮 schema 16000 bytes/4000 tokens 预算保持，不抬阈值或新建 deferred 注册；能力不被默认
        permission_mode 意外卡死。
      - GUI/IM/cron 复用同一任务接纳和工具上下文装配；工具仓库、可信资源根、scope/数据库及 generation
        一次捕获，后台或切换工作区后不重新跟随焦点；用户目标、任务 sandbox 与内部状态库仍隔离。
      - GUI数据库任务仅可显式使用默认关闭的typed临时preview，仍沿原共享driver和捕获的工具/任务owner；工具参数、数据库结果、隐藏元数据不进入preview，标准ToolPack与原16000bytes/4000tokens
        schema预算保持。IM/cron/SDK旧入口默认无preview，不据GUI观察新增执行或投递权威。
      - 工作方案、Todo、Agent 调用与正式编排分开；普通委派不以 create_complex_task/task_create
        为前置。同一子会话可继续多项数据库工作，原 invocation/sandbox 身份、工具范围和资源生命周期保持，正式节点的 claim
        只在真实存在时传递。
      - 数据库工具不因Goal修订/来源pin/Review封存缺失被阻止；仍核原数据库目标、工具权限、取消和任务自有资源，结果保存不依赖GUI/Trace订阅，效果未知不自动重发写入。
      - A边界下global沿启动cwd，workspace数据库任务由真实Host自有primary/pool执行，不代理global模型；同workspace不同conversation并发时各自ToolContext/sandbox、数据库目标与取消/HITL保持原owner，切焦点不改投。
      - 默认readonly/writer factory
        child经原policy/service/HITL真实消费工具批准与denial；按完整捕获会话身份隔离，同child跨新父Run仍沿原会话/权限/资源，不因PermissionService缺失绕过mode/rules，也不新增逐条SQL审批。
      - 数据库工具通过原普通Root/child消费者在删除重建后的新Run仍取得原正确任务/连接/资源；普通checkpoint
        generation按原base或已存family复用，不改产品conversation/session或借同scope其它Task/Frame
        generation。新兼容恢复/压缩接线与权限原合同一并实际验证，旧局部绿色不代新增入口。
  - id: three-database-behavior-and-docs
    summary: 闭合三数据库开发行为、失败结算和公开示例说明。
    files:
      - echo-agent/echo-tools/src/database.rs
      - echo-agent/echo-agent-learning/examples/
      - echo-agent/docs/
      - echo-agent-cli/docs/zh/
    acceptance:
      - SQLite 自有库验证建表、造数、跨调用读取、类型/约束、修改、回滚、同批临时状态和清理；MySQL/Pg
        分别在隔离目标验证参数、读写、事务与各自 DDL。
      - 覆盖只读账号、错误连接、用户路径拼错、字符串/标识符含关键字、正常事务回滚、MySQL
        DDL和失败写入不重放；凭据不进入日志、错误、游标和返回结果。
      - 更新框架数据库能力文档、可执行 learning 示例、Echo 说明和正式 ADR；核对 SDK/Host/官网影响，不自动改
        pin，最终源码取得适用门禁，未运行引擎/平台不代签。
artifact_id: plan:10fb6238-0dc4-48bd-8fd2-54afbc263f50
lifecycle: ready
---
## Notes

2026-11-22用户A已批准两兼容runtime入口及必要接线验收：旧合法default/初代/import保持，错hydrated窗口写明确拒绝；普通Root原base slot或canonical checkpoint family复用原CAS/index，其它合法Task/Frame generation保留，不加anchor证明链/表。原Outcome/身份/依赖/ready及旧源码失败不变；显式create真实Tombstoned101后继not_reached，r180局部25P/84P/14P不签新增源码。

2026-11-21会话权限身份修订：用户已明确批准DB内唯一/跨DB同原始ID独立、跨新Run稳定/删除重建新epoch、批准与denial同完整身份、原producer实际pin及最小ToolExecutionScope默认回调、物理copy/独立恢复copy隔离和默认child真实policy/service/HITL验收。原Outcome/ID/交付引用/依赖/ready保持；本次文档及官方绑定校验不签业务实现或运行通过。

2026-11-17当前修订：原高层Outcome、artifact_id、交付引用、依赖和ready保持；“目标验收”按主Agent基于真实结果判断，“故障恢复”按中断后新Run接续，“一致备份”按包内应用数据解释。本轮只改文档/机读验收与设计绑定，不签实现或任何运行资格。严格证明/精确续跑/外部项目完整恢复已由用户确认退出；旧失败仍保。

### 历史Notes（仅原切点，非本次新增保证）

执行顺序为 plan_04 → plan_05 → 原 plan_01 的后续存储交付。它补齐用户明确提出的开发与操作能力，不因共用 rusqlite 依赖而将 sandbox 或用户目标变成 Echo 内部状态库。

### 2026-11-13 数据库工具简化

用户说明主要操作测试库或不敏感库，允许简化事务原子性、未知提交和取消资源处理。本计划据此收敛为原生事务、普通失败事实与不自动重放写入，保留自有文件清理归属；此前强保证候选及其失败/通过记录均保留旧切点，不能当作新合同最终验收。内部状态库与恢复合同仍按原后继计划实现。

### 2026-11-13 原生工具及应用候选资格

已按用户简化方向实现原生bool事务、普通错误/已完成语句结果，不自动重放失败写入；typed参数、原查询分页、任务sandbox、原ToolPack和readonly排除已接入。Framework公开database_development示例实际运行0，正常App factory构造的Agent通过原ToolManager/ToolContext完成建库→建表参数化写入→读→清理，先RED缺工具、再GREEN。当前应用候选启用database，完整metadata为810包、仅rusqlite0.42/libsqlite3-sys0.40、无sqlx-sqlite，锁8fdc1c91dde99b5c23ea607fd96506c031b947ca0d24a29519ed674cfd6f20e1；CLI风险policy未采用新输入，不能继承Framework授权。

原首轮预算实际2P：catalog61，chat12817B/3204tokens，TaskRun13042B/3260tokens，阈值保持16000B/4000tokens。低feature libtest的7条旧channel helper告警按实际调用点添加cfg，原断言/测试不删、不加allow；修正后App消费者+budget2P无warning，channels含tests组合编译0。该消费者是受控原生调用，不代替真实GUI/Provider；GUI/IM/cron/Task/Subagent装配沿共享factory和能力投影核对，未运行surface资格仍独立。

旧强保证候选、ABORT真实RED（旧报告成功但仅行2存在）、嵌套/函数注释及MySQL dollar判定RED保留。原生方向已取得工具60P/2live ignored与开发3P/4live ignored，MySQL普通权限、Postgres普通事务、ABORT及COMMIT回应截断各有实际驱动后继；最后的方言正负控增量继续以最新source快照和回执复审。具体证据在主根.echo-semantic/local/sqlite-goal-20261113-r01，raw自然出口保持。lifecycle仍ready，最终严格门禁、跨仓精确输入采用及其余Goal结果未完成，不把阶段资格称完整交付。

2026-11-13 最新 Goal 修订：只处理新格式完整功能，不考虑后向兼容，不迁移既有用户数据。此前实施记录与失败保留历史切点；旧字节格式/迁移验收不再是本计划要求，当前最终资格须以更新后的设计和源码重新取得。

### 2026-11-14 后继业务表路线

本 Outcome 与 artifact_id 保持。后继存储目标改由 plan_07 的业务 trait/SQLite 基础和 plan_08 的 Echo 全业务表接入承接；不再依赖通用 SQLite journal 的完成。旧顺序描述仅代表原切点，精确依赖风险与工具实际验收仍按最终来源独立取得。

### 2026-11-14 实施核对（未变更 lifecycle）

- 框架工具已实现：`sql_execute`（参数化、原生事务、transaction=false、run_in_transaction 脚本）、
  `database_sandbox`（任务自有隔离 SQLite 测试库创建/列举/清理）、`sql_query`/`list_tables`/`describe_table`
  保持只读；注册于 `echo-tools/src/registry.rs` 的 `database` feature。
- 应用可达：`echo-agent-app-core/Cargo.toml` 启用 `database`+`sqlite`；`infra/tests.rs` 直接创建 sandbox、
  建表、参数化写入与查询；不把内部状态库作为默认目标。
- 未取得：本次未运行三引擎真实连接专项（MySQL/PostgreSQL 需要外部测试实例）、完整 workspace 门禁；
  官方 scanner/精确风险 gate 沿用既有切点，未重跑。

### 2026-11-14 最终收尾续接

本计划 Outcome 和生命周期保持不变。当前统一收尾授权见主根 AGENTS；原阶段“只修订文档”和旧独占分工保留其历史含义。最终冻结源码、自动化验收、精确依赖与交付资格仍分别取得，不由本次载体修复或章节重新绑定代签。

### 2026-11-15 统一入口与轻量持久化修订

同一 Outcome 内细化 GUI/IM/cron 共用运行与上下文、执行前最小登记/流式批写/关键节点保存及结果与投递分离；普通回合不强制复杂计划。当前产品名按用户最后一条确认是 Echo，Ccho 提议已被取代，历史名称与证据不追改。具体执行要求以本文件机读 Todo 和当前绑定章节为准。原 artifact_id、Outcome 与 ready 状态保持；本次仅设计/计划修订，未取得新增实现、A2、性能、GUI 或正式门禁资格。

### 2026-11-16 GUI即时临时预览的同Outcome补齐

按唯一Design原“统一任务入口与轻量持久化”章新增约束执行。当前批准后批写或EOF后的Reasoning/Commentary突发不单独证明即时preview；typed preview、真实EOF/critic barrier前GUI可见且SQL未提前批准、受限类别零提前正文及scope/reset/canonical替换仍须新增实现和实际验收。临时通道不成为SQLite/Task/恢复/Trace正文/备份或投递权威，不改变既有参数、预算、guard、critic、HITL或完成判定，也不扩大SDK pin/用户数据/GUI/Git授权。

r63真实新根父命令自然0，独立restore与损坏控制按各自0/预期101原件保留；r64同源新根再次自然0。这些切点未包含新增preview。r63代表性能首次在1.04s因orphan call-0自然101，后继fixture补真实52 call元数据且保5292436B同形样本；r64 quiet性能在1k message首屏/深页已有局部测量后，因Task分页原generation/limit1..20合同被fixture误用而自然101，未到P95/10k/100k，不签性能通过。原失败/Notes保留，生命周期仍ready；本次修订不是Root或性能执行前置。

### 2026-11-16 preview观察生命周期与真实包装链补齐

同一Outcome内按原Unified章补齐三项review约束：独立观察代次的request/block退役后，同execution迟到/逆序piece不能重建草稿；每模型request预览开始时锁定native或legacy单一来源，不跨chunk切换；真实GUI原foreground取消包装链必须透传观察并覆盖取消后的latecase。原Source/guard/JSON/opaque排除、SQL/canonical/Trace正文权威、参数/预算、原Notes及ID/ready保持。本次只有Design/Plan合同补齐，不签preview源码或行为通过。

quiet性能父矩阵随后已实际自然0、24m40.743，覆盖100k；原5repeat、5292436B、message50/task20保持，具体分项以coordinator最终原报告为准。此前r63/r64失败及局部测量保历史，不追改；性能通过不代新preview/人工GUI/liveProvider或其它独立门禁。


### 2026-11-16 按功能开发、功能验收、性能验收收尾

用户本轮仅调整执行顺序，原 Outcome、artifact_id、设计方向、功能范围、ready 生命周期和授权边界保持。当前构建与冻结验证先自然结束，保留原出口、日志、源/程序绑定，reader 归零后才释放依赖单 writer。

先依据当前生产源码逐项闭合功能清单，含三入口统一运行/上下文、当前表/无内部 JSONL、普通与复杂任务、工具/HITL/控制/UNKNOWN、历史/Fork/Side/删除/发送就绪、即时预览和真实 JSON 消费、三引擎与 Echo 身份。开发中允许必要 typing、lint 和定向正确性验证，不把 Source PASS/helper/Mock 接通冒作全部功能完成。已落摘要复用保留 WIP 与原失败，只核正确性；暂缓新增性能优化、缓存/预计算/批次/事务改造和反复压力运行。

所有必要代码与生产消费接线闭合后，固定明确源码、feature/profile 与程序来源，统一执行完整功能矩阵。一致 backup_to、外部资源清单、原源路径不可用的独立进程恢复和坏备份拒绝属于本阶段。数据/来源/外键/错误终态/生命周期失败返回功能修复，不只标性能未达。各原完整命令与选择器 scope 如实记录，局部不替完整。原混合 5000 用例中的完整性、仅一次、任务/投递及 UNKNOWN 仍是功能合同；原计时阈值与含混合用例的完整出口留第三阶段，不新增 ignore/skip、删改或放宽原用例。独立正确性通过不冒原混合通过。

功能验收通过的稳定源码才进入独立安静性能窗口，原 5.29MB、1k/10k/100k、合法分页、冷进程/窗口/保存/并发/空间、轻量接纳/首可见输出/批写/关键 checkpoint/终态/发送成本和 5000 条 HTTP 原 15/10/20 秒预算全部保持。准备、业务测量与完整成本分列。性能改源后先复验受影响功能，再重测；旧源码结果只保原切点。

中文文档和状态按实际阶段更新，未完成最终验收不标 completed。最终锁/consumer 精确风险采用仍独立；全部可独立推进的授权工作完成后才提交具体人类裁决。人工 GUI、live Provider、手机、SDK/Host、main CI 及 Git 交付分别列未取得资格，不扩大权限。当前逐源清单和单 writer 记录保存在主目录 .echo-semantic/local/sqlite-goal-20261113-r01/finalization-r01/function-closure-r83/。

### 2026-11-16 工作安排与Agent执行解耦

数据库工具在轻量调用和显式编排中复用原工具/资源合同；普通子调用不依赖正式 PlanTask，角色复用不改变 sandbox 归属或清理权限。 原 artifact_id、Outcome、交付引用及 ready 保持；本次仅文档与计划修订，不签新增业务代码、功能、性能或依赖资格。

### 2026-11-16 无图执行归属

Outcome 与原身份保持；数据库工具沿原主/子调用owner，不再以PlanTask/claim分配sandbox。保原连接隔离、权限、只读、事务和全部三引擎验收。已有源码/失败按原切点，本次只修订文档。
