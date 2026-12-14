# 2026-12-04 数据库表设计与历史会话加载现状梳理及简化迭代计划

记录日期：2026-12-04。本文是**只读梳理与建议**，不修改任何 DDL、源码、计划状态或已确认决定；涉及的取舍在末尾"需要确认的决策"中列出。证据来源为当前源码与 `~/.echo/workspaces/Lp-agent/.echo/state.sqlite` 的只读查询（`mode=ro`，未写入）。

## 结论先行

1. 当前工作区 SQLite 库有 **58 张表、108 个索引**，而其中只有 **1 个会话、76 条消息**（2 条用户、29 条助手、45 条工具）。复杂度不来自业务量，来自存储模型本身：全量内容寻址、流式 delta 去重与 raw/approved 双视图、以及大量"证明/回执/世代"簿记表。
2. 2026-11-17 的"个人桌面轻量设计"只简化了执行、完成判断、恢复与备份语义，并明确写了"本次不修改任何 DDL"——表结构没有被动过。用户感受到的冗余正是这一层。
3. 历史加载慢的结构性原因：正文不内联（超过约 6.5 KB 就变成前端再拉一次的引用）、对话模式筛选 SQL 在相关子查询里逐行解析 JSON、首屏之后还有二级 IPC 瀑布、`restore` 整段加载会话并阻塞 loading，以及写侧每回合约一万行簿记与读侧竞争同一个单写者库。
4. 对照 ZCode（工作区内源码已核实）：`session` / `message(data JSON)` / `part(data JSON)` 三层、正文内联、读一页两条 SQL。Claude Code / Codex 按公开资料均为"每会话一个追加写 JSONL 文件"，本次搜索服务超时未重新核实。

## 一、数据库表设计现状

### 1.1 实际规模

| 项目 | 数值 | 来源 |
| --- | --- | --- |
| 表 | 58 | `sqlite_master` 只读统计 |
| 索引 / 触发器 | 108 / 2 | 同上 |
| 会话 / 消息 | 1 / 76 | `echo_agent_conversation`、`echo_agent_message` |
| `echo_agent_content_blob` | 17,965 行，31 MB，平均 1.2 KB | 同上 |
| 其中 < 64 B 的 blob | 1,497 个（合计 9 KB） | 同上 |
| 库文件 / WAL | 54 MB / 8 MB | 文件系统 |

表按归属分组（依据源码 DDL 位置）：

| 分组 | 张数 | 表 |
| --- | --- | --- |
| Framework 核心（`echo-state/src/sqlite/schema.rs`，`FRAMEWORK_TABLE_COUNT = 29`，Echo 用 `SchemaScope::Core` 只建 23 张） | 23 | database_metadata、memory_kv_head、content_blob、content_hash_window、metadata_node、model_output_source、output_delta、message_version、message_tool_call、message_block_ref、conversation、message、conversation_projection、transcript_projection_receipt、transcript_projection_ordinal、managed_import_locator、managed_conversation_delete_receipt、runtime_state_authorities、runtime_state_versions、agent_checkpoints、checkpoint_message_ref、external_asset、message_asset_ref |
| Framework 可选 journal（Echo 不建） | 6 | journal_stream、journal_batch、journal_event、read_projection、read_projection_item、retention_pin |
| 应用聊天（`chat_event_log/chat_event_store.rs`） | 5 | chat_turn、chat_control、chat_publication、chat_usage、chat_change |
| 应用任务（`tasks/task_runtime/business_tables/mod.rs`） | 4 | task_run、task_record、work_todo、task_operation_receipt |
| 应用状态/可见性（`state/sqlite.rs`） | 4 | conversation_visibility、internal_turn_receipt、internal_turn_message、conversation_handoff |
| 应用工具输出（`tool_execution.rs`） | 2 | tool_execution、tool_output_chunk |
| 应用调度 / 路由 / 删除 / 演化 | 2 / 2 / 1 / 2 | schedule、schedule_occurrence；agent_inbox_target、agent_group；conversation_delete_operation；evidence_candidate、review_operation |
| Framework 其它（delivery、trace、evolution audit） | 2 / 2 / 2 | delivery、delivery_attempt；trace_run、trace_event；mutation_operation、change_entry |
| 记忆与 FTS（`memory/sqlite_store.rs`） | 1 + 8 | memory_kv 及 memory_kv_fts 的 8 张影子表 |

DDL 分散在应用层 8 个文件中各自 `CREATE ... IF NOT EXISTS`，没有统一的表目录或依赖图；框架侧另有 `shared`（workspace 与 user 库都建）与 workspace 专属两种 scope。

### 1.2 写放大（同一库，3 个回合）

| 表 | 行数 | 含义 |
| --- | --- | --- |
| `chat_publication` | 15,227 | `turn_id` 全部为 NULL；`source_content_id` 15,227 个 blob 引用 |
| `chat_control` | 9,238 | 其中 `native_anchor_index` 5,160 行、`native_display_witness` 5,111 行，`status='current'`；真正的输入/HITL 控制只有个位数 |
| `chat_change` | 4,779 | `change_kind='agent'` 5,345 个 payload 引用 |
| `output_delta` | 4,121 | 平均每个 `source_id` 127.5 个 delta，每个 delta 一个 blob |
| `message_block_ref` | 8,242 | 每个助手消息版本 raw 171.5 条 + approved 171.5 条 |
| `message_version` | 88 | 助手消息 31 条全部走 native version，没有一条直接使用 `message.content_id` |

也就是说，一条助手回复平均落盘：1 个 version + 1 个 source + 127 个 delta + 343 个 block_ref + 约 1,700 行 publication/control 簿记。历史渲染只需要最终正文、工具调用和工具结果。

### 1.3 复杂度的五个来源

1. **全量内容寻址。** `echo_agent_message` 一行有 7 个 `*_content_id`，`echo_agent_message_version` 有 12 个 content 引用。正文、附件、工具参数、执行状态、坐标全部是 blob 行，读一条消息要做多次解引用；小对象碎片化（1,497 个 blob 不足 64 字节）。
2. **流式输出去重与双视图。** `output_delta`、`message_block_ref`、`model_output_source`、`metadata_node` 服务于"delta 级去重 + raw/approved 两个视图 + 转换链"。这是 Framework 的输出去重合同，但它被 Echo 的每一次回复完整落盘。
3. **簿记被当成业务行。** `chat_control` 把输入队列、HITL 与流式投影的锚点/见证混在一张表；`chat_publication` 每回合数千行。它们是实时流式投影的消费位点，不是聊天业务事实。
4. **证明/回执/世代层。** `conversation_projection`（epoch、retention_floor）、`transcript_projection_receipt/ordinal`、`runtime_state_authorities/versions`、`agent_checkpoints` + `checkpoint_message_ref`、`task_operation_receipt`、`managed_*_receipt`、`content_hash_window` 等，在这个库里多数是 0～2 行，却各自带 CHECK、FK 与索引。
5. **表定义分散、影子表多。** 应用 8 个文件各自建表；FTS 影子表占 8 张。

### 1.4 个人桌面助理真正需要的最小集合（建议）

| 保留 | 说明 |
| --- | --- |
| conversation | 标题、归档、创建/更新时间、父子关系 |
| message（正文、工具调用、工具结果内联） | 超过阈值的大对象才溢出到 content_blob，保留去重 |
| run（轻量） | 状态、目标、所属会话 |
| todo | 会话级 |
| hitl request/response、输入队列 | 当前行 |
| schedule、schedule_occurrence | cron |
| memory_kv（+FTS） | 记忆 |
| attachment/external_asset | 附件引用 |
| usage（可选） | 用量 |

目标：Echo 工作区库 **≤ 15 张表**。Framework 的 SQLite CAS/journal 合同按 `AGENTS.md` "框架 vs 应用"规则单独评估，不因 Echo 简化而删除公开能力；Echo 通过更窄的 `SchemaScope` 不再创建 delta/双视图/回执类表。

## 二、历史会话加载流程现状

### 2.1 链路

前端 `conversationStore.loadConversation` → `conversationApi.get`（IPC `get_conversation`，默认 `dialogue=true`，`limit=50`，后端对话模式封顶 40）→ `conversations_history::read_page` → `SqliteConversationStore::dialogue_history_page`（`history_page_with_selection`）→ `render_dialogue_page` → `project_page`（512 KB 响应预算，超限则减半重读）→ 返回。

首屏之后的调用：

- 对话模式：`primeDialogueBodies` 对最新一条、最后一条用户输入、最终回答各发一次 `read_conversation_history_content`，**按游标循环**拉取，每页在前端做 SHA-256 校验（`verifyHistoryBody`）。
- 完整模式：`primeNativeHistory` 对**每条** `nativeHistory.state === 'unloaded'` 的消息发 `get_conversation_native_display_page`（并发 2，按游标循环），每个片段再发 `historyContent`。
- 非对话模式随后 `restore_conversation`：`load_agent_transcript` **整段**加载会话重建模型上下文，快照校验 3 次；期间 `isLoading` 保持为 true。

### 2.2 慢点清单（按证据强度排序）

| # | 位置 | 问题 | 证据 |
| --- | --- | --- | --- |
| 1 | `sqlite_conversation_history.rs` 对话筛选 SQL | 对每条扫描到的 assistant 行，在相关子查询里 `json_valid(CAST(payload AS TEXT))` + `json_extract` 解析执行坐标，再 `EXISTS` 查 block_ref；无法走索引，扫描长度取决于尾部连续的工具消息数 | 源码 L1596–L1618 |
| 2 | 内联预算 | `inline = (byte_budget/limit).clamp(256, 16384)` = 256 KB / 40 ≈ 6.5 KB；超出即成为 `content_refs`，前端再发 IPC 游标循环并校验 SHA-256 | L1644；`conversationStore.ts` L95–L122 |
| 3 | 响应预算重试 | `project_page` 响应超过 512 KB 时以半数消息重读，最坏多次往返 | `conversations_history.rs` L490–L527 |
| 4 | `get_conversation` | 会话行读 2 次、快照校验 2 次、`workspace_control_for_generation` 3 次 | `conversations.rs` L2314–L2408 |
| 5 | 完整模式二级瀑布 | 每条消息 ≥ 1 次 `native_display_page` + 每片段 1 次 `historyContent`，并发 2 | `conversationStore.ts` L136–L146、L1494–L1548 |
| 6 | `restore_conversation` | 整段 `load_agent_transcript` + 3 次快照校验，阻塞 loading | `conversations.rs` L4536–L4614 |
| 7 | 写读竞争 | 单写者 WAL 库上，每回合约 1.5 万行 publication/control 写入与历史读取竞争；WAL 8 MB | 1.2 节 |
| 8 | 可观测性 | 只有 debug 构建下 `ECHO_HISTORY_DIAGNOSTICS` 分阶段打印，没有端到端基线数字 | `conversations.rs` L4520–L4534 |

本次**未做**端上计时，以上是结构性判断；Phase 0 先建立数字。

### 2.3 对照

| 实现 | 存储形态 | 打开会话 | 依据 |
| --- | --- | --- | --- |
| ZCode（工作区 `ZCode/apps/zcode-cli/.../session-store/schema.baseline.sql`） | SQLite：`session` / `message(id, session_id, sequence, data JSON)` / `part(id, message_id, session_id, sequence, data JSON)`，正文内联；其余为 workflow/DAG 与用量表 | `message` 按 `sequence` 取页 + `part` 按 `message_id` 批量取，两条 SQL | 源码已核实 |
| Claude Code | 每会话一个追加写 JSONL（`~/.claude/projects/<cwd>/<session>.jsonl`），一行一条消息/工具记录 | 读取文件重建；列表读索引/头部 | 公开资料，本次未重新核实 |
| Codex CLI | 每会话一个 `rollout-*.jsonl`，首行会话元数据，之后逐条响应项 | `resume` 读文件重建；列表只读首行 | 公开资料，本次未重新核实 |

共同模式：**一次追加一条完整记录、正文内联、列表只读元数据、打开只读一个文件或两条 SQL、没有二级取正文瀑布**。

## 三、简化迭代计划（个人桌面助理定位）

原则：一份数据只存一次；读一页一条 SQL；没有消费者的能力不建表；保留短事务、必要 FK/唯一键与入口去重；不做旧格式兼容或迁移（沿用既有决定）；Framework 公开合同按 `AGENTS.md` 规则独立评估。

| 阶段 | 周期 | 内容 | 验收 |
| --- | --- | --- | --- |
| 0 基线 | 1 天 | 打开/滚动/列表三个动作计时；合成 1k 与 10k 消息会话；把 `ECHO_HISTORY_DIAGNOSTICS` 的分阶段计时扩展到 release 可选开启 | 得到当前数字与阶段占比 |
| 1 快赢（不改表） | 3–5 天 | ① 对话筛选改为可索引列（如 `message.display_kind` 或部分索引），去掉 SQL 内 JSON 解析；② 内联预算改为页面总量优先，首屏正文一次返回；③ `get_conversation` 去掉重复读与重复校验；④ 完整模式 restore 不再阻塞首屏；⑤ 停止逐 delta 写 `native_anchor_index`/`native_display_witness`/`publication`，改为内存投影 + 终态落库 | 1k 消息打开时间较基线下降 ≥ 50%；每回合新增行数下降一个数量级 |
| 2 表收敛（格式 11） | 2–3 周 | `message` 正文/工具调用/工具结果内联，仅大对象溢出到 `content_blob`；Echo 不再创建 `output_delta`、`message_block_ref`、`model_output_source`、`metadata_node`、`content_hash_window`；`chat_control` 只留输入/HITL；删除 `*_receipt`、`transcript_projection_ordinal`；`runtime_state_*` + `agent_checkpoints` + `checkpoint_message_ref` 合并为每会话一行状态 JSON | Echo 工作区库 ≤ 15 张表；FK/唯一键/短事务测试通过 |
| 3 加载链路收敛 | 1–2 周 | `get_conversation` 一次返回完整首屏（正文 + 工具摘要），前端取消首屏二次取正文与逐段 SHA-256（备份时校验一次）；原生元数据严格按需；restore 从最近 checkpoint/最近 N 条构建 | 首屏 IPC 调用数 = 1（对话模式）；滚动 = 1 |
| 4 验收 | 3 天 | 固定合成会话，在安静窗口测打开/滚动/列表；原有性能断言与预算不降低 | 目标值见决策 5 |

执行边界：按 `AGENTS.md` 的写权、单文件单 writer、冻结与门禁规则分批进行；Phase 2 触及 Framework `echo-state` 的 SQLite 格式，需先完成"框架内部是否仍需要 delta/双视图"的消费者核查。

## 需要确认的决策

1. **内容去重范围**：2026-11-17 决定"保留内容去重"。建议改为"仅超过阈值的大对象去重，消息正文内联"。
2. **开启格式 11**：2026-11-17 写明"本次不修改任何 DDL"。建议解除这一条，允许表收敛。
3. **raw/approved 双视图与 delta 去重**：Echo 是否仍需要持久化 raw 块（provider 回放/审计）？若不需要，Echo 停建相关表；Framework 作为可选能力保留。
4. **Framework 跟进范围**：`echo-state` 的 SQLite 格式是否随 Echo 一起简化，还是 Echo 自建精简表、Framework 保留现有格式作为独立选项。
5. **性能目标**：建议以"1k 消息会话打开 ≤ 300 ms、滚动 ≤ 100 ms、列表 ≤ 100 ms"为首版目标，是否接受。

## 2026-12-07 整体方案评审稿

建议以 Echo 格式 11 一次交付新布局及所有消费者。上文保留为 12 月 4 日的调查记录。这里的方案替代上文的分段优化建议，供原 SQLite Goal 决策。当前正式设计、计划状态和应用实现仍以原文件与实际源码为准。

### 一条写入主路径

GUI、IM、cron 和子 Agent 继续经过现有运行时。接纳时固定工作区、数据库、产品代际、会话 epoch、Run、当前模型窗口和授权，由对应的执行 owner 提交输入、Run、工具尝试、HITL 和最终消息。临时流式预览随现有活动运行发送。已接纳消息、已确认的阶段结果、实际工具结果、取消／失败和待处理事项，在各自产生时直接保存。必须一起推进的 transcript 和窗口变更用同一短事务提交，工具尝试的记录与收尾仍在自身真实边界保存。停在外部副作用之后、原结果提交之前的尝试标为结果未知。

典型回合的持久写入规模由稳定消息、有意义的内容块、真实工具尝试和状态变化决定。普通传输切片、重复播报和纯投影游标留在活进程的有界缓冲。发现缺口时，GUI 从同一 owner 读取当前持久事实，仍活跃时再接回预览。重启后展示已保存结果和中断状态。IM 从稳定消息或已持久的交付记录读取待发正文和断点，按原接纳／投递身份去重。确实承担跨进程续读的业务游标随其事实保存。现有 IM reader 会按事件位置和摘要定位正文，因此切换时须用真实发送链路验证新引用、断点和最终状态。[流式写入](../../../../../echo-agent-cli/echo-agent-app-core/src/chat_event_log/chat_event_store.rs#L881) · [渠道续读](../../../../../echo-agent-cli/echo-agent-app-core/src/chat_event_log/channel_reader.rs#L650)

当前 IM 会发送已完成的 `Commentary` 或 `PartialAnswer`，也会在最终回答、取消或失败边界处理仍待播报的可公开内容。目标在这些边界先提交可公开正文及原顺序，再从交付记录发出。观察流掉线但 owner 仍活跃时，从 owner 接回尚未封口的块，并合并已提交的交付项。进程退出后从已提交的公开内容与交付状态接续。原 `Unknown` 转为可公开的明确判定、长正文预算及发送结果未知语义保留。这样可以由真实接纳／公开边界定义保存时机。[IM 公开内容的完成与发送](../../../../../echo-agent-cli/echo-agent-app-core/src/channel_runtime.rs#L8901)

### 数据归属与目标布局

物理格式由 Echo 定义，工作区内由原 SQLite owner 统一开启、校验和提交。目标字段按访问模式决定。用于定位、分页、权限和并发判定的字段保留可索引列及必要外键和唯一键。小而稀疏的模型扩展可用 typed JSON 随消息保存。随业务单独变化的 Run、工具尝试、队列和投递用独立行。

| 存储对象 | 保存内容与索引边界 | 现有路径如何切换 |
| --- | --- | --- |
| 数据库与会话 | 物理 owner 身份、产品代际、会话 ID 与 epoch、父子关系、标题、归档、排序时间、最近可见消息位置。列表按工作区、可见性和更新时间分页。删除栅栏在会话删除后仍可被晚到写验证。 | 用于列表、Root／child、Fork／Side、导入导出、删除和重建。切换这些入口与工作区／全局库打开。 |
| 消息、内容块、资源 | 每条已存消息有稳定 ID、顺序、角色、归属、可见性和真实状态。普通正文、短参数和短结果内联。需要独立分页的原生块和调用 header 按消息与位置查询。超大值或附件按内容身份共享，资源关联随业务行提交。 | 用同一组记录生成对话页、完整历史、模型消息和导出。已存在的调用事实及结果按稳定 ID 关联。运行态工具输出路径与模型收到的工具结果分别保存各自的值。 |
| 当前模型窗口 | 按运行作用域保存实际 typed checkpoint、版本、压缩摘要和有序消息引用。原子推进真正有关联的窗口和消息。用必要的 CAS 防止并发更新覆盖。 | Root、child、手动压缩及后续 Run 通过原 `RuntimeStateStore` 合同装配。已压缩窗口保留摘要与来源。仅追读已提交且确属当前窗口的后续记录。 |
| Run、Todo、工具执行 | Run 表达真实状态与 owner。Todo 在同一会话跨 Run 共享。工具调用和尝试分别可定位，包含真实输出、截断或溢出、失败、取消、仍待物理结算和结果未知。 | producer 直接提交，工具输出与后台观察按当前执行定位。进程重启只枚举旧活跃或有结算义务的记录。 |
| 输入、HITL、渠道与调度 | 对仍在使用的持久输入、审批请求和回复、渠道去重和送达、cron 定义和触发保留业务行，沿现有身份证明和冲突规则处理。 | GUI、IM、cron 及子会话共用同一准入。工具批准和拒绝仍绑定原数据库物理归属与 epoch。渠道投递与 Run 结束分别读取各自状态。 |
| 记忆、Trace、领域审计与 FTS | 记忆 KV 保留自身作用域、必要版本与可重建索引。Trace 和领域审计按真实配置及使用场景存储。 | 列表和历史正文直接读取消息。Trace、领域审计或索引服务独立查询。逐一盘点原路由、变更记录、用量和原有审计消费者，再确定各表的归属和保留。 |

Echo 的工作区装配目前创建具体的 `SqliteConversationStore` 和 `SqliteRuntimeStateStore`。部分业务组装通过具体类型 downcast 取数据库，备份还直接调用 Framework 的内容解码。格式 11 应由工作区装配把同一个 owner 交给 Echo 的消息、窗口和业务存储，并接通现有事务参与者及备份接口。顺着入口替换具体类型依赖，Framework 继续定义通用 trait、typed 消息、窗口恢复和合理公开后端。在声明的 Echo 全部配置下列出实际建表、主键／外键和消费者。`≤15` 只用于评审常驻业务表的收敛程度，同时报告可选业务表、FTS 影子表、索引、SQLite 文件和托管文件的物理成本。[工作区装配](../../../../../echo-agent-cli/echo-agent-app-core/src/workspace/runtime.rs#L246) · [业务 schema 注册与 owner](../../../../../echo-agent-cli/echo-agent-app-core/src/state/business_schema.rs#L58) · [备份依赖](../../../../../echo-agent-cli/echo-agent-app-core/src/application_backup.rs#L659)

### raw、approved 与完整历史

建议保留当前两种视图表达的产品语义，用同一条消息的有序 typed 内容块表达。相同块共享内容，raw 和 approved 只表达各自的成员、顺序和 presence。值真正有差异时保留差异所需的原值和身份。可合并的仅是无独立合同的传输切片。原顺序、`None` 与显式空、来源、opaque 字段、工具参数原文和大整数均能按各自入口复原。模型续聊使用原允许的模型窗口，默认对话页使用明确接纳的可见内容，完整历史和显式导出按原权限读取原始字段。未批准或只直播过的文本保持原接纳状态。

Provider 续跑依赖也已找到实际读取端。Responses 和 Anthropic 的请求组装读取 `Message.assistant_blocks`，Anthropic 的 thinking 回填还要求完整签名。格式验证要经过真实适配器，比较恢复前后发给 Provider 的有意义字段和顺序，含签名、加密 reasoning、调用标识及原参数。存储层在 Provider 支持边界内保留 typed 原值和兼容字段。[Responses 请求组装](../../../../../echo-agent/echo-integration/src/providers/responses.rs#L564) · [Anthropic 原生块读取](../../../../../echo-agent/echo-integration/src/providers/anthropic.rs#L2379)

完整历史目前会按 approved part 查找 witness，缺失时会标记详情待定。格式 11 在消息写入时保存重建语义所需的接纳状态和来源，完整历史从消息及其块直接取证。验证展示与原有接纳结果等价后，Echo 退出逐 delta `output_delta`、双份块引用、`native_anchor_index`、`native_display_witness`、流式 `chat_publication` 和只为其服务的回执。保留确有续读、权限、幂等或删除收尾用途的业务状态。每个退役表或字段在实施映射中列出原 writer、reader、替代合同与验证入口。[现有 raw/approved 读取](../../../../../echo-agent/echo-state/src/memory/sqlite_conversation_history.rs#L1176) · [完整历史 witness 校验](../../../../../echo-agent-cli/echo-agent-app-core/src/chat_event_log/native_display.rs#L969)

### 历史浏览、详情和发送

1. 会话列表查会话元数据与排序索引，一次返回一页。点开或滚动时按数据库、会话 epoch、快照 head 和消息顺序作 keyset 分页。在一次有界读事务中取满足可见性条件的消息并批量取该页必要摘要。以实际序列化响应字节装页，一次 IPC 返回可显示正文、工具摘要及下一页游标。现有 512 KiB 上限内优先显示最近一轮。超大正文返回带作用域的续读引用和明确的显示状态。
2. 完整模式首屏也先画可见消息和轻量详情摘要。展开某条消息或工具执行后按对应索引分页读取其内容。大对象读取验证原作用域、消息版本、长度及适用的有界内容完整性，跨会话或失效引用明确失败。首屏已内联的文字随页一次消费，普通页面无需逐段校验。
3. 步入发送路径才准备模型窗口。已装配的活跃会话沿原 owner 接纳。冷会话加载同 epoch 的已提交 checkpoint、压缩摘要和必要的后续消息，核对实际发送身份后才提交输入。缺失或不一致时保留草稿并给出明确失败或允许的恢复入口。浏览历史和恢复模型窗口各自向用户报告状态。

当前 `project_page` 在序列化超限后减半重读，前端对部分正文及 native 详情主动发二级请求，`restore` 仍在部分加载路径上。格式 11 用上述同一套读取合同替换 Tauri wire、前端状态和真实进入／翻页／继续发送入口。HTTP、IM、Fork、导出与备份按各自语义消费同一事实源。[当前预算分页](../../../../../echo-agent-cli/src/tauri/commands/conversations_history.rs#L482) · [前端入口](../../../../../echo-agent-cli/web-frontend/src/stores/conversationStore.ts#L2430)

### 崩溃、删除和交付切换

- 崩溃后按已提交状态显示消息、Todo、HITL 和工具结果。无活 owner 的旧 Run 标中断。用户用新 Run 接续。对未知效果保持未知。进程存活时继续使用原前后台、暂停、取消和物理 EOF 监督。
- Fork／Side 使用各自的会话身份和执行权限。跨库复制由目标持有完整所需内容。删除、重建和迟到写沿现有 epoch 栅栏处理。引用回收核消息、窗口、Fork、导出、活跃工具和未结算投递的实际保留关系。
- 一致 SQLite 快照加应用托管附件／工具输出和 manifest，由格式 11 的读取器验证 schema、FK、文件大小与 SHA。先在独立位置验证，成功后发布恢复根。测试原路径缺失、连续两代恢复和坏包拒绝。恢复场景记录模型、工具和投递执行次数，期望均为零。
- 在固定格式 10 程序和合成新根获取对照。格式 11 使用独立新根，一次接通初始化、真实生产者、读取、续聊、备份、导入导出、删除、重连及渠道。发布候选只用一种格式和一份业务权威。既有格式 10 数据库和备份保留原件，沿既有流程明确报告格式不兼容。兼容读取或采用真实旧库须另外决定。

### 参考与整体验收

Codex App Server 公开合同区分列出已存线程、读取历史和恢复运行。Claude Code 官方说明支持从本地已保存会话继续。Echo 采纳独立的历史浏览与运行准备入口，并用当前 SQLite owner 保障业务关联和独立恢复。SQLite 官方的滚动窗口示例给出基于排他位置的查询方式。原报告的 ZCode 源码对照按 12 月 4 日证据保留。上述公开合同只用于接口取舍，内部写入和性能仍按 Echo 实测。[Codex App Server 协议](https://github.com/openai/codex/blob/main/codex-rs/app-server/README.md) · [Claude Code 会话继续](https://code.claude.com/docs/en/common-workflows) · [SQLite 滚动窗口](https://sqlite.org/rowvalue.html#scrolling_window_queries)

| 验收域 | 一次整体交付的检查 |
| --- | --- |
| 写入与呈现 | 真实 GUI／IM／cron 入口生成普通消息、工具调用和失败／取消终态。长流式回复保留应显示和应恢复的稳定内容。核 raw／approved、opaque、顺序、参数精度、来源、终态和权限。用同一段 Provider 输出按不同传输粒度验证持久化业务写入随稳定记录变化。 |
| 读取与恢复 | 原 Rust wire 进实际前端列表、首屏、深页、详情和发送。正常正文首屏与单页滚动分别一次 IPC，超大对象有界续读。核完整历史、主／子会话续聊、压缩、重连、跨会话引用拒绝和极端大字段。 |
| 生命周期 | 同工作区两个会话重叠执行，核 owner 隔离、HITL、输入、取消及物理 EOF。覆盖崩溃中断、未知效果重启、未结算投递、重复入口、删除重建、晚到写、Fork／Side 和独立恢复。 |
| 面向用户的性能 | 固定 release 程序、profile、同一逻辑数据和可比冷／暖条件，记录打开到最近一轮正文可见、深页滚动完成、列表首批可见、续聊就绪的分布。1k 场景的 300／100／100 ms 是候选 p95，列表另固定会话数量。记录 SQL／IPC 次数、payload、每回合新增行、DB／索引／WAL／SHM／附件和并发读写耗时。 |
| 原有验收 | 保留 1k／10k／100k、5,292,436 B、真实 5,000 HTTP 混压、15／10／20 秒预算及人工 GUI 冷开正文可见 ≤1 秒。保留 SHA、FK、保真、权限、HITL、入口去重和独立备份恢复断言。对被明确取代的载体逐项映射，并实际运行同规模后继。 |

12 月 4 日的 `chat_control` 两个分类合计 10,271，超过所列总数 9,238。按该表所列总数和三个回合计算，`publication/control` 平均为 8,155 行。写放大基线用绑定输入和范围的逐表增量重新采集，现有数字保留为调查记录。格式 10 工作树已有 DDL 改动，基线须绑定实际构建来源。

本稿提出一项完整裁决。以新格式独立收敛 Echo 的存储与各消费者，同时保留当前 raw／approved 产品语义和 Framework 公开能力，按同一源码完成端到端验收。指标和表数作为实测评审项。本稿完成了方案与现有源码入口的对照。已核查 IM 将阶段内容交付的实际边界，以及两类 Provider 的原生块读取。具体字段与引用的完整映射、全量备份与导出路径、真实基线及格式 11 验收须以实施版本补齐。格式变更仍待决策，当前仅有文档评审稿。

## 2026-12-07 实施记录

用户已要求按整体计划实施。格式 10 在独立合成根上运行 `fresh_root_production_assembly`，实际退出 0。源码归档包含 2,447 个输入，两个基线测试程序和原日志均在主根 `.echo-semantic/local/sqlite-format11-20261207/`。实际 producer 夹具报告 170 个提交事件和 156,941 B 编码事件。该计数对应夹具绑定的事件，逐表回合新增行和 GUI 端上耗时仍待采集。初轮编译已产出程序，收据脚本的哈希函数在本机 Python 中不可用，原日志保留，后继缓存编译实际退出 0 并记录程序身份。

共享 SQLite owner 已支持应用自定义格式。新根的身份与 DDL 同事务写入，重新打开原有库时先验格式及必要表形状。备份和退役删除沿同一格式校验并复用现有物理 owner。联合 checkpoint／transcript 写入可以由应用存储提供事务操作，原 Framework 实现沿用其现有写入规则。AppCore 已通过生产装配类型检查。

Echo 已在独立测试入口实现格式 11 的紧凑会话／消息表、同事务追加与有序位置、64 KiB 内联或大值去重，以及 raw／approved 两视图共享块。阈值按序列化后的记录字节数计算。备份重开验证了两视图顺序、重复位置、缺省和显式空及大值。Framework 状态测试 573 项、联合保存测试 12 项、格式 11 紧凑 transcript 集成测试 1 项通过，程序和回执位于实施目录。集成测试初轮失败在夹具以 `u64` 读取 SQLite 整数，改用 `i64` 后通过，原退出 101 保留。

Responses 流式路径把收到的原生块观察依序并入 `Message.assistant_blocks`。后续回归同时对照可见消息和工具结果的稳定事实，以及 raw 视图各自的原始序列保真。格式 11 的正式打开、模型窗口、历史分页、执行和渠道消费者、删除、导入导出与完整包恢复已在新根定向验收。逐表写放大和安静窗口性能仍待独立验收。

## 2026-12-08 并行实施记录

| 实施范围 | 当前结果 | 定向验证 |
| --- | --- | --- |
| 会话存储与模型窗口 | 由同一 SQLite owner 提交消息与 checkpoint。完成有序读写、事务回滚、同世代恢复和删除重建、导入定位及旧代际写入隔离。应用装配可按 owner 选择对应适配器。 | `parallel-runtime-r06` 的两个格式 11 集成测试程序各通过 4 项，覆盖 transcript 与运行时。 |
| 历史读取与前端 | 对话首次读取与恢复分离，续聊、分叉及侧会话在实际需要时准备运行窗口。格式 11 提供快照分页与大正文续读，提交确认正文时保留原轮次和执行序号，历史 Tauri 响应按该事实显示正文。 | `history/vitest-r03.log` 的 6 个前端测试文件通过 347 项，使用原格式 10 wire。格式 11 正式组合夹具 `parallel-wire-r08` 通过。Tauri 历史既有矩阵 `all-wire-r08` 通过 22 项，保留 1 项原有忽略。 |
| IM 回放 | 历史切点中的格式 10 阶段正文仍按有界读取流程合并。格式 11 已增加稳定公开正文记录并保留待投递状态与结果未知处理。 | `parallel-integrated-test-channel-native-r03` 通过 26 项渠道测试。格式 11 r15 生产装配和 r18 transcript/runtime 通过，IM 真实传输仍未验收。 |
| 备份与独立恢复 | 包检查识别格式 11，通过紧凑 transcript 枚举托管输出。独立路径恢复与缺失输出、格式错配的坏包已有覆盖。 | `parallel-integrated-test-backup-r03` 通过 18 项。 |

原始结果位于主根 `.echo-semantic/local/sqlite-format11-20261207/`。删除生命周期首轮触发存储能力声明缺失，补齐后完成定向回归。组合装配首轮暴露缺少记忆 KV 权威表，已纳入格式 11 建库事务。内部回合可见性变化已接入历史快照失效，专项组合验收待执行。

格式 11 已接入新数据根。以下依赖仍决定是否可以声称整体验收完成。

1. 原生历史详情读取同一份紧凑块数据。补齐工具调用、工具结果、元数据、托管资源和大正文引用，保持 raw／approved 的来源、可见性与作用域。
2. IM 阶段正文、终态、待投递记录和重启重放接入相同持久化事实。覆盖取消与部分输出、结果未知及重复入口后，再退役逐 delta 的锚点、见证与发布写入。
3. 将默认启动、冷开工作区、删除重建、搜索、导入导出与备份恢复统一到格式 11。用同一源码与构建验证从模型生产到 GUI／IM 消费的完整场景，再核对实际建表与每回合写放大。
4. 统一功能验收完成后，再在安静窗口重跑 1k／10k／100k、5,292,436 B 和 5,000 次 HTTP 场景，保留原预算与断言。记录首屏与滚动 IPC、p95、每回合写入、表数与文件大小，另取人工 GUI 结果。

## 2026-12-09 实施记录

- 紧凑消息保留原始／批准块、原工具调用顺序及有界内容引用。原生详情、工具参数和结构化资源通过同一条消息的紧凑载荷读取。大对象继续使用原摘要、冻结快照及权限校验。
- IM 阶段输出增加格式 11 的稳定正文记录。提交阶段正文与确认状态使用原聊天事务；重开验证了已公开内容恢复、私有后缀隔离、待投递效果未知及结算后的记录退役。
- 消息元数据按原 JSON Pointer 查询，资源权限和批准块前驱查找接入格式 11。当前显式详情查询仍需完整读取对应消息载荷。
- `resume-format11-r04` 同源码定向验证实际退出 0。AppCore 44 项通过，Tauri 历史 24 项通过，保留 1 项原有忽略。两个测试程序、原日志、源码差异和锁摘要已保存在实施目录。此前编译失败、磁盘空间不足及字段不完备导致的失败原件保留。
- Fork／Side 导入增加原始 Message 的规范摘要，与存储载荷摘要分别用于来源识别和引用完整性。活动 bundle 通过目标库冻结会话内的索引定位，读取时核对原载荷。`resume-format11-r05` 共通过 47 项，含两种格式在原来源关闭后的跨库详情及正文游标回归。

- 紧凑消息新增有界历史字段，原执行状态、Provider 响应及其坐标由消息行提供。大字段按冻结快照和原消息载荷读取。`resume-format11-r06` 的四项定向回归通过，覆盖大字段、显式 null、大整数、跨库活动和会话写入前 IM 投影结算。

已在候选源码将正式建库和 IM 冷开指向格式 11，并将 IM 投影清理接入聊天会话和工作区的删除事务。生产装配使用独立合成数据根验收。聊天逐流片写入及性能与表数目标尚未验收。

## 当前 Echo schema 收敛

- 会话、消息、历史分页和原生详情移入 `state/transcript/`，checkpoint 和模型窗口移入 `state/runtime/`。产品默认打开、冷开、关闭后删除与应用备份使用当前 schema。旧开发库、备份和冻结程序保全。
- `resume-format11-r07` 的新根生产装配在原大参数单份存储断言处报错并实际退出 101。后继将超过 65,536 B 的原始工具参数写入同一内容池，模型窗口和 transcript 各保留引用。原验收继续要求原参数 SHA、空白和大整数一致以及数据库中一份原字节。raw／approved 共用两块的断言映射到紧凑载荷的共享位置。
- `resume-format11-r08` 的同一生产入口实际退出 0。覆盖受控模型、真实本地工具、HITL、坏包拒绝和原路径不可用的独立恢复。该合成库包含 45 张表，含 5 张 FTS 影子表。22 条消息对应 244 条聊天变更、331 条控制和 294 条发布记录，这是整套夹具的总量。逐回合写放大、表数目标和端上延迟还有待验收。

## 2026-12-10 新根生产与历史载体回执

- `current-schema-r15` 的 Rust/Cargo 源码 SHA-256 为 `8b5e8728ba68b02b771de64d5c87dbb98600842810ad7e045de3127a2ef1492c`。以 `channels,test-utils`、优化测试 profile 执行新根装配，受控模型、本地工具、HITL、坏包拒绝和两代独立备份恢复实际退出 0。首轮因 `EKO_DATA_DIR` 与合成根不一致退出 101，原日志保留。同一源切点的 transcript／runtime 测试通过 8 项。默认 GUI 加 `test-utils` 的 Rust 历史测试通过 54 项，保留 4 项原有忽略。前端定向测试通过 298 项。
- 两代备份及各自的恢复库包含相同 DDL。每库有 39 张普通表、1 张 FTS 虚表、5 张影子表、43 条显式索引 DDL 和 2 个触发器。完整性检查均为 `ok`，外键违规为零。第一代包的消息、聊天变更、控制和发布记录计数分别为 16、243、326、293，与格式 10 原同名夹具快照一致。第二代包对应 23、244、331、294。这些是快照总量。逐回合增量需独立采集。完整 DDL 与检查结果保存在 `.echo-semantic/local/sqlite-format11-20261207/current-schema-r15/schema-inventory.json`。
- 实际 Rust wire 导出在完整模式的已确认回复处因缺少 `native_display_ref` 退出 101。原断言和退出回执保存在 `current-schema-r15/actual-wire/`。前端 298 项的结果单独保留，当前源实际 wire 需要从修复后的生产者重新获取。
- 格式 10 原性能程序的摘要与构建回执相符，已移出旧 target 保全。原生产验收程序路径后来被同目标文件名的后继构建覆盖。原源码归档、构建回执、程序摘要、日志和合成库继续保留，重跑逐表增量前须从冻结源码重建对应程序。
- 后继把 transcript、checkpoint 与 IM 触发器和索引纳入建库、开库、备份共用的 DDL 校验，并扩充部分初始化库拒绝测试。`current-schema-r16` 在 Rust 生成测试程序时遇到 `No space left on device`，实际退出 101，未运行该测试。随后补齐完整模式已确认回复的详情引用，并给原 Rust 历史测试增加断言，实际响应导出待重跑。
- `current-schema-r17` 在同一份固定源码上对 AppCore 和默认 GUI 的 lib／tests 执行 `cargo check`，实际退出 0，输入无漂移。修改文件的格式检查通过。两个后继 target 均在无读取者后清理。`r17` 清理时可用空间为 5,182,552 KiB，低于工作区规则的 5 GiB 重构建下限。
- 空间恢复后，`current-schema-r18` 用相同输入重新运行生产新根装配及两代恢复，实际退出 0。`sqlite_transcript` 与 `sqlite_runtime` 各通过 4 项。同一应用库链接的独立探针验证四种缺损库，重开与快照检查均拒绝，原文件字节保持一致。该探针覆盖缺工具输出表、会话索引、窗口索引和 IM 退役触发器。原 AppCore 单元测试运行仍按 `r16` 的编译失败记载。
- `current-schema-r19` 在修改前端来源合并前生成了 17,910,289 字节的 Rust 历史 wire，Rust producer 实际退出 0，使用 `RUST_MIN_STACK=33554432`。该 wire 的 11 项前端测试通过，扩展到七个相关前端文件时共 309 项通过。随后分页和 Side 状态接线修改了 `conversations.rs` 及 `nativeHistoryRead.ts`。r19 wire 的 producer source freeze 因而已过期，组合测试正确拒绝当前源码。当前源码的 `conversationStore` 与 `LeftSidebar` 定向测试通过 164 项。必须用当前源码重新生成 Rust wire 后才能完成端到端资格。

格式 10 与格式 11 第一代合成快照的物理表差异如下。表名省略 `echo_agent_` 前缀。

| 格式 10 中的表 | 格式 11 的应用归属 |
| --- | --- |
| `message_version`、`message_tool_call`、`message_block_ref`、`model_output_source`、`output_delta`、`metadata_node` | 消息及其内容归 `message` 的紧凑载荷和共享内容池。历史命令、模型窗口、Fork 和导出继续从 `ConversationStore` 读取。聊天观察的 `chat_change` 和 `chat_publication` 仍存在。 |
| `external_asset`、`message_asset_ref` | 托管路径及原元数据由消息、工具执行和运行记录保存。包核对仍会检查快照所指向的文件。 |
| `conversation_projection`、`transcript_projection_ordinal`、`transcript_projection_receipt`、`managed_import_locator`、`managed_conversation_delete_receipt` | 会话行和消息行承接 epoch、投影位置、导入定位和删除栅栏。跨库合成 Fork 和重建用原身份断言。 |
| `agent_checkpoints`、`checkpoint_message_ref`、`runtime_state_authorities`、`runtime_state_versions` | `runtime_scope`、`runtime_checkpoint`、`runtime_checkpoint_message` 由原 owner 保存作用域、修订及有序窗口。 |

格式 11 还新增 `im_output` 保存待投递公开正文。上述表差异不涉及 Framework 独立格式。

| 待切换路径 | 当前 writer 与 reader | 替代接口和验收 |
| --- | --- | --- |
| 流式持久化 | 聊天事务仍保存每条变更及发布见证，后台 TaskRuntime observer 另存 Notes。完整历史、Fork 和迟到消息补认仍消费见证。 | 先让读端消费 typed 消息及稳定接纳事实。随后由活跃 owner 暂存未封口片段。对照相同输出的两种传输粒度并逐表计数。 |
| 列表 | 紧凑存储按 `updated_at, conversation_id` 读取前 100 条。Tauri 再读全量归档和 Side 关系。Side 状态还会读聊天回放。 | 元数据页携带续页位置，归档、Side 及当前状态按本页身份读取。用超过 100 条且更新时间相同的会话验证翻页。 |
| 引用回收 | 大工具参数可由消息或窗口 JSON 直接引用。外键枚举缺这些边。 | 删除、重建和窗口替换后，回收前核对消息和窗口的实际引用。跨库 Fork 持有独立引用。用两会话共享参数验证只在最后引用释放后回收。 |
| 托管文件清单 | 备份复制托管目录，再校验 SQLite 快照引用到的文件。 | 清单由同一 SQLite 快照的引用集生成。并发删除时保全快照所需原件。验证独立两代恢复和坏包拒绝。 |

以上由 Plan 09 承接。固定源统一功能和安静窗口原规模性能由 Plan 06 承接。

## 2026-12-11 默认启动与流式恢复

- 默认启动路径发现了上一轮初始化的格式 10 全局库。已取得原数据库和应用 owner 的独占锁，将全局库、含一条会话的 `Lp-agent` 工作区库及其 WAL／SHM 和本次崩溃日志移出活动目录。五个原件的 SHA-256 均核对一致。原件保存在 `~/.echo/.retired-sqlite-v10-20261211-r01`。使用应用存储工厂在原启动路径创建并重开格式 11，全局和工作区完整性检查均为 `ok`。回执位于 `startup-cleanup-20261211-r01` 与 `stream-recovery-20261211-r01`。桌面启动由人工验证。
- GUI 重连先收到已提交的聊天回放，再从原活跃回合读取未被正式内容替代的预览。回合 owner 按工作区代际、会话、根回合与活动回合匹配。复用 8 块、单包 8 KiB、单请求 256 KiB 的预览上限。前端按片段序号合流，并以界面激活和终态修订丢弃迟到响应。
- 共用同一格式 11 SQLite owner 时，后台 TaskRuntime 跳过主执行未封口片段的重复 Notes。正式块、子调用和终态仍沿各自执行 owner 提交。IM 在原聊天事务内合并同批次、同正文的片段，每块每批保存一次。公开正文封口、取消结算和投递身份仍沿原持久合同。
- `stream-recovery-20261211-r03` 的固定源 Rust 程序扩展回归通过 277 项，保留 2 项原有忽略。IM 夹具的同一正文共六片，在两批事务各更新一次，取消后仅封口公开前缀。首轮 `r02` 的夹具为每片分配了不同流 ID，原退出 101 保留。GUI 预览相关前端 175 项与 TypeScript 检查通过。桌面编译和启动路径探针记录在此前的 `r01`。
- 完整历史会逐片核对已批准位置与发布见证。Fork 和晚到的最终正文补认仍读取原发布证据。停掉聊天逐片写入前，须先接通 typed 消息的公开成员、稳定回合来源、最终回复接纳事实。IM 当前仍跨批次保存未封口正文，公开边界提交和活跃 owner 预览替代尚待接通。逐表写放大及固定源统一功能与性能验收继续由原计划承接。
