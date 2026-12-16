---
schema_version: 4
slug: 2026-11-12T1749-SQLite会话存储与输出去重/plan_01
outcome:
  summary: Framework 提供可复用的同库 SQLite 会话与恢复、输出去重和 journal 能力，保持原公开恢复与幂等合同。
  acceptance:
    - 同库协调器实际原子提交内容、窗口 CAS、transcript 和原操作回执；调用方丢失回执后可精确
      lookup，不重跑工具。File/InMemory 及不同后端组合的合理公开语义保持。
    - raw/approved 以有序引用复用同一内容，checkpoint 主路径不保存嵌套完整 messages_json；已知 canonical
      native envelope 无隐藏的完整双数组副本，逐字段与当前逻辑消息摘要 round-trip 一致；等价 JSON
      格式不维护不同字节身份。
    - 新增 SQLite journal/checkpoint 后端满足原
      JournalIdentity、batch、sequence、lookup、有限 replay 与结果未知合同；目标
      DDL、外键、幂等、序号边界与错误切点有真实验证。
    - driver-unification 的修复解析及 agent-database-tools 的实际产品能力均已验收；Framework
      在本结果最终源码上重新满足适用依赖、公开消费者和示例门禁，不能仅继承上游旧 source/lock 资格。
out_of_scope:
  - 本次文档生成不授权业务实现、依赖风险接受、真实用户数据写入或 GUI 操作。
  - 本结果不切换 Echo 默认 store、不迁移用户数据、不修改 SDK pin/protocol，不删除合理公开 File/InMemory 后端。
  - 不删原始 chunk 事实、不改压缩策略、不另建执行状态机或第二持久化协调器。
  - 继续交付前须有 driver-unification 和 agent-database-tools
    的实际结果；历史部分基础代码不代表这两个前置结果已完成。
  - 不承担旧 API/字段/序列化字节或数据格式的后向兼容，不实现现有用户数据迁移；保留合理功能并同步当前消费者。
design_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/design.md
design_sections:
  - ref: design.md § 分层与已有能力复用
    digest: sha256:6ad68ef57f09de6b91953fae5491e250d4a9f9f3d3bd78de7185b7fd032941e0
  - ref: design.md § 数据库作用域与并发
    digest: sha256:12c1337de5b32ecac35b5fda5ddb32fee8c480aa719f9249ac0fe62bd57f3dd4
  - ref: design.md § 输出去重与协议保真
    digest: sha256:98b701a668bce973fd330677c1cbc60fadbc1e225c15b7873b01cdcbb417df09
  - ref: design.md § checkpoint 保存与恢复
    digest: sha256:ed5661f544682820406ed4174e8b8e11920c541e37a38a06fa0b54fe9199e41a
  - ref: design.md § journal 与派生投影
    digest: sha256:432671a8033a0fad57e1096b018214f84db24e258ff1f5f99876a7a635e56224
  - ref: design.md § 验收标准与证据口径
    digest: sha256:87471cedcf768adc319bd0b0f199ddd7c6fe81d489c84eee2c322ec392be2872
  - ref: design.md § 公开契约、依赖与正式文档
    digest: sha256:02db96a79834fbcbfb411e52a3044d11a3c5c1097fdd64d2e7c8d77e36f77323
  - ref: chapters/01-数据库表设计.md § 编码、身份与建库约定
    digest: sha256:9ca8654358ce0674eb4281a58d77d574817d92e260d43233e8f8485d3bac854e
  - ref: chapters/01-数据库表设计.md § 数据库身份与内容表
    digest: sha256:a6098e5fd3587c9af01156630fc767e8ad6404e52e859f014762bd38b351b5fb
  - ref: chapters/01-数据库表设计.md § 模型输出、消息版本与展示引用
    digest: sha256:808a8ecaf5a0c0d150586056efe648fb948a53116b8cea5e9b6c1da0c053d514
  - ref: chapters/01-数据库表设计.md § 会话与 canonical transcript 表
    digest: sha256:f3468f1f9df91d20524c51e161f741c89b5b266e753884fb2d88dde53fe03564
  - ref: chapters/01-数据库表设计.md § runtime authority、checkpoint 与窗口引用
    digest: sha256:6bc629b037eddaaf4b4067dfcd5820b9dc88939a7d6ea9c225b309466993b1c2
  - ref: chapters/01-数据库表设计.md § journal、批次、投影与保留
    digest: sha256:248e1a82841fb21fa638283550846c62fe9f410a1a2a574b2455b34e3a7cfeef
  - ref: design.md § 驱动统一与依赖验收
    digest: sha256:8bb0e0b34ef424e435513a79ea32c40488e06cb136f5feb4467f40e081cefdbf
  - ref: design.md § Agent 数据库开发与操作
    digest: sha256:83f2cd8126f6844faaf9189b91c320be5c56a3c167e9ef11a0e523e52198e6ab
delivery_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/plans/delivery-map.md#sqlite-foundation
todos:
  - id: shared-owner-and-dependencies
    summary: 在原 SQLite 实现上形成可组合事务和受原 deadline 约束的共同数据库 owner。
    files:
      - echo-agent/echo-state/src/memory/sqlite_conversation.rs
      - echo-agent/src/state/sqlite.rs
      - echo-agent/echo-state/src/
      - echo-agent/Cargo.toml
      - echo-agent/echo-state/Cargo.toml
      - echo-agent/Cargo.lock
    acceptance:
      - 先复核本设计源码摘要与最终相关差异，确认文件单写权；已有 SQLite store 共享显式事务上下文，规范根、连接、写锁等待与
        blocking 操作均受原 deadline/取消 owner 控制。
      - 复核前置驱动结果：sqlx-sqlite 已退出最终 workspace/dev/example 解析图，SQLite
        原生绑定唯一且为已修复版本，三种数据库能力与 Agent 工具验收未退化；本结果最终 source/lock 继续通过原严格 gate，不新增
        ignore 或沿用旧风险票。
      - 目标建库使用 WAL/FULL/外键；不因现有 conversation adapter 的 NORMAL
        设置而降低设计耐久等级。相同路径但独立连接的负控不能误启用联合事务能力。
  - id: lossless-content-and-views
    summary: 规范化消息、来源和块内容，以有序引用重建 raw/approved 与 canonical envelope。
    files:
      - echo-agent/echo-core/src/llm/types.rs
      - echo-agent/echo-core/src/agent/mod.rs
      - echo-agent/echo-core/src/memory/conversation.rs
      - echo-agent/echo-state/src/memory/sqlite_conversation.rs
      - echo-agent/echo-state/src/
    acceptance:
      - 实现数据库身份、content/source/delta/message_version/reference 目标表及 presence
        约束；同一消息两个视图共享 delta 内容，None、显式空集、子集和变换输出均可无损重建。
      - 原字段的缺省/null/false/true、native 来源、签名和 opaque
        数据、块顺序逐值保持；不把只按摘要或文字相同去重当作来源身份相同。
      - 对真实格式脱敏样本验证已知 StoredMessage native envelope 的无损拆分，原规范化摘要一致；不得把完整双数组藏回
        attachments_json/tool_result_json/opaque 大字段。
      - 摘要按规范化逻辑 JSON 计算，重排键/空白/等价转义不改变操作身份；字符串/二进制 opaque 值与大整数不改写，不保留旧字节配方。
  - id: atomic-save-and-typed-hydration
    summary: 让原持久化协调器通过同库事务保存，并从规范化当前窗口直接恢复。
    files:
      - echo-agent/src/state/mod.rs
      - echo-agent/src/state/sqlite.rs
      - echo-agent/src/agent/snapshot.rs
      - echo-agent/echo-core/src/memory/conversation.rs
      - echo-agent/echo-state/src/memory/sqlite_conversation.rs
    acceptance:
      - 正常 SQLite 保存一次事务包含窗口、CAS、transcript、cursor 与回执/ACK proof；并发旧 revision、退休
        epoch、异摘要同 operation 均拒绝覆盖。
      - AgentCheckpoint 直接持有类型化 payload，SQLite/File 使用同一 validator；正常保存和 hydrate
        均不构造 messages_json，不维持旧 String DTO 或重复 validator。
      - 提交前后崩溃、取消、锁超时、响应丢失和提交结果未知均有精确 lookup 验证；当前 pending
        与非同库组合由原协调器继续处理，不重复执行外部效果。
  - id: sqlite-journal-contract
    summary: 实现可复用 SQLite journal/checkpoint，替代文件物理提交而保持原事件合同。
    files:
      - echo-agent/echo-state/src/journal/mod.rs
      - echo-agent/echo-state/src/journal/
      - echo-agent/src/state/mod.rs
    acceptance:
      - batch 内容、连续序号分配、原摘要回执和 stream head 在同一事务提交；相同身份重试返回原范围，异摘要冲突，未知结果经只读
        lookup 结算。
      - u64 的无损有序编码、有限 replay、checkpoint generation、retained floor 与 pin
        有边界测试；不能通过 signed/f64 转换损坏序号。
      - 投影 savepoint 失败时仅在外层事实确实提交后返回原 degraded；外层提交失败保留未提交/UNKNOWN，非法 reducer
        输入不被接纳为正常事实。
  - id: framework-contract-validation
    summary: 以真实生产入口完成通用存储资格和公开文档收敛。
    files:
      - echo-agent/docs/
      - echo-agent/echo-agent-learning/examples/
      - echo-agent/src/state/
      - echo-agent/echo-state/src/
    acceptance:
      - 依据最终受影响代码和 Framework AGENTS
        执行所需格式、focused、feature/workspace、文档与示例门禁，保留真实命令、源码、原始失败及自然退出；不把 DDL
        内存校验当作 adapter 已通过。
      - 补充通用 Store/Journal/Checkpoint 的正式 ADR 与说明，标明 File 与 SQLite
        的共同语义及事务能力边界；合理外部消费者合同未被静默删除。
      - 提供供后续应用接入核对的精确源码和接口清单；SDK/Host/三语言、真实 App/Provider 与 main CI 未取得的资格保持未验证。
artifact_id: plan:d18a42a1-5e38-4432-acff-25119540e527
lifecycle: abandoned
---
## Notes

2026-11-14 架构修订：本 Outcome 已 abandoned，不再作为执行来源。原 Outcome 强制交付通用 SQLite journal 作为应用前置；新目标是业务 trait 与可注入后端。后继见 [plan_07_框架业务存储契约与SQLite基础.md](plan_07_框架业务存储契约与SQLite基础.md)。本次状态表示取消旧交付定义，不表示已实现/测试失败；下方原记录、失败与验证资格完整保留，不继承为新设计验收。

本次修订依据最新数据库能力讨论，新增的驱动统一与 Agent 数据库开发工具须实际验收后，才能继续交付本结果。本计划 artifact_id、outcome、文件名与原交付引用保持；依赖修复仍是本结果完成的必要条件。

以下为此前执行会话追加的切点记录；本轮只更新文档，没有复跑其中命令或将它们扩展为新依赖/完整存储资格。

### 实施进展（2026-11-12，原执行切点）

已完成 `shared-owner-and-dependencies` 与 `lossless-content-and-views` 的第一部分，代码位于
`echo-agent/echo-state/src/sqlite/`（feature `sqlite`）：

- `db.rs`：`SqliteDatabase` 每根一个连接/写 owner，WAL + `synchronous=FULL` +
  `foreign_keys=ON`，deadline 只约束准入前等待，`BEGIN IMMEDIATE` 显式事务。
- `schema.rs`：27 张框架表与 `database_metadata` 身份绑定；旧布局显式拒绝而非静默复用。
- `content.rs`：`content_blob` 去重（校验完整字节、碰撞报错）、`output_delta` 与
  raw/approved 有序引用共享、`message_version` 摘要回读校验、presence 三态区分、
  u64 大端序号编解码。

验证：`cargo check -p echo_state --features sqlite` 通过；`cargo clippy -p echo_state
--features sqlite --lib -- -D warnings -D clippy::unwrap_used -D clippy::expect_used
-D clippy::panic -D clippy::unreachable` 通过；`cargo test -p echo_state --features sqlite
--lib` 437 通过 / 0 失败（新增 14 项，既有 423 项零回归）。

**依赖验收项未满足，本轮不勾销。** 隔离探针证实 `sqlx 0.9.0` 的 `any` feature 会拉起
`sqlx-sqlite`，后者要求 `libsqlite3-sys >=0.30.1, <0.38.0`，与修复版 `>=0.39.0` 互斥，且
`libsqlite3-sys` 带 `links="sqlite3"` 全图唯一。因此 rusqlite 仍为 0.32.1，
`RUSTSEC-2026-0459` 未解除，未新增 ignore、未弱化 fresh/yanked 检查。解除方案见
`echo-agent/docs/adr/0111-shared-sqlite-persistence-foundation.md`，需单独裁决。

尚未开始：既有 store 接入共享 owner 与事务、`EventJournal` 的 SQLite 后端、checkpoint
类型化 hydrate、历史分页、应用全链路接入与旧数据采用。

后继裁决说明：原记录的“需单独裁决”是当时切点，本次方向已确定为 SQLite 使用 rusqlite、MySQL/Pg 使用 SQLx 具体驱动。原探针“拉起”描述锁文件解析结果，不表示 dep?/feature 语法本身启用依赖；旧测试通过与依赖阻断继续保持原义。

### 2026-11-13 进入后继存储前的源码复核

只读复核纠正旧部分实施记录的覆盖范围：SqliteDatabase目前每次open新建连接/Arc，只有clone共享，尚无规范路径owner复用；std Mutex排队和运行中SQL不受现有deadline实控。User类型仍建27表、旧runtime-only/混合schema识别及format_version验证不完整，前缀尚未进入生产SQL。后续本结果必须补齐这些目标，不能把旧437项lib通过当作这些行为已实现。

canonical双数组的主要隐藏副本在MessageProjectionMeta→attachments_json，tool_result_json主要是工具身份；内容引用须复用原restore/normalized digest codec，不能只拆tool_result_json。原协调器仍按prepare→apply→ACK，多store共享路径不等于同一事务；reducer也仍先提交journal再保存checkpoint，不得在非重入共享mutex外层硬套事务。原public File/InMemory/SQLite菜单和应用i64 wire边界保持。

### 2026-11-13 schema 与共享基础的后继部分实施

前置数据库工具已按用户允许的原生简单语义通过Framework切片独立review，App正常factory消费者和原预算实际2P无warning，尚非整个Goal或CLI正式风险采用。继续本结果的schema/owner部分：27张Framework目标表及相关content SQL已统一echo_agent_前缀，User通过同一DDL定义只选择9张共享表；新格式建库单事务，旧runtime-only/非空未知库拒绝、format_version及scope在调WAL/头部前校验。旧库字节变化先取得真实RED，后继保持字节一致GREEN；旧原件不被自动采用。

规范路径的open已复用同一live Arc owner，检查scope/代际和物理文件身份；原mutex等待与运行中SQLite deadline漏洞先3项实际RED，再以原bounded keyed owner、限时锁等待和progress hook修复，提交后不重标为超时。最后echo_state sqlite lib444P、all-target Clippy0，source及真实日志在主根证据storage-partial-source-r01.json、storage-state-lib-r03.log、storage-clippy-r02.log；本批准确target在确认无reader并保存证据后cargo clean0。

这些仍是部分实施，lifecycle保持ready：async队列准入/前序key等待的可观察deadline还需在原owner设施闭合；原Conversation/Runtime store联合事务、typed checkpoint hydrate、journal/checkpoint以及公开旧SQLite store接入尚未完成，不能把444P当作它们的资格。其后的Echo主路径、分页、离线采用、性能和最终同源门禁继续按原Goal推进。

### 2026-11-13 canonical、排队与 Runtime 后继部分实施

原 blocking owner 增加有界准入/前序 key/执行槽 deadline，保留开始后的真实结果和取消后的执行归属；先取得真实2F后11P，Core lib496P。Conversation adapter 已共享 owner/事务，canonical native envelope 去除隐藏双数组，保存显式目标绑定，幂等 lookup 返回原 receipt，索引分页不解码未请求旧页；receipt revision、损坏旧页和目标归属均有原始RED/GREEN。独立审查在该切片返回1项Important：原codec可接受的metadata.content字符串不能回读；该样本随后取得实际RED，修正后State sqlite完整lib449P/0F，原编译失败和行为失败分别保留，不把它们冒作早期成功。

SqliteRuntimeStateStore已开始从显式SqliteDatabase共享owner，借用同一事务执行原CAS/ACK/退休单元；checkpoint改存message_version有序窗口引用，公共导出仍重建逻辑AgentCheckpoint。新共享格式先实际RED（旧Runtime布局被拒绝），后继SQLite Runtime定向20P/0F，覆盖原managed/pending/retirement/deadline合同与同库内容复用。JSON格式与摘要边界、语义增量复审和后继最终门禁仍在进行，不据20P签完整Runtime或本Outcome资格。

源码与原始命令位于主根证据目录sqlite-goal-20261113-r01，当前批次run-foundation-r02.json；本Plan身份、Outcome、依赖顺序和ready状态保持。协调器联合提交、正常路径typed hydrate、SQLite journal/checkpoint、合理旧SQLite菜单收敛仍须在本Outcome完成；应用接入、离线采用、性能与最终同源资格继续沿既有后续Plan推进，不缩小Goal。

2026-11-13 最新 Goal 修订：只处理新格式完整功能，不考虑后向兼容，不迁移既有用户数据。此前实施记录与失败保留历史切点；旧字节格式/迁移验收不再是本计划要求，当前最终资格须以更新后的设计和源码重新取得。


### 2026-11-13 当前新格式部分实施（联合保存前）

后继用户已取消后向兼容和既有用户数据迁移，旧采用计划已 abandoned；本节替代前文当前时态中的字节配方/离线采用要求，原失败与验收仍保留历史切点。Framework schema 为 format2，26张工作区基础表/8张User共享表，应用目标另加3表。canonical 元数据以逻辑 JSON 子树/不可变内容引用共享 native 输出，不再保存空白、token 或转义游程配方。Core 的有效 JSON 字段、操作摘要和 StoredMessage 相等性按规范化逻辑值比较，整数保持无损，opaque 文本原值保留。

AgentCheckpoint 直接持有版本4类型化 payload，SQLite 依有序 message_version 引用组装相同类型；不再保存嵌套 messages_json。真实 typed checkpoint RED2F→定向2P、SQLite Runtime当前25P/0F，退役重建使用原 ManagedConversationDelete::prepare，不复用不相干的runtime版本号。曾发生的23P/2F和两轮常量路径编译失败均保留，不能改写为当时通过。Core 先前501P之后还存在后继相等性/接口修改，须重新取得最终同源检查。

ConversationStore新增强快照/有界页/正文分片API，SQLite使用canonical_ordinal唯一索引、短读快照和替换generation，无全量切片兜底。大整数与UTF8分片的初步2项回归实际通过；这不代替完整场景、查询计划、App/GUI或性能验收。后端IPC、journal和前端由各自独占writer交付，Main只维护共享store/schema/owner及总体集成。当前后端IPC首轮真实Cargo窗口进行中，Main源码以ipc-integration-freeze-r03.json冻结。

仍未闭合：协调器同库联合保存、journal独审问题修复、App默认接线及native publication有界展示桥接、当前全量门禁/独审和后续新数据根/性能验收。Plan继续ready，不据部分测试标记完成。原始证据位于主根.echo-semantic/local/sqlite-goal-20261113-r01/。


### 2026-11-13 联合保存与语义复核切点

原coordinator已调用同owner可选能力；原CAS/apply/ACK在一个事务中执行，正常提交、幂等、ACK故障全回滚、stale CAS、epoch fencing、不同owner、过期请求及原协调器的延迟FK见证均有实际验证。最终ACKproof绑定完整原CAS请求规范化摘要，保留普通ACK重放语义；未新建ledger/执行状态机。原2F与追加4F1P的真实反例均保留，当前13项联合回归通过。Root lib1068P/2原ignored、State484P、Clippy/safety0；两轮独立语义复审闭合对应Important，结论仅为已实现切片。

新增统一echo_agent::sqlite入口、workspace_id getter和App3表bootstrap接缝，供TaskRuntime writer注入同一owner；Framework精确锁保持，CLI当前新候选819包/d05ef374…未作风险采用。TaskRuntime代码写权已独占留给用户指定会话，Main不并写其目录。

本Plan仍ready：进程崩溃/UNKNOWN/取消等运行证据、journal已提缺陷与派生写回调、完整feature/workspace/文档示例/依赖门禁仍未完成。后续应用默认装配、native有界展示桥接、新数据根和性能继续按原Goal，不把局部通过改作完整Outcome完成。