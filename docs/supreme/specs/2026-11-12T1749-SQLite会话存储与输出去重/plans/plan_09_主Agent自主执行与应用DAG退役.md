---
schema_version: 4
slug: 2026-11-12T1749-SQLite会话存储与输出去重/plan_09
outcome:
  summary: Echo 以主 Agent、Todo 和按需委派组织工作，全部结构化业务采用 SQLite 当前状态与必要历史，移除应用通用 DAG 和内部
    JSONL，保留可靠执行、恢复与目标验收。
  acceptance:
    - GUI/IM/cron沿原共享运行时/AgentTurnDriver和SQLite
      owner，由主Agent安排Todo、直接工作或按需委派；一Todo多调用、同子会话继续与前后台控制真实可用，无应用DAG或默认内存旁路。
    - 原接纳捕获会话/工作区/数据库/可信根、工具/模型/权限/HITL及生命周期，显式传给实际模型任务；同可变session互斥、错目标/迟到隔离和工具物理收尾保持。
    - Run/ToolCall实际结果与状态由原执行路径直接保存，UI/Trace/通知consumer缺席不使已结束调用永久Running；结果保存失败如实提示可能效果/未保存，不自动重跑。
    - 主Agent根据真实工具/检查/review结果判断目标完成；取消普通Goal/Review封存证明、来源pin和通用completion
      gate硬门槛，接受模型判断可能出错，但不伪造检查通过或错误结果。
    - 重启恢复已保存记录与必要窗口，旧活动无实际owner时标中断并以新Run继续，不精确复活原调用或自动重发未知写入；简单稳定ID/唯一键处理实际入口重复。
    - 全部应用业务继续SQLite，无内部JSONL/全历史重放兜底；保聊天/长目标/消息/HITL/工具/附件/preview批准历史/Trace/投递/cron/演进/ForkSide删除/三引擎和Echo身份，给plan_06当前源码统一验收。
    - 批准Session/SessionTool和denial使用完整原DB/物理路径/代际/workspace/conversation/Rootchild/session/epoch身份；新Run稳定、删建隔代、跨DB同原始ID及独立copy/恢复copy隔离，默认factory
      child实际policy/service/HITL和同child新父Run链真实验证。
    - 删除重建后原普通producer base raw slot或canonical[tag,base,oneUUID] checkpoint
      family在新Run/continue/managed恢复导入/manual压缩完整消费；原产品会话/session/Run、初代/import与其它合法Task/Frame
      generation保，Retired不复活，不新增schema/anchor证明链。
    - 用桌面正常入口重开工具密集会话，先看到连续的用户输入和已确认最终回复。展开执行过程后能追溯原工具、审批和子智能体调用。浏览、展开与继续发送各有独立耗时和失败状态，按原冷打开正文可见不超过
      1 秒的目标取得人工结果。
out_of_scope:
  - 本次为已确认的个人桌面轻量设计修订；文档不等于实现。后继按实际安全写窗复用既有WIP和失败，不自动操作旧用户数据、GUI、SDK pin或Git交付。
  - Echo不建设应用DAG、通用Goal证明/全效果exactly-once、跨库/文件/网络事务或完整外部执行环境恢复。Framework
    独立公共合同继续验证。
  - 不保隐藏DAG/Workflow引擎，不建设严格模式的另一套Goal证明或全链路回执服务；不把设计简化当删除所有hash/CAS/claim/外部资源保护的授权。
  - 本次不采用旧用户数据或承诺旧schema/旧序列化兼容；必要最小DDL先同步表章节，复用既有成果，不把文档更新冒实现完成。
  - 不在功能闭合前增加性能优化/反复压力；原性能规模、预算和仍成立的数据/权限断言保留。
  - 不扩展workspace身份的AgentRuntime来直接compose整个全局应用；该原正向要求按用户A裁决取消并独立拒绝，不取消真实workspace
    Host的业务执行、Review、并发与原owner保护。
design_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/design.md
design_sections:
  - ref: design.md § 设计结论与授权边界
    digest: sha256:5816550f9061fcb4c8e9784e31632b4a467b544933bf36b692246eef22c93f7e
  - ref: design.md § 公开契约、依赖与正式文档
    digest: sha256:8a9a08707905aecb69651610ac041720b73a45d753611f05e4a1cdf8a830a831
  - ref: design.md § 目标行为与范围
    digest: sha256:de454ebb7706abbe8f891bbbc6397827147b55c24c593b16be45202da3e286b9
  - ref: design.md § 统一任务入口与轻量持久化
    digest: sha256:682b92830a979f20094a83dc4740508b8db52ca686ce2063c03cb4d392bce6fc
  - ref: design.md § 工作安排、Agent执行与目标验收
    digest: sha256:d0fb3f7f2e65346aee2c75119aa5d6cdc2755eb21c749dbabc7ec80e66f4cb49
  - ref: design.md § 数据库作用域与并发
    digest: sha256:fe51ac938d43684654f1514f98bb82d0853ef04109e17abc253b08f9ae0b9f33
  - ref: design.md § 业务表权威与状态恢复
    digest: sha256:ec82184a7e63eb1d0560b75e13c83f78f7d3617928c48cb51954e8beed54787b
  - ref: design.md § 历史分页与界面接纳
    digest: sha256:3499a8bc74b7c24de68a3a1048363ce2e24783d8cffe3b75ed3b260f4a61af4c
  - ref: design.md § Fork、删除与保留
    digest: sha256:f7fe00d9a33c76f84af4a1eff47adaa607eabec2935b4a7ab4bb70473afa44a5
  - ref: chapters/01-数据库表设计.md § 统一任务身份与存储归属
    digest: sha256:b0fc0f91931a5178b951d2fdaedf2a7d8a1bccc7c6af9ab3be23a27fececf2c6
  - ref: chapters/01-数据库表设计.md § 业务当前状态、历史与保留
    digest: sha256:35ca5be8cb9580586e523708bf66778e310552e419ecffea08601c61d50ab4dc
  - ref: chapters/03-主Agent执行与应用DAG退役.md § 决策、范围与明确代价
    digest: sha256:54c6c054a159df242f35967fc99e0d6fd5b405982563bd6c5c81acbfb8a71c0d
  - ref: chapters/03-主Agent执行与应用DAG退役.md § 目标实体与执行数据流
    digest: sha256:5887bf3eb9eaae251b586ba40c340c0eef27a5eb82a6d62d14781720e29392e8
  - ref: chapters/03-主Agent执行与应用DAG退役.md § 应用退役与 Framework 保留清单
    digest: sha256:cfa47c473ba590594fcadf7c74446a9b428a7732c13ec87d23e21fa321df4ced
  - ref: chapters/03-主Agent执行与应用DAG退役.md § 上下文、消息与人工介入
    digest: sha256:68f33dbafd71252eb5e982e530c35e89ab86da7190fba8a0c9b42a34a08b5a05
  - ref: chapters/03-主Agent执行与应用DAG退役.md § 目标验收与失败恢复
    digest: sha256:8e1f905de3fe43983a5684f4f3f14a9a963512d67de212af805d7f4b1fb2dc2e
  - ref: chapters/03-主Agent执行与应用DAG退役.md § SQLite 当前状态与新格式边界
    digest: sha256:1ffb287db544d9ec0eebeba65a3d35b2d27281bf334114140be0a8a4c635a01c
  - ref: chapters/03-主Agent执行与应用DAG退役.md § 功能与性能验收的保留和替代
    digest: sha256:32d1df8e565909ae2a36c04cb3242b3957b5e4998050da5e699d344894b444a7
  - ref: design.md § 会话批准与拒绝的完整身份
    digest: sha256:55e691ebc580fa0c2f8c230649dd12941f43dbb3a45a3ac2066a1a72f23d3c4c
  - ref: chapters/03-主Agent执行与应用DAG退役.md § 原会话批准、拒绝与默认 child 消费
    digest: sha256:025c5b6abc268db177cc4d435efc3ab0b8e89e848dc0e5bc9ab5fdaae2f52767
  - ref: chapters/01-数据库表设计.md § 会话权限身份的现有字段映射
    digest: sha256:0ecd724f0da1410a3ab4bd0d7b0f86cceafc66dcc0e2e0f0d50656e20bd649a9
  - ref: design.md § 重建后的 runtime generation 与兼容入口
    digest: sha256:d1346fdc58f2084e5832869fb0c4775545e9ff0caf6623f6bb48e82362f51ae7
  - ref: chapters/01-数据库表设计.md § 重建会话的 checkpoint generation 映射
    digest: sha256:c920afa0743aa4cb8f36b80bf8a3695081e9221f40952e4d43b811482ecf0d86
  - ref: chapters/03-主Agent执行与应用DAG退役.md § 普通 Root 重建、恢复与压缩的同 generation 消费
    digest: sha256:3b3a65e9dd54942e880a91824dbafec185abf1365f5c5a05944a42a0c93f26c3
  - ref: design.md § 按模型调用保存会话
    digest: sha256:96f2e32354dcfd3022ce96933044662d19b929229e017286a2a85dcaaf54b405
  - ref: chapters/01-数据库表设计.md § 按调用保存的读写范围
    digest: sha256:4c3fdf4be554aec055d7f011da9bb0ab129cdeeba118ea48d63847ae36debf92
delivery_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/plans/delivery-map.md#echo-agent-runtime
todos:
  - id: retire-app-graph-consumers
    summary: 从全部应用入口解除正式图消费，保留原共享运行机制。
    files:
      - echo-agent-cli/echo-agent-app-core/src/tasks/
      - echo-agent-cli/echo-agent-app-core/src/infra/factory.rs
      - echo-agent-cli/echo-agent-app-core/src/plugin_components.rs
      - echo-agent-cli/echo-agent-app-core/src/tool_exposure.rs
      - echo-agent-cli/src/tauri/commands/task_runtime.rs
      - echo-agent-cli/web-frontend/src/components/task/
      - echo-agent-cli/web-frontend/src/stores/taskRuntimeStore.ts
    acceptance:
      - 按真实producer/consumer区分复用、收缩、退出与Framework独立能力；移除应用图工具/Schema/搜索提示/IPC/UI/图恢复和所有默认内存旁路，不按tasks目录批量删除。
      - 普通Goal路径退出GoalToolStart/Source、Review input/result/head、artifact
        pin和通用封存验收/恢复协议，不另保隐藏严格模式；测试/review/产物继续为普通真实调用结果。
      - 主模型方案/Todo不产生依赖/执行者/claim；领域方案正文沿原规则，可执行DAG插件明确不支持；角色/工具/深度与必要保护继续。
  - id: direct-work-and-goal-verification
    summary: 主Agent依据真实结果判断完成，原执行路径直接保存Run与ToolCall结果。
    files:
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/
      - echo-agent-cli/echo-agent-app-core/src/chat_driver.rs
      - echo-agent-cli/echo-agent-app-core/src/conversation_input.rs
      - echo-agent-cli/echo-agent-app-core/src/scheduler/
      - echo-agent-cli/echo-agent-app-core/src/channel_runtime/
      - echo-agent-cli/echo-agent-app-core/src/tool_execution_projection.rs
      - echo-agent-cli/echo-agent-app-core/src/subagent_event_projection.rs
    acceptance:
      - 主模型可直接执行/多次委派并读取结果更新Todo；用户要求的测试/review应实际运行，保存真实退出码/错误/输出摘要，Goal完成明确为模型判断而非机器证明。
      - 真实工具/child完成由原调用回调/收尾直接写原Run/ToolRepo，不经UI/Trace/异步projection
        ready-proof才能结束；同事实只一原写路径，事件仅通知，不双写权威。
      - 副作用前仅核原执行有效性、取消、目标/工作目录/数据库和权限/HITL，不再强制Goal修订/物理开始pin同事务作为普通工具准入。
      - 输入登记失败不启动；结果保存失败明确可能效果和未保存；Run结束、Todo/Goal判断、检查结论与送达分别展示，不将普通工具错误后父Turn正常回复错误地当Goal通过。
      - 普通Todo以原conversation_id为会话作用域，在同一SQLite数据库scope内跨新Run继续读取和更新；Interrupted旧Run保持只读终态，不复制Todo或回填工具结果。
      - 运行方式与调用关系独立：普通Root、长Run
        Root按原DB/scope、Run、会话、有限Turn、消息与独立execution校验，复用Root/HITL；合法child核实际admission/session/parent/lineage，损坏身份明确拒且不从Root失败落入child。
      - 顺序波次steer/cancel后明确未准入调用的规范化合成结果由原执行路径先保存再交付，一次逻辑终态不重复回调；已准入缺原outcome与ExecutionNotSettled不伪造终态。
  - id: ordinary-delegation-lifecycle
    summary: 闭合普通子会话、多次调用和后台控制及HITL真实链路。
    files:
      - echo-agent-cli/echo-agent-app-core/src/delegation_scope.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_resources.rs
      - echo-agent-cli/echo-agent-app-core/src/agent_pool/
      - echo-agent-cli/echo-agent-app-core/src/agent_control.rs
      - echo-agent-cli/echo-agent-app-core/src/hitl/
      - echo-agent-cli/src/tauri/commands/chat.rs
      - echo-agent-cli/web-frontend/src/hooks/
      - echo-agent/src/agent/subagent/
      - echo-agent-cli/echo-agent-app-core/src/runtime.rs
      - echo-agent-cli/echo-agent-app-core/src/workspace/runtime.rs
      - echo-agent-cli/echo-agent-app-core/src/state/app_state.rs
      - echo-agent-cli/echo-agent-app-core/src/infra/factory.rs
      - echo-agent-cli/echo-agent-app-core/src/manual_compression.rs
      - echo-agent-cli/echo-agent-app-core/src/managed_conversation.rs
    acceptance:
      - 生产和集成复用真实装配捕获一次原owner及生命周期，child有自己的session/window/执行身份，不借父responder或当前焦点/Pool弱引用/guard取服务。
      - 同子会话可多次新调用且保前文/隔离，活动会话使用原互斥；实际前后台可发现、消息/等待/取消/暂停，队列accepted不冒已消费或完成。
      - 进程重启后恢复已保存记录，已无活跃owner的旧调用标中断，以新Run继续；不恢复旧future或盲目重发效果未知写入，活进程取消仍等待物理结束。
      - 主/子HITL保原request归属、统一呈现与精确有效回复，不重复配对/批准/结算；迟到/取消/重开回复不授另一调用权限，无人值守按原策略而非自动批准。
      - 输入、IM
        message、cron触发、HITL回复仅使用必要稳定ID/唯一键去重；不为全部控制/进度更新建立摘要回执与普遍exactly-once协议。
      - global入口以首次启动cwd捕获scope，数据根/数据库/项目目标分别绑定；workspace由原注册Host持自有primary/pool，不借global模型代理。workspace
        Runtime直接compose整个应用明确拒绝，原资源沿原owner结算，不重标scope或另造库。
      - 同workspace两个独立conversation实际同时执行，分别消费自己的模型上下文、会话Todo、Run与真实结果；一方取消/HITL回复/迟到响应不影响另一方，共享服务只消费原捕获身份，同可变session原互斥保持。
      - 工作区业务Review正控改走真实注册Host及自有primary/pool，保原数据库、数据与生命周期；真实生产owner/scope/并发缺陷继续修，不能通过重标global或弱化断言代替。
      - Echo原scope回调核原owner/context与producer Live pin，opaque
        key包含原workspace/scope、DBid/产品代际、原canonical native
        DB路径字节、Root/child、原conversation/child
        session/epoch；不读全局目录，不由cwd/项目或焦点推导数据库，不以Run/Turn/transport切碎同会话。原库与不同物理路径copy/独立恢复copy隔离。
      - 沿原readonly/writer默认factory及Pool实际配齐并消费原permission policy/service/child
        HITL，保持role/工具/深度/mode/rules及session/window/parent/lineage；同child跨新父Run保批准/拒绝历史，Root/child/取消互不串用。不能以PermissionService=None或专用手工注入服务fixture代默认装配。
      - 已确认的无关B构造和deferred本地mode镜像修复保留，不清A有效批准；真实policy/授权边界改变仍按原失效规则。缺pin/非Live/epoch变更先拒绝、原pin不换签，普通revision变化不误清会话状态；回调无新IO且guard仍只保活/校验身份。
      - 普通Root从原producer捕获的base slot及完整canonical[tag,base,一次opaqueUUID]
        family在原scope/index/typed Managed
        checkpoint选唯一ordinary候选；其它合法Task/Run/Frame
        generation保留且不计ordinary冲突，不按profile/名字/仅前缀/排序猜。初代/合法import原ID保，同family
        import推进epoch不换key；pending/损坏/多ordinary/UNKNOWN不当空会话。
      - 完整退休记录匹配前一代且当前 Live、旧普通 key 为 Retired 并且无当前普通 family 时首次选新 checkpoint
        key，经原pre-model
        CAS/index持久，后继newRun/continue/restore/manual复用；不改rawconv/session/childS/Run、不每Run新UUID、不加anchor/sourceDigest/历史重证。恢复/导入原load/pending/locator/checkpoint/projection/CAS同ID并用已批准resume入口；manual用原flow和新invocation入口，原IO
        receipt/取消/物理await不丢。
      - 完整内部 checkpoint 编号在会话创建前拒绝。独立 Framework checkpoint 已经打开新 scope
        时，使用原库前一代完整退休记录验证身份，保留独立 checkpoint。缺失或冲突明确拒绝。
      - App从原DB/IO owner做必要authority/scope index/typed
        checkpoint装配读取，优先复用已取得值并记录候选代次数/实际耗时；不称O(1)/全链零IO，不建缓存目录/表。permission
        callback和原producer epoch pin仍零新IO/不换pin；runtime family不作为权限或session身份。
  - id: current-tables-without-graph
    summary: 收敛SQLite业务当前状态与必要短事务，移除Echo非必要证明/回执协议。
    files:
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/work_arrangement.rs
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/agent_invocation_store.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/
      - echo-agent-cli/echo-agent-app-core/src/workspace/
      - echo-agent-cli/echo-agent-app-core/src/state/
      - echo-agent/echo-state/src/sqlite/
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/mod.rs
      - echo-agent-cli/echo-agent-app-core/src/conversation_deletion.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_driver.rs
      - echo-agent-cli/echo-agent-app-core/src/channel_runtime.rs
      - echo-agent-cli/echo-agent-app-core/src/channel_runtime/
      - echo-agent-cli/echo-agent-app-core/src/tool_execution/
      - echo-agent-cli/echo-agent-app-core/src/chat_preview.rs
    acceptance:
      - 按表章节当前轻量映射复用conversation/Run/ToolCall/Todo/HITL等载体，逐项处置图和Goal证明记录；旧DDL只是库存，必要最小字段/格式变化先同步，不自动迁旧数据。
      - 保内容去重、有界页面、真实类型/原始批准/opaque数据、必要FK/唯一键及消息/结果状态的本地短事务；仅实际并发保护或独立公开合同所需CAS/lease/hash继续，不通用化强证明。
      - 新根各域无内部JSONL或全历史重放兜底，不双写两个权威；删除与仍被会话/窗口/Fork引用的内容保护保持，外部文件/网络不冒SQLite原子事务。
      - 以echo_agent_work_todo唯一保存(conversation_id,todo_id)，同一用户会话的并发Run不得复制清单；不同数据库/workspace隔离，会话删除按原聚合清理，内容仍用原content
        pool和普通短事务。
      - 显式create沿原identity lock→删除admission→handoff guard，在真实Deleted
        epoch上CAS重建并核更高Live；普通ensure不自动复活，未完整删除/迟到/冲突保原拒绝。原runtime
        Retired/scope/index/CAS权威保持，不新DDL/目的表或重证链；现有Tombstoned101原失败保留，后继阶段not_reached不补签。
      - 同一输入只接纳一次，模型文本按一次调用合并，思考按完整块保存。每次实际工具尝试有独立身份，结果只保存一次。并发返回、重复通知和真实重试分别核对。
      - 运行期增量由原执行在内存中合并和预览。先切换历史、Fork、Side、晚到确认和
        IM，再停普通分片的聊天日志、发布索引、展示见证、正文引用、IM pending 和后台备注。Trace、快照与备份不持久化普通增量。
      - 必要阶段按原 owner 提交稳定消息、状态和窗口引用。重启标记无主活跃记录中断，在新 Run 接续，未知写入不自动重试。
  - id: conversation-navigation-without-message-counts
    summary: 侧栏、归档和搜索使用会话摘要，工作空间切换复用原切换回执。
    files:
      - echo-agent/echo-core/src/memory/conversation.rs
      - echo-agent/echo-state/src/memory/sqlite_conversation.rs
      - echo-agent-cli/src/tauri/commands/conversations.rs
      - echo-agent-cli/src/tauri/commands/workspace.rs
      - echo-agent-cli/web-frontend/src/components/layout/LeftSidebar.tsx
      - echo-agent-cli/web-frontend/src/components/sessions/ArchivedConversationsPanel.tsx
      - echo-agent-cli/web-frontend/src/stores/conversationStore.ts
      - echo-agent-cli/web-frontend/src/stores/workspaceStore.ts
      - echo-agent-cli/web-frontend/src/api/endpoints.ts
      - echo-agent-cli/web-frontend/src/types/api.ts
    acceptance:
      - 摘要携带会话身份、标题、更新时间与已有归档和支线信息。SQLite
        的列表与搜索语句省略逐会话消息计数。原正文搜索的命中范围与结果顺序保持，搜索命中工具正文时按原权限和可见性导航。
      - 工作空间切换省略仅供 debug_conversation_count 的完整会话列表查询。通过实际 IPC 和 SQL
        记录核对列表、搜索与切换，无逐会话 COUNT(*) 和调试列表附加查询。
      - 最近任务、搜索、工作空间和归档界面均省略消息数。独立 Framework
        计数接口、历史冻结边界和恢复回执按各自语义保留计数。主会话、用户支线与顶部子智能体导航分别验证。
  - id: visible-dialogue-history-page
    summary: 冷打开和向上翻页使用同一轻量轮次页，直接返回可见用户输入、已确认最终回复和实际轮次状态。
    files:
      - echo-agent-cli/src/tauri/commands/conversations.rs
      - echo-agent-cli/src/tauri/commands/conversations_history.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/chat_event_store.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/native_display.rs
      - echo-agent/echo-state/src/memory/sqlite_conversation_history.rs
      - echo-agent-cli/web-frontend/src/api/endpoints.ts
      - echo-agent-cli/web-frontend/src/stores/conversationStore.ts
      - echo-agent-cli/web-frontend/src/components/chat/ConversationTimeline.tsx
    acceptance:
      - 复用当前作用域、冻结快照和排他 keyset 游标。按真实用户输入的顺序选取最近可见轮次，复用 chat_turn
        的会话定位和已保存的输入关联。通过消息主键或来源索引点查原用户正文与已确认的最终回复。普通输入、排队后接纳与 steer
        复用各自原关联，回合状态行和重复执行行不能被算成新的用户输入。
      - 最终回复复用已有发布来源与核验规则，保留已确认正文、来源缺失、等待、失败、取消和中断等真实结果。当前格式已有会话用有界查询取得仍可验证的记录。查不到精确对应项时只对受影响轮次标明缺失，禁止用最新
        assistant 文本或根轮次相同推定最终回复。
      - 响应只传一次页级快照和作用域。每轮以稳定身份携带用户输入、最终回复的正文或续读引用、原状态和过程入口。按最终编码字节预算装页，整页不超过原
        512 KiB。超长可见正文用原字节数及 SHA 引用续读。继续页从实际返回的最早轮次续读，便于验证追加尾部后无漏、无重及滚动定位稳定。
      - 首开及普通翻页均不调用执行详情、工具摘要、用量统计或模型窗口恢复。采集原 IPC 调用与 SQL
        足迹验证首显没有逐消息补读或过程表扫描。等价受控夹具覆盖 149 条消息、密集工具输出及三次子调用，最近问题和最终回答先可见。
      - 使用三轮 IM、一轮定时任务和一轮页面输入验证每条原问题和唯一对应回复。按消息读取已确认正文，折叠执行过程不影响结果，打开历史无需重放分片。
  - id: expand-history-execution-on-demand
    summary: 执行过程按原轮次和执行身份分页，点击具体条目再读取原件。
    files:
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/native_display_activity.rs
      - echo-agent-cli/src/tauri/commands/conversations_history_display.rs
      - echo-agent-cli/src/tauri/commands/tool_executions.rs
      - echo-agent-cli/web-frontend/src/lib/nativeHistoryRead.ts
      - echo-agent-cli/web-frontend/src/lib/nativePresentation.ts
      - echo-agent-cli/web-frontend/src/stores/conversationStore.ts
      - echo-agent-cli/web-frontend/src/components/chat/ConversationTimeline.tsx
    acceptance:
      - 点击执行过程才按确定的原轮次、执行和快照批量取活动摘要与工具状态。复用原工具输出、参数、推理和资源引用，点单项时再读原字节。翻页以实际活动位置推进。同一快照下的重复展开可复用已读数据或合并同一在途读。
      - 同一根轮次内的多个执行分别读取活动。后端按与前端一致的具体执行归属分类，只有根归属的活动由会话级入口去重展示。保留来源拒绝和真实未知状态，坏记录不覆盖已确认正文或无关活动。
      - 展开后再折叠、切换 A→B→A 或删除重建时，原加载结果只在所属会话和快照仍有效时发布。迟到或跨作用域数据进入隔离路径。顶部子智能体查询及活跃
        HITL 沿原独立入口验证。
  - id: restore-history-context-on-first-send
    summary: 普通浏览直接进入历史，首次发送以原检查点和发送准入恢复上下文。
    files:
      - echo-agent-cli/src/tauri/commands/conversations.rs
      - echo-agent-cli/echo-agent-app-core/src/managed_conversation.rs
      - echo-agent-cli/web-frontend/src/stores/conversationStore.ts
      - echo-agent-cli/web-frontend/src/components/chat/ChatPanel.tsx
      - echo-agent-cli/web-frontend/src/hooks/useTauriChat.ts
    acceptance:
      - 用户可在历史打开后输入草稿。首次提交复用原 scope、快照及模型窗口恢复，取得可发送回执后交给原发送路径。并发提交只共享同一恢复工作，发送按原
        input 身份和防重逻辑执行。
      - 记录正常首次发送、恢复失败后重试、等待时切会话或取消、以及已有活跃轮次四类真实路径。失败保留草稿，旧恢复回执不能授权新会话发送。Fork、Side、历史重发和需要恢复的入口沿各自原接纳顺序验证。
  - id: product-consumers-and-assertion-mapping
    summary: 同步真实前后端消费、文档和退役用例映射后进入统一验收。
    files:
      - echo-agent-cli/web-frontend/
      - echo-agent-cli/echo-agent-app-core/tests/
      - echo-agent-cli/docs/zh/
      - echo-agent/docs/
      - echo-agent/echo-agent-learning/
      - echo-website/
      - AGENTS.md
      - echo-agent/AGENTS.md
      - echo-agent-cli/AGENTS.md
    acceptance:
      - GUI、IM、cron 和子 Agent 使用同一格式 11 装配提交消息、Run、工具尝试及
        HITL。以不同传输粒度重放同一逻辑输出，对照持久业务记录与公开边界。按格式 10 表及控制类型逐项核对替代接口后退役旧发布链。
      - 重连、投递、Fork／Side、导入导出、删除重建、引用回收与新根恢复消费同一套记录。新根禁用旧格式采用，旧 epoch 的迟到写必须拒绝。
      - 当前Rust
        JSON进入原transport/store/hook/组件；工作判断/运行/送达不混态，preview的未批准/受限类别/reset/迟到/发送就绪继续原合同，日志详情可读且不假完整。
      - 旧用例/源码/失败逐条记仍成立、用户取消/替代、Framework独立合同；证明链退出不等修绿，owner/数据/权限/真实HTTP/HITL/必要去重和性能预算不减，不批量skip/ignore。
      - 同步中文正式说明/ADR/示例/官网及主根/子仓规则，明确模型误判、中断后新执行与默认应用备份的代价；当前源定向正确性后交plan_06统一功能/备份/性能，不提前completed。
artifact_id: plan:df5f54c5-9850-4ee8-8632-6e025923eda9
lifecycle: ready
---
## Notes

冷历史切片以受控工具密集会话为基线。上一轮读取 50 条原生消息时，单计展示元数据已有 639,897 B；17 项分页回归覆盖了超限缩页和连续翻页。本轮需复现真实首屏、受控用量和过程展开，保留这些原切点的字节与结果。

读路径按用户动作分开。侧栏只发摘要列表请求。点会话发一次轮次页请求，翻页使用其冻结快照和游标。点过程发原轮次活动页请求，点条目再发原字段读取请求。点发送触发模型窗口恢复。首版轮次页建议最多 20 轮，沿 512 KiB 上限装页，以受控样本实际响应大小和首显耗时验证该参数。

先在同一受控快照上取得优化前的阶段耗时和查询数，用相同构建配置测优化后结果。分别记录 SQLite 选页、组装及序列化、IPC 字节数、首个正文可见、过程展开首屏和恢复就绪。另记打开及普通翻页触发的过程详情数、重复读页数，以及首次发送请求数。现有 Plan 06 继续承担功能闭合后的原规模性能验收。

当前实现按消息序号和冻结快照选取对话页，并按原发布事实核验最终回复。后续按完整轮次分页需要把输入接纳的原 turn ID 关联到用户正文的持久消息主键。当前 ConversationInputReceipt 保留输入 ID 和 turn ID，正文行保留消息主键和序号，TranscriptProjectionSettlement 对外提供批次和代次。普通输入、排队输入及 steer 的逐条关联仍需从各自的保存路径接通。受控 149 条消息的 SQL 和 IPC 足迹，以及真实桌面首屏 ≤1 秒，仍待验收。

格式 9 退役 `echo_agent_history_entry`、`echo_agent_retention_ref` 和重复的 `idx_chat_publication_conversation`。新库的发布记录点查和有序列表使用现有复合主键。当前表目录记录实际 DDL，统一恢复与性能验收仍由 Plan 06 承接。

2026-11-22用户A已批准两兼容runtime入口及必要接线验收：旧合法default/初代/import保持，错hydrated窗口写明确拒绝；普通Root原base slot或canonical checkpoint family复用原CAS/index，其它合法Task/Frame generation保留，不加anchor证明链/表。原Outcome/身份/依赖/ready及旧源码失败不变；显式create真实Tombstoned101后继not_reached，r180局部25P/84P/14P不签新增源码。

2026-11-21会话权限身份修订：用户已明确批准DB内唯一/跨DB同原始ID独立、跨新Run稳定/删除重建新epoch、批准与denial同完整身份、原producer实际pin及最小ToolExecutionScope默认回调、物理copy/独立恢复copy隔离和默认child真实policy/service/HITL验收。原Outcome/ID/交付引用/依赖/ready保持；本次文档及官方绑定校验不签业务实现或运行通过。

2026-11-17当前修订：原高层Outcome、artifact_id、交付引用、依赖和ready保持；“目标验收”按主Agent基于真实结果判断，“故障恢复”按中断后新Run接续，“一致备份”按包内应用数据解释。本轮只改文档/机读验收与设计绑定，不签实现或任何运行资格。严格证明/精确续跑/外部项目完整恢复已由用户确认退出；旧失败仍保。

### 历史Notes（仅原切点，非本次新增保证）

用户于2026-11-16明确确认Echo应用退出通用DAG。本计划为已改变的应用Outcome创建新身份，承接原SQLite Goal既有可复用成果；plan_08保留原结果并abandoned，不能据编号从头重做或丢WIP/真实失败。先当前功能开发与定向正确性，固定源统一功能和备份后才由plan_06执行性能。Framework独立可选DAG、精确依赖/用户数据/SDK/GUI/Git边界不扩张。

### 2026-12-07 格式 11 的应用接线

AppCore 部分接纳和装配入口已通过 SQLite 事务参与者复用原数据库。格式 11 的紧凑 transcript 目前由隔离测试入口构造。计划剩余工作是完善应用物理表、把原执行保存和窗口恢复接到该格式，并完成历史、渠道、删除、导入导出及备份的整套切换。

### 2026-12-10 格式 11 切换进度

现有生产新根装配已开启格式 11，并共用 transcript、模型窗口和应用 SQLite owner。完整历史、Fork 与晚到补认仍引用原发布见证。会话列表已增加有界续页，Side 状态读取按当前页父会话收敛，导出的原生字段和前端唯一调用来源合并已有当前 wire 回归。退役前仍需把逐片聊天日志和后台运行写入移入活跃 owner 的有界缓冲，补齐消息与 checkpoint 内容引用回收，并用当前源码重新生成 Rust wire。状态保持 `ready`。[验收切点](../reports/schema-and-history-loading-review-20261204.md#2026-12-10-新根生产与历史载体回执)

### 2026-12-11 流式恢复进度

GUI 重连已从原活跃 owner 接回有界预览。共用格式 11 owner 的主执行不再重复写入未封口片段的 TaskRuntime Notes。IM 将同批次同正文的 pending 更新合为一次。聊天流仍保存逐片发布见证供完整历史、Fork 和晚到正文补认使用，IM 未封口正文仍随批次入库。须完成这些读写切换及两种传输粒度的逐表增量验收后才能退役。状态保持 `ready`。[实施记录](../reports/schema-and-history-loading-review-20261204.md#2026-12-11-默认启动与流式恢复)
