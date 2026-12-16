# r96：工作安排、Agent 调用与显式编排收敛

> 本报告保留 r96 原“普通协作加应用显式图”的开发切点；后继用户已在主会话确认采用应用 DAG 退役方向，本报告不再是当前执行来源。原源码、失败、r04文档资格和停点保全，当前采用记录见[无图方向接续](no-dag-adoption-r101.md)。

记录日期：2026-11-16。当前阶段为**功能开发中**。本报告是原 SQLite Goal 的执行映射与边界记录，不创建 Goal、不改变五份 Outcome/Plan 身份，也不表示新源码功能或性能已经通过。

## 执行依据与最近安全写窗

采用原 [续接入口](../continuation-prompt.md)、[设计](../design.md)、[Goal](../goal.md)、[表及身份映射](../chapters/01-数据库表设计.md)、[数据库工具合同](../chapters/02-Agent数据库开发与操作.md) 和 [交付映射](../plans/delivery-map.md)，活动来源仍是原 plan_04/05/06/07/08，生命周期均保持 ready。

r95 原默认配置代表性命令已经自然结束：严格复杂图与真实 Subagent 冷恢复 exact 测试为 1 通过、0 失败、0 ignored，原受测源码无漂移，程序、日志和源码绑定已保全。该结果仅属于 r95 原切点，不证明三层新关系或第二阶段完整功能通过。r96 进入写窗前重新记录唯一主目录、三仓 HEAD/分支/dirty/staged 状态以及准确 target/保留程序的 lsof reader 归零结果；原件位于主根 `.echo-semantic/local/sqlite-goal-20261113-r01/finalization-r01/relationship-model-r96/entry.json`。

后继写入按文件分配单一 writer，所有构建与测试由主会话协调冻结实际依赖。功能开发期间只做必要类型和定向正确性，不启动原性能队列；已有摘要复用与计时 WIP、真实失败和历史回执保留。

## 三层与当前源码映射

| 职责 | 既有生产组件及本轮收敛位置 | 当前差异和收敛方向 |
| --- | --- | --- |
| 普通工作安排 | 应用 `tasks/task_runtime/work_arrangement.rs`，原 TaskRuntimeStore/SQLite task_record；factory 普通 Todo 工具 | 原 TodoItem 继续可投影正式节点；新增普通 Todo 逐行当前事实不要求 executor、依赖、claim 或 SubagentRun，不驱动 DAG 或执行终态 |
| Agent/子会话与一次调用 | Framework `SubagentRegistry/Executor`、`agent_tool`、ExternalRunContext/ToolContext；应用 `agent_invocation_store.rs` | 角色定义、session/Agent 身份与每次 execution 分开；同子会话后续调用保持原角色、窗口和准入。普通调用不套用正式 SubagentRun 的强 task FK |
| 调用级原归属 | Framework `DelegationScope`；应用 `delegation_scope.rs`、`chat_resources.rs`、`agent_pool/admission.rs` | 在原接纳处显式捕获 owner，消费实际 selected definition；移除深层从全局投影注册或 Pool 弱引用重找 TaskRuntime owner 的兜底。孩子有自己的工具作用域，不将 guard 变成可读容器 |
| 显式编排 | 既有 TaskSpec/TaskExecution/TaskClaim、revisioned_runtime、TaskRuntime executor 与 domain_plugin | 唯一 DAG/claim/证据内核保持。TaskExecutor 区分 CurrentAgent 与 Subagent，规范化后复用原 agent_role；kind 继续管操作性质、工具、锁和证据。CurrentAgent 必须是本次原协调者 |
| GUI/IM/cron 及生产/测试装配 | 原 ConversationInput、AgentTurnDriver、ChatResources、AgentPool、factory | 保留三入口共享接纳/轻量 TaskRun 和各自适配；统一原 business runtime 绑定核对，并让子 factory 继承原 ConversationStore/RuntimeStateStore；不增加数据库或调度器 |
| 完成与结果 | `create_complex_task`、`agent_tool`、原 TaskRun/TaskExecution/Turn 与独立 delivery | 前台等待结果，后台 accepted；前台复杂运行以 settled 加真实 run_status 表达，失败细节保留。工具 success、父 Turn Completed 和 Todo completed 各有自己的含义，不能代正式验收 |

本表记录正在进行的实现和集成责任。普通子会话作为原协调 Agent 执行正式节点、所有实际入口的完整宿主绑定、父/子事件消费、冷恢复与完整前后端验证，仍需在最终源码上逐项闭合；不能因为类型已定义、测试夹具通过或某一严格图通过就宣布完成。

## 原存储复用与唯一当前权威

本轮复用 `echo_agent_task_record`，仅新增 `idx_task_record_identity(record_kind, record_id, run_id)` 点查索引，无新表、数据库或第二当前权威。字段和 reader/writer 映射已写入表章节的“普通工作安排与独立调用的当前行映射”。

- `work_todo`：主模型维护的普通 Todo，按原轻量 run/todo_id 与实体修订更新；不需要执行者或正式节点，不自动推进 Goal/调用。
- `agent_session`：稳定子会话、原 Agent 实体、角色和 conversation；首次实际父轻量 Run 为稳定存储 owner，后续父 Turn 点查原 owner，不双写会话权威。
- `agent_invocation`：一次 execution、原 session、实际父 run/execution、turn、真实状态/outcome 与结果引用；未绑定正式节点时关联保持缺席。
- `agent_invocation_result`：原结果正文 FK pin，调用当前行保存 content_id/长度/SHA；只有真实 envelope 时带可选 source_event_id，不从 execution_id 造事件来源。
- `session_active_invocation`：同一子会话的轻量准入指针，与 session 当前行同事务建立；接纳后续调用前核前次 call 已 settled 且 outcome 非 UNKNOWN，再以指针修订 CAS 更换。指针不复制终态；缺失、活动中、未知或引用损坏明确阻塞，冷开不清空或自动重跑。

各行绑定原数据库/代际、logical scope、scope generation、owner run 和身份；持久 scope_generation 精确取原 DB.product_data_generation，不持久宿主 receipt.host_generation 或用新 receipt 覆写旧 session，live receipt 仍在副作用前按原宿主代际核对。存储使用原 content codec、SHA、FK、短事务与实体修订 CAS。正式节点及其尝试仍由原 PlanTask/SubagentRun/claim 权威保存。当前行损坏、跨 scope/代际、错误来源或迟到冲突明确拒绝，不从历史、父最终文本或文件重放修补。

## 本次文档校验

原表章节更新后，官方校验先真实拒绝 plan_06/07/08 的过期章节摘要，原自然出口 1 保留。随后使用 Supreme 官方 `delivery-map.mjs revise/validate` 与 `plan-artifact.mjs revise/validate` 刷新原绑定；五份原计划及 map 后继 validate 均自然 0。对比确认原 artifact_id、Outcome、Todo、out_of_scope、引用、ready、正文、交付结果及依赖未变。

首轮官方 revise 的 stdin pipe 在本机得到真实 EAGAIN/1，原 stdout/stderr/receipt 保留；后继以普通文件 stdin（非 TTY）执行相同官方 CLI 自然 0，没有手算或手改 digest。完整记录在主根 `.echo-semantic/local/sqlite-goal-20261113-r01/finalization-r01/relationship-model-r96/docs/file-stdin-r04/plan-bindings-execution.json`。后继会话准入指针及持久/宿主代际区分更新后，分别通过同一官方 CLI 刷新/验证；原 r02/r03 的 0 与新章节导致的 stale/1 分别保留，不追改旧结果。该结果只签文档结构和绑定，不签代码、运行、备份或性能。

主根与两个相关子仓 AGENTS 的当前条款同步三层关系及验收顺序；历史授权、精确风险、原失败和证据没有改写。Framework 公开合同在 [ADR 0114](../../../../../echo-agent/docs/adr/0114-invocation-delegation-scope.md) 与 [工作安排和 Agent 调用](../../../../../echo-agent/docs/zh/task-agent-relations.md) 同步，应用显式执行者见 [ADR 0070](../../../../../echo-agent-cli/docs/zh/adr/0070-explicit-task-executors.md)。

官网仅最小修订现有中文能力源中“所有 Todo 都是只读图投影”的相反表述；`public/llms-full.txt` 等生成物及 dirty-source 正式同步门禁保持原边界，没有通过手改生成内容或旧 clean-source 结果签新发布。

## 继续完成与分阶段资格

第一阶段仍须完成全部必要生产接线与定向正确性，保普通聊天无图、主 Agent 更新 Todo、多委派/同子会话继续、前后台/消息/取消恢复；正式图的合法执行者、依赖、claim、产物、observed/review 与失败终态；GUI/IM/cron 原 scope/owner/工具/Trace/HITL/可信根不漂移。保预览/批准、历史/发送就绪、投递/cron、演进、Fork/Side/删除、三引擎工具与 Echo 身份。

功能闭合后固定源码、feature/profile 和程序来源，统一验证当前完整适用功能/静态/feature/示例/构建，以及真实 Rust JSON 到前端完整消费。隔离新根无内部 JSONL、同库事务失败、当前权威损坏、一致备份、外部资源清单、源路径不可用的独立进程恢复和坏备份拒绝都属于第二阶段功能验收；数据、来源、FK、终态或生命周期失败须返回修复。

第三阶段仅使用功能验收通过的稳定源码，在独立安静窗口执行原 1k/10k/100k、5,292,436 字节同形样本和原 5000 条 HTTP 混合压力，保全部 15/10/20 秒、HTTP/HITL/only-once 预算与断言。独立 5000 正确性不代原计时压力通过；记录准备、分项/整体耗时及 DB/索引/WAL/SHM/外部空间，改源先复验受影响功能。r95 及更早通过都不自动续签 r96。

本次没有新取得人工 GUI、真实 Provider、手机、SDKHost、精确 main CI 或 Git 交付资格；未 stage/commit/push/merge/发布、未改 SDK pin、未自动采用旧用户数据。最终精确 source/lock 风险裁决在所有可独立工作完成后另按原合同处理。
