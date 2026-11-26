---
schema_version: 4
slug: 2026-11-12T1749-SQLite会话存储与输出去重/plan_04
outcome:
  summary: Framework 统一采用已修复的 rusqlite SQLite 绑定，数据库工具改用具体驱动且保留三种数据库查询能力，消除 SQLx
    SQLite 依赖冲突。
  acceptance:
    - 最终解析图不含 sqlx-sqlite，sqlite3 links 对应唯一已修复的 libsqlite3-sys；Framework
      数据库工具和内部 store 使用兼容 rusqlite，编译图与锁文件图分别记录。
    - sql_query、list_tables、describe_table
      的原参数、类型、分页和只读行为保留；SQLite/MySQL/PostgreSQL 各自实际驱动查询验证闭合，不移除公开数据库能力。
    - Framework/CLI 各自按实际 source/lock 取得适用严格门禁，不新增 ignore、不降低 fresh/yanked 或继承旧
      consumer 授权；原风险身份保持原合同，SQLite 新依赖未授权风险继续阻断。
out_of_scope:
  - 当前已授权本计划实现与自动化验收；不包含现有用户数据库操作、自动 GUI、SDK pin 更新或未授权的 Git 交付。
  - 本结果保持原查询工具合同；新增写入和 sandbox 的完整开发能力由 agent-database-tools 独立交付，不夹带宣称完成。
  - 不等待上游发布作为本轮实现方案，不长期维护 SQLx 私有补丁，不重命名 links、伪造版本或删除 SQLite 能力。
  - 不承担旧 API/字段/序列化字节或数据格式的后向兼容，不实现现有用户数据迁移；保留合理功能并同步当前消费者。
design_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/design.md
design_sections:
  - ref: design.md § 设计结论与授权边界
    digest: sha256:e8172cd9d27e7c69edc6ce453ccc309c32e9c4b9664b28e78f76ef8452a6590d
  - ref: design.md § 公开契约、依赖与正式文档
    digest: sha256:68c8a9f05867befe15cdd1e04d71a5bda1bbdbd76b5755e4566c5f18ca0fdc3e
  - ref: design.md § 数据库工具与后继实施记录
    digest: sha256:1e570bd00c111cdb881d03ad960a33fcc9813130ac31de8156b9ffe599195776
  - ref: design.md § 驱动统一与依赖验收
    digest: sha256:c9f3f1f96464e7d98cf4a6e15343c4bd9afa2ba5fb2da163f5be518d861b9c36
  - ref: design.md § 分层与已有能力复用
    digest: sha256:0574fac6e3b7ae411a082379b31118dfac3ec80800cdf4ad2b2491622049b786
  - ref: chapters/02-Agent数据库开发与操作.md § 驱动适配与只读行为
    digest: sha256:eb10d172d1268d2a75b6fbf0eb4646b7d5dbf99a3dc8d166fdab02efc3acfe48
delivery_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/plans/delivery-map.md#driver-unification
todos:
  - id: exact-driver-graph
    summary: 形成无 sqlx-sqlite 的修复依赖图，统一 SQLite 原生绑定并保留其它驱动能力。
    files:
      - echo-agent/Cargo.toml
      - echo-agent/Cargo.lock
      - echo-agent/echo-state/Cargo.toml
      - echo-agent/echo-tools/Cargo.toml
      - echo-agent-cli/Cargo.toml
      - echo-agent-cli/echo-agent-app-core/Cargo.toml
      - echo-agent-cli/Cargo.lock
    acceptance:
      - 从实际解析和 features 库存开始，SQLx default-features=false，移除 sqlite/any/default
        macros/migrate/json，检查 workspace/dev/example 的重新引入；保留原目标驱动所需类型和 TLS，不能借去
        feature 缩减能力。
      - 以修复版 rusqlite/libsqlite3-sys 候选验证锁定解析、links 唯一、工具链和受影响 features；不因当前
        target 未编译 sqlite 就认为冲突解除。
      - 必要时使用 SQLx 具体 crate 的最小入口，避免另建 ORM；保留候选与正式采用差异、旧锁及原扫描失败。
  - id: concrete-driver-query-adapter
    summary: 将原 AnyPool 查询改为 rusqlite 与 SQLx 具体驱动，复用原分页与结果。
    files:
      - echo-agent/echo-tools/src/database.rs
      - echo-agent/echo-tools/src/registry.rs
      - echo-agent/echo-state/src/memory/sqlite_conversation.rs
      - echo-agent/src/state/sqlite.rs
      - echo-agent/echo-state/src/sqlite/
    acceptance:
      - 连接、查询、list/describe、列解码通过内部具体后端分支进入
        DbRows/PageInfo；工具名、原参数、分页与产物行为保持，不复制业务逻辑。
      - SQLite blocking 操作沿原 owner/deadline/取消设施，外部目标与内部状态库连接隔离；既有 store
        和已实施的共享基础适配新 rusqlite API。
      - 保留原 SQLite PRAGMA/动态类型/NULL/非有限数字/大结果断言，MySQL/Pg 保留原类型和只读事务；不以默认 null
        或字符串兜底隐藏解码失败。
  - id: driver-consumer-evidence
    summary: 以三种真实测试目标和最终依赖切点取得驱动交付资格。
    files:
      - echo-agent/echo-tools/src/database.rs
      - echo-agent/echo-agent-learning/examples/
      - echo-agent/docs/
      - echo-agent-cli/docs/zh/
    acceptance:
      - SQLite 查询夹具改用 rusqlite，MySQL/Pg 在各自隔离测试环境或明确测试连接验证；缺环境如实未验证，不以 SQLite 代签。
      - 保留实际命令、原始失败和自然退出，完成适用各仓审计/feature/公开示例门禁；受影响 SDK/Host 合同独立核对，不自动更新固定 pin。
      - 正式说明记录驱动分工和已修复解析，旧 plan_01/ADR 的历史阻断不改记为当时已通过；交付原3个工具真实能力对照。
artifact_id: plan:d521d2b7-773e-4cdf-a167-8c9f5531f3ec
lifecycle: ready
---
## Notes

2026-11-22仅刷新已批准runtime兼容入口修订的Design绑定；原驱动Outcome/Todo/风险范围保持，无新权限或runtime实现任务，旧source/lock资格不续签。

2026-11-21仅刷新当前Design章节绑定；驱动Outcome/工具语义/原Todo和风险范围保持，不新增权限实现任务或续签source/lock资格。

2026-11-17当前修订：原高层Outcome、artifact_id、交付引用、依赖和ready保持；“目标验收”按主Agent基于真实结果判断，“故障恢复”按中断后新Run接续，“一致备份”按包内应用数据解释。本轮只改文档/机读验收与设计绑定，不签实现或任何运行资格。严格证明/精确续跑/外部项目完整恢复已由用户确认退出；旧失败仍保。

### 历史Notes（仅原切点，非本次新增保证）

虽然编号为 04，按 delivery-map 它首先交付。它解除依赖阻断并保持三种数据库查询能力，然后由 plan_05 增加开发与操作能力。原 plan_01 部分基础代码和未完成依赖验收保留，不因拆分被勾销。

### 2026-11-13 Goal 执行切点

用户已直接要求创建 Goal 完成该设计和全部计划；此为本次实施授权，初版文件中“本次只修订文档”描述保留其原阶段含义，不作为拒绝当前实现的理由。提交/推送/合并/发布、真实用户数据采用、GUI人工验收和精确风险接受仍独立。

本阶段已实现具体驱动适配和依赖修复候选：SQLite统一rusqlite0.42.0/libsqlite3-sys0.40.0，SQLx关闭默认及SQLite/Any路径，保留三种数据库；保留原3个只读工具和分页/产物合同，修复lookahead解码、原SQLite URL选项兼容及blocking owner资源租约保留，并完成原runtime epoch的checked整数API适配。新增可执行公开database_readonly示例。数据库写入/sandbox仍未开始，不冒作plan_05完成。

最终本地候选锁为15f262c3cf6b751300df08afdc01ac6762aea76c158c38ef41915be46ce4b11c（677包）。rustix已精确修复1.1.6；相对本任务pre-rustix候选仅其version/checksum变化，其余676包及全部边保持。早先8089候选出现的6条Windows边重选已恢复，原件保留，不沿用“原8089无边变化”的错误描述。

直接验证：当前锁数据库11P/2显式live ignored，MySQL5.7和PostgreSQL17.12隔离实际驱动各1P/server0，Framework runtime SQLite19P、echo_state sqlite437P，fmt与定向Clippy/公开示例运行0。两项独立审查阻断已先取得RED并修复，最终最小锁/代码复审pass；这些不代表完整跨平台/GUI/main CI已取得。

严格依赖：原4ignore下actual/canonical双默认fresh（deny warnings）各0、0漏洞0额外warning，原JSON各454B/SHA60f23fadf166d7ae449b82af21f134e32a5f7e1b075bb3b8187e0118d934f0a6。原cargo-deny四类scanner0；原正式baseline仍旧锁，gate1，候选原strict parser匹配49组108身份，唯一hashlink0.9.1→0.12.2，其余107身份保持。候选authorization明确CANDIDATE_UNAPPROVED，正式policy/baseline/ignore未改；采用需用户本次精确裁决，之后实际运行原控制和正式比较。源/缓存/网络失败、rustix额外告警和各真实RED全部保留。

证据根：主根.echo-semantic/local/sqlite-goal-20261113-r01/；原步骤run.json，最终步骤run-final-driver.json，精确采用提案framework-exact-adoption-proposal.md。临时CONNECT只改子进程转发、官方DNS/TLS/fetch/yanked保持，已停止且reader0。官网clean-source门禁不绕过：源说明已修改，网站候选在website-candidate，正式站点本次手工改动已回退到原预像，原先其它站点修改保留，正式同步待源码提交。

当前lifecycle保持ready，Goal未完成；下一步先等待并处理该Framework精确采用裁决，禁止绕过前置门禁启动plan_05。全工程最终合并门禁及其它仓风险/发布资格按最终冻结切点取得，不把本定向证据改称完整交付。

同一候选补充验证：仓库规定的15组独立feature逐项cargo check均自然0，workspace全目标/全feature组合check及两项workspace Clippy（全目标-D warnings、lib/bins禁用panic类API）均自然0。18项的完整日志、退出回执与哈希汇总位于证据根feature-workspace-verification-summary.json；候选12个输入和正式旧baseline均无漂移。本次补齐构建证据不等于正式基线采用、完整workspace测试或后续计划验收；原精确裁决问题继续有效，不重复请求。

### 2026-11-13 精确采用及后继入口

用户已直接批准“同意，仅本次 Framework 精确绑定（推荐）”。原问答authorization.json的SHA256为1b86a0f0462dd84afca6fc3d90cb849141aefda4b6c6239a7d7d0ceb27492fc2。核对候选12个输入无漂移后，只采用本次锁15f262c3及hashlink0.9.1→0.12.2，正式baseline SHA256为abe6a706091d4d4f69881da908659938bbe75157e9cac48a9309a90b41bd9a5c。采用后原14控制0，原strict parser对完整原官方raw/receipt正式比较0，ACCEPTED_BY_HUMAN、49组108身份。正式执行为证据根formal-adoption-r01/execution.json（SHA256 fa8a275c45b3ea3bae0671e9f120a1579e8801d24d000527a9e583246397f915）；未重跑scanner，旧gate1、候选和网络失败保留原义。主根/Framework规则已同步本次精确裁决。

前置驱动与本次Framework依赖资格已有实际证据，后继按原Goal授权进入plan_05；未来CLI source/lock及其门禁独立，不继承本次授权。全工程最终门禁和正式提交仍在整体Goal后续收口，lifecycle保持ready，不提前签完整交付。

2026-11-13 最新 Goal 修订：只处理新格式完整功能，不考虑后向兼容，不迁移既有用户数据。此前实施记录与失败保留历史切点；旧字节格式/迁移验收不再是本计划要求，当前最终资格须以更新后的设计和源码重新取得。

### 2026-11-14 后继业务表路线

本 Outcome 与 artifact_id 保持。后继存储目标改由 plan_07 的业务 trait/SQLite 基础和 plan_08 的 Echo 全业务表接入承接；不再依赖通用 SQLite journal 的完成。旧顺序描述仅代表原切点，精确依赖风险与工具实际验收仍按最终来源独立取得。

### 2026-11-14 实施核对（未变更 lifecycle）

- 依赖解析图：framework `Cargo.lock` 无 `sqlx-sqlite`；`echo-tools/Cargo.toml` 的 sqlx 为
  `default-features=false` + `runtime-tokio/mysql/postgres`；rusqlite 0.42 / libsqlite3-sys 0.40，
  sqlite3 links 单份。精确锁与正式风险 gate 沿用 AGENTS 已采用切点，本次未重跑。
- 数据库工具：`echo-tools/src/database/{drivers,execute,parameters,sandbox}.rs` 提供
  `sql_query`（只读）/`sql_execute`/`database_sandbox`/`list_tables`/`describe_table`；
  应用 `infra/tests.rs` 真实调用 `database_sandbox create` + `sql_execute` 造数查询；
  `echo-tools/tests/database_development.rs` 与 `echo-agent-learning/examples/database_*.rs` 存在。
- 本计划仍未取得：最终 Framework/CLI 精确 consumer/lock 门禁与完整门禁（本次只做源码与 focused 验证）。

### 2026-11-14 最终收尾续接

本计划 Outcome 和生命周期保持不变。当前统一收尾授权见主根 AGENTS；原阶段“只修订文档”和旧独占分工保留其历史含义。最终冻结源码、自动化验收、精确依赖与交付资格仍分别取得，不由本次载体修复或章节重新绑定代签。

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

本次任务/Agent 关系修订不改变驱动 Outcome、依赖风险接受或三引擎范围；仅刷新实际依赖的设计绑定，不能据此采用新锁或 consumer。 原 artifact_id、Outcome、交付引用及 ready 保持；本次仅文档与计划修订，不签新增业务代码、功能、性能或依赖资格。

### 2026-11-16 应用 DAG 退役后的继续范围

本 Outcome/身份保持，只刷新已确认设计绑定。三驱动解析/能力、精确风险和既有失败不受应用退役图影响；旧 Notes 中后继 08 的指向仅保历史，现由 09 接应用结果。文档不续签 source/lock 或运行资格。
