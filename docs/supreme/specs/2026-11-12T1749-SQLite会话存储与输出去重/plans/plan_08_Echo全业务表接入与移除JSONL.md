---
schema_version: 4
slug: 2026-11-12T1749-SQLite会话存储与输出去重/plan_08
outcome:
  summary: Echo 全部结构化业务使用 SQLite 当前状态与必要历史表，移除所有 JSONL 持久化路径并保留原产品能力。
  acceptance:
    - 正常 Echo 装配只注入 SQLite
      业务存储，覆盖会话/窗口、TaskRuntime/聊天控制、Agent/渠道投递、cron、记忆/技能/review/evidence、工具输出和启用
      Trace，直接和间接 JSONL 持久化均退出。
    - 各当前业务表是单一状态权威；读取、列表和重启恢复直接查询当前状态/必要窗口，无 journal 全量重放、并行旧状态文件、双写或遇错回读。
    - 原来源/接纳、Goal/DAG/证据与完成、HITL/输入/后台观察、投递尝试、调度、Fork/Side/Handoff、删除保留等功能完整；历史分页和恢复就绪保持真实归属。
    - 所有自建表有 echo_agent_ 前缀，同库业务单元原子更新；跨库/外部发送/技能源文件沿必要回执，不新建全局事务或 exactly-once
      系统。
    - GUI/IM/cron 是同一 Agent
      任务运行与存储装配的触发适配器；统一接纳和一次捕获上下文，普通消息走轻量路径；执行前最小登记、内容批写、关键节点保存，结果提交后认定完成，投递终态单独结算。
    - GUI 对外名称、默认助手身份、应用 HTTP User-Agent 与正式产品文档统一
      Echo；技术标识与现有数据根按原规则保留，历史证据不改名，Framework 品牌由应用注入。
    - 工作方案/Todo、Agent 调用、显式 TaskRuntime 编排在真实产品中解耦；普通协作不自动建
      DAG，正式图的严格证据/恢复合同保留，所有结构化当前事实继续使用原 SQLite owner。
out_of_scope:
  - 当前已授权本计划实现与自动化验收；按最新写权统一与单文件单 writer 执行，不自动操作 GUI、不采用现有用户数据，也不推断 Git 交付授权。
  - 不迁移/回读/删除现有 .echo/.eko 与旧 schema，不兼容旧字段/摘要/字节格式。
  - 不删除框架文件后端、用户 .jsonl 输入/附件或外部网络/stdio 协议；配置/技能源文件、普通文本日志与大产物保留文件职责。
  - 数据库工具不连接内部状态库作为默认目标，SDK pin/协议、精确风险和 Git 交付不从本计划推断授权。
design_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/design.md
design_sections:
  - ref: design.md § 设计结论与授权边界
    digest: sha256:c87f5c55d75cd1be77479c5ddf278db70dcd8b88e2ad8134986254391ef1d8f2
  - ref: design.md § 现状与已核实证据
    digest: sha256:785317a8543de6ac73becde22c9ba1567cf1a5023a1bed1cd76ccc549f9a644c
  - ref: design.md § 目标行为与范围
    digest: sha256:f748b1faa8613149ab05c98c5d79b09e4b6676445d68fe26a6841fbf9c74bf1a
  - ref: design.md § 分层与已有能力复用
    digest: sha256:7085ac2f3ea0675fb01ab9b583f8dda05d68177ed31d6af77e240bdbf127c2cd
  - ref: design.md § 数据库作用域与并发
    digest: sha256:de912d54f8d900ea6d692edc1133703bb0e3e15a9629d88d03e8fad8d2e1b61d
  - ref: design.md § 业务表权威与状态恢复
    digest: sha256:fd6be47a4ceff5ff2f105989e8b62f5c509c69105defc65b74ee6cc88fd78dd0
  - ref: design.md § 历史分页与界面接纳
    digest: sha256:b15ff51b40484f1352b0c35880db324b004abed90aed7dba27fbdfc1cacc07ce
  - ref: design.md § Fork、删除与保留
    digest: sha256:f7fe00d9a33c76f84af4a1eff47adaa607eabec2935b4a7ab4bb70473afa44a5
  - ref: design.md § 异常与恢复场景
    digest: sha256:651147b862447097c8274a81bbb53dfa14d11a2854e7f015ffa982462c2f2751
  - ref: design.md § 验收标准与证据口径
    digest: sha256:882dcd2fec6bbca6a6b20889487be348256255e0a1771c8f4683a8300831280a
  - ref: chapters/01-数据库表设计.md § 表目录与现有实现映射
    digest: sha256:26a98b800ef9abc7864835240aa20e42427eda8eacb882d5fb328296ecffa2d2
  - ref: chapters/01-数据库表设计.md § 业务当前状态、历史与保留
    digest: sha256:4cc45d90aa470e25d0c3c11d4d83e9fad35ee7b6c159a981e2b400cb18d394f8
  - ref: chapters/01-数据库表设计.md § 应用索引、可见性与外部资源
    digest: sha256:5ecff0fc7de90724592d37891c9637bdaa58485581559fa2d9f41751b6d47bf9
  - ref: chapters/01-数据库表设计.md § 索引查询与事务约束
    digest: sha256:0625a93e8da965f36d0a7b99ac77c044f79e0c1c589b55a6c019f4708a24e547
  - ref: chapters/01-数据库表设计.md § 格式8：当前记忆键权威与见证
    digest: sha256:f2e6f03550e0beebe5ecfc7afb26cb34a018a82157d5dc29d2c8dd25937c6471
  - ref: design.md § 统一任务入口与轻量持久化
    digest: sha256:902d39752bbf8656cfbf672aa05fe5df84e78da1d3caa93eefc67f4bbc9ab7d7
  - ref: chapters/01-数据库表设计.md § 统一任务身份与存储归属
    digest: sha256:63a65fad3085fcc61e46c7eb90bd6966b1ec88b70139e8a529f08dcb0d33f602
  - ref: design.md § Echo 产品命名与身份
    digest: sha256:3e3a1f62700de26a8d0bcba6c9a655a64fd75ef7a8365074532e11af39bb12d4
  - ref: design.md § 工作安排、Agent执行与目标验收
    digest: sha256:997db2708cd7fc3d74f785918c468aaf21fe0bbd74b873b4d1098ff66b78fa72
delivery_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/plans/delivery-map.md#echo-business-tables
todos:
  - id: sqlite-assembly-and-state-authority
    summary: 解耦工作安排、Agent执行与显式编排，统一三入口上下文及 SQLite 当前状态。
    files:
      - echo-agent-cli/echo-agent-app-core/src/state/
      - echo-agent-cli/echo-agent-app-core/src/workspace/
      - echo-agent-cli/echo-agent-app-core/src/infra/
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/
      - echo-agent-cli/echo-agent-app-core/src/conversation_projection.rs
      - echo-agent-cli/src/tauri/commands/chat.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_driver.rs
      - echo-agent-cli/echo-agent-app-core/src/conversation_input.rs
      - echo-agent-cli/echo-agent-app-core/src/channel_runtime.rs
      - echo-agent-cli/echo-agent-app-core/src/channel_runtime/
      - echo-agent-cli/echo-agent-app-core/src/scheduler/
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/event.rs
      - echo-agent-cli/echo-agent-app-core/src/foreground_turn.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_resources.rs
      - echo-agent-cli/echo-agent-app-core/src/agent_pool/
      - echo-agent-cli/echo-agent-app-core/src/agent_control.rs
      - echo-agent-cli/web-frontend/src/stores/
      - echo-agent-cli/web-frontend/src/components/chat/
      - echo-agent/echo-core/src/agent/
      - echo-agent/echo-orchestration/src/tasks/
      - echo-agent/src/agent/subagent/
    acceptance:
      - 沿真实 GUI/IM/cron producer 到 admission/driver/store/工具/投递给出调用与身份映射；复用既有
        TaskRuntime、AgentTurnDriver、ConversationInput，仅收敛实际分叉；普通对话不虚构
        PlanTask，复杂任务保留原 Goal/DAG/证据与完成判定。
      - 共用装配一次捕获输入/occurrence、task/run/turn、原全局或工作区 scope、物理库与
        generation、conversation/runtime/task
        store、ToolRepo、Trace、可信产物根/配置及模型/HITL 策略；路径由原 API 提供，后台和恢复不跟随 GUI
        焦点重选；同逻辑模型不合并所有物理库或输入/执行/尝试/投递身份。
      - 执行权在执行前检查；最小登记与必要认领可合并原短事务，队列无需接纳即认领；流式内容有界批写且界面及时显示，工具/HITL/暂停保存必要原身份与恢复点，结果和终态提交后才认定任务完成。
      - 建立每个实体/既有字段/来源/当前或历史用途/新表/实际消费者的映射清单；复用现有 SQL owner/内容/CAS，不把整个
        Run/事件全集存进单个 blob。
      - TaskRun/PlanTask/依赖/Subagent
        attempt、Goal要求/证据/continuation、artifact/review/raw-input/指导明细和原回执全部有无损映射，Task完成等变化经原规则后同事务提交。
      - 聊天回合/输入/HITL/command/publication/presentation/usage
        直接存当前表；订阅补读保留必要变化历史，来源与接纳不由任意文本猜测；启动不从事件重建当前状态。
      - 业务模块不导入通用 journal
        的实现/身份/replay/floor；同库联合保存与跨库回执各守真实边界，缓存损坏从权威行恢复，权威损坏失败。
      - 恢复为启动/中断分支，停止/取消贯穿生命周期；HITL 回复/steer 控制原执行，不自动变成新任务；GUI 设置与历史查询不是 Agent
        任务。不新增分布式锁服务、全局事务或每步批准，原本机 producer lease 与保护用户数据的边界保持。
      - GUI在原ChatSink/Journaled wrapper/共享AgentTurnDriver中显式透传owned optional
        typed preview观察，沿同一captured
        execution/turn/scope/generation/database与原producer；不把borrowed
        sink延长到spawn，不从InvocationResourceGuard取依赖，不新增executor、状态权威或数据库owner。非GUI/旧入口默认关闭且不继承sender。
      - 临时preview使用独立typed wire，只允许真实typed assistant text/output_text或明确legacy
        content；captured非空GuardManager/structured JSON/opaque或signed-redacted
        reasoning/工具参数结果/隐藏未知类别不提前发。原critic/guard/完整块刷新、批写、source/hash/FK及结果/Task终态提交不变，preview不进入canonical
        AgentEvent/Chat SQL/Trace正文或恢复/备份。
      - 沿真实GUI的原foreground取消包装链透传可选preview观察，不因wrapper默认None丢掉callback，也不绕过原取消/admission/owner；在EOF前到达实际consumer，取消及关闭后原retired观察拒绝late
        piece，不能只用直接inner sink测试代签。
      - 普通会话默认主 Agent 理解目标并自行执行，方案正文、Todo、普通 Subagent 委派均不自动创建
        TaskPlan/PlanTask/claim。一条 Todo 可由主 Agent 或多个子调用完成；同一子会话可继续相关工作，不新增手工
        Agent 选择/协作组管理页面。
      - 普通委派工具独立于 create_complex_task/task_create；保角色发现、独立子上下文、前台等待/后台
        accepted、后续消息和原取消/结果回执。agent/session 身份与每次 execution 身份分开，Todo
        关联仅供来源定位，不自动驱动执行状态。
      - 仅明确提交强依赖、逐节点验收或可恢复编排时使用原 TaskRuntime DAG；领域
        requires_plan/工具/委派深度策略保留，不因默认轻量化绕过。正式节点的工作 kind 与执行者选择分开，CurrentAgent
        指原协调 Agent，不跟 GUI focus 或默认 global primary；不同合法执行者遵守等效范围与验收。
      - 领取/接纳时以私有完整绑定捕获原 TaskRuntime、SQLite
        owner、scope/generation、conversation/runtime/tools/Trace、可信根、模型/HITL及生命周期；业务准入显式传递而非深层从全局注册/Pool
        弱引用重找。子调用构造自己的上下文，不复用父前台 task-local/responder。生产与集成测试复用同一资源装配合同。
      - 完成语义分别表达 Todo 进度、Agent 调用 outcome、Turn 结束、TaskRun settled 状态、Goal 和
        delivery；前台返回 accepted 或 settled 加真实 run_status，不以 status=completed 包住
        terminal=failed。子模型未启动时报准入失败；Agent 成功但证据/验收不足不得提交任务 Completed。
      - 先交付逐实体身份/唯一键/字段/表/权威/可选关联及真实 consumer 映射：普通 Todo/Agent 调用无 PlanTask FK
        时不得伪造节点；正式节点保持 revision/claim/FK/内容 SHA。优先复用合适原记录，必要最小 DDL 先同步表章节与
        schema 验证，不双写权威或换扩展名重放。
  - id: delivery-and-scheduler-tables
    summary: 投递与定时触发从当前业务表领取、结算和恢复。
    files:
      - echo-agent-cli/echo-agent-app-core/src/agent_router/
      - echo-agent-cli/echo-agent-app-core/src/channel_delivery.rs
      - echo-agent-cli/echo-agent-app-core/src/channel_runtime/
      - echo-agent-cli/echo-agent-app-core/src/scheduler/
      - echo-agent/echo-orchestration/src/scheduler/
      - echo-agent/echo-state/src/delivery.rs
    acceptance:
      - Agent/渠道投递以稳定 delivery/attempt
        身份持久化，条件认领与迟到结算验证真实；重启直接查未完成记录，未知外部效果不自动重发。
      - 调度配置与 occurrence 分开存，原触发身份唯一与同库投递一次提交；missed-run/重试/后台归属保持，不经文件构造器打开
        occurrences journal。
      - 渠道重连仅恢复连接/接收与投递；执行完成与送达完成分别保存，发送失败只重试原 delivery，不重新运行 Agent 或工具；cron/IM
        按源策略归一接纳，不另建任务权威。
      - IM/cron/SDK默认无GUI临时preview，渠道投递仍只消费原已接纳结果/收据；不能以preview入队、提前送达、恢复或完成任务，原delivery/occurrence/claim/终态合同不变。
  - id: memory-evolution-tools-and-trace
    summary: 记忆/技能/候选与工具流/Trace 的所有生产 JSONL 路径改用表。
    files:
      - echo-agent-cli/echo-agent-app-core/src/evolution/
      - echo-agent-cli/echo-agent-app-core/src/tool_execution.rs
      - echo-agent-cli/echo-agent-app-core/src/infra/
      - echo-agent-cli/echo-agent-app-core/src/workspace/
      - echo-agent/src/evolution/
      - echo-agent/src/trace/mod.rs
      - echo-agent/echo-state/src/memory/
    acceptance:
      - 原
        FileStore/JsonlChangeLog、Memory/Skill/CandidateOperationJournal、EvidenceStore
        与 ReviewReceipt 的应用接线均替换；KV、候选交互、audit/lineage/准备完成与 review 终态保持。
      - 技能源文件操作保留最小 SQL 操作记录及原文件指纹核对，数据库中状态提交与外部文件真实结果分别验证，不另建通用清算系统。
      - 工具 detail/输出流与 Trace 头部/分条事件通过原接口存表，有界批写、分页读取和保留；无
        stream.jsonl/JsonlRunStore 后门，不删除原可观察能力。
      - 纯 SQL 准备阶段不留下独立持久 Prepared；当前值/head/FTS/audit/operation/候选与结算在原 owner
        短事务原子完成。流输出按批次写新内容，不按 token 提交或重写全历史；外部文件/网络未知效果继续保留真实 UNKNOWN。
      - preview不是工具流、记忆演进或Trace正文的旁路，不持久化临时内容；原工具/Trace只记录原canonical事实，保来源、approved与回执边界，不由临时UI显示生成新的业务状态。
  - id: bounded-history-and-retained-behavior
    summary: 分页、恢复、Fork/Side 与删除沿业务表主路径完整可用。
    files:
      - echo-agent-cli/src/tauri/commands/
      - echo-agent-cli/web-frontend/
      - echo-agent-cli/echo-agent-app-core/src/managed_conversation.rs
      - echo-agent-cli/echo-agent-app-core/src/conversation_archive/
      - echo-agent-cli/echo-agent-app-core/src/conversation_deletion.rs
      - echo-agent/echo-state/src/memory/
      - echo-agent-cli/web-frontend/src/types/api.ts
      - echo-agent-cli/web-frontend/src/hooks/useTauriChat.ts
      - echo-agent-cli/web-frontend/src/hooks/chatEventHandler.ts
      - echo-agent-cli/web-frontend/src/stores/chatStore.ts
      - echo-agent-cli/web-frontend/src/components/chat/NativeMessageTimeline.tsx
      - echo-agent-cli/echo-agent-app-core/src/chat_driver.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/event.rs
      - echo-agent-cli/src/tauri/commands/chat.rs
    acceptance:
      - 首屏/深页按稳定消息身份、冻结快照与条数/字节预算读取；工具/来源/大正文按需，未装载不冒充空或完整。前端合页/锚点/迟到归属和真实发送就绪由其责任方验收。
      - 保留 raw/approved 语义与 native/opaque 身份；同库 Fork
        引用、跨库复制、visibility/internal-turn/Handoff
        和源关闭后恢复沿原合同，清理不删仍被窗口/快照/未结算操作引用的内容。
      - 实际GUI订阅/store/渲染使用独立ephemeral
        map并标明未批准，绑定原receipt及execution/turn/request/block/piece与scope/generation；不插入canonical/history
        store。原请求替换/critic重写、取消/错误/结束、consumer关闭、同ID新attempt和晚到piece均reset或拒绝，不转到当前focus；同源canonical按原身份替换/清理，不按文本/时间猜。
      - preview队列、可见文本、单片字节与发送节奏有界且UTF-8完整，native/legacy同源不重复；背压只丢弃/reset并等原canonical，不触发执行取消/失败/完成，不改变发送就绪/HITL回复资格或UNKNOWN。真实EOF/critic
        barrier前允许片段可见且SQL未提前批准，受限类别零提前正文，保原分页/锚点/来源与大正文合同。
      - 独立观察代次的retired
        latch在Reset、critic拒绝或canonical替换后使对应request/block永久退役；同execution晚到或逆序piece也不能重建临时map。同ID新attempt只接纳新代次和原scope/generation，原foreground取消/关闭后的latecase不能重现草稿。
      - preview每个request在开始时锁定native或legacy单一路径，实际跨chunk混合来源负控只容许原已锁定通道，不能按文本或后续metadata切换/重复；无法证明来源和类别稳定时保持无preview，原SQL批准与受限类别排除不变。
      - UI 分别呈现模型工作清单与真实 Agent 调用/正式节点结果；Subagent 完成不自动勾 Todo，Todo completed 不授
        Ready/HITL/TaskCompleted。普通子会话历史按原身份可读可继续，迟到消息/取消/重开不转到当前焦点或同 ID 新代次。
  - id: remove-jsonl-paths-and-prove-production
    summary: 逐项删除旧物理机制并验证生产装配没有 JSONL 持久化。
    files:
      - echo-agent-cli/echo-agent-app-core/src/
      - echo-agent-cli/src/
      - echo-agent-cli/docs/zh/
      - echo-agent/docs/
      - AGENTS.md
      - echo-agent/AGENTS.md
      - echo-agent-cli/AGENTS.md
    acceptance:
      - 对每个旧 writer/reader/默认构造器列出替代消费者和删除结果，移除应用
        FileEventJournal/SegmentedFileEventJournal、JSONL Store
        与分段/checkpoint/replay/repair 旁路；不通过换扩展名或隐藏在框架默认构造中规避。
      - 临时新根运行完整后检查无内部 JSONL
        创建/追加/恢复；静态零引用只作为辅助，生产路径和背景服务必须实际命中，历史夹具/用户输入/协议/普通日志区别列明。
      - 按最终差异完成本地门禁、ADR/中文说明/示例影响与 CLI 精确风险审查；交给 plan_06 最终新根/性能验收，局部旧通过不签新增范围。
  - id: echo-product-identity
    summary: 将 GUI 对外产品名称统一为 Echo，接通真实身份来源与说明。
    files:
      - echo-agent-cli/tauri.conf.json
      - echo-agent-cli/web-frontend/
      - echo-agent-cli/src/tauri/
      - echo-agent-cli/echo-agent-app-core/src/infra/
      - echo-agent-cli/echo-agent-app-core/src/profiles/
      - echo-agent-cli/docs/zh/
      - AGENTS.md
      - echo-agent-cli/AGENTS.md
    acceptance:
      - 核对实际窗口/页面/弹窗/关于帮助、默认助手提示词与 HTTP User-Agent 的生产来源，统一准确大小写
        Echo，产品元数据、适用测试和正式中文文档同步；不把静态搜索命中数当作 GUI 资格。
      - 保留 echo-agent-cli/EkoConfig/EKO_*、bundle
        identifier、包名、表前缀及协议等必要技术标识；不对通用 Framework 写死 Echo，不无差别替换历史证据或移除合理公开能力。
      - 命名不附带现有数据迁移、根目录重新选择或旧文件回读；现有数据根沿独立批准的路径 API。与前端/共享装配负责人协调单一
        writer，必要门禁按最终源码重新取得，人工 GUI 未运行则明确待验。
artifact_id: plan:7337dacf-a617-43c9-9f8d-a36f127af63f
lifecycle: abandoned
---
## Notes

2026-11-14 取代原 plan_02 的事件溯源执行位置，并补齐投递/cron/记忆演进/工具流/Trace 的应用范围。原 TaskRuntime、ChatEventLog、前端和 IPC 写权继续有效，实施前按实际接口和责任方对齐；本次不派发消息或转移写权。通用 SQLite journal 不属于本计划前置。

### 2026-11-14 实施进展（早先业务表切点）

- 已完成接线：workspace/global 记忆 KV→`SqliteMemoryKv`；工具执行→`from_database`（删除
  `<detail>.json`/`.stream.jsonl` 符号）；Trace→`SqliteRunStore`（factory 删除 `JsonlRunStore`）；
  Agent 投递→`AgentRouter::at_default_root_with_database`（agent_router 内文件 ledger 已删）；
  技能变更审计→`SqliteChangeLog`；业务表注册/`SchemaScope::Core`。
- 已有验证：`business_schema_tests` 3 passed；`chat_event_store_tests` 5 passed；
  tool_execution 20 passed/1 failed（cursor 路由已修、待复验）；trace 5 passed；
  agent_router 26 passed、agent_control 59 passed；evolution 74 passed/1 sandbox 环境失败；
  `echo_state` delivery 15 passed。
- 未完成（不得宣称移除完成）：ChatEventLog flip（`SegmentedFileEventJournal` 及
  `at_default_root()` 仍在生产）、`TaskRuntimeStore` `FileTaskShadow`→SQL adapter、
  scheduler runner `OccurrenceJournal`、evolution evidence/background-review/rule-promotion
  文件路径、conversation deletion 文件墓碑。精确文件:行号清单见
  `lane-inventory` 报告与 `lane-chat`/`lane-task`/`lane-scheduler` 交付报告。

### 2026-11-14 最终收尾续接

本计划 Outcome 和生命周期保持不变。当前统一收尾授权见主根 AGENTS；原阶段“只修订文档”和旧独占分工保留其历史含义。最终冻结源码、自动化验收、精确依赖与交付资格仍分别取得，不由本次载体修复或章节重新绑定代签。

本轮明确收尾项包括：全局 Task SQL 装配、真实 COMMIT 失败传播、command/attempt_snapshot 当前族与有限任务页；聊天多 owner 的 head/revision CAS 与完整命名空间；cron admission/claim/terminal 同库事务与完整状态查询；演进/Curator/Rule/Review 的注入、终态 CAS 和仅未完成恢复；Agent 地址/组当前表；聚合删除协调 SQL 行。上述均属当前 Outcome，不能延期后宣称本计划完成。plan_06 的最终新根、备份与性能结果仍另行取得。

### 调度定义与同 owner 合同的后继收尾

当前 definition 接线逐行使用 schedule 表及 retired/current 索引，删除保留 occurrence 外键历史；不把整个 Vec 放入 KV、不迁旧文件。mutation kind/target 索引和物理事务归属校验属于原当前状态/同 owner 目标内补齐。Main 的 echo_state 527通过与 scheduler76通过仅保留原测量切点，后继接线、应用新根、性能与最终 Review 仍待实际取得；lifecycle 不变。

### 聊天 scope 代际与渠道当前请求映射

复用现有 control 行保存随机 scope generation，append expected_generation 同事务校验，delete/recreate 轮换 token；原 JournalIdentity 仅 wireDTO 承载。Reader/Origin 共享读点按物理路径/database_id/stream/generation 隔离并沿 drop 生命周期释放，渠道 original_fact 保存首次原请求并使四处消费者不再回读 change 历史。本次无新 DDL，r07 行为尚未实测；appcore-full-r03 正在编译不算通过。原 framework-lib-r01 自然101、1102P/3F/2ignored（两项NotFound与候选lineage项诊断中）保留，不改最终资格或ready生命周期。

### 格式7与有界完整性后继（当前源码，未新增行为资格）

本Outcome不变：格式7先拒旧6/payload与迁移，body单份+64KiB窗口hash，range返回≤64KiB/校验读取≤128KiB；typedargs ref/hash、Parts manifest/真实envelope metadata与原Text/ResourceLink searchconcat保持。FTS缓存只从currentKV修复，producerlease早于Review/tool/chat恢复，基础reader/backup保留。工具≤16KiB分类chunks/display manifest/显式canonical full；Trace header/roster/event keyset/verifiedrefs/普通event_page诊断与显式full分离。native approved witness、activity唯一body与typed标准JSONPointer source、scopeS/restoreABA/大整数wire/UserParts附件按需仍按当前owner收尾。准确DDL按最新chapter，表数按组件重算；旧55表/raw/失败与r11前2298P1376P和TSscoped482P切点不续签新来源。没有新增Cargo/真实IPC/新根性能或最终Review通过，lifecycle仍ready。

### r15当前源契约续接（Outcome不变）

opaque Memory纯prepare与稳定actionID在同owner事务核candidate/current/generation后提交KV/FTS/audit/op/candidate/receipt；no-op不降Active，Undo原batch/tip/ABA，Hot文件仍外部边界。Task先logicalscope/小header再payload绑定；Chat活动索引+512keyset/terminal stableid点查、原generation与HITL/FIFO position；固定Workspace ToolRepo/capturedruntime、Tool/Trace显式gen/DB/conversation及Import无canonicalowner证据Unavailable/raw均属原目标闭合。本次仅增加chat_control索引、typedpayload，无新表/旧数据迁移。Framework r15源无漂移的State544/Root1388P2ignored/FTS实际RED→GREEN只签其切点；新App/Tauri/ToolScope、TSr06新wire、新根性能/正式依赖门禁/最终Review仍待取得。官方绑定校验不使ready变completed，旧raw/abandoned/失败原义保持。

### 格式8 required key-head 当前权威（同一Outcome）

shared Core required echo_agent_memory_kv_head保存每键checked BLOB8语义revision/presence/tip，与KV/FTS同TX；raw samevalue/delete/TTL/dedup/recreate推进清tip，只有真实recall CAS严格两字段例外。head不含body/historyFK，只随DBgeneration退休，open不扫key/history、不回填；cold/liveowner/backup缺head先拒旧7/6及payload。准确Full30/Core24/UserFull10/UserCore4，App普通57+FTS1/aux5。Root后继key witness/pending/pointUndo/mixed step仍在修，具体未稳方法不固化；Hot不伪file+SQLatomic。State8本轮554P自然0仅窄源切点；旧7的544/1388等与Root实际RED3+1失败原件保留，不续签Root8/App/GUI。Tauri v2新wire、TS组合、新root/perf/formalrisk/fullgates/最终review仍pending，lifecycle仍ready、不改Outcome/ID/abandoned。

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

以主模型组织普通工作、运行时管理真实调用、TaskRuntime按需显式编排为实现目标；此前 owner/复杂图测试失败保留，仅补测试装配通过不能代新生产关系实现。 原 artifact_id、Outcome、交付引用及 ready 保持；本次仅文档与计划修订，不签新增业务代码、功能、性能或依赖资格。

### 2026-11-16 用户确认应用 DAG 退役后的历史边界

本计划原Outcome明确保留应用正式图等全部原产品能力，与最新具名退役冲突，不再执行；保留原artifact_id、Outcome、Todo、历史Notes与失败后标abandoned，不改称completed。此前原Outcome不变的修订记录仍保各自切点。本次只机械刷新新Design章节绑定以便文档可检验，图语义仍是本计划历史目标，当前执行由新plan_09的不同Outcome承接；同一SQLite Goal继续。
