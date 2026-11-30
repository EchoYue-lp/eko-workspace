# Echo SQLite Goal：个人桌面 Agent 的轻量执行、存储与恢复

本文件修订原Echo SQLite Goal，不创建替代宿主Goal。2026-11-17用户已要求按个人桌面应用定位简化原实现，并明确要求立即修订原Design、Goal和活动计划。唯一设计入口为[design.md](design.md)，执行来源为[continuation-prompt.md](continuation-prompt.md)和原活动plan_04/05/07/09/06。

## Goal 正文

完成当前Echo SQLite Goal，采用个人桌面助理所需的轻量合同：Echo应用继续退出通用DAG，以主Agent理解目标、维护普通Todo、自行执行或按需委派为核心；Framework独立可选DAG和合理公开存储能力保留。同一conversation的Todo跨Run共享，中断后新Run继续读取并更新原清单；一项Todo可多调用，同一子会话可继续。独立子上下文不自动新建数据库、工作区或worktree。

GUI/IM/cron共用原运行时、接纳、AgentTurnDriver和SQLite owner。一次捕获原会话/工作区/数据库/工作目录、工具、模型、权限/HITL与生命周期，显式传入真实模型任务，不从当前焦点或深层全局注册重找。保留同一可变session互斥、原角色/工具/深度、主子各自HITL归属与统一呈现、真实取消和工具物理收尾。

2026-11-20 用户已确认 A 边界：global primary 组合全局应用，global scope根在首次启动时捕获 cwd；workspace 沿真实 Host 持有自己的 primary/pool、数据库与代际，不代理为 global 模型。数据根、数据库与项目执行目标分别绑定。同一 workspace 的不同 conversation 可实际并发，模型上下文、Todo、Run、取消和 HITL 各自隔离，共享服务只消费原捕获身份；原同 session 互斥保持。

不扩展 workspace 身份的 AgentRuntime 来直接 compose 整个应用，该组合方式明确不支持并独立拒绝；旧正向要求按本次范围取消，不冒作通过。工作区业务 Review 改走原真实注册 Host，保 owner、数据与生命周期；发现原工作区路径的生产缺陷继续修，不能通过改标 global 或放宽身份断言处理。以上同 workspace 并发与隔离属于统一功能必验，不是仅文档或顺序测试即可完成。

2026-11-21 用户确认会话 ID 在所属 DB 内唯一、跨 DB 同原始 ID 独立；同 session 跨新 Run 稳定，删除重建新 epoch。共享批准与拒绝历史使用同一完整捕获身份，包含原 workspace/DBid/产品代际、canonical native DB 路径、Root/child、原 conversation/child session 和真实 epoch；原库与独立副本/恢复副本互不借用授权。Framework 沿原 ToolExecutionScope 的最小默认回调消费 opaque namespace 与原 producer pin，不新增 IO/全局目录；SQL 绑定缺 Live pin 在效果前拒绝，standalone 合同保持。默认 factory child 须真实消费原 policy/service/HITL 并验证同 child 跨新父 Run 继续，不能只测 namespace 或绕过原 mode/rules；已修的无关构造与 mode 镜像不误清其它会话状态继续保留。完整合同及实际验收见 Design，不以文档更新冒作实现通过。

2026-11-22 用户批准 `resume_from_state_store_for_runtime(&str)` 与 `force_compress_context_with_invocation(focus, &AgentInvocationContext)` 及必要原消费者接线。删除重建后用原 scope index/typed checkpoint 精确复用普通 producer 的 base raw slot 或首次 canonical checkpoint family，保初代/import 和其它合法 Task/Frame generation；原 Retired 不复活，runtime key 不替 conversation/session。显式压缩先持原 execution mutex 核真实 hydrated scope/runtime，错窗要求先独立 load-only 恢复，持锁跨全部 await；旧合法 default 保留，错误跨窗写明确拒绝，不虚构 Framework manual close/EOF owner。完整普通/continuation/恢复/导入/压缩、pending/UNKNOWN/多候选及实际读取成本属于当前源验收，文档与旧局部绿色不能代签。

2026-11-26 用户确认保留完整 canonical checkpoint key 格式，在新会话显式创建时直接拒绝。删除重建须核原库前一代完整退休记录和当前 Live 会话。独立 Framework generation 先写入新 scope 时，普通聊天仍可分配自己的 checkpoint。记录缺失或不匹配时明确报错。

运行方式与调用身份分别表达：普通/长 Run 均可为 Root，按原完整身份复用 Root/HITL；child 按真实 admission/session/parent/lineage 执行，损坏身份明确拒绝。保原无进展监督，接纳与绑定不冒作业务进展，剪裁前后当前进展一致，真实进展清零连续计数。

Run/ToolCall的真实结果与状态由原执行路径直接保存；事件/界面/Trace只负责通知、诊断和查询，不再依赖异步投影消费者才能结束。保普通SQLite短事务、必要外键/唯一键、内容去重、有界历史和类型保真；只在重复发送/IM消息/cron触发/HITL回复等实际入口使用稳定ID与简单去重，不建设普遍exactly-once、通用操作摘要/重放回执或跨库/文件/网络事务协议。

Goal完成由主Agent根据真实结果判断，并明确是Agent判断而非机器证明。用户要求的测试和review应实际执行并如实记录；取消Echo普通路径的GoalToolStart/GoalToolSource、Review输入/结果/head封存、产物来源pin及通用completion gate硬门槛。保真实工具退出码、结果/错误、必要输出和可回看过程，不伪造检查通过、不将可能已生效的写入当未执行。

重启恢复已保存会话、Todo、结果和必要模型窗口；没有实际活跃owner的旧运行标“已中断”，以新Run继续剩余工作，不精确复活旧调用、不自动重跑未知写入。进程存活时的后台工作、消息、取消、暂停和资源监督仍正常；请求取消不等于工具已经退出。

默认一致备份SQLite及应用管理的附件/工具输出/必要产物，使用简单清单验证包内完整性；外部项目文件、用户数据库、远程环境只列依赖，缺失明确提示。原路径不可用时在独立位置/进程恢复包内应用数据，不要求恢复整个外部执行环境或重新证明历史Goal；坏数据库、坏格式、包内声明文件缺失/损坏明确拒绝，恢复不运行模型/工具或重发投递。

保留聊天、长目标、主/子会话、前后台与消息/等待/取消/暂停、工具/附件/HITL、即时preview与canonical批准、历史/发送就绪、Trace、投递、cron、记忆/技能演进、Fork/Side、删除、SQLite/MySQL/PostgreSQL工具及Echo身份。所有结构化业务继续SQLite，无内部JSONL或历史全量重放兜底。Framework 独立公共合同继续验收。

## 本地安全验收范围

2026-11-27 用户明确将当前迭代的安全验收限定在项目自有代码，包括 Echo 与 Framework 自有实现、调用第三方的接线以及项目自行维护的补丁。审查覆盖本轮直接影响的权限、会话和数据归属、文件访问、备份恢复及外部输入边界。已确认的自有代码安全缺陷须修复并实际验证，报告按审查和回归覆盖范围陈述。

第三方库、传递依赖和 vendored 上游代码自身的漏洞修复、专门升级、漏洞告警清零及精确风险复签退出本地完成条件。依赖仍作为锁定构建输入，驱动、feature、编译和实际调用行为照常验收。现有扫描、失败与候选记录按原切点保留。正式发布依赖资格适用其独立规则。

## 完成门槛

| 阶段 | 当前目标的证明方式 |
| --- | --- |
| 功能开发 | 上述轻量数据流真实接线；执行保存结果不依赖UI/Trace；必要保护与全部保留能力可用，已知缺陷按新合同修复 |
| 固定源码统一功能验收 | 固定源码、features、profile 和程序，完成适用功能、静态检查、feature 检查、公开示例、构建、自有代码安全审查与回归。覆盖实际 Rust JSON 到前端、新数据根、短事务、中断接续、一致备份、独立恢复与坏包拒绝。 |
| 性能验收 | 功能通过的同源稳定程序，安静运行原1k/10k/100k、5,292,436B、5000真实HTTP混压与15/10/20秒预算；记录准备/分项/总耗时和DB/索引/WAL/SHM/文件空间 |

旧严格证明/精确续跑/外部项目完整恢复的测试和失败保留原件，按需求变更逐项记录取消/替代；仍成立的身份、数据保真、权限、HTTP/HITL、必要去重、来源及性能断言不弱化，不用批量skip/ignore或旧程序结果冒当前通过。文档更新不代表实现完成，活动5计划仍ready，原01/02/03/08保持历史abandoned。

## 授权与边界

保留既有成果和真实失败，不从旧计划编号重做，不创建替代Goal。后继执行先核实际安全停点，在途命令自然结束、source/program/log/真实退出保全、reader0后按单writer写入。新的代码/逻辑/设计冲突先调查并及时找用户确认，已确认方向不重复询问。

2026-11-26 用户授权在各所属仓的非 `main` 任务分支暂存并本地提交对应里程碑，可如实记录 WIP，提交使用 `git -c commit.gpgsign=false commit`。自动采用旧数据、操作 GUI、修改 SDK pin、推送、合并、发布和更新 `main` 仍需各自授权。最终报告以实际实现、当前源功能与性能结果、适用的安全审查及未完成事项为准。人工 GUI、真实 Provider、手机、SDK Host、三语、精确 main CI 与 Git 交付各有独立资格。

## 2026-11-27 续接切点

- r227 的 AppCore 回归通过 2,418 项，Tauri Rust 库通过 197 项，前端消费同轮 Rust 导出通过 1,501 项。各结果适用于各自实际运行的源码和选择器。
- r229 的启动与备份回归通过 18 项，新数据根备份集成入口通过 1 项，覆盖独立进程恢复和再次备份后恢复。以最新源码和回执确认后继进度，最终同源统一功能与原规模性能仍待收口。

## 2026-11-30 本地验收

固定生产源码的功能、项目自有代码复审、独立备份恢复、历史规模和 HTTP 混压均已取得本地验收结果。终轮只调整混压测试夹具的两处状态读取频率。真实通过次数、原始失败、数据空间、程序身份和本地检查点见 [本地验收记录](reports/local-acceptance-20261130.md)。五份计划的正式交付状态为 ready。
