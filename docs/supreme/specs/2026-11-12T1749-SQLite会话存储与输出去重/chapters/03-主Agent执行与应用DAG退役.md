# 主 Agent 执行、应用 DAG 退役与个人桌面简化

## 决策、范围与明确代价

2026-11-16确认Echo应用退出DAG，2026-11-17在同一原Goal内进一步确认个人桌面简化：主模型依据真实结果判断完成；崩溃后中断并以新执行接续；默认备份应用数据而非完整外部项目环境。本章取代旧通用Goal证据协议、普遍操作幂等证明和精确冷续跑的应用要求，Framework独立可选DAG不变。

接受模型判断可能有误、未保存流尾可能丢失、外部效果结果不明需检查、外部环境不随默认备份恢复。仍须如实展示失败，防串会话/写错项目、重复副作用、数据丢失和未经授权操作；这些不是多用户安全隔离问题。

## 目标实体与执行数据流

| 实体 | 轻量职责 |
| --- | --- |
| 会话/子会话 | 消息、角色、上下文与父子关系；同session可多次工作 |
| Run | 一次主/子实际工作，原输入/父调用/来源、状态、结果和错误 |
| ToolCall | 原工具ID、参数、实际结果/退出码、错误和输出引用 |
| Todo/目标说明 | 按conversation共享跨Run的会话工作清单；完成是工作判断，不产生图或机器证明 |
| HITL/投递/cron | 原请求、回复/送达/触发事实，稳定ID作必要入口去重 |

优先复用已有业务表与Framework类型；不要求每种内部Turn/attempt再建独立持久化审批状态机。原接纳→真实模型/工具/普通委派→执行路径直接保存结果与状态→通知UI/Trace。通知消费者缺失不能使已结束工具永久Running，也不另加ready-proof协议掩盖耦合。

## 应用退役与 Framework 保留清单

Echo退役图工具、PlanTask/依赖/图claim、隐藏DAG、图自动重试/恢复、图IPC/UI与默认内存旁路；进一步收缩普通Goal completion gate、goal_tool_start/source、Review input/result/head、artifact来源pin、逐操作digest/replay receipt和精确原调用续跑。

保留主/子会话、轻量Run、工具、消息/等待/取消/暂停、权限深度、HITL、原物理收尾、会话窗口、SQLite/内容与历史、所有其它既有产品功能。Framework原独立DAG、合理存储选项及其严格合同不删除。requires_plan的方案正文沿原规则，需要可执行图的插件在Echo明确不支持。

## 上下文、消息与人工介入

接纳一次捕获工作区/会话/实际数据库、工作目录/可信根、工具、模型、权限/HITL与生命周期；后续不跟GUI焦点或全局登记重选。必要取消/目标/权限在副作用前检查，不以Goal修订或证据标记作为普通工具准入前提。同一可变session沿原互斥；稳定输入/消息/cron/request ID与必要唯一键处理常见重复，不承诺外部恰好一次。

主子调用各自拥有HITL请求；统一GUI/IM呈现并按原ID回复。业务澄清由主模型协调，工具批准不借父请求伪造授权；迟到/重复/已取消回复不作用于另一调用。无交互传输或无人值守按原策略报不可用/等待，不自动批准或跳当前窗口。

### global primary、workspace host 与同工作区并发

2026-11-20 用户已选择 A：global primary 负责全局应用组合，global scope/执行根取首次启动 cwd；workspace 由原注册 Host/WorkspaceResources/执行装配持有自己的 primary/pool、数据库和代际，不以 global 模型代理。数据库、产品数据根和项目执行目标分别绑定，不从其中一个推导另一个。

同一 workspace 的不同 conversation 是可同时工作的独立会话，实际模型窗口、普通 Todo、Run、取消和 HITL 归属分别保持。共享 command、Review、Trace、投递与其它服务必须消费本次捕获的会话/执行身份，不能用 GUI 焦点或共享服务推断原 owner；同一可变 session 仍沿原互斥。

workspace 身份的 AgentRuntime 直接 compose 整个应用明确不支持，原正向要求取消并由入口独立拒绝；不重标 global、补假 owner 或创建替代库。工作区业务 Review 正控改走原真实注册 Host、自有 primary/pool，保原数据、owner及生命周期。当前路径发现生产缺陷继续修，不将 scope/并发/数据错误归入已取消要求。

### 原会话批准、拒绝与默认 child 消费

2026-11-21 用户已确认 Design“会话批准与拒绝的完整身份”：DB 内 conversation 唯一，跨 DB 同原始 ID 独立；同一 session 跨新 Run 稳定、删除重建新 epoch。批准与 denial 共用原 workspace/数据库身份/产品代际/canonical native DB 路径、Root/child、原 conversation/child session 和真实 epoch；Framework 只组合 opaque namespace 与原 agent_name。原库、不同物理位置的 copy 及独立恢复 copy 不能共用授权，cwd、项目目标和数据根仍分别绑定。

真实执行沿原成功 producer 取得 Live authority 后固定本次 pin，ToolExecutionScope 的最小同步 callback 只检查/编码原值；不新增 IO、补取新 epoch 或把已失效执行改绑新代。普通 revision 推进不清会话有效状态；SQL 绑定缺 pin、非 Live 或 epoch 不符在缓存/HITL/效果前拒绝，独立 standalone 默认 None 保持原合同。原 `before_effect`、准入/取消、mode/rules、工具和角色边界继续独立执行，namespace 不等于批准，guard 不承担服务读取。

默认 readonly/writer factory-backed child 必须由原 factory/Pool/宿主真实传递和消费 permission policy/service 与自己的 HITL；不能将 `PermissionService=None` 路径误称已获得 SessionTool/denial 隔离，也不能用手工注入父服务的专用 fixture 代替默认装配。保原 child 的 role/工具/深度、session/window、parent/lineage 和物理收尾；同 child 在新父 Run 中沿原会话继续，批准/拒绝与其它 Root/child 相互独立。已修的无关 B 构造与 deferred mode 镜像不误清 A 保持；真实 policy/授权边界改变沿原失效合同。此为已批准实现与验收要求，当前未由本文取得运行资格。

### 普通 Root 重建、恢复与压缩的同 generation 消费

2026-11-22 用户批准两个兼容 Framework 入口：`resume_from_state_store_for_runtime(&str)`、`force_compress_context_with_invocation(focus, &AgentInvocationContext)`。旧合法 default/standalone/File/InMemory 与原 None 返回保持；原已 hydrate B 却以 A 保存的错误跨窗路径明确拒绝，不能按 revision 同值放行。它们不改产品会话/session/child S，不启动假 Turn，不将 Framework 恢复/压缩核心复制到 App。

原普通 producer 从捕获的 base raw slot 与其 canonical `[App-normal-root-generation-tag, 原 captured base, 一次 opaque UUID]` family 选择 checkpoint，沿原 scope index 和 checkpoint 核对完整编码、owner 与 generation。显式创建在写入前拒绝完整内部编号。初代及合法 import 保留原 ID。完整删除后，原库前一代退休记录须匹配当前 Live 会话。原 scope 可以仍为 Tombstoned，或已由独立 Framework generation 在新 epoch 打开。旧普通 slot 已退休且无当前普通 family 时，由原 pre-model checkpoint CAS 和 index 持久化新 key。其它合法 Task、Run 或 Framework generation 保留原绑定。多候选、损坏、pending 和未知状态沿原路径明确处理。

普通 GUI/IM/chat、新 Run 与 conversation continuation 在原共享 driver 消费该 ID；显式 managed 恢复/导入的 load、pending settle、locator、checkpoint/projection/CAS 与最终恢复必须一致。恢复新入口复用原 close admission/cancel、execution mutex、preparation owner、reconcile/hydration，沿 snapshot 有效 scope/runtime 取原 checkpoint；load-only 不调用模型/工具/投递。旧独立 Run/长 Root 保它实际 producer 捕获的 runtime ID，不能按名字或运行方式把它合并到普通 family。

手动压缩沿原 App foreground/Pool/ProductDataIo flow/IO receipt 选择同 ID，调用新 invocation 入口；显式 override 在任何 hook/trace/save/provider 前取原 execution mutex，锁内以真实现成 typed scope/runtime 来源核当前窗口原 scope 与 Hydrated ID，不只比配置或 revision；错配/未 hydrate 要求先另一次完整 load-only，锁内不递归恢复。持锁跨 hooks/save/真实 compressor/fallback/取消 await/Prepared CAS 与 trace 原 future；Context→cursor→version→hydration 原锁序保持，不在内层反向取 execution mutex。

Framework 原 manual 压缩无 close/EOF owner，本次不新增该治理；App 原 owner 仍真正 await provider/CAS，取消/UNKNOWN 不假终态。旧 cancel options 只放 default invocation，沿原 runtime.cancel 优先否则 invocation.cancel，不新增 union。common ID 检查只收紧明确已 Hydrated 到另一 ID 的错误写，原 Uninitialized/Absent/default 合法行为保持；legacy 入口不全持 execution mutex，其交错下实际冻结/Prepared/CAS 身份必须取真实证据，不冒作新增全局并发保证。

所需 authority/scope index/typed checkpoint 是局部原 DB owner 的额外装配读取，复用已取得值并记录实际代次数成本；不建新缓存、表或全局服务。与权限 callback/producer pin 无新增 IO 的合同分开，权限仍用真实 epoch，不拿 runtime family 当批准。

### 原调用上下文进入实际模型任务

driver与producer继续原两个Rust异步任务。本次project/Turn/进度绑定经原invocation/snapshot与宿主scope显式传入真正模型循环；Root不登记成child、不重复HITL/结算，child派生自己的绑定、同调用retry复用。原无宿主scope的独立embedding保留，不新建可读guard容器或公开projector override；代码已做的有效接线保留。实际模型请求、原HITL和并发隔离是验收来源，不能只测driver登记存在。

`conversation_turn / long_running` 表达运行方式，`Root / child` 表达调用关系，不能互相推断。Root 捕获并核对原 DB/scope、Run、会话、有限 Turn、消息和独立 execution，保持 `agent_session_id=None`，复用原 Root/HITL 上下文。真实 child 核实际 admission、session、parent 和 lineage；损坏或不完整身份直接拒绝，Root 校验失败不得继续按 child 处理。不得回填假 session，或以删除运行方式条件代替完整身份校验。

## 目标验收与失败恢复

主Agent按任务实际需求测试、读文件或请求独立review，再报告完成/不足/阻塞。保真实结果和检查摘要，取消通用封存证明和Goal来源验收硬门槛；Todo、实际执行与送达分别展示。父Turn可在普通工具失败后正常回复，但工具失败不变成功、未执行检查不变通过，用户可回看修正模型判断。

结果保存由原执行收尾直接负责，UI/Trace异步通知失败不决定业务终态。SQLite短事务只包本库必要记录，不包模型/文件/网络和投递。工具效果发生后记录失败，说明可能已完成且未保存，不重跑作为补偿。

重启读回消息/Todo/结果与必要窗口，没有实际owner的旧活动运行标中断，后续新Run继续。未知写操作先检查，不自动重发。活进程内取消等待工具/子进程真正结束，不通过删除状态或observer关闭提前释放资源。无需恢复每条历史Goal pin、operation receipt或旧调用的精确断点。

接纳、producer 绑定与生命周期记账不计业务进展；原连续三轮无进展暂停仍保留，真实业务进展清零。未剪裁与剪裁后重开应得到同一当前指纹和连续计数，不能靠把接纳算进展来掩盖测试期待错误。

## SQLite 当前状态与新格式边界

继续原当前业务表、内容去重、必要FK/唯一键、短事务与分页；表章节定义轻量映射。当前格式8的DDL与严格记录是实施库存，后继按真实消费者收缩，不仅因存在就保留协议，也不无依据删其它Framework消费者需要的字段。实施必要最小DDL先同步章节/字段，不双写权威、不读旧数据或重放历史兜底。

应用备份包含一致SQLite与应用管理文件，简单清单验证包内完整；外部项目/用户数据库/远端环境只列依赖，明确缺失而非恢复失败。原路径不可用时，独立位置/进程可打开包内会话/附件/工具结果；不运行模型/工具、不重新证明历史Goal，不默认重建整个执行环境。坏包/坏库拒绝，原件不变。

恢复根再次备份继承旧包内文件/引用，并合并新托管文件，保存当前数据库快照。不同引用的包内路径冲突通过新位置保留两份；同一受清单约束引用的内容冲突拒绝。旧源、首包和中间恢复根不可用后，二次独立恢复仍须按原引用读回旧、新字节，不增 DDL、版本管理或启动全扫。

## 功能与性能验收的保留和替代

先完成必要功能与定向正确性，再固定source/features/profile/program统一功能/静态/公开示例/构建/Review，最后安静性能。实际Rust JSON到前端、正常重开/中断后新Run、HITL、消息/取消、原owner、主/子真实结果直接落库、无通知消费者仍可结束、新根无内部JSONL、包内备份与坏包拒绝分别验证。

完整测试装配集中于原场景入口，分别接通主模型、真实受控 Critic 与继承 child；保 named-owner guard、Critic 阈值/cache/校验和实际候选观测，原子保持 inherited client/model/已有 config.model 一致。固定模型角色、自定义 Critic 与生产严格匹配规则不因测试注入降低。Root 正控/child 负控、进展剪裁对照及真实进展清零均为功能验收，不由静态检查代签。

同一 workspace 的至少两个独立 conversation 必须实际重叠执行，核各自模型上下文、Todo/Run与结果，单边取消、HITL有效回复及迟到响应不影响另一方；global启动cwd、workspace自有primary/pool与共享服务原身份分别取证。业务Review经真实Host验收保原数据与lifecycle；workspace Runtime直接compose拒绝与原正向要求退出单列，静态检查、顺序运行或更换scope名不能代签。

权限验收必须实际调用消费链：跨 workspace/DB 的同原始 ID 批准与拒绝分别隔离；同 session 跨新 Run 保留历史，删除重建隔离旧代，原库与独立 copy/恢复 copy 不串用；无关 B 构造/deferred 镜像保 A。默认 factory child 的真实 policy/service/HITL 及同 child 新父 Run、Root/child 与取消隔离单独验证；缺失/非 Live/变化 epoch 在副作用前拒绝，普通 revision 推进不误失效。不得以 opaque key 相等、直接 helper 或只测 Root 代替实际默认 child。

删除重建验收须从完整真实 create→首 Run/checkpoint→聚合删除→ensure 拒绝→显式 create→更高 Live→两次新 Run/continuation→恢复/import/手动压缩贯通；同 scope 其它合法 generation 不误选，错窗同 revision、跨 await/legacy 交错、pending/多义/损坏、旧 Retired/epoch 与取消均保原真实断言。已有显式 create 的 Tombstoned 101 只签失败阶段，后继 not_reached；r180 局部 25P/84P/14P 不能续签新入口、后继实现或整体功能。

旧严格协议用例/源码/日志/出口保全，逐条标“仍成立”“用户确认取消/替代”“Framework独立合同”；取消不等修绿。不得删弱仍成立的数据/权限/来源/opaque/raw-approved/真实HTTP/HITL/必要去重与物理收尾断言，不批量新增skip/ignore。

原1k/10k/100k、5,292,436B、5000HTTP混合压力和15/10/20秒预算不变；载体退出严格协议时按同负载新语义记录替代，不宣称旧命令0。准备/分项/总时和DB/索引/WAL/SHM/文件空间完整，独立5000正确性不替计时压力，旧源码结果不续签。

## 参考与本次证据限制

当前唯一入口是原Design；官方参考与取舍见其“参考实现与关键取舍”。本侧只有文档和官方结构校验，不实施业务源码、不联系子代理或主会话、不改SDK/GUI/Git/旧用户数据。旧设计/源码/失败是保留前像，文档修订不签任何新增实现、运行、备份或性能资格。
