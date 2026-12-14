---
title: Echo 个人桌面 Agent 的轻量执行与 SQLite 存储设计
artifact: design
carrier: markdown
chapters:
  - chapters/01-数据库表设计.md
  - chapters/02-Agent数据库开发与操作.md
  - chapters/03-主Agent执行与应用DAG退役.md
---

# Echo 个人桌面 Agent 的轻量执行与 SQLite 存储设计

## 设计结论与授权边界

2026-11-17，用户在本侧会话要求重新评估个人桌面 Agent 的复杂度，随后明确要求“立即修订原 Design、Goal 和活动计划。然后给出新的 goal、新对话提示词”。本次采用此前完整展示的推荐方案及三项取舍：主 Agent 根据真实结果判断目标完成；进程崩溃后恢复记录，以新执行继续剩余工作；默认备份应用数据，外部项目和远程环境列为外部依赖。本条取代本主题旧的通用 Goal 证明链、普遍操作幂等回执、原调用精确冷续跑和外部执行环境完整恢复要求。

Echo 是单用户、本地个人助理。保留 GUI 主入口、IM、cron、SQLite 当前业务状态与历史、主 Agent／普通 Todo／按需委派；应用继续退出通用 DAG，Framework 的独立可选 DAG 不删除、不改成 Echo 隐藏模式。Framework 可注入的 File/InMemory/SQLite 等合理公开存储选项继续保留。

简化的目标是减少维护负担和状态耦合，仍防止本机数据丢失、重复副作用和结果串会话。保留普通 SQLite 短事务、必要外键/唯一键、正确工作目录和数据库绑定、同一可变会话执行互斥、原权限/HITL、真实工具结果及取消后的物理收尾。取消的是全链路机器证明和跨数据库/文件/网络的强一致承诺，不是取消 SQLite 原子提交或把未知写入标成成功。

本次只写原主题文档和原活动计划，不实现业务代码、不改变已运行程序或主会话状态、不新建替代 Goal。现有 WIP、失败、source/program/log/receipt 与旧资格原样保留。唯一开发根、单文件单 writer、编译实际依赖冻结与自然出口/保全/reader0 后写的规则继续。操作 GUI、采用旧用户数据、修改 SDK pin 和 Git 交付继续依据 Goal 中的实际授权。

2026-11-27 用户明确将本地安全验收限定在项目自有代码。第三方漏洞治理、专为上游告警升级版本及精确风险复签退出本地完成条件。此前本主题要求以第三方依赖审计阻断本地完成的条款和候选升级安排由此裁决取代。

2026-11-20，用户在原 Goal 内明确采用 A 边界：global primary 负责全局应用组合，workspace 通过真实 Host 持有自己的 primary/pool；同一 workspace 的不同 conversation 可独立并发。此为原目标的归属与验收澄清，不创建另一架构、Goal 或计划，不把 workspace Runtime 直接 compose 整个应用列为要求；原 owner、上下文、Todo/Run、取消/HITL和共享服务隔离继续必验。

当前框架基础格式8及已有 DDL 只记录已存在的实现切点，不把文档修订写成新 schema 已实现。若实施确需最小 DDL/格式调整，先同步表章节与字段映射；不自动读取、升级、合并或删除旧 .echo/.eko 数据。自建业务表保持 echo_agent_ 前缀。

## 现状与已核实证据

本次复用原 SQLite Goal 的实现、原主会话失败调查和本侧只读源码核对。当前代码已具备 SQLite 内容/会话/窗口/业务当前状态、有界历史、普通主子调用、工具、HITL 与流式运行；同时仍含 GoalToolStart/GoalToolSource、Review input/result/head、产物 pin、操作摘要/回执和完整来源恢复等严格协议。

原 r124 应用定向批次为34通过、36失败、1原有ignored；它是特定源码的真实开发结果，不是全仓通过率。部分失败来自夹具 scope/产物根/角色发现不符，另有真实 Root 来源接线和结果消费者依赖问题。新设计不能把这些原失败重记成功，也不能以移除证明链掩盖仍成立的错 owner、工具状态不落库、错误角色或重复副作用问题。后继实际进度以主会话最新源码/写权/freeze/receipt 为准，不按旧 handle 或本段数字重启工作。

### 当前生产路径

沿现有 ApplicationServices/AgentRuntime、AgentTurnDriver、调用 snapshot/宿主行为合同、SQLite owner、工具仓库及 GUI/IM/cron 适配器收敛。driver 与模型 producer 的两个 Rust 任务保留；本次原上下文显式跨任务传递的有效修复继续复用。

### 数据库工具与后继实施记录

Framework 的 rusqlite 绑定统一、SQLx SQLite 冲突解除、SQLite/MySQL/PostgreSQL 原生驱动、自建测试库与参数化读写是原独立成果。本次不改变 SQL 方言、权限、参数、只读工具、驱动事务或依赖审计合同，具体功能继续由第二章与 plan_04/05 验证。

### 大 checkpoint 的实际组成

原始/批准消息重复和 checkpoint 嵌套 JSON 是原 SQLite 改造要解决的问题，内容去重、有界读取和类型保真继续成立。简化 Goal 协议不授权丢失模型上下文、opaque 原文、附件或大型工具结果。

## 目标行为与范围

用户与主 Agent 交流；主模型维护方案/Todo、自己调用工具或按需委派，阅读结果后调整安排。同一 conversation 的 Todo 是跨 Run 的同一会话工作清单；旧 Run 中断并创建新 Run 后，新 Run 读取和更新原清单，不复制或重签 Todo。Todo 不要求执行者、依赖、claim 或 SubagentRun；一项 Todo 可由多个调用完成，同一子会话可继续工作。领域要求、角色、工具权限和委派深度继续按已批准配置执行，不因个人桌面定位新增权限门控。

保留普通聊天、长目标、主/子会话、前后台/消息/等待/取消/暂停、工具和附件、HITL、预览与批准、历史和发送就绪、Trace、投递、cron、记忆/技能演进、Fork/Side、归档/交接/删除、三引擎数据库工具及 Echo 身份。应用不注册/调度/恢复通用 DAG，不自动创建新库/工作区/worktree。

应用结构化状态保存于 SQLite 当前业务表，必要历史用于浏览；不创建或回退读取内部 JSONL，不用历史全量重放修补当前权威。配置、AGENTS/Skill/Hook 源、凭据、附件和大型文件维持原文件职责，外部协议及用户提供的 JSONL 不属于内部持久化退役。

新的结果语义是：Run 状态只表达实际执行；Goal/Todo 完成表达主 Agent 的工作判断与用户反馈，不承诺机器证明全部要求已满足。已知工具失败、未运行的检查和可能生效的未知写入必须如实展示，不能伪造通过或成功。

## 统一任务入口与轻量持久化

GUI/IM/cron 继续复用原共享运行时、接纳和 SQLite owner。GUI 负责交互；IM 负责渠道身份/收发/重连；cron 负责调度与稳定触发标识。历史浏览、HITL 回复、消息控制和停止不是新的 Agent 业务任务。

接纳处一次捕获原工作区、会话、数据库、执行身份、工作目录/可信根、工具、模型、权限/HITL与生命周期，后续使用该值，不跟随 GUI 焦点重新查找。轻量 Run/ToolCall 当前状态由原执行路径直接写入；同库结果与状态可在一次短事务提交。事件总线、UI、Trace和查询投影负责观察/展示，不成为保存真实工具/子调用结果的必需消费者。

```mermaid
flowchart LR
    S[GUI / IM / cron] --> R[原共享运行时与接纳]
    R --> A[主 Agent / 工具 / 普通子调用]
    A --> W[原执行路径保存真实结果与状态]
    W --> DB[SQLite 当前业务记录]
    W --> N[通知界面 / 历史视图 / 可选 Trace]
```

| 时点 | 最小持久化 | 错误处理 |
| --- | --- | --- |
| 输入接纳 | 保存输入标识与 queued Run 等必要小记录 | 保存失败不宣称已接收、不启动本次执行 |
| 流式输出 | 活跃执行在内存中合并，按现有预览限制即时展示 | 断开后可重新获取活跃预览，崩溃后未完成的尾部允许丢失 |
| 模型调用结束 | 保存一条有序的助手消息和已完成的内容块，模型窗口引用该消息 | 未确认的候选内容不作为最终回答。失败和中断保留真实状态 |
| 工具/子调用返回 | 直接保存真实结果、错误和结束状态 | 结果保存失败明确提示，不抹掉已发生效果、不自动重跑 |
| HITL | 原 request ID、Run/ToolCall、请求/回复及活动状态 | 重复或迟到回复不作用于另一执行 |
| Run 结束 | 回复/结果引用与本 Run 状态使用短事务 | DB 失败呈现“结果未保存”，不把工具重执行当补偿 |
| 通知/Trace | 从已保存状态派生或追加诊断记录 | 通知或可选 Trace 失败不改写真实执行结果 |

### global primary 与 workspace host

global 入口以进程首次启动的 cwd 捕获 scope/执行根，沿原 global primary 和应用生命周期组合；数据根、数据库 owner 与项目执行目标分别绑定，不能由数据库路径反推项目，或因后续 cwd/GUI 焦点变化改投。全局运行上下文不是工作区模型的替代入口。

每个 workspace 沿原 registry/Host/WorkspaceResources 和执行装配，持有自己的 primary、Pool、数据库及代际。Host 级资源可共享；不同 conversation 由原池取得各自的 Agent/模型窗口、Todo、Run 和控制身份，不能代理到 global primary 或混用另一会话上下文。一次执行捕获的 owner、工作目录、工具、模型、HITL及生命周期继续显式传递给真正 producer；同一可变 session 的原互斥保留。

将 workspace 身份的 AgentRuntime 直接交给 ApplicationServices::compose，要求它组合整个全局应用，是本次明确不支持的组合方式；原相关要求按已确认范围退出，入口明确拒绝并沿原 owner 结算已构造资源，不重标 global、不另造数据库或替代服务。工作区业务 Review 的正向验收改走真实注册 Host 及其自有 primary/pool，保原数据库、数据与生命周期；原 workspace 身份、owner或并发链上的生产缺陷仍需修复，不能借 A 取消这些保护。

### 即时临时预览与已批准结果

保留已有默认关闭、typed、调用级 preview：仅明确允许的普通文本可在 EOF/critic 前显示，guard 非空、结构化 JSON、opaque/signed/redacted reasoning、工具参数和未知类别不提前公开。预览不进入 SQLite/历史/恢复/备份/投递权威，不授予发送就绪或 HITL 批准。

request/block/执行观察代次、UTF-8与队列/字节边界、native/legacy单路、reset与canonical替换、取消/结束后迟到隔离继续保留。不能用临时显示替代实际批准内容，也不因 preview consumer 失败取消真实执行。

## 工作安排、Agent执行与目标验收

### 职责与默认路径

主 Agent 理解目标、安排 Todo、执行或委派、检查真实结果并报告判断。普通 Todo 是文本进度；Goal 是用户目标和主模型判断；一次 Run 是实际工作，内部可含多次模型请求与工具调用。Framework 的 Turn/Invocation 不必各自在 Echo 再形成一套持久化验收状态机。

### 应用与 Framework 的边界

Echo 继续退出 task_create/update/list/execute、图用途 create_complex_task、PlanTask/图 claim/拓扑/图恢复及默认内存工具旁路，不以 Todo 依赖或另一 Workflow 引擎复活。Framework 独立可选 DAG、公开存储与其既有消费者继续按原合同维护，不因 Echo 简化删除公共能力。

### 归属、权限与领域要求

保留原捕获的会话/工作区/数据库/可信根；同一可变 session 使用已有执行互斥，避免同时修改上下文。重复点击发送、IM同message ID重连、同cron触发与同HITL回复只使用稳定ID/唯一键/原执行锁作必要去重，不为每次进度/Todo更新生成通用命令摘要和重放证明。

角色与工具权限、委派深度和明确授权继续执行。requires_plan 若只是工作方案，沿正文表达；需要可执行 DAG 的插件在 Echo 明确不支持。明确要求测试或独立 review 时主 Agent 应实际调用并如实报告，不把这种要求扩成所有普通工作的通用机器证明协议。

### 会话批准与拒绝的完整身份

2026-11-21 用户明确确认：`conversation_id` 只在其所属数据库内唯一，跨数据库可使用相同原始 ID；同一会话跨新 Run 保持身份，删除后重建使用新 epoch。共享 PermissionService 的 Session/SessionTool 批准和私有拒绝历史必须使用同一完整身份，不能只按原始 conversation 字符串或新生成 UUID 分桶。既有“构造无关 B 不清 A 有效批准”和“deferred 本地 mode 镜像不清其它会话状态”修复保留；实际 policy/授权边界变化仍沿原失效规则处理。

Echo 在原捕获 owner 下生成 opaque key：包含原 workspace/scope、database_id、product_data_generation、原数据库 canonical native path 的无损字节、Root/child 类别、原 conversation_id、child 自己的稳定 session（Root 无 child session）及原真实 conversation epoch。Framework 将 opaque key 与原 agent_name 作无歧义元组编码，批准与拒绝共用该命名空间。数据库路径来自原数据库 owner，不由 cwd 或项目目标推导；原库与物理位置不同的数据库副本/独立恢复副本即使逻辑 DBid/代际相同也保持独立。Run/Turn/execution、普通 revision、临时 host generation、当前焦点和 provider transport 不进入稳定会话键；原执行准入仍分别核这些实际调用字段。

复用现有 `ToolExecutionScope`，增加已确认的最小同步回调：`permission_scope_id(&ToolContext, Option<&ConversationProjectionAuthority>) -> Result<Option<String>>`，默认 `Ok(None)`。默认值保留既有 standalone、File/InMemory 等独立消费者的权限合同，不要求它们新增持久化；`Some(nonempty)` 仅提供会话命名空间，不表示 Allow。Echo SQL 绑定必须取得原成功 producer 已实际取得的 Live authority pin；缺失、非 Live、身份/epoch 不符或空 key 在缓存/HITL/工具效果前报错，不回退原始 conversation key。Framework 不依赖 Echo 表，guard 继续只保活/校验身份，不可读取服务。

本次执行中的 pin 只消费原成功 ensure/save producer 返回的真实 authority，并沿原 snapshot/执行上下文传递；不新增 IO、不补查“当前 epoch”、不以新 owner 或新 epoch 替换旧 pin。比较原 conversation/epoch/lifecycle，正常 revision 推进不使会话批准失效；同执行发现代际变化或已删除必须拒绝。该 pin 是本次权限身份的来源，不恢复已取消的通用 Goal 证明协议，也不承诺权限缓存跨进程持久化。

默认 readonly/writer factory-backed child 必须实际消费原角色/工具范围、真实 permission policy/service 与各自 HITL，沿同一 child session 跨新父 Run 继续；不能仅给 Root 增加回调或在 `PermissionService=None` 的路径上宣称已隔离。沿原 factory/Pool/宿主绑定完成必要装配，保原 mode/rules、委派深度、Root/child 归属与取消/物理收尾，不借注入父 responder、全局目录或新的权限系统补齐。具体字段映射见第一章，实际消费者与验收见第三章。

### 重建后的 runtime generation 与兼容入口

2026-11-22 用户明确批准两个兼容 Framework 入口及必要的原应用接线与验证：`resume_from_state_store_for_runtime(&str)`、`force_compress_context_with_invocation(focus, &AgentInvocationContext)`。恢复返回原 `Result<Option<AgentCheckpoint>>`，压缩返回原 `Result<(ForceCompressStats, Option<CompressionCheckpoint>)>`；不新增参数类型、表、公开存储模型或 SDK pin。旧合法 default/standalone、File/InMemory 等能力保持；无配置/无 checkpoint 的原合法 None 不被改成必须先 hydrate。此次授权和文档不表示接口、选择器或新增消费者已实现。

产品 conversation/session/child S、Pool key 和 Run 身份保持原值，runtime generation 仅标识 checkpoint。普通 Root 从本次原 producer 捕获的 base raw slot，以及其在真正删除重建后首次声明的内部 canonical `[App-normal-root-generation-tag, 原 captured base, 一次 opaque UUID]` key 族选择；后续按原 scope index 和真实 typed Managed checkpoint 核完整元组/base、scope、checkpoint/runtime/projection generation，精确复用当前普通 Root。UUID 不是新 session，不每 Run 生成。Task/长 Root 和独立 Framework 在同 scope 的其它合法 generation 继续按各自原 producer 绑定，不计作普通 Root 歧义；不按运行方式、角色提示词、名字、仅前缀、排序或墙钟重选。

完整 canonical checkpoint key 格式由 Echo 保留。显式创建在写入前拒绝该格式，普通 ensure 可以读取已有会话。原 base 和合法 import 的现有 generation 优先保留，同 family 的 managed import 推进 epoch 后仍使用原 key。

普通 Root 在原库校验当前 Live 会话、前一代完整退休记录及其 Retired 条目。原 scope 可以仍处于 Tombstoned，也可以已由合法的独立 Framework generation 在重建后的 epoch 打开。已提交导入先按其有效 locator 确定重建 epoch。旧 checkpoint 已退休且当前没有普通 family 时，首次选择新 key，由原 pre-model managed checkpoint CAS 和 scope index 持久化。缺失或不匹配的退休记录、损坏、歧义和未知状态明确报错。旧 Retired 及合法独立 generation 保留原身份。

普通聊天、GUI/IM、conversation continuation、显式 managed 恢复/导入和手动压缩必须消费同一选定 checkpoint generation。恢复入口复用原 close admission 的 cancel、execution mutex、preparation owner、pending reconcile 与 hydration/恢复核心；有效 scope/runtime 来自本次 snapshot，不重新用 raw ID 覆盖。恢复是 load-only，不创建输入/Run/session，不执行模型、工具或投递。

压缩的显式持久化身份 override 分支在任何 hook、trace、save/provider 前取得原 execution mutex；取锁时不持 Context/cursor/version/hydration，持到全部 hooks、pre-save、真实 compressor/fallback、取消 await、Prepared CAS 和 trace 原 future 结束。在锁内用原 typed `(scope,runtime)` 权威或其它真实现成来源核当前窗口的原 scope 和实际 Hydrated ID，不能只比较 numeric revision、或仅以 Agent 配置 scope 相等代替窗口归属。未 Hydrated/错 scope/错 ID 明确拒绝，要求先在另一完整操作中 load-only 恢复；锁内不递归 resume。Prepared 原锁序保持，不在内层反向获取 execution mutex。

旧 options 包装把原 cancel 放 default invocation，再委托新压缩核心；取消源沿原 `runtime.cancel` 优先、否则 `invocation.cancel`，snapshot/compressor 使用同一选定 token，不新增 union 或第二 cancel 参数。common 保存检查拒绝已 Hydrated 到 B 却以 A 保存的错误路径，这是明确的错窗拒绝收紧；原合法 Uninitialized/Absent/default 不被普遍要求先 hydrate。旧 legacy 压缩/force_checkpoint 并非都取 execution mutex，不能冒称新增锁已治理全部公开 API 并发；真实冻结/Prepared/CAS 的窗口身份与交错正确性必须验证，不能只用一次 precheck 代签。

Framework 原手动压缩没有 close/EOF owner；本次不添加另一 close controller。App 继续持原 foreground/Pool/ProductDataIo flow 和 IO receipt，取消后仍真实 await provider/CAS，mutex 或 volatile rollback 不表示物理结束。原 hook/trace/managed CAS/窗口恢复核心留在 Framework，不能复制到 App、重命名 raw 会话或用假模型 Turn 绕过。

runtime generation admission 可从原 DB owner 做局部 authority、scope index 和 typed checkpoint 读取，优先复用原函数已取得值；成本按真实候选/代次数记录，不冒作 O(1) 或全链无新增 IO。`runtime_state_ids` 现有枚举与 deadline/物理收尾按原设施管理，不新增目录/表/全局缓存。此为装配读取；permission callback 与原 producer epoch pin 仍无新增 IO、不换 pin，权限身份继续使用真实 conversation epoch。

### 原绑定跨越实际模型执行边界

保留 driver/producer 两个异步任务与已确认的原 invocation/snapshot/DelegationScope.scope_execution 传递方式，在真正模型任务中安装原调用绑定。Root 不伪造成 child，不重复请求/登记/结算；child 使用自己的绑定，同一次合法重试复用原值。无宿主 scope 的独立 embedding 保留原合同，不造库或假子调用，不用全局焦点/Pool弱引用/可读guard重找服务。

运行方式 `conversation_turn / long_running` 与调用关系 `Root / child` 是独立维度；GUI、cron、后台长 Run 都可以是 Root。Root 沿原捕获的 DB/scope、Run、会话、有限 Turn、消息与独立 execution 身份校验，`agent_session_id=None`，复用原 Root/HITL 上下文。child 按真实 admission、稳定 session、parent 与 lineage 校验，沿原 child HITL 生命周期执行。身份不完整或不一致明确拒绝，不从 Root 校验失败继续落入 child，也不从 Turn/stream 猜 execution。无原 HITL 通道时仅在工具实际需要批准时报告 unavailable，不另找 GUI 或建立新通道。

### 工具物理准入与证据来源

副作用前只核执行仍有效、取消、原目标/工作目录/数据库和权限/HITL，不再为普通工具强制提交 goal_tool_start，也不要求 Goal 修订/证据 pin 成为读文件、shell或委派的准入前提。保留原工具调用ID、参数、实际结果/退出码、错误和必要输出引用，能查看即可；不新增一套 GoalToolSource 证明链。

在原执行回调/收尾路径保存 ToolCall 与 Run 结果，Framework 仅调用中立宿主行为，不直接依赖 Echo 表。异步投影可以服务 UI/诊断，但不能成为把工具状态从 Running 改为真实终态的唯一途径，不另加消费者就绪证明协议补偿这个耦合。

### 完成、恢复与明确放弃的保证

主 Agent 依据真实结果判断 Goal 完成；Todo 勾选、Run执行结束、检查通过与投递送达分别展示。取消通用 Goal completion gate、Review input/result/head封存、artifact origin pin与按SQL提交位置证明目标满足等 Echo 硬门槛。测试/review作为普通工具或子调用的结果保留，不删已发生的失败、不把没有运行写成通过。接受模型判断可能出错，由用户回看与继续交流纠正，不宣称机器可证明的完成。

进程重启恢复消息、Todo和结果；没有实际活跃执行者的旧运行标“已中断”，保最后已知活动和可能副作用。后续通过新 Run 继续工作，不精确复活旧调用、不自动重发未知写入。活跃进程内取消仍须等待原工具/子进程实际退出；不为简化提前释放占用资源。

原无进展监督保留：接纳、producer 绑定和生命周期记账不算业务进展，连续三轮无进展才触发原暂停；真实业务进展应清零连续计数。当前进展与计数来自 SQLite 当前事实，剪裁事件历史后重开仍一致；这与通用 Goal 证明门禁分开。

## Echo 产品命名与身份

2026-11-15 用户最新确认：GUI 产品名称统一为 **Echo**，替代 Eclip；此前同一讨论中的 Ccho 提议由本条取代。命名变更与当前 SQLite Goal 一同实施与验收，而非仅更新计划标题。

对外窗口/标题/欢迎页/弹窗/关于和帮助文案、默认助手身份、应用 HTTP User-Agent 及正式中文产品说明采用 Echo，实际涉及的产品元数据和对应测试随同更新。按真实消费者核对，不能对所有 echo/EKO/Eclip 字符串做无差别替换；历史记录、证据路径和原始失败保留原名与原切点。

`echo-agent-cli`、`EkoConfig`、`EKO_*`、既有 bundle identifier、包名、数据库表前缀和协议身份等技术标识不因产品改名自动变更。Framework 保持通用，由应用注入 Echo 身份；不把品牌写死在通用 Framework。数据目录沿当前独立批准的路径 API；本次命名不额外调整用户根或工作区根，不新建品牌目录迁移、旧根回读或兼容采用路径。主根与应用子仓的现行命名规则随正式实现同步，既有历史授权不改写。

自动化验收覆盖实际产品身份构造与界面文案，区分合理保留的技术/历史名称；不以静态字符串搜索代替正常应用接线。真实窗口和用户 GUI 验收仍由人工完成，不因源码替换或文档校验宣称已取得。

## 参考实现与关键取舍

本次只复用成熟机制所覆盖的窄事实，不从其它产品推导 Echo 必须复制完整控制平面：

- [Claude Code subagents](https://code.claude.com/docs/en/sub-agents)：独立子上下文、工具/权限和向主调用返回结果支持按需委派；不由此推断其内部存储或恰好一次保证。
- [OpenAI Agents SDK sessions](https://openai.github.io/openai-agents-python/sessions/)：会话历史可跨多次执行保留；HITL中断续接是明确提供的能力，不表示本地应用必须承诺所有外部效果精确续跑。
- [SQLite atomic commit](https://www.sqlite.org/atomiccommit.html)：保留引擎原生本地事务，不再自建覆盖模型、文件、网络与投递的全局事务承诺。

已明确接受：主模型可能误判目标完成；崩溃后用新执行接续；外部项目与远程环境不默认完整恢复。这三项取舍减少证明、协调与恢复协议，但不允许伪造工具结果或自动重复未知写入。

## 驱动统一与依赖验收

| 场景 | 目标驱动 | 独立作用域 |
| --- | --- | --- |
| Framework/Echo 内部 SQLite 状态库 | 同一已修复版本的 rusqlite/libsqlite3-sys | 原工作区/用户根及持久化 owner |
| Agent 自建 SQLite 测试库及用户 SQLite 连接 | 同版本 rusqlite | 工具调用和任务资源 owner，不复用内部状态库连接 |
| 用户指定 MySQL/PostgreSQL | SQLx MySqlPool/PgPool 或相应具体驱动 | 用户提供目标和原工具调用上下文 |

扩展原 `database.rs` 中的小型后端分支并统一映射 `DbRows`/PageInfo/错误，不另建 ORM、独立数据库进程或通用查询状态机。SQLx 显式 `default-features=false`，移除 `sqlite`、`any`、默认 macros/migrate/json 及经其它 workspace/dev/example 路径重新引入的依赖；按实际使用保留 runtime、MySQL/PostgreSQL、原有类型和 TLS 能力。不能为去依赖而静默取消原受支持类型或连接行为；如高层 features 无法满足目标解析图，使用 SQLx 对应具体 crate 的最小必要入口。

Framework 采用 rusqlite 0.42.0/libsqlite3-sys 0.40.0 的历史批准和正式记录见 AGENTS。用最终锁文件与 feature 图验证 sqlx-sqlite 退出解析图、sqlite3 links 唯一且指向统一绑定。按当前锁定输入继续验证编译、公开示例及三引擎调用行为。第三方漏洞报告及精确风险裁决保留其历史身份，正式发布资格按对应规则独立处理。

驱动改造首先保持既有查询、列举表、结构查询的公开行为和分页结果；增加写入能力由独立数据库工具交付闭合，不能通过保留只读工具就宣称全部开发场景完成。

## Agent 数据库开发与操作

完整目标接口和行为见 [Agent 数据库开发与操作](chapters/02-Agent数据库开发与操作.md)。本地开发可由 Agent 自建测试库、建表、生成模拟数据、运行 SQL/迁移并检验结果；外部目标遵循用户交办任务及账户权限。开发测试与直接操作用户库共用驱动适配及结果编码，不共用连接或默认清理范围。

保留原只读查询和结构工具，补充参数化 SQL 执行、批量事务及本地测试库创建/清理能力。默认测试库跨工具调用保留，事务在单次调用或单脚本内完成。写操作不标成 ReadOnly，当前任务范围内连续执行沿既有自动行为权限机制，不增加 require_full_auto 门控或每条 SQL 的额外批准。

数据库工具采用驱动原生事务，默认启用，可通过 transaction=false 明确不包整批事务；MySQL DDL 等遵循数据库自己的隐式提交规则，不承诺任意 SQL 整体原子回滚。失败返回原生错误和已有语句结果；连接中断时说明操作可能已生效，不自动重发写入。资源释放沿用原运行时和驱动生命周期，保留避免误删用户文件的归属检查。

## 分层与已有能力复用

| 层 | 目标职责 | 复用与边界 |
| --- | --- | --- |
| Framework 业务契约 | 消息保存/分页、运行快照、投递认领/结算、调度触发、变更记录及 Trace 等各自的存储能力 | 优先复用 ConversationStore、RuntimeStateStore、Store、ChangeLog、RunStore 和已有运行 owner；只为真实缺口补最小业务接口 |
| Framework 后端实现 | 同一业务契约可由文件、内存、SQL 或调用方 HTTP 服务实现 | 不要求调用方具有本地路径、SqliteDatabase、JournalIdentity、replay/floor 或 SQL 事务句柄；HTTP 例子证明可扩展，不要求本次内置 HTTP 后端 |
| Framework 可选 journal | 面向确实选择事件溯源的独立使用者 | 不删除合理公开实现；也不让全部业务接口继承 EventJournal 或强迫外部实现 reducer/checkpoint |
| Echo 产品策略 | 数据根、业务表 schema、可见性、任务完成、恢复就绪和前端接纳 | 通过 SQLite 实现注入原业务 owner；产品专属表形状与状态不下沉成通用框架强制模型 |
| Agent 数据库工具 | 三引擎查询/结构/执行与任务测试库 | 复用既有工具和驱动；不共用内部状态库的连接、事务或默认目标 |

业务 trait 接收类型化读写请求并返回真实结果，有界历史通过游标查询。既有公开接口确需 operation 身份或 expected revision 时继续其原合同，但不据此要求 Echo 的每次普通更新都增加摘要、回执与多层修订证明。不新增要求任意后端执行 SQL 的通用数据库 trait，不用“append event + replay”替代所有业务方法。异步与错误类型沿现有公开接口，不假设远端调用与 SQLite 拥有同一原子能力。

Framework 独立 DAG 继续复用原内核；Echo 仅复用无图的运行状态迁移、调用控制、取消与目标完成规则。现有 reducer 中无 I/O 的领域校验/转换可复用为“当前状态 + 命令 → 新状态/副作用描述”；它不再负责启动时读全事件，也不复制出第二套调度器。SQLite adapter 用短事务保存校验后的变化，不能绕过领域规则直接任意 UPDATE。

Echo 不再消费 DAG/节点 claim；工作安排和目标完成由主模型依据实际要求与真实结果判断，真实调用由原执行 owner 管理。检查和来源记录可供回看，不恢复通用机器验收 gate，不调度执行，也不形成固定一对一映射。

现有标准 SQL、外键/唯一约束、索引、SqliteDatabase、blocking owner、内容引用和协调器覆盖大部分需求。只补现有业务 trait 的注入缺口、当前状态与历史/子项的 SQL 映射。新机制上线即删除对应应用旧 writer/reader；表数量、通用抽象数量和已写代码行数不是交付目标。

## 数据库作用域与并发

### 数据根

全局用户根默认 ~/.echo，工作区/项目状态根为原 root/.echo；绝对 EKO_DATA_DIR 可覆盖用户根。内部状态、Agent自建测试库、用户指定数据库各自独立连接与目标。旧目录不自动采用，错误路径不创建替代空库冒充原目标。

原调用捕获一次实际数据库和工作目录。工作区切换、同名会话、删除后重建及迟到响应使用必要身份/代际隔离，不能把个人单用户误解成永远只有一个并发操作。

同一 workspace 内多个独立 conversation 可同时工作。并发执行须各读自己的已存上下文、Todo 和 Run；取消或 HITL 回复只作用于原 execution/request，不能停止、批准或结算另一会话。共享 command、Review、Trace、投递及其它进程/Host 服务只消费原捕获身份，不以当前焦点、全局 primary 或服务共享推断会话归属。不同 conversation 可并发，不取消同一可变 session 的既有互斥。

### 连接、事务与耐久性

继续 SQLite/WAL、短事务、必要外键/唯一键和原连接生命周期。输入/Run、工具结果/状态、最终消息/Run状态、HITL回复是合理的同库提交边界；不把模型请求、外部文件写入、远端数据库和消息发送装成一个事务。不新增全局锁服务或跨库提交协调器。

普通状态更新不必全部经过operation digest/replay receipt/多层CAS；仅在已有并发覆盖风险或公开存储合同确需时复用必要revision/CAS，不批量删除保护当前窗口、记忆变更或Fork/删除的合法机制。稳定消息ID/cron触发ID可用唯一键防常见重复，不承诺外部效果恰好一次。

## 内容模型与引用关系

会话/子会话保存消息与父子关系；Run保存一次实际工作与结果；ToolCall保存参数/真实结果；Todo以会话为当前归属，跨Run保存普通工作安排；HITL保存请求与回复。普通工作不需GoalRequirement/ReviewHead/多层证明记录。逻辑收敛优先复用已有业务表，不预先另建全部表或第二写入权威。

保留既有单份内容池、大对象/附件引用、有界分页、必要外键和基础类型检查。来源正确、原始与批准内容、None/显式空/null/false、大整数、native/opaque/签名以及数组顺序仍保真，不因简化改变模型或界面数据。

内容SHA可继续用于实际去重、损坏检测和备份文件清单；不再为每个Todo/Goal/Review/执行步骤编织摘要证明图。现有存储引擎内部格式/摘要若有独立公开消费者，不以Echo产品简化直接删除。具体映射见表章节的新当前合同，旧DDL是库存。

## 数据库表设计

表章节的2026-11-17当前合同规定简化逻辑实体、直接结果保存、必要事务与去重、HITL、中断接续及应用备份。该章随后保留的格式8 DDL与旧严格协议标为实现库存，不能再据其存在要求应用继续产生Goal/Review证明。

本次文档不改DDL、版本号或源码。实施按真实消费者逐项判定复用/收缩/退出，先同步最小字段映射，再修改代码；不双写两个当前状态权威、不用文件或旧历史重放兜底。

## 按模型调用保存会话

2026-12-14 用户确认[七项存储目标](goal.md)。此节适用于 Echo 新写入。永久数据量取决于实际内容、完整块、模型调用、工具尝试和必要控制事件。传输切分只影响直播期间的更新次数。

**示例**　用户问一次，模型先请求两个工具，再依据结果回答。主聊天显示一问一答。历史中有一条输入、两条助手消息、两个独立调用及各自的结果。思考和正文按原顺序归入所属消息。回复分一次或分数千次送达，以上数量相同。

### 运行和写入

1. GUI、IM、定时任务及子会话沿原入口接纳。用原输入身份去重，排队记录、Run 和模型窗口引用同一份提问。独立输入即使文字相同也各有记录。
2. 复用当前模型调用已有的输出缓冲，按原会话、执行、请求及内容块身份区分。普通文本和可合并的思考增量按序追加，保留换行和 Unicode。不同请求、块、阶段、可见范围和工具边界不能拼接。预览可合并刷新，慢界面不阻塞结算。沿用原输出上限和有界预览，不另存一份无限增长的事件数组。
3. 模型调用结束时提交一条助手消息，其中可有多个完整内容块及工具声明。每个完整思考块只保存一次，按原权限展示。仅在原执行确认后展示最终正文。纯工具请求不造空回答。保留原协议需要的签名、加密内容、来源和阶段，禁止把增量列表整体塞进一个 JSON 字段。
4. 工具开始前按原权限和 HITL 处理，实际调用独立记录。每次尝试用原调用身份关联唯一结果，真实重试有自己的尝试身份。并发返回按 ID 配对。工具详情、模型接收的摘要和原始文件按各自语义保留，相同正文复用引用。
5. 输入接纳、模型调用结束、工具或 HITL 等待与返回、压缩和运行结束时，按需要更新原窗口或状态。只更新变化的引用，不在每个阶段复制整段会话。运行中重连读取原执行的内存预览。进程消失后，已提交内容照常可读，未收尾的运行标中断。新 Run 只接续未完成的工作，未知外部效果由用户核实。

### 实施顺序和退役范围

- **先验证写入和重开**。用相同合成数据按整块、细粒度两种方式送入现有驱动。检查[表与读写路径](chapters/01-数据库表设计.md#按调用保存的读写范围)。同一调用的正文、工具参数和结果不在多张表中各保存一份。
- **让读端使用完整消息**。先让主聊天、完整历史、晚到的最终确认、Fork、Side、模型窗口、导出和备份从同一批稳定记录读取。已确认正文可直接显示，展开过程才取详情。IM 只为已接纳的可发送内容保留必要投递记录，发送结果与模型结算独立。
- **再停逐片写入**。退出只为普通流式增量生成的日志、索引、展示见证、后台备注和未完成 IM 正文。保留输入去重、批准、终态、必要诊断及投递状态。独立 Framework 消费者继续使用原公开接口，Echo 的保留策略不强加给 SDK。

[OpenAI Agents SDK 流式事件](https://openai.github.io/openai-agents-python/streaming/)区分模型增量和完整条目。[Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python/blob/main/src/anthropic/lib/streaming/_messages.py)在接收流时累积消息并提供完整结果。Echo 采用这项区分，把传输细节留在活跃调用中，具体存储由已有 SQLite 会话和工具仓库承担。

## 输出去重与协议保真

`assistant_blocks` 表示原始输出记录；`approved_assistant_blocks` 表示运行时允许呈现的记录。物理去重不能消除两种语义，也不能把 `approved` 改成用户人工审批。

1. Echo 以完整内容块保存原始值、阶段、来源和顺序。普通传输增量只参与内存组装。协议要求独立保留的签名、原生对象和不可拆分字段保持原值。
2. 展示接纳默认引用已有块。若接纳结果与原始块相同，保存引用，不复制完整对象。若 Guard 等变换了内容，保存新的内容版本，并记录与原始输出的关系；不能声称变换后文字来自原 provider 原件。
3. `None`、`Some([])`、非空已接纳投影保持区别。显式空集禁止消费者回退展示原始块；缺省不能被数据库 reader 猜成“全部通过”。
4. 新写入只恢复原有语义内容和完整块顺序，不要求还原网络切分时刻或逐字打字过程。既有历史不自动重写。
5. 签名、redacted/opaque reasoning、provider_response、工具错误的缺省/false/true、显式 null、native source 坐标等逐字段保真。不能把 opaque 数据当普通文本合并或展示。
6. `Message.content`、`reasoning_content` 等与块内容只有在能证明规范化结果完全相等时才共享物理内容；不能为了去重改变消息的逻辑值。恢复和显式导出需要完整 Message 时，按当前类型模型重建。

新格式的 StoredMessage/批次摘要使用仓库现有 canonical_json_bytes：对 JSON 容器解析并递归排序对象键，数组顺序、值类型、缺省/null 和 opaque 字符串保持。批次用有序 ordinal+消息摘要绑定内容；不维护旧 v1 摘要别名或字节重放配方。规范化只处理声明为 JSON 的容器，不能递归解析 opaque 字符串、改写签名或进行 Unicode 正规化。

当前格式7还将typed toolcall参数按原顺序单份存引用并保canonical参数SHA，不另存完整tool_calls数组；完整Message仅显式恢复时重建并验原digest。MessageContent::Parts使用JsonReference manifest，原Text、Image/File、ResourceLink标量与UI/native metadata引用同份内容，metadata根绑定实际envelope的物理`/content`树。canonical transcript仅在原text_content相等时复用该manifest；None/显式空/custom override保持原值。显式搜索沿原Text/ResourceLink有序空分隔拼接和LinkedResource.model_text计算当前逻辑文字，不读Image/File正文，不额外存一份搜索正文，limit在匹配后应用。

内容blob的正文单份保存，每64KiB只增加长度/SHA元行；完整读取校验整体SHA/长度，range每次返回≤64KiB并只读取验证覆盖的一至两个窗口（≤128KiB）。未读其它窗口不冒作整份内容已验。FTS只作当前KV的可重建查询缓存，open及每次search核shape与本scope的key/namespace/content ref闭合，健康search有元信息查询成本、不是O(1)，但不decode全部权威body或历史。缺失/partial只重建本scope，physical index损坏可重建整cache形状但仅decode当前scope；其它live handle按自身scope惰性补齐，不会因另一scope修复静默漏结果。权威digest错误不得进入cache repair。

本主题的明确体积目标是消除同一消息中 raw/approved 的重复内容，以及 checkpoint 的 JSON 字符串嵌套。数据库页、索引和必要事实副本仍占空间，不承诺 5.29MB 直接变成 52KB，也不以只测主数据库文件大小证明整体收益。

## checkpoint 保存与恢复

### 当前窗口与 typed 恢复

保留正常会话关闭重开、主/子会话多次工作、上下文压缩和必要typed消息窗口恢复。实际模型读取原会话与批准内容，不把临时preview或工具日志拼作新的用户输入。发送就绪由原会话加载/当前执行互斥等直接事实决定，不要求重新完成历史Goal证明。

### 保存的同库事务

同一 SQLite owner 在一个事务内核对原 scope、epoch、运行代际和版本，写最终 checkpoint 并追加消息，各推进一次修订。普通联合保存没有持久准备态和第二次窗口读取。相同请求重试核对当前 checkpoint 的前序和原消息追加回执。不同的 Framework 存储 owner 与已存的待确认投影继续使用分步结算。

窗口按现有位置键写入，只有版本发生变化的位置才更新，窗口缩短时删除尾部引用。原始和已接纳输出逐字段及顺序相同时，SQLite 从原始视图批量写入已接纳视图的引用。读取同一消息的两个视图时，共用已校验的完整块正文，并分别按各自的引用顺序组装。

当前窗口与消息/Run状态使用原本地事务完成必要关联，不强制把所有业务域的head/audit/op/receipt塞进同一提交。进程崩溃后已保存记录可查看；旧活动运行标中断，新 Run 读取既有消息/结果继续，不原地恢复旧future、工具进程或原调用的精确断点。

已经可能发生的外部写入不能因缺checkpoint而自动重跑。结果记录不足时说明不确定，先检查现状或等待用户决定。

启动恢复只读取旧活动 Run 和仍有物理 owner 结算义务的终态 Run。Run 当前记录给出候选标记。普通启动不消费自动恢复旧 Run 配置。历史普通 Goal 事件仍可读取，新的历史事件不维护第二份 GoalRequirement 或 GoalEvidence 当前记录。

## 业务表权威与状态恢复

### 当前业务状态与变化历史

SQLite当前记录表达真实消息、Run、工具、HITL、输入队列、投递、调度和记忆/技能变更。一次事实有一个写入责任；原执行路径保存结果，变化事件用于通知和有界历史。不以异步consumer的在线状态、event ACK或派生Goal pin作为真实执行已结束的额外必要条件，不重放全历史来重建权威。

### Agent 投递与 cron

执行与送达分开记录。保留稳定message ID/occurrence ID及必要唯一键，防重连/同触发重复入队；明确失败可按原策略重试发送，不能因此重跑Agent。发送结果不明时提示可能已送达，不新增通用exactly-once、逐操作摘要和对账服务。无人值守继续原权限/HITL/missed-run策略，不自动改向当前GUI。

### 格式8：当前记忆键权威与见证

既有Framework记忆KV/CAS/Undo及其格式8机制是当前独立公共能力和实现库存。Echo简化不把所有业务更新都提升成同等协议，也不无依据删除仍供记忆/演进/其它消费者使用的内部字段。按实际消费者保留必要并发保护，精确risk/lock资格独立。

### 记忆、技能、工具输出与 Trace

这些功能继续保留并采用SQLite/应用管理文件。大输出和附件不重复塞入Run；可选Trace/诊断通知失败不把已发生执行改写为失败或未执行。核心结果保存失败明确报未保存，不自动使用文件作为新权威或重跑工具。

### 可见性、来源与保留

保留原批准展示、消息可见性、同库内容引用、Fork/Side和必要删除保护。旧Goal来源proof仅作为历史记录，不授新调用权限，也不再阻塞打开历史/继续聊天。当前真实删除/活跃资源不能因为简化被误当可回收。

## 历史分页与界面接纳

### 侧栏与搜索

最近任务、工作空间历史、归档列表和侧栏搜索使用会话摘要。摘要提供会话身份、标题、更新时间与导航所需的归档或支线信息。前端省略消息数量，列表和搜索的 SQL 也省略用于返回消息数量的逐会话 `COUNT(*)`。正文命中的搜索查询继续检查原正文。普通子智能体会话由主会话顶部选择，用户主动创建的 Side Conversation 继续走既有支线入口。

工作空间切换直接使用已有切换回执和实际会话列表，移除为打印调试数量而再次执行完整列表读取的路径。Framework 现有显式计数消费者、历史快照边界和模型恢复仍使用各自的数量语义。

### 打开历史只读对话正文

打开会话时，默认按用户输入与回复的轮次分页。首屏返回可见用户输入、该轮已确认的最终回复、稳定的轮次锚点和「执行过程」入口。失败、取消或中断且没有最终回复时显示原状态。待校验的历史来源在受影响轮次提示，部分流式输出不能冒充最终回复。仍在进行的轮次继续通过原实时入口呈现。

应用从已有轮次、输入关联、原消息和已批准的最终发布事实构造对话页。优先复用现有库和索引，只点查所选轮次的正文及最终回复引用，展开执行过程时才查该轮的详细运行记录。对当前格式已有数据沿原精确发布来源解析。缺少关联或发布确认时保留可读的用户输入与真实终态，在对应轮次说明回复不可确认。多次执行、续接或多次用户输入按原身份和顺序关联，依据当前可核验的关系返回。禁止按最后一条 assistant 消息、最新时间或相同 root 推断最终回复及归属。

会话范围、快照标识和分页边界由页级返回。每个轮次提供按原归属续读的稳定引用。消息和输出正文继续使用原内容引用及字节校验。首屏按最终传输字节数装页，轮次数量上限与既有 512 KiB 响应上限共同约束。当完整正文超出预算时返回有身份的续读引用，并优先自动续读可见最终回复正文。工具、推理、原始字段、用量与完整活动都在对话正文首显之后按各自入口读取。普通翻页也使用相同的轻量对话页。

游标绑定数据库身份、workspace/product-data generation、conversation epoch、transcript generation、冻结 head 及排序锚点。使用稳定位置和身份作排他游标，避免深 OFFSET 与全会话扫描。一次 SQL 读取使用短快照，新尾部消息不影响冻结前缀。删除重建、历史替换或数据代次变化使旧引用失效，界面按当前身份重新读取。切换 A→B→A 时只接纳本次选择的响应。

### 展开执行过程与继续发送

展开某轮的「执行过程」后，按该轮原执行身份分页读取工具、推理、审批和子智能体活动。每一页按轮次批量取记录与摘要，工具条目再次展开才取完整参数、输出与附件。已核身份的结果可在同一快照下复用，重复展开或连续点击合并同一在途读取。只有根轮次归属的活动可在会话级集中展示，具备具体执行归属的活动只进入所属执行。个别详情无来源、读取失败或已过期时保留其余已确认正文和活动，并在对应区域提供明确状态。

关闭或折叠过程时，普通对话页发出的执行详情请求为零。取消打开会话时废弃旧查询的呈现资格。顶部子智能体列表按原调用身份独立点查，历史活动流有缺口时保留已知结果和实际不完整状态。进行中的 HITL 原请求继续走实时入口，历史活动的展开和加载状态不控制审批可见性。

历史首屏可见与模型上下文就绪分别观察。继续发送时复用原检查点与发送准入，完成必要恢复后才执行新输入。活跃会话沿原运行 owner 路径继续。按已有准入规则处理恢复失败、等待和取消，并保留用户草稿。普通浏览不要求初始化模型窗口。

### 持久化与简化边界

消息、模型窗口、工具执行和活动分别由已有存储拥有。界面按需组合读结果，复用原 SQLite 作用域、短事务、现有索引和内容引用。保留原来源、真实终态、权限及工具结果。无需为首屏再持久化一份消息正文、聚合工具详情或建立第二套运行状态。

格式 9 移除闲置的 `echo_agent_history_entry` 和 `echo_agent_retention_ref`。发布点查与有序列表使用 `echo_agent_chat_publication` 的复合主键，同列同序的 `idx_chat_publication_conversation` 同时退役。现行表目录记录 DDL 和字段。

### 原生详情读取合同

大 native view 的有序 part header 使用同一 snapshot/version/view 的排他位置游标，按条数与序列化字节预算共同读取。正文、reasoning、provider source 大字段保留作用域引用；存在但未读与原始 None 分开。每个 header 保留完整原块的版本化 canonical publication digest，独立于存储的 record_digest；摘要是查询身份，不是审批。复用前序格式 6 已有的摘要、有序 tool-call 小 header、有界原坐标和额外元数据路径索引；本次业务表集合使用显式新格式身份，旧库仍拒绝接纳，不实现升级兼容。


原模型 Message 的 tool_calls 同样保留 None、Some([]) 与非空集合。message_info.native 为真时提供精确字符串 count 与作用域引用；按同一 snapshot/message version 和排他 position 读取至多50条 tool-call 来源 header，响应仍受字节预算约束。header 保留原 call_id、call_type、function_name、provider_source 的 presence/Loaded/Deferred/ref，不读取 arguments 大正文，不在 Framework 判断 tool-only、Settled 或接纳。普通未带 native 元数据的 StoredMessage 仍由其原 JSON 字段/引用表达，不能把未解析 JSON 宣称为原 Message 的空集合。

写入原 Message 版本的同一事务先保存原调用数组，再保存 count 与可索引的 `echo_agent_message_tool_call` 小 header；读页使用 (version_id,position) seek，不用 json_each 整个参数数组后 LIMIT 冒充有界。原顺序、重复调用身份和大 opaque arguments 保留，非法外层 ToolCall JSON 沿原 validator 失败；跨会话/代际/版本引用或计数/位置缺口明确报错。该表是原版本的有界读取索引，没有独立 Store、运行 owner 或执行状态机。取舍沿 SQLite 官方索引查找和滚动窗口 keyset 示例：[query planner](https://www.sqlite.org/queryplanner.html)、[scrolling window](https://www.sqlite.org/rowvalue.html#scrolling_window_queries)；原大 JSON blob 继续用于完整模型恢复，来源页不能依赖全数组解析。

原 execution status、provider response 与 provider source 的小坐标在同一原写事务中保存为独立规范化 JSON 内容引用。历史页即使未读大 reason/model/item_id，仍能有限读取 execution/request/精确字符串sequence/phase/status 或原protocol/request/provider坐标；不从大JSON查询提取，也不把mini坐标重建成原完整对象或接纳结果。坐标与完整对象的presence成对保持；身份自身过长时明确Deferred并保留完整坐标引用，不能截断或默认不存在。完整对象的原引用继续保留；页级小坐标类型与完整对象类型分开，来源hint、part与tool-call页复用同一小坐标，不新增业务状态机或独立owner。这些必要列和索引沿用前序格式6的内容语义；本次业务表 schema 以新的显式格式身份初始化，已有不支持格式拒绝且保留原件，无升级兼容。

原native metadata超出原模型投影的差异由通用extension节点索引承接，使用RFC6901 JSON Pointer寻址；Core不硬编码应用import、local或批准字段。索引与原envelope在同一原写事务准备，已知投影/native子树继续引用，大未知对象/数组只保存结构和叶值引用，opaque字符串不再解析。小字段批量point lookup至多100项、子节点按position keyset至多50项，均绑定同一snapshot/消息版本/envelope与响应字节预算；大标量走物理引用，不解析整个大import JSON后LIMIT。原投影之外的“差异”是该接口的明确范围，原模型字段仍由既有typed native/part/tool接口提供，完整恢复保持原值。

缺失节点只能在当前完整索引根已验证时返回Missing；未准备、损坏、预算未读与Missing不能合并，不据此默认local。null/空对象/空数组/原缺省、顺序与精确数字保持，原import的serde Message摘要不换成canonical消息或块摘要。额外元数据根可包含逻辑native/projection引用，这类节点明确为未物化引用，不能伪装成Loaded原值。原对象可经原完整恢复取得，页面不先load_message或拼完整元数据再切片。

旧prototype的raw/approved view引用只用于有序part页；原正文、reasoning、source、coordinates和metadata叶值用物理body ref。替代接口闭合后删除whole raw/approved/attachments虚拟逐片重建路径，保留完整模型恢复及显式导出的合法能力，不维持旧wire/格式兼容。这一选择复用现有JsonReference与内容去重、SQLite主键/父节点索引及RFC6901，不新增执行状态机、跨库owner或第二审批器。

现有消息历史与详情接口保留至多 50 条的原有约束，整页 IPC 上限仍为 512 KiB。延迟加载应当保留原工具结果、来源和执行顺序。对已展开的过程，逐页呈现加载进度与来源状态。

前端使用稳定后端消息 ID，合并页面时按身份去重，prepend 后保持滚动锚点，实时尾部与冻结历史页分开更新。工作区切换、会话选择和恢复继续绑定现有 loadGeneration/owner token。A→B→A、迟到 B、随后 C 和 Fork/Side 来源视图的接纳沿既有规则，不因分页而提前放行。

普通历史消费绑定选定scope S的workspace/product generation、数据库、conversation epoch、消息version/digest、snapshot及字段purpose；选择A→B→A、删除重建或恢复后旧响应不得因表面id相同被接纳。bigint序号、参数和canonical JSON不经JavaScript Number往返，显示、复制与“继续加载”使用原字符串/bytes合同。

User/Tool资源不归assistant批准：Parts按原display_content优先级、ownedInput/ToolResource隐藏fallback及整消息owned条件决定的text_joiner，由一个Rust纯helper给出authoritative/parts/absent和有界资源描述。图片、File、URL、opaque metadata按需，附件name/mime/size/source和URL Loaded/Deferred保持，不为小段用户文字整hydrate大附件。

activity页limit1..50、byte_budget4KiB..256KiB；≤16KiB小记录Inline，较大记录返回带原cursor/event_id/content_hash/timestamp/scope/payload_kind的小header和body_ref{reference,bytes,sha256,codec}。正文每片4..64KiB（Tauri选16KiB），只有原bytes总长和完整SHA闭合后严格解码/parse，不把预览或截断JSON冒完整记录。keyset/每片重核原approved source及scope generation；Import首holder保存一份bundle/body索引，同root后继仅locator，source关闭仍从目标verified receipt读取，不扫完整transcript找holder。

## Fork、删除与保留

同库 Fork/Side 可以引用不可变前缀，但目标 conversation 的 epoch、ordinal、运行身份和接纳记录仍独立；来源身份按原合同保留，不能制造目标已经执行的事实。跨库 Fork/导入必须复制目标独立恢复所需内容并逐值核对，完成前不发布半成品目标会话，不依赖源进程、源窗口或源数据库以后一直存在。

删除、clear 和 generation 退休在原 owner 下提交其原有 tombstone/epoch 与引用变化。Echo 聚合删除的接纳栅栏和已完成清理步骤存入 `echo_agent_conversation_delete_operation` 当前行，与 Framework 的 `echo_agent_managed_conversation_delete_receipt` 已完成删除事实分开；协调行不外键依赖会话，避免会话删除后级联丢失尚未结算的清理债务。晚到写、apply 或 ACK 不复活已退休代次。模型窗口、未结算操作、展示来源、Fork/Side 和保留策略都参与内容引用闭合；不能仅因 GUI 未显示就删除原始内容。

当前窗口、Fork/Side、未结算投递/变更及活动快照的保留引用在其业务数据库内更新。先证明历史或内容已无业务保留者，再按既有保留策略删除；不依赖 journal retained floor，也不因 SQLite 自带恢复而取消逻辑保留规则。垃圾回收只处理已无引用的不可变内容，采用受控批次，不在每次保存后全库扫描或执行 VACUUM。

外部附件和大型工具产物仍由原资源 owner 管理，数据库保存身份、摘要和路径引用。文件回收保留现有收据与崩溃恢复合同；SQL 事务不能假装与任意文件系统删除同时原子生效。

## 新数据根、备份与恢复

Echo 只维护一套当前应用 schema。会话、消息、分页和原生详情归入 `state/transcript/`，checkpoint 和恢复所需模型窗口归入 `state/runtime/`。默认建库、冷开、恢复、备份与删除使用同一个应用格式定义。磁盘保留格式号，旧开发库及备份报格式不兼容并保全原件。Framework 独立维护其 SQLite 格式和公开合同。

当前 Goal 在独立合成数据根验收。性能对照使用冻结的旧程序和同规模合成数据。

默认备份包包含SQLite一致快照和应用管理的附件、大型工具输出及已纳入管理的必要产物，并记录简单清单。继续复用原SQLite backup/VACUUM INTO等一致快照能力，不能只复制可能落后WAL的主库；多库分别快照，不宣称跨库/文件系统原子提交。

外部项目源文件、用户数据库、远程环境、外部技能源默认只列依赖，不纳入“必须完整恢复”的承诺。用户显式选择导出文件时可纳入清单，不自动覆盖用户项目。原路径不可用时，在独立位置/进程恢复包内应用数据，确认会话、消息、附件和工具结果可读；缺外部依赖提示缺失，不再让历史Goal来源关系或项目环境一致性阻止打开备份。

坏数据库、格式错误、包内声明已包含却缺失/损坏的管理文件必须明确拒绝，不清空原数据；外部依赖未打包与坏备份是不同结果。恢复不运行模型、不重发工具/投递，也不重新签历史Goal/Review证明。

安装后的数据根正常可写，再次备份须保留原 scope/数据库清单中的包内文件与旧引用，并合并本根新增托管文件，数据库取当前一致快照。保留旧包内映射；不同原引用仅包内路径同名时，为新引用分配独立位置，两份身份与内容均保留。相同受清单约束的原引用内容一致可复用，不一致则拒绝，不能覆盖历史含义；本次不扩展托管产物版本管理或物理去重体系。

## 异常与恢复场景

| 场景 | 目标行为 |
| --- | --- |
| 输入/Run登记失败 | 明确未接收，不启动本次执行 |
| 本地短事务提交前崩溃 | SQLite负责本事务原子性，不出现半条关联数据 |
| 工具产生效果后记录失败/回应丢失 | 保留真实错误，提示可能已生效，不自动重跑写入 |
| 主/子Run正常结束 | 原执行直接保存结果和状态，UI/Trace缺席不使其永久Running |
| 程序重启时上次仍活动 | 已无实际owner的旧执行标中断，展示最后活动，以新Run继续 |
| 请求取消但工具尚未退出 | 显示取消中，原监督者等待物理结束，不提前释放资源 |
| IM重连/重复点击/同cron触发 | 稳定ID与必要唯一键处理常见重复，不承诺外部exactly-once |
| HITL重复/迟到/切焦点 | 只作用于原仍有效request和执行，已取消请求不批准另一调用 |
| 进度/Trace/通知失败 | 不改写真实执行结果，不阻塞核心结果保存 |
| 原路径不可用的备份恢复 | 包内应用数据独立可读，外部依赖明确缺失，不重执行 |
| 内部坏备份/旧格式 | 明确拒绝且原件不变，不自动迁移/清空/读旧文件兜底 |
| 删除/Fork/恢复后迟到响应 | 原会话/代际校验拒绝，不串会话或复活删除内容 |

主模型可处理普通工具错误后继续回复；父Turn结束不表示该工具成功或Goal已满足。用户明确要求的检查未运行/失败时必须如实报告。

## 验收标准与证据口径

### 正确性

1. GUI/IM/cron沿同一装配运行；主Agent直接完成、一Todo多委派、同子会话继续、后台消息/等待/取消/暂停可用，无应用DAG或隐式内存图工具。
2. 实际Run/ToolCall结果由执行路径写入；去掉UI/Trace/通知订阅后仍能保存终态。原owner/工作目录/数据库/同会话互斥、角色/工具/深度与HITL明确授权继续成立。
3. 普通Goal/Todo和可选review不要求通用source pin/封存证明；真实工具结果/退出码/错误可查看，模型判断与运行事实、送达状态分开，不虚构未运行的检查。
4. 本地短事务和正常关闭重开可用；崩溃后的旧活动运行明确中断，新Run基于已保存记录继续。写入效果不明不自动重发，取消未物理结束不提前释放资源。
5. 新根无内部JSONL；原raw/approved、opaque/native、显式空、参数/大整数、附件/大工具日志和分页预算保真。实际Rust JSON进入原前端transport/store/hook/组件，preview/批准/发送就绪/迟到隔离分别验证。
6. 一致备份包在原路径不可用时于独立位置/进程恢复包内应用数据；无模型/工具重跑；外部依赖缺失明确提示，包内坏文件/坏数据库拒绝。取消旧通用Goal/Review证明及完整外部项目恢复验收。
7. SQLite/MySQL/PostgreSQL实际驱动、自建库、参数化读写/事务/清理与只读边界继续原标准；无相应服务时如实未验证，不用SQLite或mock代替其它引擎。
8. Fork/Side/删除、投递、cron、记忆/技能演进、Trace和Echo身份保留；Framework独立DAG/存储消费者原合同另验，不随应用简化退役。
9. 分别验证普通 Root、长 Run Root、合法 child 与身份损坏的 child；运行方式不改变调用身份，Root 不产生 child HITL 收据或额外子调用。
10. 测试场景对主执行模型、Critic、继承 child 的装配完整且一致。按原 named-owner guard 接通真实受控 Critic，保阈值/cache/校验并观测实际候选；inherited client/model/已有 config.model 原子一致。固定模型角色与自定义 Critic 保独立绑定，不放宽生产 builder 或 setter 合同。
11. 未剪裁对照与剪裁后重开精确核无进展第一轮 `stalled:run:no-progress/1`、Run Running、direct result None；真实业务进展正例清零，后续无进展从第一轮重计。重备份后在旧源、首包和中间恢复根均不可用时，二次独立恢复读回旧、新托管文件及各自原字节/SHA。

12. 同一 workspace 的两个独立 conversation 实际重叠执行，分别核真实模型窗口、Todo/Run与结果，原 owner/数据库/代际/工作目录固定；对一方取消、HITL回复和迟到消息不影响另一方，原共享服务按捕获身份隔离，不能以两个顺序运行或 global primary 代理代签。
13. global 启动 cwd 与数据根/项目目标分别验证；workspace Host 自有 primary/pool 的业务 Review 正控保原数据及生命周期。workspace Runtime 直接 compose 整个应用明确拒绝，原要求退出须有逐项需求处置和旧失败原件，不能将拒绝记作原正向场景通过。
14. 以真实工具批准/拒绝消费验证：同原始 conversation ID 在不同 workspace/数据库中独立；无关 B 构造及 deferred mode 镜像保留 A 有效批准；同一 session 跨新 Run 保留其 Session/SessionTool 批准与拒绝历史，删除重建隔离旧代；原数据库与独立物理副本/恢复副本不串用。默认 factory child 的真实 policy/service/HITL、同 child 新父 Run 继续、Root/child 及取消隔离分别取证；epoch 缺失/变化/非 Live 在效果前拒绝，不以字段相等、namespace helper 或手工注入服务代替真实消费者。
15. 显式创建完整删除后的同 raw 会话，经真实更高 Live epoch 和新合法 checkpoint generation 完成两次新 Run、continuation、显式恢复/导入与手动压缩。独立 Framework generation 先打开新 scope 时，普通聊天仍可开始，并保留独立 checkpoint。退休记录不匹配时拒绝；显式创建使用内部 checkpoint key 格式时在写入前报错。初代及合法 import 保留现有 ID。恢复 load-only 计数为零。已 hydrate A、B 同 numeric revision 的错窗压缩须在 hook/save 前拒绝，跨 await 换窗、legacy 交错、pending、多义、损坏与旧 Retired 均核原真实结果。原显式 create 的 Tombstoned 失败及后继 not_reached 保留。
16. 验证只有输入与最终回复的会话、工具密集的会话、一根轮次跨多次执行、失败或中断无最终回复、原来源缺失、超长正文、添加新尾部后向上翻页，以及选中 A→B→A。首开及普通翻页的执行详情请求为零，展开只发所属轮次的批量读取，原始参数和输出等到具体条目展开。原始失败与未知状态保真，过程读取失败时已确认的最终回复保持可见。
17. 侧栏与侧栏搜索不渲染消息数。实际调用路径的 SQL 不为摘要执行逐会话消息计数，切换工作空间不为调试再次列全量会话。主会话入口、用户支线和顶部子智能体导航分别验证。

18. 对相同调用和相同内容只改变普通增量切分。分别在流中、结算后、关闭重开后核对。逐表统计新增行与实际写入次数，检查索引、内容池、IM、Trace 和窗口载体，防止先逐片写再删除、反复覆盖同一行或隐藏到大字段。流中可见性符合权限，切分变化不增加永久业务记录和逐片写入，最终正文和工具结果逐值相同。

### 复杂度与空间

不新增另一调度器、通用幂等/提交协议、Goal证明服务、历史重放后端或完整环境恢复管理器。原消息内容去重、批写、有界读取保留；度量DB/索引/WAL/SHM/应用文件及外部空间，不把备份或旧证据算成写放大收益。

### 性能

继续“功能开发完成→固定源码统一功能验收→安静性能”。保原1k/10k/100k、5,292,436B和5000条真实HTTP混合载体及15/10/20秒预算，不因本轮简化自动降低规模/阈值；准备/分项/总耗时和样本局限齐全。独立5000正确性不代计时压力，旧source/profile结果不续签。若载体含已明确取消的严格协议断言，先记录需求退出与替代用户可观察断言，再运行同负载当前载体，不宣称旧原命令通过。

GUI 历史按固定程序和同一受控快照对照测量。记录点击到最近一轮正文可见、首次展开到状态摘要可见、继续发送到恢复就绪的耗时，以及各阶段的 SQL/IPC 次数、响应字节数、重复页读取和是否触发执行详情。人工桌面冷打开保留正文可见 ≤1 秒的原目标。自动化存储耗时、受控前端渲染和人工桌面点击各自记录。

### 资格

严格协议的旧测试和失败原件保留。逐项分成“仍成立保留”“本次用户确认取消/改目标”“Framework独立合同”，不能全加skip/ignore、批量降低仍成立断言或将旧失败改0。退出机器证明测试不是产品回归修好；owner错误、错误结果/丢数据、非必要消费者阻断终态、角色发现失败仍是功能缺陷。

文档结构校验仅签文档，不签实现。最后相关代码后取得当前源定向/完整功能、static/features/examples/build与最终Review，随后性能。人工GUI、真实Provider/手机、SDKHost/三语、mainCI和Git交付独立报告，未取得不代签。

## 公开契约、依赖与正式文档

Framework 业务存储 trait、合理后端、独立 DAG、原 AgentTurnDriver 与流式、权限、HITL 合同继续适用。保留 sql_query 只读、sql_execute 原生事务与错误、sandbox 资源归属和 ToolPack/schema 参数。Framework 其它消费者、SDK pin 和正式发布依赖资格遵循各自规则。

本地安全审查覆盖项目自有实现、自有的第三方调用接线和项目自行维护的补丁。核对受本轮影响的执行权限、会话与数据隔离、路径与文件权限、备份打包和恢复、外部输入及错误处理。已确认的自有代码安全缺陷以定向检查和适用回归验证后收口。第三方库、依赖与 vendored 上游代码自身的告警退出本地门槛。保留历史扫描和风险政策，按锁定输入检查实际构建与行为。

实施者在安全源码窗口按本设计同步主根与子仓规则、中文ADR/示例/官网影响。本侧只修本主题Design/章节/Goal/活动计划与提示词，不写AGENTS/业务代码，不接管主会话原源码writer；当前明确用户修订是本主题新授权来源，旧规则中的严格保证不能覆盖用户本轮已确认取舍。若实现暴露新的产品/公共契约取舍，先调查并及时找用户确认，不擅自扩张。

本设计在原主题原位修订，原Goal继续；活动plan_04/05/07/09/06保留高层Outcome、artifact_id、交付引用、依赖和ready，仅修相关验收与Todo。原01/02/03/08维持历史abandoned字节，不创建替代计划或替代宿主Goal。

## 源码切点与实施前复核

唯一工作根 /Users/ls/MyWork/code/ylp_agent_learn/lp-agent。用户本侧请求只授权当前文档修订；主会话可能仍有独立源码writer或编译。开始后继实施前完整读取continuation-prompt.md、当前Design/Goal/章节及活动5计划，再核最新AGENTS、实际源码、写权、freeze、进程与真实receipt。在途命令自然结束/保全source、program、log和真实出口、实际依赖reader0后再写。

本次前像、授权、逐文件SHA、原计划身份/DDL和官方校验回执保存在主根 .echo-semantic/local/sqlite-goal-20261113-r01/desktop-simplification-20261117-sidechat-r01/。旧r124及更早数字只保原切点；不能按恢复摘要中的旧handle重启、不能把文档完成写成当前源码通过。

原数据与dirty WIP归用户所有；按实际消费者复用已完成接线，特别是原上下文跨任务、正确owner/HITL、同子会话、流式批准/历史、SQLite去重与分页。与新设计不符的严格协议按需求变更收缩，不盲回滚或从头重做。

## 关联计划与本轮验证

当前交付依赖仍见delivery-map.md；driver-unification→agent-database-tools→storage-contracts→echo-agent-runtime→fresh-validation保持。原5活动计划高层Outcome不变，其中“目标验收”按本次新语义解释，“故障恢复”按中断后新执行接续，“一致备份”按包内应用数据，不再隐含机器证明/精确续跑/完整外部项目恢复。

精确路径见continuation-prompt.md。Plan身份与ready保持；原plan08及01/02/03不恢复。修订后用官方delivery-map/plan CLI重算绑定并校验；文档通过不代实现、功能、性能或依赖资格。本侧不创建新的宿主Goal、不向主会话发送消息、不派发子代理。

旧Design完整前像在本次证据目录，以下历史记录保留原切点，不能当作本次新保证或新资格。

## 历史切点记录（不作为当前实现或验收结论）

以下早先格式、源码和验收记录保持历史原义。与最新应用 DAG 退役相冲突的目标只在原切点成立，不能继续据此要求 Echo 建图或续签资格。


### 2026-11-15 格式7文档同步历史边界

当前Outcome保持，新增有界完整性与typed引用是原目标内闭合，不引入旧数据采用或新执行状态机。准确DDL平台核对为普通56+FTS虚表1/aux5（应用物理62，sqlite_sequence另计），Framework Full29/Core23/UserFull9/Core3；其验证只签文档/源结构。原2298P/1376P等r11前切点与TSscoped482P/类型lint0不能签本轮真实IPC、native活动或生产装配；新源码的编译修复、真实失败与未取得资格继续按独立回执记录。官网本轮不再次刷新，Framework dirty-source同步缺口仍保留。


## 2026-11-15 r15源契约与资格切点

Framework受测冻结输入r15无漂移：State格式7完整lib544通过/0失败，FTS live scopes原实际RED0P/3F→同命令GREEN3P/0F，Root sqlite,subagent完整lib1388通过/0失败/2原ignored，均按原receipt自然退出。Framework workspace libs no-default check-r02自然0但仍有一条dead_code警告（W1），不能签W0；fmt-r15自然0；这些只签各自原source/features，不是Framework全feature/应用新源最终门禁。原失败与旧数字保留原切点。

App Evidence同事务接线、Task current行绑定、Chat活动恢复和Tool/Trace作用域的后继源尚未取得新统一编译/完整域验收；TS r05真实r14 wire回放3通过只覆盖其已提供响应。r06新增scope与真实ref.field消费尚无最终新wire组合资格，不能继承r14或旧完整前端数字。新根/备份/性能、正式精确依赖采用/原gate、最终Review、真实GUI/Provider/手机/mainCI/发布继续独立，计划不标完成。

## 格式8本轮资格边界

State owner五源清单匹配，新增10条回归定义。Main本轮 `state-format8-tests-r01` 已自然0、554通过/0失败/0ignored；只签该State source/features切点。Root全历史/Store ABA反例已有实际tests-only RED：raw三项和history一项均自然101，原程序/源/raw保全，Root后继实现尚无GREEN。原格式7 State544/Root1388/no-default零警告等结果只保原受测切点，不续签格式8或新App。

r17 typecheck曾自然101/3错误，Main/Tool的源码修复尚未后继验证；r17 Task源审查PASS和其它修复只按原范围记录，不能合并成最终实现Review通过。新Tauri v2 exporter、TS真实新wire、App/GUI全量、新根/备份/性能、正式精确依赖与最终门禁/Review仍未取得。五计划保持ready，Outcome与ID不变；旧raw/失败/abandoned不追改，官网本轮不刷新。
