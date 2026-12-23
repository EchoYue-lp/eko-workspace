# R04-04　应用入口、调用方与迁移边界

本文描述[冻结输入](R04-inputs.json)里的 CLI `8e52397f`、框架 `51889770` 和 SDK `388fb084`。表名、行号和调用统计只适用于此切点。应用核心路径相对 `echo-agent-cli/echo-agent-app-core/src/`，`src/tauri/` 相对 CLI 仓。下文的迁移建议与删除候选需在实施后按[删除门槛](compatibility-removal.md)重新核实。

## 入口与状态归属

```text
Tauri / IM / 定时触发
  ├─ ApplicationServices::compose → AppStateComposition → GlobalDatabaseHoldings
  │   └─ WorkspaceAccess / WorkspaceRuntimeRegistry → ScopedChatRuntime
  ├─ chat_driver / scheduler::runner / executor::resume → 原工作区 TaskRuntimeStore
  │   ├─ Run、Goal、Todo、子调用、通知义务 → SQL 当前行与原操作回执
  │   └─ 执行注册、租约与结束观察 → 框架执行层
  ├─ ChatToolExecutionScope → 工具调用与分块 → 产品详情及展示
  ├─ ScopedCommandCellRegistry → BackgroundCommandManager → Run / Chat 投影
  └─ ChatJournalSession / JournaledChatSink → ChatEventLog → ChatEventStore
      ├─ 代次、覆盖位置、有界回放 → 框架通用判定
      └─ ChatTurn、HITL、输入、发布、保留与投递 → 应用 SQLite 事务
```

- `runtime.rs:880–1112` 在 `AppState::from_shared` 创建后绑定同一生命周期、CommandCell、删除恢复、Run 工具和池，随后启动调度与任务服务。调度工具、渠道和 Agent control 安装结束，才在第 1086 行执行 `cron_runtime.bind`。拆分后保留启动失败回滚、弱引用发布、先安装后开放执行的顺序。
- 全局通过 `state/composition.rs:42,94,146,265–278` 装配。工作区通过 `workspace/runtime.rs:259–264,635–708` 绑定相同数据库的聊天、工具、任务和项目资源，先取得宿主、持有 I/O 生命周期，再恢复。IM 的只读发现路径 `state/workspace_service.rs:294–380` 对未加载工作区只开已有数据库，不能因一次枚举启动项目执行。
- `state/shutdown.rs:53,122,298–323` 先关闭接纳并通知取消，再等待各 owner。失去物理完成证据时仍要保留关联 Agent、池和 I/O。调用方放弃等待、文本已流完、发生超时或 UI 报错均不足以释放原执行。
- `api/mod.rs:248` 重导出 `AppState`，`src/lib.rs` 再导给桌面入口。跨模块搬迁需要修改真实调用点、文档和构造测试。冻结的框架和 SDK Rust/清单未见依赖应用核心或直接消费这些应用入口，外部嵌入者仍需按本仓公开契约处理。

## 调用清单与复核方法

[完整清单](callers.json)覆盖 CLI 冻结提交的 411 个 Rust 文件。324 个产品源文件含混排模块，另有 83 个整文件测试或测试支持和 4 个示例。工具屏蔽注释与字面量，并在混排模块中排除 `cfg(test)`、纯 `test-utils` 和测试函数。保留产品 feature 与平台分支的并集。方法统计仅含固有实现，不含独立函数、trait 方法、字段读写或宏展开。

| 类型 | 方法数 | 其中公开 pub | 生产直接调用 | 涉及文件 | 未发现生产调用的方法 |
|---|---:|---:|---:|---:|---:|
| AppState | 176 | 116 | 436 | 48 | 23 |
| TaskRuntimeStore | 213 | 97 | 813 | 49 | 21 |
| ChatEventLog | 101 | 46 | 247 | 36 | 5 |
| ChatEventStore | 28 | 0 | 85 | 11 | 0 |
| ScheduleService | 42 | 17 | 86 | 6 | 8 |
| FileTaskStore | 17 | 0 | 30 | 2 | 0 |

`impl_methods` 保存定义文件、行号、可见性、同名声明数及各类调用的文件和行号。`product` 含类型内部调用。另有 4 处 `TaskRuntimeStore::project_environment` 作为函数值传递，单列 `product_reference`。`other_receiver` 保存剔除的同名方法，例如 21 处 `conversation_inputs()` 和 59 处 `conversation_store()` 均由其他对象接收。`test` 和 `example` 保留同名候选，便于全面检索。另列 `scheduler_runner_helpers`、`symbol_occurrences` 及 DDL 来源。此清单按源码词法匹配和人工核对接收者生成，无法推断动态分派和仓外依赖。零调用只能作为删除复查入口。

在本目录使用 Python 3.9 以上版本。前两条仅查清单，第三条从冻结 Git 对象重建并逐字节核对。若改动已落地，仍需对当前源码另作检索、编译和测试。

```sh
python3 -B inventory_callers.py --show AppState::workspace_control_for_generation
python3 -B inventory_callers.py --show TaskRuntimeStore::register_observed_run_driver
python3 -B inventory_callers.py
```

## AppState 的迁移顺序

冻结版 `state/app_state.rs` 有 7,481 行。第 76–6209 行的固有实现包含 173 个非测试方法。另有 `manual_compression.rs:83` 两个方法和 `state/workspace_service.rs:885` 一个方法。其余大段代码还包括独立模型准备函数和 AgentControlAppOps 实现。只移动一个 impl 块会漏掉两类调用方。

| 基线位置 | 建议承接者和首要调用方 | 必须保留的语义 |
|---|---|---|
| 78–139、494–589、1715 | 组合与生命周期仍由 `state/composition.rs` 和 `runtime.rs` 组装。范围访问统一到 `WorkspaceAccess` | 同一数据库校验、池工具策略绑定、生命周期注册。CommandCell 关闭等待归 `state/shutdown.rs:241` |
| 140–492、6226–6486 | 模型配置服务复用 `model_config.rs`，改 `providers.rs`、`config.rs`、`channels.rs`、`weixin_cron.rs` 和渠道管理 | 保存与发布共享同一串行入口。渠道配置修改有 10 处调用，需要保留配置修订检查及原模型不被重建的分支 |
| 590–1714、4127–4346、5458；另含手动压缩 | 会话服务协调 `ConversationInputService`、`SideConversationService`、`ConversationDeletionService`、归档和压缩。改 Tauri conversations、history、chat、panels 及 IM execution、commands | 保持会话与工作区身份、原提交后清理、手动压缩结算、原始输入与追加约束。归档条目已失效时 `src/tauri/commands/conversations.rs:4469` 只清可见性标记 |
| 1729–2018、2456–2499 | `ScheduleService`、`ChannelRuntime`、`BackgroundTaskService` 和启动装配。改 `runtime.rs:1035,1055`、`scheduler/tools.rs:105,173`、渠道管理与 Tauri 调度 | 全局定义库和触发时捕获的工作区分开绑定。通知未开始才允许领取，已开始且无法证明结果保持 unknown |
| 2019–2455 | TaskRuntime 启动服务协调 HITL、聊天输入、CommandCell 和已接纳 Run 恢复 | 同一作用域只允许一个恢复执行者。保留暂时失败后的重试、SSH 宿主激活与未结算记录 |
| 2500–2661 | `tool_control.rs`、插件健康和审计；改 `src/tauri/commands/tools.rs`、`panels.rs`、`infra/background.rs` | `ToolControlService` 已由框架重导出。应用保留必需工具、来源、跨池发布和生效回执，避免另建策略存储 |
| 2662–3151、3414–3536、5128–5141、5453、5490–6209、`workspace_service.rs:885` | Workspace 服务与现有 `WorkspaceAccess`，改 Tauri workspace、文件、会话、任务、工具、备份与渠道入口 | `chat_runtime_for_scope` 有 47 处生产调用，`workspace_control_for_generation` 有 39 处。`capture_scope` 的两处生产调用在 `channel_runtime/ingress.rs:71,99`。保留工作区代次、业务数据代次与项目修订的区别 |
| 3152–3413、3537–4126、4347–4970、5051–5080、6211、6487–7481 | Agent 控制与路由。复用 `agent_control.rs`、`state/agent_control.rs`、`agent_router/`。改文本命令、IM、任务和会话 IPC | `AppStateAgentControlOps` 与弱引用绑定需一并迁移。原始转交、源指纹、投递可见性和失主核对不能靠重发补齐 |
| 4971–5050 | 应用关闭入口及具体 owner 的关闭方法 | 保持两阶段关闭、清理失败聚合与依赖保活 |
| 5081–5127、5142–5452 | `ExtensionControlService`、MCP 配置和 `StructuredExtractionService`；改 `extension_control/service.rs`、`extension_commands.rs`、Tauri panels | 跨已加载运行时发布前保留原范围、修订和安装错误 |

冻结版未见 `AppState` 直接执行 SQL。第 1579、3684、3763、4071 行等待的是会话或投递，需随对应业务逻辑迁移。第 564 行调用 CommandCell 关闭。工具输出详情已有独立 repository，AppState 在第 6114 行注册工作区 artifact 配置。分拆应沿这些职责完成，不以文件变短代替调用方切换。

## 执行、任务与恢复

| 入口与提交链 | 下沉到框架 | 应用保留 |
|---|---|---|
| `tasks/task_runtime/executor/limits.rs:13–260` → `infra/llm.rs:97`、`chat_resources.rs:378`、`infra/factory.rs:1266,2188`、`register.rs:12`、`command_cells.rs:327` | 进程共享的模型、写、shell、Subagent 准入、等待、取消、期限及物理释放 | Echo 的配额配置与诊断。所有工作区和调用入口使用相同预算 |
| `chat_driver/preparation.rs:236,242`、`scheduler/runner.rs:236,296`、`executor/resume.rs:82,85` → `store/runtime.rs:1662,1730,1738` | 执行接纳与代次、取消、物理完成观察、资源保留 | 工作区租约和 Run、后台任务、触发与用户恢复资格。另查 `tasks/service.rs:329,475`、`weixin_delivery.rs:723` |
| `store/runtime.rs:1334–1661,2080–2190,3959–4144,4581–4916` 及 `store/workspace.rs:475–734` | 租约释放、取消竞争、owner 丢失、物理 EOF 与 unknown | Run 状态映射、待结算记录、`turn_lifecycle.rs:345` 和 `continuation.rs:185,352,639,785` 的继续条件、代次切点、观察者清理。不能把取消请求直接写成完成 |
| `ChatToolExecutionScope` 在 `chat_resources.rs:358,476,549,653,775` → `tool_execution.rs:653,717,845,1193` | 批次、字节预算、位置与输出分页、artifact 读取、effect 和结果合同 | 实际调用前核对原生主调用或子调用，保留 workspace、run、conversation 和详情绑定。`tool_execution_projection.rs:238–338` 观察展示，禁止重复写正文或代替物理工具结算 |
| `command_cells.rs:1113,1598,1783,2195,2408,2595,2673` → 框架 `echo-orchestration/src/tasks/command_cell.rs:116,519,1008` | 复用 `BackgroundCommandManager` 和 `CommandCellWatcher`。统一原 Run 与 Chat 两个终态等待循环、观察租约、终态快照及带 owner 的取消 | 启动前校验、作用域权限、Run/Chat 归属、投影失败重试、watch 手动中止和原投递回执。中止一次 watch 不能停止底层命令 |
| `boot_reconciler.rs:43,73` → `store/runtime.rs:4768`、`agent_invocation_store.rs:958`；`state/composition.rs:271` 与 `workspace/runtime.rs:259` 另行恢复工具 | 执行层扫描前一代未结算项，凭原 receipt 区分未启动、运行未知和已物理完成 | 只在独占原业务根后分类，普通读连接不能触发恢复。按原执行修复投影，保持旧 Run 结算与新 Run 接续规则 |

`state/business_authority.rs:42–76` 和 `tasks/task_runtime/root_authority.rs:181,340` 提供进程级 OS 互斥与代次。该互斥保护整库恢复。每次执行的 lease 限定执行者，不能用数据库锁替代单次执行回执，也不能在 CLI 和框架同时生成两个 producer epoch。内存路径也要核对同一代次来源。

## 事件原语与聊天保真

1. `chat_event_log/projection.rs:2643` 编码流身份，`journal.rs:2937` 解码，`event.rs:87,106` 定义产品 envelope 和 replay。通用原语需覆盖正反向身份检查、缺省会话回退到 root turn、跨流拒绝与序号溢出。
2. `journal.rs:238,324,345,451` 及 `event.rs:818`、`session.rs:537` 区分单条和成批写入。缓冲前捕获持久代次，写入前检查，原事务再次比较。`chat_event_store.rs:831–904` 核对范围、代次与 head。`projection.rs:659,757` 的批次也要复用同一递增判定。删除并重建后，旧生产者不得创建或污染新流。
3. `chat_event_store.rs:1898–1977` 从 `__chat_scope_generation` 控制行读代次，从 `coverage` 发布行读当前 head。历史可裁剪，不能取历史行数或最后一个保留位置重建当前序号。`projection.rs:1024–1139` 的缓存与 `retention.rs` 的保留逻辑必须沿用同一事实源。
4. `journal.rs:625,643,661` → `chat_event_store.rs:688,3079,3156` 需要在一个读快照冻结 head、floor、generation 和实际页，保留 `cursor_reset`、`truncated`、返回首项与保留首项的区别。Tauri 的 `src/tauri/commands/chat.rs:2005` 消费带代次回放。普通 `replay` 在 `state/app_state.rs:644`、`command_cells.rs:868,903,988`、`src/tauri/commands/chat.rs:136` 和 `conversations.rs:81` 仍有 6 处调用。
5. `hitl_current.rs:678` 在原事务内追加控制结果，`journal.rs:585` 在正式提交后更新缓存。输入、审批、渠道原始回执、发布覆盖、usage、原生历史锚点和保留规则继续由产品维护。禁止由新通用原语独立写另一份可回放日志。

## 从格式 11 到新库的核对范围

[调用清单](callers.json)中的 `application_ddl_tables` 按声明源码列出 36 张表或虚表，`shared_ddl_tables` 另列 4 张框架基础表。基线合计 39 张普通表与 1 张 FTS 虚表，未计 FTS 自动影子表。此处为声明清点，空根建库与备份恢复需另行验证。

| DDL 归属 | 基线对象 | 迁移核对 |
|---|---|---|
| 应用 26 张普通表 | 会话、消息、IM 输出 3，checkpoint 3，工作区投影 4，任务 4，删除 1，Agent 路由 2，聊天 5，审核 2，工具 2 | 产品事实用 `echo_product_*`，执行层只经公开合同写 `echo_exec_*`。将内容和 chunk 的唯一存储与产品详情引用区分开 |
| 框架注册到应用的 9 张普通表与 1 张虚表 | delivery 与 attempt、schedule 与 occurrence、mutation 与 change、memory KV 与 FTS、trace run 与 event | `scheduler/schedule_sqlite.rs:9` 是重导出。若新产品关系接管某项数据，需接通原写入、读取与恢复，避免重复持有投递义务或调度定义 |
| 框架基础 4 张普通表 | database metadata、content blob、content hash window、memory KV head | `echo-state/src/sqlite/schema.rs:126–157` 在应用格式创建事务里加入，原内容池与格式身份不可机械全局改名 |

- `state/sqlite.rs:75–123`、`state/business_schema.rs:26,47,67,97,153` 和 `state/transcript/mod.rs:30,176,341–353` 同步正式空库、重开、内存装配、形状校验及快照。旧根不读取业务数据、不自动升级或回写。
- `business_tables/authority.rs:194` → `business_tables/store.rs:1343,1395` 在同事务核对操作摘要与 revision，提交当前行、内容引用与原始回执。事件是有界历史。删除事件后必须能从当前行恢复。`business_tables/result_notice.rs:141` 确保首次进入有资格的终态才生成通知义务，`weixin_delivery.rs:632,676,961` 以原目标和原投递状态恢复。
- `state/content_inventory.rs:231,733,744,816,1018` 有两种内容遍历和形状核对，`application_backup.rs:542,611,668,683,1505,1703` 校验快照、托管文件、工具及命令输出。新内容引用、旧删除事务、外键和还原后再次备份都要覆盖。

## 兼容路径处理清单

| 路径 | 结论和迁移依赖 |
|---|---|
| `tasks/task_runtime/mod.rs:19,21,37–38` | `file_shadow`、`history_projection` 和 `run_authority` 共用 `current_records`。迁移 11、6、6 处生产符号出现位置（含定义）及测试引用后删除别名。`current_records.rs:13,84,89,175–303` 仍供事件、回执、错误和原始输入校验使用 |
| `file_store.rs:70–443`、`store/runtime.rs:235,2400`、`store/workspace.rs:904` | 只有 `SqliteTaskShadow` 实现 `TaskRuntimeShadow`，其查询在 `business_tables/shadow.rs:606–618` 总返回 SQL 结果。迁出当前行查询、分页游标和查询边界，再移除只为旧后端保留的可选查询、扫描、包装和失效注释。16 处生产 `file_store()` 调用均在 `store/runtime.rs`。保留操作 guard、状态过滤、删除墓碑、limit+1、游标代次和排序 |
| `store/runtime.rs:4360` | `latest_task_ui_run_for_conversation` 先列全部头再逐项筛选。可复用 `business_tables/store.rs:2451` 的工作区、会话、visible_only 与 limit 查询，并校验详情或可见性一致性，覆盖同时间排序、隐藏任务与损坏行 |
| `scheduler/service.rs:1175–1239` | 六个 `ToolParameters` 适配方法只被旧工具测试使用。将 `scheduler/tools.rs:617–1113` 改为覆盖 `SchedulerTool::dispatch` 及类型化入口，再移除这些方法和 `SchedulerToolService` 别名。保留 `service.rs:1045` 仍调用的 `check_manual` |
| `state/app_state.rs:1801` → `scheduler/service.rs:593` | 唯一外部调用是 `scheduler/service_tests.rs:170`。改用持有已观察定义修订的 `configure_notification`。真实渠道调用在 `src/tauri/commands/channels.rs:256`。`scheduler/tools.rs:146` 已持写入槽，禁止回调相同服务再次接纳 |
| `scheduler/runner.rs:59–118,493–516,673–780` | 旧 `new_scheduler_runner` 与 `new_scheduler_runner_with_weixin` 未见生产或测试调用，其带 store 版本各有一个上游 wrapper。`build_occurrence_fire_fn` 有 9 个测试调用，带通知版本另有 8 个。先迁移真实触发与固定资源测试，核对重导出，再处理包装。保留 `new_scheduler_runner_for_runtime` 和共享的 `build_occurrence_fire_fn_with_source` |
| 公开构造、工具与展示入口 | `new_in_memory_with_shadow_root` 在 `echo-agent-app-core/examples/goal_round_review_live.rs:195` 仍有消费者，`open_for_workspace` 和 `ChatEventLog::open` 也用于 `lh6_concurrency_soak.rs`。当前实现使用 SQL。低调用数不能证明可删除 |

以上为源码盘点，未执行构建、运行时回放、性能、GUI 或线上验证。最终验收场景及夹具归属见[测试迁移设计](test-migration.md)，新执行层边界见[事务合同](transaction-contract.md)。
