# AGENTS.md

## 2026-11-17 当前 SQLite Goal：个人桌面轻量设计

用户已在当前主会话明确采用磁盘中 2026-11-17“个人桌面轻量设计”。本条取代下方旧通用 Goal/Review/产物证明链、消费者就绪证明、普遍 exactly-once、精确复活旧调用及完整外部环境恢复要求；旧源码、程序、失败、授权和验证原件保留原切点，不重签旧资格。执行入口仍为主根 `docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/continuation-prompt.md`，以最新 Design、Goal、三个章节、delivery-map 和原 plan_04/05/07/09/06 为依据，五份活动计划保持 `ready`。

- 主 Agent 理解目标、维护普通 Todo、自行执行或委派，并依据真实结果判断完成。取消 Echo 通用 Goal/Review/产物证明门禁；工具 success、Turn 结束、Todo 勾选和投递仍各自表达事实，不伪造成功。
- Run、ToolCall 与子调用结果由原执行路径直接保存。UI、Trace 和异步投影只作观察/展示，不以消费者就绪或消费回执作为执行结束前置。保留原 owner、数据库、scope/generation、会话/窗口、权限、角色、委派深度、HITL、取消和物理 EOF 监督；Framework 通过中立宿主合同消费绑定，guard 不变可读容器。
- 保留普通短事务、必要 FK/唯一约束、内容去重和必要入口去重；不建设全效果 exactly-once、通用操作 digest 重放或跨效果事务。独立 Framework/记忆/文件等确有用途的原 CAS、hash 和 claim 不因名称批量删除。
- 崩溃后原活跃记录标为中断，读取已存会话和窗口，以新 Run 接续；不精确复活旧 future/调用，不盲目重发结果未知的写入。普通前后台、消息、等待、暂停/取消及独立子会话保留。
- 默认备份一致 SQLite 快照、应用托管附件/工具输出与简单 manifest。外部项目、用户数据库和远程环境列为依赖；包内应用数据在原路径不可用时可恢复，坏包拒绝，恢复不执行模型/工具/投递或复核历史 Goal 证明。
- Echo 无应用 DAG；Framework 独立可选 DAG 和合理 File/InMemory/SQLite 能力保留。GUI/IM/cron 继续复用原共享运行时，不新增调度器或人工 Agent 组控制台。
- 先完成功能和必要定向正确性，再固定明确源码/feature/profile统一功能验收，最后安静运行原规模性能。旧严格测试退出须逐项记录需求变更；仍成立的权限、数据保真、必要去重、HITL及原性能断言/预算不得削弱，不增加 skip/ignore 冒作通过。

严格唯一主目录、单文件单 writer、依赖冻结；在途命令自然结束并保全 source/program/log/真实出口，reader 归零后才写。文档更新不代表实现完成。新的代码、逻辑或设计冲突给出证据和建议及时找用户确认，已确认轻量方向不重复询问。不采用旧用户数据、不自动 GUI、不改 SDK pin、不 stage/commit/push/merge/发布；依赖风险、人工 GUI/Provider/手机/SDK Host/main CI 与 Git 资格分别验收。

## 2026-11-16 当前 SQLite Goal：Echo 应用退出 DAG

用户已在主会话明确裁决“采用磁盘新方向：退出 Echo 应用 DAG”。本条取代下方旧“应用保留显式图/CurrentAgent 节点”的目标；旧授权、源码、程序、失败与验证原件保留原切点，不因改方向重签资格。唯一执行入口仍为主根 `docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/continuation-prompt.md`，最新方向见同目录 Design、Goal 与第三章。

- **主 Agent 安排与执行**：主模型理解目标，维护可选方案/Todo，自行调用工具或按需委派，读取真实结果后更新安排。Todo 不要求依赖、执行者、claim 或 SubagentRun，一项可由多个调用完成，同一子会话可继续工作。不把普通顺序安排编译成轻量图或另一个 Workflow 引擎。
- **Echo 应用退役范围**：移除 task_create/task_update/task_list/task_execute、图用途 create_complex_task、图专用 schema/提示词/IPC/HTTP/UI/默认内存工具旁路，以及 PlanTask/依赖/图 claim/节点自动重试和按图恢复。CurrentAgent 不再是应用正式节点选项，不保高级模式或隐藏 DAG。不按 TaskRuntime/tasks/claim/revision 名称整包删除共享运行能力。
- **Framework 独立能力**：TaskSpec/TaskExecution/TaskClaim、唯一 DAG 内核、合理公开图工具/存储/示例和测试继续作为独立可选能力维护；解除 Echo 消费，不扩大为框架能力删除。原图语义回归转入独立 Framework 消费者，不能以应用退役弱化其合同。
- **保留可靠运行**：GUI/IM/cron 共用原接纳、轻量 TaskRun、AgentTurnDriver 和 SQLite owner。保留 Goal/要求/证据、Todo、稳定 Agent/session、一次 invocation/execution、真实工具尝试、输入/producer/schedule/delivery 认领、CAS、消息/HITL、前后台/取消/暂停/恢复、配额与物理 EOF/UNKNOWN 监督。投影、监督槽和 lease 按真实非图用途复用，不盲回滚有效修复。
- **原归属与身份**：一次捕获原 owner、scope/宿主与产品代际、数据库、会话/窗口、工具、Trace、可信根、模型/HITL和生命周期。普通 child 派生自己的 scope/provider，缺必需 owner 在副作用前拒绝，不从全局投影注册、Pool 弱引用或 GUI 焦点重找。持久 scope_generation 使用 DB.product_data_generation；live host receipt 单独核对。Framework 只消费宿主行为，InvocationResourceGuard 仍只保活/匹配身份。
- **真实结果与目标验收**：accepted、调用 outcome、Turn 结束、TaskRun settled、Goal 验收、Todo 进度和 delivery 分开。保原目标修订、真实产物/来源、observed 和确有要求的 review；解除 PlanTask/claim 前置，不以清单勾完、父 Turn Completed 或工具 success 代签目标。证据不足、相关失败、验证器异常和 UNKNOWN 不得完成；辅助失败保真但不虚构所有历史调用必须成功。
- **领域与恢复**：角色/工具/委派深度和证据规则保持。requires_plan 若只要求方案正文沿原规则；确需可执行 DAG 的插件在激活/调用前明确不支持，不静默转 Todo。恢复读取原 SQLite 当前事实和窗口，由主模型继续安排，已完成效果不重跑，活跃/未知 session 不当空闲，消息入队不等于已读或立即中断工具。
- **当前计划与验收**：活动计划为原 plan_04/05/07/09/06；plan_08 保原身份/Outcome并 abandoned，不能改回 ready 或冒作完成。仍按功能开发→固定源统一功能（含备份/源路径不可用的独立恢复/坏备份拒绝）→安静性能推进。原图载体保全后逐项映射，Echo 无图替代场景保原1k/10k/100k、5,292,436B、5000 HTTP、15/10/20秒、SHA/FK/opaque/raw-approved/HITL/only-once断言，不加skip/ignore、不改低阈值；不声称旧原命令通过。

当前为功能开发，规则/文档更新不代表应用图已退役、目标新schema已建成或最终功能/性能通过。仍限唯一主目录、单文件单 writer、实际依赖冻结、在途命令自然退出/证据保全/reader归零后写。精确依赖风险、旧用户数据、SDK pin、自动GUI与Git交付边界不变；不 stage/commit/push/merge/发布。

## 2026-11-16 原三层关系历史切点（已由应用 DAG 退役裁决取代）

本轮用户已明确要求按原 Goal、唯一 Design 与原 plan_04/05/06/07/08 实施；执行入口为主根 `docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/continuation-prompt.md`。以下是已确认目标及当前规则，不代表实现或验收已经完成，不创建替代 Goal，也不续签旧源码资格。

- **工作安排**：主模型理解目标、形成可选方案、维护普通 Todo、选择自行执行或委派并读取结果。普通 Todo 不要求执行者、依赖、claim 或 SubagentRun；一项可由主 Agent 或多个调用完成，不能由勾选推断 Agent、正式任务、Goal 或投递成功。
- **实际执行**：GUI、IM、cron 复用原共享运行时、接纳、轻量 TaskRun、AgentTurnDriver 与 SQLite owner。角色定义、Agent/子会话及一次调用各有身份；普通委派不以 `create_complex_task`/`task_create` 为前置，不因批准方案、更新 Todo、工作复杂或调用 Agent 自动建 DAG。同子会话可继续工作，独立上下文不自动创建新数据库、工作区或 worktree。
- **显式编排**：明确选择强依赖、逐节点验收、受控重试或可恢复编排时，复用唯一 TaskRuntime DAG 与 TaskSpec/TaskExecution/TaskClaim。`TaskRun → PlanTask → SubagentRun` 仅描述正式编排，不是所有普通工作的强制关系。节点 kind 与执行者选择分开；`CurrentAgent` 是原协调 Agent，不能按 GUI 焦点或固定 global primary 重选。领域 `requires_plan`、角色、工具、深度、claim、产物/observed/review 与完成规则保持。
- **调用归属**：接纳/领取时一次捕获原 owner、scope/generation、数据库、会话/窗口、TaskRuntime、ToolRepo、Trace、可信根、模型/HITL 和生命周期。仅正式节点携带原 task/revision/claim；无节点不填假 FK。必需 owner 缺失须在副作用前拒绝，不在 Subagent 深层通过全局投影注册表、Pool 弱引用或 GUI 焦点兜底。Framework 只消费宿主行为合同，不依赖 Echo 表，不把 InvocationResourceGuard 改为可读服务容器。
- **真实状态**：普通调用、Turn、TaskRun、Goal、Todo 与 delivery 分别表达当前事实。前台等待真实结果，后台先返回 `accepted`；`settled` 配原 `run_status`/调用 outcome，不用 `status=completed` 包住失败终态。消息入队不等于已读、完成或立即中断工具；父 Turn Completed 或工具 success 不能代正式验收，UNKNOWN 不盲重发。
- **收尾顺序**：先功能开发与必要定向正确性，再固定源码/feature/profile统一功能验收，最后独立安静窗口性能验收。备份、外部资源、源路径不可用的独立恢复及坏备份拒绝属于功能验收。保留既有成果/WIP、失败、原预算、SHA/FK/来源/opaque/raw-approved/HTTP/HITL/only-once 断言；不增加 skip/ignore 或弱化耐久。当前在途验证自然结束、证据保全且依赖 reader 归零后才写，严格单文件单 writer。

本条不扩大依赖风险、旧用户数据采用、SDK pin、自动 GUI 或 Git 交付授权；不 stage/commit/push/merge/发布。正式中文说明、ADR、示例及计划状态随真实实现同步；五份活动计划在完成 Review 与最终验证前保持 `ready`，旧资格仅保原切点。

## 2026-11-14 SQLite 最终收尾的写权统一与并行授权

用户在当前主会话直接回答“统一移交并允许并行 Subagent（推荐）”，将 TaskRuntime、ChatEventLog、分页 IPC 和性能验收写权统一移交本主会话，并允许按互不重叠范围派发 Subagent。原问答保存在主根 `.echo-semantic/local/sqlite-goal-20261113-r01/finalization-r01/authorization.json`，SHA256 `895e800e161d862a3a66ce40768f32978d620efc485ab367807a05d95584bc65`。此条取代下方这些范围的旧独占保留；原交付、失败、证据与冻结快照保留，仍严格单文件单 writer、独立 target 与依赖源码冻结。不扩大依赖风险、SDK pin、用户数据、自动 GUI 或 Git 交付授权。

## 2026-11-14 当前 SQLite Goal 的 journal／前端写权移交

用户对当前主会话列明两个范围、已有审查问题和接管理由的问题直接回答：“移交给主 AI 收尾（推荐）”。原问答保存于主根 `.echo-semantic/local/sqlite-goal-20261113-r01/main-takeover-r01/authorization.json`，SHA256 `5c2193cca71fe0f82b44fdafa95663850c82aee1523a01e434698cc53819ccbe`。

本次将 `echo-agent/echo-state/src/journal/` 与 `echo-agent-cli/web-frontend/` 的当前 SQLite Goal 写权移交主 AI，覆盖已列明缺陷修复、必要接口和最终验收，取代后文对这两处的旧独占保留。原未提交交付、失败与验证证据须保留；当前应用验证的源码冻结释放后才能写入其依赖。IPC、ChatEventLog、TaskRuntime 和性能会话的其它写权不变，不因此允许并发 writer 或全仓格式化。

本次不扩大 Goal、依赖风险接受、SDK pin、GUI 操作或现有用户数据权限；不授权 stage、commit、push、merge 或发布。唯一主目录、独立 target、源码冻结、真实失败与自然退出的规则继续保持。

## 2026-11-13 Framework 驱动统一新锁的精确绑定

用户对本次列明新锁和完整身份变化的问题直接回答：“同意，仅本次 Framework 精确绑定（推荐）”。原问答在主根 `.echo-semantic/local/sqlite-goal-20261113-r01/authorization.json`，SHA256 `1b86a0f0462dd84afca6fc3d90cb849141aefda4b6c6239a7d7d0ceb27492fc2`。

本次仅采用 Framework 锁 `15f262c3cf6b751300df08afdc01ac6762aea76c158c38ef41915be46ce4b11c`（677包）；仍49组108个完整name/version/source身份，唯一替换hashlink 0.9.1→0.12.2，来源均为`registry+https://github.com/rust-lang/crates.io-index`，其余107身份保持。正式baseline仅更新锁和该身份，SHA256 `abe6a706091d4d4f69881da908659938bbe75157e9cac48a9309a90b41bd9a5c`；deny.toml、cargo-deny0.20.2、原四类命令、原strict parser、14控制及原4个audit ignore保持，不增加ignore/allow、不关闭fresh/yanked。rusqlite0.42.0/libsqlite3-sys0.40.0替换受影响绑定，sqlx-sqlite退出解析图；rustix精确修复1.1.6。下方旧锁、失败及授权保留历史切点，不冒作本次新采用。

采用前actual/canonical默认fresh audit（额外deny warnings）均自然0、原4ignore下0漏洞/0额外warning；原四类scanner0，旧正式gate1和候选比较0分别保留。采用后仍须实际执行原14控制，并用同一完整官方raw/receipt经原parser取得正式比较；实际结果另记。此授权不接受未来锁、版本、来源、风险或CLI/SDK变化，不授权GUI、用户数据采用、提交、推送、合并或发布；后续Goal各结果、完整本地门禁和精确main CI分别验收。

正式采用后，原14项控制实际自然0，原未改strict parser对同一完整官方raw/receipt复核自然0，authorization=ACCEPTED_BY_HUMAN、matches_exact_baseline=true、49组108身份。原scanner0未重跑，raw为726150B/SHA256 `6a44afcf1899514283d3a16b799816ae7bcbdc5c7bb79eb88b3e5668ed831aab`，旧gate1与原失败保留。采用后执行在主根 `.echo-semantic/local/sqlite-goal-20261113-r01/formal-adoption-r01/execution.json`；执行后新锁、baseline、deny策略无漂移。

## 2026-11-11 历史恢复修复与 rustix 补丁的 CLI ac2a2c6d 精确绑定

用户对列明本次源码、新锁和原五项完整风险身份的问题直接回答：“同意，仅本次 CLI 候选（推荐）”。原问题与回答保存在主根 `.echo-semantic/local/eclip-history-process-repair-20261111-r01/rustix-fix-candidate-r01/authorization.json`，SHA256 `1363fd5d16716dade859189213edf37c122e7bce1af07516eec60111b5570a3f`。

本次仅采用 CLI consumer `ac2a2c6da75e315ab6a46eb4a917fdfbf88d754667099d8dcba8a8b28b187ad1`（275个 Rust／构建输入）及新锁 `863741e7fdcc7253982d8aa0a99a3f0c683ba57367811acc9157449f8fea1c85`（769包）。依赖身份只将 rustix 1.1.4 更新为 1.1.6／checksum `e5e76742e5294153d4dde1207dbec5bdd81eef6fabdc0d2118babadabfd858aa`，修复新增 `RUSTSEC-2026-0486`；其余768包块、全部依赖边和来源保持。policy只更新 lock＋consumer，SHA256 `326670a101b62a4156c087236f8298ef4f6c90a57ef23d1f48e678f26193a7cf`。原五项完整 name/version/source/checksum/advisory/kind、collector、checker、八控制与扫描设置保持，不增加 ignore、不关闭 fetch/yanked、不扩大过滤或接受未来风险。

原 glib 0.18.5 unsound，以及 proc-macro-error 1.0.4、zvariant 5.13.1、zbus_names 4.3.4、zvariant_derive 5.14.0 unmaintained 仍未修复，本次不是零 warning 审计。候选全目标编译、原八控制和 actual-lock／canonical-origin 两项默认 fresh 严格比较已通过；原 scanner 各1、0漏洞、恰原5 warning，原网络失败及空JSON保留。采用后仍实际执行原八控制及两项默认 fresh 正式门禁，scanner 与 gate 分别记录，正式结果另行补记。

本次不采用 Framework／SDK 的新锁或基线，也不继承给其它仓。Framework 独立完整门禁仍被 SQLite `RUSTSEC-2026-0459` 阻断；GUI 验收由用户人工完成，尚无完整 GUI ≤1秒通过声明。提交、合并、发布与精确 main CI 仍按原流程独立处理。下方 f8 与更早授权、失败和验证保留原切点意义。

正式采用后原8项控制实际自然0；actual-lock与canonical-origin两项默认fresh正式gate／caller均自然0，原官方scanner各自然1、0漏洞、恰原5项完整warning、769包，ignore=[]、noFetch=false。DB为 `fd6f39814c4d3c359fdbe223d0280dec4933f78f`／1458条。两份独立原JSON分别为formal-actual-r01：10795B／SHA256 `c50e6b28b2f7649397030eb21995d07f59b785f1a4941612416689efbaca97e1`；formal-canonical-r01：10795B／SHA256 `c50e6b28b2f7649397030eb21995d07f59b785f1a4941612416689efbaca97e1`。正式执行为主根 `.echo-semantic/local/eclip-history-process-repair-20261111-r01/rustix-fix-candidate-r01/formal/execution.json`，SHA256 `439a4633444d319d13000de7d86e299cef0f57f8505b19d88758c7f0013f9b56`。执行后consumer、正式锁与policy无漂移；旧告警、新增rustix拒绝、网络／空JSON及候选原件均保留。原五风险仍未修复；GUI仍由用户人工验收，Framework／SDK、提交／合并／main CI继续独立处理。

## 2026-11-11 活动流修复的 CLI consumer f8c17e15 精确绑定

用户对列明本次源码、原锁与五项完整风险身份的问题直接回答：“同意，仅此次 f8c17e15 精确绑定（推荐）”。原问答保存在主根 `.echo-semantic/local/eclip-review-repair-20261111-r01/authorization.json`，SHA256 `56f9701be4865ba81c34f3b17abf9e528f81beb84c1a2cfb8f177fb0f0e81b00`。提问中的283为沿用旧记录的数量标注；原collector实际统计275输入，批准的consumer哈希与当前字节始终相同，原问答保留并另记更正，不增加输入或授权范围。

本次仅绑定 consumer `f8c17e156b10a998ce9d2cde50d99a3ad6b1baa9e66caa22230b5457793fc5d4`（275个Rust/构建输入）与原锁 `48eece730daaa9eff539e416861454441c23c54abf02bacaa2c3bdb375bd6329`（769包）。policy仅更新consumer，SHA256 `996ec5d13ad1711e662e371f84c4680e2afb4be199154278f40946a5ddf74dfc`；原五项完整name/version/source/checksum/advisory/kind、collector、checker、八控制、URL、TLS、fetch、yanked与ignore设置均保持。不接受后续新源码/锁/版本/来源或新风险，不向Framework/SDK继承。

原glib0.18.5 unsound，以及proc-macro-error1.0.4、zvariant5.13.1、zbus_names4.3.4、zvariant_derive5.14.0 unmaintained仍未修复，本次不是零warning审计。候选八控制已通过；两项默认fresh候选扫描在GitHub数据库下载阶段失败、原JSON为空，原件保留。两个缓存诊断各为scanner1、零漏洞与原五warning，但noFetch=true，明确不能替代fresh或正式门禁。采用后仍执行原八控制及actual-lock/canonical-origin两项默认fresh正式gate，scanner与gate出口分别记录。完整Rust矩阵、本地前端及受控浏览器资格与真实App/GUI、Provider、main CI分别验收。

正式采用后原8项控制自然0；actual-lock与canonical-origin两项默认fresh正式gate/caller均自然0，两个原官方scanner各自然1、0漏洞、恰原5项完整warning、769包、noFetch=false、ignore=[]。DB为`28d73fc95e5972af3403225a217def57dcaba3c4`／1446条；两份独立完整原JSON各10795B／SHA256 `7d89c8eee75ac2ac45c680577bb5dde6f9a6b7c55a96c2903d10bf0d393334ef`。完整记录为主根`.echo-semantic/local/eclip-review-repair-20261111-r01/formal-risk-execution.json`，SHA256 `f1903c972c190a0ab2bb0d65c48666ae9943ab8802fe58ee02e9338a2c517a0b`。原正式旧consumer拒绝、网络失败/空JSON、候选及缓存诊断全部保留，不追改为fresh成功；275输入与正式policy在执行后复核无漂移。用户明确的14px正文/11px代码及读取/编辑/搜索分类已实施；真实GUI空闲窗口、App/Provider和精确main CI资格仍单独验收，原五风险未修复。

## 2026-11-10 提示词与夹具后继 bb038 的 CLI 精确绑定

用户对本次列明最终源码、原锁和五项风险的问题直接回答：“同意，仅此次 bb038fb1 最终绑定（推荐）”。原问题与回答保存在主根 `.echo-semantic/local/eclip-system-prompt-merge-20261110-r01/fixture-repair-r03/authorization.json`，SHA256 `d44624f59b007839790ea11275018bf273b1163042993f0ec5c114ce11d6f2b3`。此前8c批准保留原切点，未冒作本后继授权或正式采用。

本次只将CLI原五项完整风险身份绑定到consumer `bb038fb1c8e6f864f837b201e40e4f03c5fb19aead5028b9a47258ca1cd7e4c7`（283输入），原锁仍为 `48eece730daaa9eff539e416861454441c23c54abf02bacaa2c3bdb375bd6329`（769包）。相对95b，生产增量仅为提示词与共享正文去重；另有既有装配测试和两个cfg(test)夹具的原子就绪发布修复。集成测试同步当前提示词断言，不改变consumer输入。无新依赖、features、平台调用或原五风险显式消费API。policy仅更新consumer，SHA256 `43a1d6c32c84b0036678141a3b3844f37612525eb678d818a96895dd7b85ccba`；原五项完整name/version/source/checksum/advisory/kind、collector、checker、原8控制和扫描设置保持。

批准前actual-lock/canonical-origin两项fresh官方扫描各自然1、0漏洞、仅原五项完整warning，候选严格比较均0；原8控制在明确候选policy上实际通过。直连fetch失败与空JSON原件保留；后继仅为该进程使用透明CONNECT，官方URL、TLS验证、fetch、yanked和协商不变，未增加ignore/过滤或修改全局网络配置，临时连接已退出。候选结果不代替批准后的原8控制及两项default fresh正式gate，scanner与gate出口分别记录。

首轮全量测试遗漏独立EKO_DATA_DIR并使用macOS临时路径别名，真实101保留；隔离后两个就绪文件竞态的自然101、后继集成旧文字断言的101也保留。两个夹具只改完整内容发布时点，不改生产实现、断言、超时或轮询预算。原15项显式ignored保留，未用单项通过替代完整命令。运行证据位于主根 `.echo-semantic/local/eclip-system-prompt-merge-20261110-r01/`，最终完整门禁和精确main CI仍须实际取得。

原glib0.18.5 unsound及proc-macro-error1.0.4、zvariant5.13.1、zbus_names4.3.4、zvariant_derive5.14.0 unmaintained仍未修复。本次不是零warning审计，不接受未来源码、锁、版本、来源或新风险，不向Framework/SDK继承；App、GUI/手机、真实模型和精确main CI分别验收。下方95b与历史授权、失败保留原切点语义。

正式采用后原8项控制自然0；actual-lock与canonical-origin两项default fresh正式gate/caller均自然0，两个原官方scanner各自然1、0漏洞、恰原5项完整warning、769包，ignore=[]、noFetch=false。数据库为 `d9cb059f3217db87aeccd190b81eaffe8cc29cb9`／1430条；两份独立完整原JSON均10795B／SHA256 `90cdcbd7417299c7989caa0a1529fd90421eae000fbaf12f1753ed63d3a67596`。完整正式记录为主根 `.echo-semantic/local/eclip-system-prompt-merge-20261110-r01/fixture-repair-r03/formal-audit.json`，SHA256 `5ff399c3e2738240b92939e1500ca880d56d5f379e30819588a2ee5cea03c747`。原网络/环境/夹具/旧文字断言失败均保留；临时CONNECT已关闭、scanner及连接读取者归零。最终完整Rust命令及最小feature自然0，core2371通过/0失败/15原有ignored；其它target和doctest分别保留各自原结果，不能把本地门禁当作App、真实模型或精确main CI。

## 2026-11-09 CLI consumer95b 的最终精确绑定

用户对本次具体问题直接回答：“同意，仅本次精确绑定（推荐）”。原问题与回答保存在主根 `.echo-semantic/local/dependency-exact-binding-20261109-r02/authorization.json`，SHA256 `3e394dd4404cb529b1ae8a4f461eda57696fac65b720b985d2007d94a66f18f3`。

本次仅将 CLI 原五项完整风险身份绑定到 consumer `95b7d02ad130a5bbb886183e9c365d780b36ad35a7f9256163375d42cc744a97`（283输入）及原锁 `48eece730daaa9eff539e416861454441c23c54abf02bacaa2c3bdb375bd6329`（769包）。相对554仅六Rust文件变化：生产增量仅SSH POSIX包装保存、传递并关闭独立stdin fd；其余为真实Git/cwd夹具、精确cfg及None后代资源负控。所有依赖/features、五项完整name/version/source/checksum/advisory/kind、原checker/collector/八控制和扫描设置均保持。policy仅机械更新consumer，SHA256 `d65ffe6697a3f799cb7ff4f0d762239d639a27ac3906b7ed3ba965d79b264f11`。

当前源码原完整Rust/GUI八项自然0、两版Node前端验证通过；两次最新default fresh官方scanner各自然1、零漏洞、仅原五项warning，候选严格比较各0。旧两次fetch失败原件与UNKNOWN保留；网络恢复使用当前官方DNS默认直连，未增加ignore、no-fetch、过滤、强制协议或全局网络配置。正式采用后仍须原八控制与actual-lock/canonical-origin两项fresh正式精确门禁实际通过；候选比较不冒作正式gate。

原glib0.18.5 unsound及proc-macro-error1.0.4、zvariant5.13.1、zbus_names4.3.4、zvariant_derive5.14.0 unmaintained未修复。本次不是零warning审计，不接受未来源码、锁、版本、来源或新风险，不向Framework/SDK继承；App、GUI/手机、真实provider与精确main CI独立验收。下方554和旧授权/失败保留其原历史事实。

正式采用后原8项控制实际自然0；恢复后的actual-lock和canonical-origin两项default fresh正式gate/caller各自然0，两个原官方scanner各自然1、0漏洞、精确原5完整warning、769包、ignore=[]、noFetch=false。DB为 `7a40350e1b8ba5b656d909f88222a8059a83d88d`／1422条，两份独立原JSON均10795B／SHA256 `c89fea7b249432cbb925ea45458a3a12ad16c31a9634c22439b1b5e00dd301d9`。原8控制沿首次采用后同切点实际0原件保留，未重复；首次正式POST fetch失败未被追改，成功后继单独记录。完整实际执行为主根 `.echo-semantic/local/dependency-exact-binding-20261109-r02/formal-cli-r02/execution.json`，SHA256 `4fb2e3c90fc8b80accb467fd03190dd5a113c28344c4fef0eabdd5605dd3132f`；handoff SHA256 `e218bde7eba2559cf3dfa0615ba4d414be3f1f556c87c022ed91cf86ed3b6dc2`。283源码、正式d65 policy及工具无漂移，临时透明连接与scanners/readers均已退出；原风险未修复，本事实不替代App/手机和精确main CI。

## 2026-11-09 CLI consumer554 的本次精确绑定

用户对本次具体问题直接回答：“同意，仅本次精确绑定（推荐）”。原问题与回答保存在主根 `.echo-semantic/local/dependency-exact-binding-20261109-r01/authorization.json`，SHA256 `b940901e6c755ea39725be1ad184c6713aa6c9c388f9c29e8d1b4d2ffd305733`。

本次仅将 CLI 原五项完整风险身份绑定到 consumer `55413633c252b53cc79116b374a03d36fcdcfc3ec00dd093d159c91809e6eac4`（283 输入）和原锁 `48eece730daaa9eff539e416861454441c23c54abf02bacaa2c3bdb375bd6329`（769 包）。consumer 仅因微信诊断源码变化，原五项 name/version/source/checksum/advisory/kind、collector、checker、原8控制及扫描策略均不变；不增加 ignore 或过滤。policy 仅更新 consumer 字段，采用后原8控制和 actual-lock／canonical-origin 默认 fresh 正式门禁仍须实际通过，分别记录 scanner 与 gate 出口。

原 glib0.18.5 unsound，以及 proc-macro-error1.0.4、zvariant5.13.1、zbus_names4.3.4、zvariant_derive5.14.0 unmaintained 风险仍未修复；本次不是零warning审计，不接受未来任何新源码、锁、版本、来源或风险，不向其它仓继承。GUI／手机、App和精确 main CI继续单独验收；整体提交合并仍按本次已授权整合目标与原门禁执行。下方旧43ed绑定和失败保留历史原义。

批准后的原8项控制已实际自然0；两个原正式默认 fresh gate/caller均自然0，scanner各自然1、0漏洞、恰原5项完整warning、769包、ignore=[]、noFetch=false。数据库为 `7a40350e1b8ba5b656d909f88222a8059a83d88d`／1422条；两份独立原JSON均10795B／SHA256 `c89fea7b249432cbb925ea45458a3a12ad16c31a9634c22439b1b5e00dd301d9`。完整执行位于主根 `.echo-semantic/local/dependency-exact-binding-20261109-r01/formal-cli-r01/execution.json`，SHA256 `4490c6d7fd133485f256a24cc26c745681f8ebb23005343c92825cce12f68f4e`。283输入、policy和工具无漂移，临时转发与scanner均已停止；原五风险未修复，不以风险gate通过代替App、手机或精确main CI。

## 2026-11-09 SDK 新锁的独立精确裁决

用户对列出精确 pin、锁和新增身份的本次问题直接回答：“同意，仅本次 SDK 精确绑定（推荐）”。原问题与回答保存在主根 `.echo-semantic/local/dependency-exact-binding-20261109-r01/authorization.json`，SHA256 `b940901e6c755ea39725be1ad184c6713aa6c9c388f9c29e8d1b4d2ffd305733`。

本次仅接受 Framework main `3413d64dae23353c6d02c546ac374deded855827` 和 SDK 锁 `95e3caabaf5e72fc71ad1d6b79964eae1883b297f0006667e39c4c3a6eb8c5e5`（654 包）：原49组107个 name/version/source 身份全部保留，仅 quick-xml 组新增 `0.42.0`／`registry+https://github.com/rust-lang/crates.io-index`，现49组108身份。唯一机器权威为SDK仓 `echo-agent-sdk/.cargo/cargo-deny-duplicate-baseline.json`；cargo-deny0.20.2、原四策略命令、严格parser及原四项 audit ignore不变，不新增 allow/ignore。

批准前 actual／canonical 默认 fresh audit均自然0、0漏洞及0额外warning（原4ignore保持），原四策略 deny scanner自然0；旧正式基线因锁变化拒绝的gate1与候选同raw校验0分别保留。批准后须执行原14控制并对完整原raw／receipt正式严格复核，不把候选结果改写成旧正式成功。本次不接受未来 pin、锁、身份或风险，不继承 Framework／CLI 裁决，不豁免完整 SDK、Host、三语、平台或精确 main CI。下方旧锁、旧来源和失败仍按原切点解释。

正式采用后的原14项控制已实际自然0；原未改严格parser对完整原scanner0的raw／receipt执行正式复核自然0，`authorization=ACCEPTED_BY_HUMAN`、`matches_exact_baseline=true`、49组108身份。原raw为695282B／SHA256 `14a615b61b4518ea4b84315bd6be2e1823f2e82e527bc5d091f8145048575616`，未重跑scanner，旧正式gate1保留。采用后执行位于主根 `.echo-semantic/local/dependency-exact-binding-20261109-r01/formal-sdk-r01/execution.json`，SHA256 `5b9ad60aeda348f539f4144400e4b11b6cb66b20eae2a77021ec8342d67c1576`。本次actual／canonical fresh audit各自然0、原4ignore下0漏洞与0额外warning的原件为主根 `.echo-semantic/local/integrated-acceptance-20261108-r01/sdk-main-validation-r01/dependency-candidate-3413-r03/execution.json`（SHA256 `8fba40c1516e36ebafdde6e1ebd0fa6f8b17b57b9918bb5d25758bbb9aeb0e89`）。复核只签依赖输入范围，不冒完整SDK工作源无变化、Host／三语或精确main CI完成。

## 2026-11-09 本次整合交付范围

用户当前目标明确要求框架、应用、SDK、官网和主工程的既有开发成果全部合入各自 `main`，交付时仅保留主分支，并清理多余构建产物、旧制品、备份和日志。用户已澄清 learning 指 `echo-agent/echo-agent-learning`，随框架交付，不是顶层被忽略的样例目录。

本次范围包含经功能核对的历史任务分支和 Exa 移植，覆盖旧迭代“保留 baseline 分支”或“Exa 不在合并范围”的限定；固定历史 tag、必要来源与恢复证据继续保留。仍按任务分支开发、适用本地门禁、PR squash 合入 main、精确 main CI 的原流程执行；子仓提交推送后才更新主工程指针。确认旧分支功能已覆盖且远端 tip 未变化后再清理，不能以删分支替代功能整合。

此范围不扩张任何精确依赖风险接受，不覆盖原数据或用户正在运行的 App，不授权自动 GUI 操作。SDK 升级须独立验收，GUI/真实 Provider/手机收发资格与源码、构建及 main CI 分别记录。

## 当前 GUI 产品名称：Echo

用户于 2026-11-15 明确要求 GUI 产品由旧名称统一改为 **Echo**。对外界面、弹窗、安装包产品名、产品说明、默认助手身份和应用 HTTP User-Agent 均使用 Echo；正文读音为 **/ˈɛk.oʊ/**（EK-oh）。默认用户数据根为 `~/.echo`，工作区及项目状态根为 `<root>/.echo`；绝对 `EKO_DATA_DIR` 仍可覆盖用户根。改名前的用户数据原样保留，不自动读取、搬迁、合并或删除。历史授权、日志、验证原件及其路径保持原义，不通过改名重新签署资格。`echo-agent-cli`、`EkoConfig`、`EKO_*`、`eko.yaml` 和既有 bundle identifier 保留技术标识。通用 `echo-agent` 框架不硬编码产品品牌，产品身份由应用注入。

本文件是 AI agent 在本仓库工作时的**最高优先级约束**(优先级高于 agent 默认行为和任何技能)。请严格遵守。

`echo-agent/AGENTS.md`、`echo-agent-sdk/AGENTS.md`、`echo-agent-cli/AGENTS.md` 各自承载独立的提交门禁与仓库级规范(供独立检出使用)。修改本文件中与子仓库相关的规范时,必须同步更新对应子仓库的 AGENTS.md,防止两边漂移。

---

## 2026-11-08 CLI 源码的本次精确绑定

用户直接回答本次具体问题：“同意，仅本次精确绑定（推荐）”。原问题、原回答及范围保存在主根 `.echo-semantic/local/dependency-exact-binding-20261108-r01/authorization.json`，SHA256 `ad2267dc75aaec224777c4133a00c1c54277906fc6f0152f1a31b9486c24bae1`。

本次仅将CLI原五项完整风险身份绑定到已验证源码提交 `efbf200c0d2ff9c4ff20ba567e2660fa0200e248` 的consumer `43ed071e6471d4ab627520a74843fdd8c3524a023b30c85205270176257c3143`（283个输入），锁仍为 `48eece730daaa9eff539e416861454441c23c54abf02bacaa2c3bdb375bd6329`（769包）。policy只变consumer字段，collector、checker、原五项name/version/source/checksum/advisory/kind和原8项控制保持；采用后仍须原actual-lock及canonical-origin默认fresh正式门禁实际通过，并分别保留scanner与gate出口。

上述原8项控制及两项默认fresh正式门禁已实际通过：每个scanner自然1、精确gate／caller自然0，0漏洞、原5项warning、769包，noFetch=false、无过滤。完整回执为主根 `.echo-semantic/local/dependency-exact-binding-20261108-r01/fresh-formal-r08/execution.json`（SHA256 `d37d2107d27c33064242880ffebdfb63b2c36054ff0969b0b829f1611d42820b`）。早先网络失败与受控中断仍保留，不追改为自然成功；临时进程连接转发已停止，未关闭TLS、fetch或yanked检查，未修改系统网络配置。

本节仅更新下方11月5日CLI consumer42a的当前时态，不改历史授权或失败，也不向Framework/SDK继承。原五项风险仍未修复，不是零warning审计；不预授未来任何新源码、锁、版本、来源或风险。GUI/手机、完整工程与main CI继续单独验收，推送、合并及发布不由此次风险答复授权。对应CLI独立AGENTS同步维护。

## 2026-11-05 两仓新锁的用户精确裁决（历史切点）

用户在当前协调会话直接回答：“同意本次 Framework 8fb62e 与 CLI 48eece 新锁的精确绑定，不自动接受后续新风险。”原文回执为主根 `.echo-semantic/local/dependency-exact-binding-20261105-r01/authorization.json`，SHA256 `a2e324628e7ad1c11dc737405a48cb46a36e8333f109e15f66b4836810815a62`。本节更新下方历史绑定的当前时态，不改旧授权和失败事实。

- Framework 仅接受锁 `8fb62e249fc8fa3114a51b85277f201a98bb190572a80293a91555d8a519e928`（677包）。原49组107个name/version/source身份完整保留，仅quick-xml组新增 `0.42.0`／`registry+https://github.com/rust-lang/crates.io-index`，现49组108身份；唯一机器权威仍为该仓 `.cargo/cargo-deny-duplicate-baseline.json`。原deny策略、cargo-deny 0.20.2、完整四类命令和严格parser不变，所有其它变化继续阻断，不增加ignore/allow。
- CLI 仅接受锁 `48eece730daaa9eff539e416861454441c23c54abf02bacaa2c3bdb375bd6329`（769包），consumer仍为 `42a1dd0dd843ee8629ff12dc20d238dc9356c7b35d29e4bd3b353c0b72d53f42`。该仓policy只更新lock字段；原五项完整风险身份、collector和checker不变，原8控制只机械更新包数量及对应负控。官方scanner真实出口与精确gate分别记录，仍须原actual-lock及canonical-origin两gate实际通过。

这不是风险修复或零warning审计，不预授未来锁、版本、来源、consumer或新风险，不向SDK继承；不授权GUI、提交、推送、合并或发布。局部媒体、完整工程、App及main CI继续分别验收。对应Framework及CLI独立AGENTS已同步本裁决。

## 项目简介(冷启动免重新读)

`eko-workspace` 是 EKO 的顶层 Git superproject,通过 submodule 统一管理四个**互相独立的 git 子仓库**,但不是 monorepo。工作根目录为 `/Users/ls/MyWork/code/ylp_agent_learn/lp-agent`。

技术栈总览:Rust 后端(`echo-agent` 框架 + `echo-agent-cli` 应用)+ React/TypeScript 前端 + Tauri 桌面壳。

### 当前迭代的开发目录与并行边界

用户已指定唯一开发目录 `/Users/ls/MyWork/code/ylp_agent_learn/lp-agent`，四个子仓仍在各自目录内独立维护。源码、工程文档、构建产物、验证回执与恢复材料必须位于该主目录内，不新建外部 worktree；已有外部目录只作冻结迁移来源，成果与必要证据归档回主目录后按依赖和恢复校验结果清理。同一主目录可以多会话并行，但必须按文件明确单一写入责任；验证某一快照期间冻结它及所依赖的源码。

---

## 产品定位与安全边界(做安全决策前必读)

**EKO 是本地个人超级智能助理,运行在用户自己的机器上,不部署到线上,不存在多用户 / 公网攻击场景。**

这条定位是所有安全设计的出发点,影响每一个"要不要加权限门控"的决定:

- **威胁模型是本地的**:没有跨用户隔离、没有公网暴露、没有恶意租户。用户能打开这个应用,本身就说明用户信任这台机器。
- **不要套用线上 Web 服务的威胁模型**:诸如"防 XSS→RCE""防 SSRF 内网穿透""多用户权限隔离"这类线上服务的安全闸,**默认不适用于 EKO**。给本地桌面应用硬加这些门控,只会让正常功能(终端、MCP 扩展)在默认配置下不可用,是典型的过度设计。
- **交互式 vs 自动化要区分**:终端、文件选择器这类是**用户主动操作**的开发者工具,不该被"agent 自动执行权限"(`full-auto`/`default` 等 permission_mode)卡住——那是管 agent 自动行为的闸,不是管用户交互的闸。`full-auto` 这类权限模式只应用于 **agent 自动决策路径**(如 agent 自己跑代码、写文件),不要套到用户直接点的功能上。
- **用户自扩展的能力由用户自己负责**:用户配置 MCP server、加载技能、写 hook,是用户在扩展自己的助理——用户在扩展前会自行评估风险,框架不必越权替用户把关到底。保留对**明显错误输入**(命令名拼错、URL 用了明文 http)的轻量校验即可,不要做权限级拦截。
- **何时该加防护**:仅当(1)防止用户无意中的数据丢失(如覆盖未提交改动)、(2)防止框架自身 bug 造成破坏、(3)本地也成立的通用安全(如不把密钥打进日志)时才加。**默认不加权限门控;要加必须在注释里写明"本地场景下为何仍需要"。**

- **数据持久化方向已由2026-11-13 Goal更新。** Echo 的结构化会话、恢复、ChatEventLog、TaskRuntime及历史分页按当前SQLite设计实施，应用接入所需sqlite/database features可以启用。内部状态库、Agent任务测试库、用户提供数据库各自独立目标与连接；自建业务表统一`echo_agent_`前缀。保留合理的Framework File/InMemory公开选项；旧.echo/.eko数据不自动读取、迁移、合并、删除或回读；当前Goal不实现旧数据采用。开发阶段不以旧schema/迁移兼容成本否决已确认改造。精确依赖风险、用户数据、GUI与Git交付仍按各自边界验收。

- **当前产品目标是 GUI 主入口，继续保留 IM 收发和 cron 后台触发。** 用户已批准从 EKO 退役独立 TUI、REPL、CLI/JSONL 产品入口，不再扩张待退役入口的能力对等目标。GUI 内置终端、Agent shell、桌面最小启动参数、构建命令与独立 SDK Host stdio 不属于该退役范围。先让 GUI/app-core 接管 IM、cron、共享启动/退出和恢复 owner，再删除旧入口；不能按 `src/cli` 目录名连带删除共享能力。GUI、IM、cron 继续保留 Task/Subagent、工具、HITL、记忆、附件与共享恢复。
- **能力目标与当前实现分别验收。** 固定分支和 `pre-retirement-2026-10-24` tag 保留完整旧能力；退役设计或文案不代表实现已经删除。A2A/LSP 是具名批准的跨仓退役，仍须先解除消费者依赖并验证保留契约；不得据此删除其它合理框架公开 API。外部 echo-semantic 工具合同修复继续排除，原校验阻塞保留。
- **纯界面布局能力不要求跨 surface 复制。** `Side Conversation` 仍为 GUI 的侧栏/并行面板能力，提供创建、树形导航和支线管理；IM 的普通 conversation、Subagent 和既有 fork 行为继续保留，不新增 Side Conversation 专用 channel wire contract。现存终端入口的普通对话行为随入口退役核对，不能反向成为长期保留旧入口的理由，也不能连带删除底层共享能力。
- **Agent 协作由 AI 自动组织。** 跨会话通信、主/子 Subagent 消息与协作组编排由 Agent 使用既有工具和运行时完成。GUI 不提供要求用户手动选地址、发送协作消息、维护 Agent 组或管理投递收据的页面/控制台。用户参与并行探索使用 Sidechat 或 Forkchat；既有对话、任务/Subagent 结果呈现及 HITL 保持其核心能力。

> 历史教训:不得把某入口当前未接入 TaskRuntime 误读成底层能力不需要。后继用户已明确批准退役独立终端入口；当前必须验证的是共享能力由 GUI/IM/cron 接管完整，不能沿用旧入口长期扩张目标来阻止退役。

> 历史教训:agent 多次把"动 SQLite schema/迁移"当作反对 DomainProfile 合并等改动的理由,又在清理 SQLite 死字段时把 `SqliteStore`/`SqliteConversationStore` 当"活代码保留"——都是没记住"echo-agent-cli 不需要 SQLite"这一定位,退回到线上服务的迁移思维。定位已固化于此,不得再犯。

> 历史教训:曾有一批安全 commit 给 `create_terminal` / `connect_mcp_server` 加了 `require_full_auto` 门控,导致默认 `default` 权限下终端打不开、MCP 连不上——这是把"线上服务防 XSS"的思维错误套到本地桌面应用上。这类门控已移除,新增功能不要再重蹈覆辙。

### 统一术语:只有 Subagent,没有 Worker(强制)

**`echo-agent` 和 `echo-agent-cli` 在产品模型、领域模型、运行时模型和代码术语中都只有 `Subagent`,没有 `Worker` 概念。** Echo 使用主 Agent、Todo、稳定子会话与独立调用，不消费 PlanTask/图 claim；主/子是协调关系，不固定工作与 Agent 一一对应。`TaskRun → PlanTask → SubagentRun` 仅可用于 Framework 独立图消费者及明确历史记录，不是当前 Echo 模型。

- **禁止新增 worker 术语**:类型、trait、结构体字段、函数、模块、变量、工具参数、事件、日志、注释、文档和 UI 文案均使用 `Subagent` / `subagent`,不得新建 `Worker` / `worker` 命名。
- **内部实现也不例外**:不得以"worker 只是线程池/调度器内部叫法"为由保留两套术语。执行槽、并发许可、运行句柄等若服务于 subagent,也使用 `subagent` 命名。
- **随手清理是强制要求**:后续优化、迭代、修复过程中,只要在所触及的 `echo-agent` / `echo-agent-cli` 代码或文档中遇到遗留 `worker` 命名,必须在同一改动中顺便迁移为 `subagent`,并同步修改调用点、序列化字段、事件、测试和文档;不得继续扩散旧术语。
- **外部固定协议例外**:仅当第三方 API / 协议的固定名称无法修改时,可在最小适配边界保留其原始 wire name,但内部必须立即转换为 subagent 术语,并写明这是外部兼容字段,不是本项目概念。

> 历史教训:项目曾把产品层称为 Subagent,同时在执行器、池、事件和注释里继续使用 Worker,造成两套心智模型并存,也让后续方案误以为存在独立的 worker 层。现在统一删除该区分:它们都是 Subagent。

---

## 关键决策:先调研业界优秀实现,不要闭门造车(强制)

**背景**:曾发生过 agent 凭直觉设计架构(如把"plan 是否被批准"塞进 run 运行时状态机,做出 13 状态的复杂状态机),结果与 Claude Code / Codex / Cursor / Devin 等成熟系统的共识相悖(它们都把 plan 当 artifact、用 prompt/权限驱动批准、不靠运行时状态机锁),引入了本可避免的系统性 bug。这类问题不是"代码写错",而是"没看过别人怎么做就自己拍"。

**规则:遇到关键决策(架构选型、状态机设计、API 形状、Agent 编排模式、数据流模型等),动手前必须先搜索调研业界成熟实现,再给出方案。**

- **必查的参考实现**(按相关度选):
  - **Claude Code**:agent 编排、plan mode、subagent、TodoWrite、工具/权限模型、skills 机制。注意它的 plan mode 是 prompt 注入而非运行时强制——很多"看起来需要状态机"的事,成熟做法是 prompt/行为驱动。
  - **Codex (OpenAI)**:非交互事件流(`codex exec --json` 的 `item.in_progress/completed/failed`)、任务生命周期、sandbox 权限模型。
  - **Cursor / Devin**:plan-then-execute 模式、plan 作为可编辑 artifact、background agent、approval gate 设计。
  - 其它按问题相关度补充(Windsurf、Copilot Workspace、LangChain plan-and-execute、SWE-bench 上的高rank方案等)。
- **怎么做**:用 WebSearch / web reader 查官方文档、设计博客、逆向分析文章、GitHub issue。提炼**跨系统的共性模式**(多个独立实现收敛到同一种做法 = 强信号),再结合 EKO 本地个人助理的定位(见上节)取舍。
- **输出要求**:在给用户的方案/spec 里,明确写出"参考了哪些实现、它们怎么做、本项目为何这样取舍"。不允许只给结论不列依据。
- **不是每次都查**:只有"关键决策"要查。修个明显 bug、改个文案、加个测试不需要。判断标准——**这个决策错了会影响多处、且业界已有成熟做法**,就要查。

> 反面教训:那次 13 状态机的 bug,如果动手前先花 10 分钟查"Claude Code / Codex 怎么做 run 状态机",就会发现它们根本没有"Planning/AwaitingApproval/Ready"这种 plan-审批-状态,会直接避开整个 bug。调研成本远低于返工成本。

---

## 关键决策:这个功能该放在框架还是应用?(强制)

**背景**:本仓库 `echo-agent`(通用 Agent 框架)和 `echo-agent-cli`(EKO 应用)职责分明——框架是可被其它项目复用的通用能力,应用是 EKO 的产品逻辑。但曾出现把 **EKO 专属概念**(本地桌面助手才需要的多资源信号量、approval gate、特定 UI 投影表)硬塞进通用框架的提案,代价是框架被产品逻辑污染、复用性下降,且与"通用框架应保持轻量"的业界共识相悖。

**规则:动手写任何"能放在框架、也能放在应用"的功能前,必须先回答这个问题——它属于框架层还是应用层?想清楚再动手。**

判断标准:

- **放框架的条件**(全部满足):这是**任何**用 echo-agent 的 agent 都可能需要的通用能力(不依赖 EKO 的产品决策)、与具体业务/产品形态无关、可以独立编译、测试和文档化。它不要求已经存在第二个外部消费者；“多个项目可复用”是语义判断，不是等待消费者出现的前置门槛。
- **放应用的条件**(满足任一):只服务于 EKO 的产品形态(本地桌面助手)、依赖 EKO 特有的产品决策(本地优先、交互式审批、特定 UI 字段)、换一个产品就不成立。
- **拿不准时的默认**:放在**应用层**。应用层下沉到框架容易,框架污染后清理难。先在应用层跑通、确认是通用需求,再下沉——这符合"YAGNI"。
- **外部采用量不是资格门槛**:框架本来就是为了吸引新的开发者。没有现有外部调用不能作为拒绝产品无关能力进入 framework 的理由；它只能作为 API 稳定性、文档优先级和是否拆包的补充证据。
- **把应用概念塞进框架的代价**:框架体积膨胀、被特定产品的状态机/并发模型/数据模型绑架,新项目复用时要先剥掉一堆无关代码。这和"过度加权限门控"一样,是典型的过度设计。

### 删除框架代码的判定:echo-agent 不服务于 echo-agent-cli(强制)

**echo-agent 是独立的通用框架,不是 echo-agent-cli 的私有库。** 框架 API 的存在不由 echo-agent-cli 是否调用决定。

**规则:删 echo-agent(框架)任何代码前,判定"死"的标准必须是"框架内部 + 所有合理复用方都不需要",而不是"echo-agent-cli 没调用"。**

具体:

- **❌ 错误判定**:"echo-agent-cli 没用 SqliteStore/没调 HybridCompressor → 框架该删它"。这是把应用当框架的唯一消费者。通用框架提供多个 `Store` 实现(FileStore/SqliteStore/InMemoryStore)、多个压缩器(SlidingWindow/Summary/Hybrid)是**正常的框架设计**——给不同复用方按需选。echo-agent-cli 选 FileStore 是 CLI 的事,不构成删 SqliteStore 的理由。
- **✅ 正确判定**(删框架代码须满足其一):
  1. **框架内部也无人构造/调用**(`#[allow(dead_code)]`、只在 `#[cfg(test)]`、被永远 false 的 guard 挡住),且**不是合理的对外 API**(无 pub、无 doc、无 doctest、非 trait 的多实现之一)。
  2. **被新实现明确取代且新实现覆盖旧的全部能力**(如旧 HumanGate 被新审批路径取代)——此时删的是"框架内部的旧机制",不是"框架对外 API 的一个选项"。
  3. 框架自身的 bug/冗余(如重复的内部 helper)。
- **拿不准时的默认:保留**。框架 API 删了,复用方(现在或将来)的代码会断;留着至多多占一点编译时间。YAGNI 在框架层是**反向**的——对内私有死代码删,对外 pub API 谨慎删。
- **判断动作**:删框架 pub 类型/fn/feature 前,先 grep **整个 echo-agent 仓库**(不只当前 crate)确认无构造点/调用点;再判断它是不是"trait 的多实现之一 / 合理对外选项"——是的话,**即使当前无调用也保留**(它是框架的能力菜单,不是死代码)。

> 历史教训:agent 多次因"echo-agent-cli 没调用"就判定 echo-agent 的 pub API(如 HybridCompressor、SqliteStore)可删,或把"CLI 不用 SQLite"当成"框架该清理 SQLite 实现"。都是把应用当框架唯一消费者。echo-agent 服务的是**所有**用它的项目,CLI 只是其一。

> 历史教训:曾有一份合并方案要把 EKO 的"四信号量并发模型(write/shell/llm/subagent)+ 12 张关系型投影表 + approval gate"全部收归框架 `TaskExecutor`/`TaskStore`,理由是"统一一套调度器"。但这些是编码 agent 才需要的并发约束和 UI 投影,通用框架根本没有——硬塞等于把产品逻辑写进框架。调研后发现这些在应用层做得更好,框架应只保留通用原语。

---

## 关键决策:动手前先查"是不是已经有了"(强制,防重复造轮子)

**背景**:本仓库代码量大、子 crate 多,框架和应用各自有任务/存储/调度/工具的实现,且历史迭代留下过**死代码**(编译进来、注册进来,但运行时永不触达)。曾有一份重构计划要把 `run_id / title / kind / agent_role / files / summary / Skipped / Paused` 等"新增"到框架 `Task` 结构——但这些字段**当时就已经存在**(`task.rs` 里早已写好)。计划是基于过时认知写的,差点做无用功。

**规则:动手新增任何东西(字段、函数、类型、模块、工具、表)之前,必须先在仓库里查清楚:这个东西是不是已经存在?在框架还是应用?是活的还是死的?确认后再决定是复用、扩展还是新建。**

具体怎么做:

- **先用 Grep / Glob 搜整个仓库**(不只当前 crate):按名称、按概念、按相邻命名风格搜。框架和应用常常各自有同名概念的不同实现(如框架的 `create_task` 工具 vs 应用的 `task_create` 工具),要分清哪个是活的、哪个是死的。
- **区分"定义存在"和"运行时可达"**:一个类型/工具可能编译进来甚至注册了,却永远不被调用(典型信号:`#[allow(dead_code)]`、只在 `#[cfg(test)]` 里用、调用点被某个永远为 false 的 guard 挡住)。动手前要确认你要改/删的东西是不是真在跑。
- **能复用就不新建,能扩展就不另起**:发现已有实现能覆盖需求时,优先用/扩展现有的,而不是并行造一套。这和本文件"代码清理:无需兼容,过时代码可直接删"是一条线的两端——发现重复就归一,发现过时就删。
- **框架和应用都要查**:别只看应用就以为"框架没有、需要新增"。应用有某个概念,不代表框架也需要;框架已经有的能力,应用不要重复实现。

> 反面教训:那次"新增 `run_id`/`title`/`kind`/`Skipped`/`Paused` 字段"的计划,如果在动手前对 `Task` 结构 grep 一次,5 分钟就能发现这些字段全已存在,整段 Phase 1 工作量(~2 小时)直接省掉。查的成本永远远低于造轮子的成本。

### 实现前门禁:先定分层,再证明没有重复(强制)

上面两条不是写方案时才考虑的原则,而是**每次实现前必须完成的代码门禁**。任何同时涉及 `echo-agent` 与 `echo-agent-cli` 的能力,动手前必须留下可核验结论:

**必须先想清楚框架层与应用层的定位;严禁重复造轮子。** 分层结论和全仓库重复性搜索缺一不可,不得以工期、迁移复杂度或“先留着以后删”为由跳过。

1. **先写分层判定**:明确列出“通用机制 / EKO 产品策略 / 适配边界”三部分。依赖 DAG、重试、取消、revision safe point 等跨产品成立的机制放框架;DomainProfile、reviewer 策略、worktree、文件权威、UI/TUI/CLI 投影等留应用。没有第二消费者不能阻止通用机制下沉；拿不准时先留应用,不得把 EKO 字段包装成“通用配置”后塞进框架。
2. **先搜完整仓库再新增**:按类型名、trait、字段、行为和调用路径同时搜索 `echo-agent` 与 `echo-agent-cli`;必须区分“已经定义”“已经注册”和“主路径真实可达”。没有完成这一步,不得新增类型、状态、validator、store 或 executor。
3. **严禁平行实现同一语义**:同一种动态 PlanTask 调度、DAG 校验、状态迁移或 revision 语义只能有一个权威实现。迁移阶段可以短暂有 adapter,但每个阶段都必须切换至少一条真实主路径并删除被替代逻辑;禁止只新增抽象、保留旧主循环,把删除工作无限推后。
4. **适配器必须保持薄且转换无损**:应用 adapter 只做类型转换、metadata 注入、产品 policy/hook 和调用框架服务;语义不同的字段(如可执行检查与语义验收)不得为了迁就旧结构而压平成一个字段,转换必须有 round-trip/字段级测试。adapter 不得重新拥有 ready frontier、DAG 主循环、通用重试/取消、死锁判断或第二套 plan validator。若 adapter 开始出现这些逻辑,说明分层已经失败,必须停下来重新设计。
5. **未完全收敛必须显式归档**:如果一次提交只能完成分阶段迁移,必须在 `docs/MASTER-PLAN.md` 写清已切换的权威路径、仍存在的重复、下一阶段删除目标。复杂度只能决定迁移顺序,不能成为长期保留双实现的理由。
6. **应用无图，框架独立图只有一个内核**：Echo 不注册或消费 task_create/task_update/task_list/task_execute、图用途 create_complex_task、PlanTask/依赖/claim及图恢复；Framework 保留独立可选 TaskSpec/TaskExecution/TaskClaim 和唯一 DAG。Echo 普通 Todo/Agent session/invocation/Goal 分别保存原 SQLite 当前事实，主模型安排与目标验收不形成新调度器。不得重新引入进程全局 todo_write、Todo 依赖图、隐藏高级模式、TypeScript Workflow 或改名图引擎。

---

## 四个项目的定位

| 项目 | 类型 | 定位 |
|---|---|---|
| **`echo-agent/`** | Rust crate (`echo_agent` v0.2.0) | **核心 Agent 框架**。生产级 Rust AI Agent 框架:ReAct 引擎、多 agent、记忆、流式、MCP、IM 渠道、工作流。是其他项目的基础依赖。 |
| **`echo-agent-sdk/`** | Rust workspace + TypeScript/Python/Java SDK | **独立 SDK 产品**。拥有 Protocol、Host adapter、明确接受的跨语言合同、三语言 SDK、正式文档、示例、脚本和 CI。Host 精确依赖 framework revision；Protocol 无 framework 依赖；完整 Rust public inventory 仅为非阻断遥测。 |
| **`echo-agent-cli/`** | Rust workspace + Tauri + 前端 | **应用层 = EKO**。基于 `echo-agent` 的 CLI 与桌面应用(品牌名 EKO)。包含子模块:`echo-agent-app-core`(应用核心逻辑、任务/会话/状态)、`web-frontend/`(React+TS+Tailwind v4+Zustand 前端)、`src-tauri/`(Tauri 桌面壳)。 |
| **`echo-website/`** | Vite 站点 | **官网 / 展示站点**。独立的 Vite 驱动网站,与 agent 运行时无依赖关系。 |

> 顶层 `eko-workspace` 仓库只管理跨项目文档、协作规则和 submodule 提交指针。四个目录仍各自是独立 git 仓库(`git -C echo-agent` / `git -C echo-agent-sdk` / `git -C echo-agent-cli` / `git -C echo-website`),子仓库代码必须在所属子仓库内提交。SDK 的 framework build pin 与顶层 framework gitlink 独立管理。

---

## 代码、文档与示例同步(强制)

**文档语言统一使用中文。** 后续新增或修改的设计、计划、说明、验收清单和交付报告均使用中文，不再为形式新增英文副本。代码、命令、API/协议标识及原始日志保留原文；历史证据不因翻译而改写。本规则同样适用于四个子仓库。

### 文档归属边界(强制)

1. **各子仓库承载各自正式、长期维护的框架/SDK/产品文档。** 通用框架概念、公共 API 和框架架构文档归 `echo-agent/`；SDK 合同、语言 API、Host adapter 与 SDK ADR 归 `echo-agent-sdk/`；EKO 产品架构、运行时、交互与应用配置文档归 `echo-agent-cli/`。正式文档必须放在其所属子仓库内，并随该子仓库代码独立提交、维护和发布。
2. **顶层 `lp-agent/` 只承载跨仓库协作内容和阶段性工程材料。** 允许保存跨仓库协作规则，以及测试记录、spec、计划、审计报告、评审材料和阶段验收证据；不得把正式的框架/产品说明文档放在顶层 `docs/`，也不得让顶层文档成为子仓库产品行为或公共 API 的长期事实源。

3. **任何代码修改都必须同步检查并修改对应的文档、`examples` 代码示例以及 `echo-website` 相关内容**,确保实现、示例和对外说明始终一致。
4. **凡是涉及项目架构、关键组件或重点代码的新增与修改，都必须补充或更新对应文档和代码注释**。注释应重点说明设计意图、关键约束和非显而易见的逻辑，不写只是复述代码表面行为的无效注释。
5. **提交前必须明确检查文档、`examples` 和 `echo-website` 是否需要同步更新**。某项与本次改动无关或确实不适用时，必须在提交说明、PR 描述或任务交付说明中写明原因，不得静默跳过。
6. **架构变更必须使用 ADR(Architecture Decision Record)记录**。ADR 至少应包含背景、候选方案、最终决策、取舍理由和影响范围；优先遵循所属子仓库已有的 ADR 约定，没有现有约定时放入该子仓库的 `docs/adr/` 目录。
7. **`examples` 必须纳入可执行的编译或测试链路**，并作为提交前验证的一部分，防止示例与真实 API 长期漂移。新增或修改示例时，必须同步补齐对应的编译或测试入口。

---

## Rust 编码硬性约束(最高优先级)

### 1. 字符串处理:UTF-8 安全,禁止字节级截断

**背景**:Rust `str::len()` 返回**字节数**而非字符数;用字节索引切片(`&s[..n]`、`&s[n..]`)在遇到中文、emoji 等 UTF-8 多字节字符时会切到字符中间 → **panic**。

**规则:处理任意可能含中文/emoji 的字符串时,必须用字符迭代器,全部使用 `take`,禁止字节截断。**

正确写法(本项目既有 pattern,大量在用):
```rust
// 截断到 N 个字符(Unicode 标量值),永不会 panic
let preview: String = s.chars().take(N).collect::<String>();
// 判断长度用字符数
if s.chars().count() > N { ... }
// 需要"前 N 字符 + 后缀"
format!("{}...", s.chars().take(100).collect::<String>())
```

错误写法(**禁止**,会在中文/emoji 上 panic):
```rust
&s[..100]      // ❌ 字节切片,中文 3 字节会切到中间
&s[100..]      // ❌ 同上
s.len() > 100  // ❌ 这是字节数,不是字符数(判断可改用 chars().count())
```

参考既有正确实现:`echo-agent/src/agent/snapshot.rs` 的 UTF-8 安全截断、`trace/mod.rs` 的 `chars().take(80)`、`react/run/execution.rs` 的 `chars().take()`。

### 2. 禁止任何会导致系统 panic 的 API(最严,全部禁止)

**规则:绝不使用任何在异常输入下会 panic 的 API。** 处理外部/不可信输入(用户文本、文件内容、网络数据、工具结果、配置)时尤其严格;内部逻辑同样遵守。

禁止清单 → 必须用安全替代:

| 禁止 | 安全替代 |
|---|---|
| `.unwrap()` | `.ok_or(...)?` / `unwrap_or(default)` / `unwrap_or_else(\|\| ...)` |
| `.expect("msg")` | 同上,带明确错误处理 |
| `arr[i]` / `v[i]`(可能越界) | `arr.get(i)` 返回 `Option`,再处理 |
| `&s[..n]` 字节切片 | `.chars().take(n).collect()`(见上) |
| `"123".parse::<i32>()` 不处理错误 | `.parse().map_err(...)?` 或 `parse::<i32>().unwrap_or(0)` |
| 整数运算可能溢溢出 | `checked_add` / `checked_mul` / `saturating_*` / `wrapping_*` |
| `panic!` / `unreachable!` / `todo!` | 返回 `Result` 或处理该分支 |

**审查尺度**:对每一处 `unwrap`/`expect`/直接索引都质疑。只有"经过前置校验、逻辑上 100% 不可能失败"的极少数内部场景才可酌情保留,且须有注释说明为何安全。

---

## 提交与推送(GPG 签名 + 验证)

### 提交/推送:跳过 GPG 签名

**背景**:本机全局 `commit.gpgsign = true`,但 GPG 签名在当前环境会反复失败。每次提交不要让 git 反复尝试签名再失败。

**规则:所有 `git commit` 必须显式关闭 GPG 签名。**

```bash
# 顶层 superproject 只提交跨项目文档、规则和 submodule 指针:
git add AGENTS.md README.md docs/ .gitmodules echo-agent echo-agent-sdk echo-agent-cli echo-website
git -c commit.gpgsign=false commit -m "..."

# 子仓库代码在对应子仓库目录内单独提交:
cd echo-agent        # 或 echo-agent-cli / echo-website
git add ...
git -c commit.gpgsign=false commit -m "..."
# 推送同理(推送本身不签名,正常 push 即可):
git push
```

> 注意:每个子项目是独立仓库,提交前务必确认当前仓库。跨仓库改动必须先提交并推送子仓库,再提交顶层 superproject 中的 submodule 指针;不得只提交指向未推送子提交的指针。

### 分支规范:任务在非 main 分支开发,按任务合并(强制)

AI 编程常把一个任务拆成很多细粒度提交,逐 commit 跑全量门禁太耗时。因此:

- **新任务必须在非 main 分支开发**,分支命名 `<type>/<user>/<任务名>`。`<type>` 是任务事件类型,与 conventional commits 前缀对齐:`feature`(新功能)、`fix`(bug 修复)、`doc`(文档)、`debug`(排查/诊断类调查)、`refactor`(重构)、`test`(补测试)、`chore`(构建/工具/依赖)。如 `fix/Echoyue/journal-race`、`feature/Echoyue/unified-turn`。worktree 场景见"Worktree 并行开发与合并规范"。main 保持随时可发布。
- 开发阶段可以细粒度拆分提交,每个 commit 只需通过与改动范围匹配的 focused 快检(下节第 1 条),**不要求每个 commit 跑全量门禁**。
- **合并粒度 = 任务**:任务完成后,先 `git merge main` 进任务分支,在任务分支上跑适用的本地全量门禁(下节第 2 条),全部通过后开 PR 并 **squash merge 成一个 commit 进 main**,commit message 用与分支一致的类型前缀(如 `fix: ...` / `feat: ...` / `docs: ...`)。四个子仓库的 CI 仅由 push 到 `main` 触发,任务分支和 PR 不自动触发 CI,不免除合并前本地门禁。合并后必须核验精确 main 提交的 CI 全绿才能完成交付;任何失败仍须修复,不得因已合并而跳过或绕过。交付完成后 `git branch -D` 删除任务分支。
- 跨仓库顺序:echo-agent 的改动先合入其 main,echo-agent-cli 的任务分支再合并(其 CI 跟踪框架 main)。
- 各子仓库的 AGENTS.md 已同步此规范,修改时必须两边一起改。

### 验证分层:迭代快检 + 合并门禁 + 条件矩阵

**规则:开发阶段(非 main 分支)每个 commit 完成与改动范围匹配的 focused 验证即可;全量门禁只在任务合并到 main 前执行,所有已执行命令必须全部通过(零失败、零报错)才能合并。** 不再要求每次任务重复执行默认 feature、all-features 和逐 feature 三套高度重叠的全量矩阵。

**关键:遇到任何失败 —— 包括"预先存在的失败""与我改动无关的失败""测试本身写错的失败" —— 都必须修复,不得跳过、不得绕过、不得用 `--no-verify` 或只跑子集蒙混。** 否则测试套件会逐渐失效,项目无法维护。具体:

- 测试失败 → 修测试或修被测代码,直到对应测试全绿。
- 编译警告/错误 → 全部消除(`cargo clippy` / `cargo test` / `tsc` 零错误)。
- **格式化(强制,CI 依赖)** → `cargo fmt --all` 跑过**且** `cargo fmt --all -- --check` 退出码 0(零 diff)。CI 会跑 fmt 检查,**fmt 不干净的提交会让 CI 红**——本地必须先 fmt 再提交,不能依赖 CI 兜底。前端同理(`prettier --check` / 项目脚本)。
- 只有"全部通过"这一个状态可以提交;不存在"大部分通过就先提交"。

echo-agent-sdk 与 echo-agent 的依赖检查分别按各自独立 AGENTS.md 中经用户接受、绑定各自精确 Cargo.lock 版本/source 组基线的 cargo-deny `warning[duplicate]` 合同执行；framework 既有人类裁决接受精确49组/107个crate-version-source身份，历史锁 SHA-256 `7607c1458036adc04e64858215e21d45f7f8ae1ffa992ad82fba97e7a72aa528`；2026-10-28 Root仅授权已批准A2A/LSP退役的本次c48→1442机械绑定维护，当前676包锁为 `1442bf309239cca9354070fee0d6278bb53cb8aeee0cafa436e97c64a93324af`。原官方scanner自然0、同49组/107身份逐项不变，原未改正式caller复用同一raw/receipt已实际自然0、原policy14项控制自然0；旧caller1/网络1保原。此维护不是新的用户风险接受，不新增ignore/allow，不预授未来锁/组/版本/来源，不扩SDK或CLI。唯一当前机器权威仍为framework独立精确baseline，不从SDK自动继承。两仓均保留官方原始输出及自然退出码，其它类别、新组/少组、版本或来源变化仍阻断。echo-agent-cli 另按其独立 AGENTS.md、`.cargo/accepted-dependency-risks.json` 和 `docs/supreme/specs/cancellation-observation-consumer/dependency-risk-decision.md` 中真实用户已接受的当前交付精六项 lock/consumer 合同执行：锁 SHA-256 `d2e7b7ebc035d35940f20fd9a95628a37ddf13bba2c1d5c828cdac142ae41680`，原 glib 0.18.5、proc-macro-error 1.0.4、bincode 1.3.3 继续冻结；官方 scanner 自然退出 1、零漏洞和恰六项 warning 原样保留，由独立精确风险 gate 退出 0 表示符合已接受合同，不是风险修复或零 warning 审计。新增 warning、漏洞、身份或输入漂移仍阻断，不自动续期或新增 ignore。三仓例外互不继承，编译警告、其它工程与提交/分支门禁保持不变。

#### 1. 迭代快检(开发过程中)

开发过程中优先跑最小相关集合,不要每改一处就重跑全 workspace:

```bash
# Rust:按改动 crate / 测试名缩小范围
cargo test -p <crate> <test_name>
cargo check -p <crate>

# echo-agent 的默认 workspace 快检
cd echo-agent
cargo test --workspace --locked

# 前端:按文件或测试名缩小范围
cd echo-agent-cli/web-frontend
npx vitest run <test-file>
```

快检只用于迭代,不能替代下面的提交门禁。

#### 2. 合并到 main 前门禁(强制)

`echo-agent` 与 `echo-agent-cli` 都是真正的 Cargo workspace。`cargo ... --workspace` 会覆盖 workspace 全成员,**不再逐 crate 重复执行命令**,也不再额外跑一遍默认 feature 的 `cargo check/test/clippy`。

`echo-agent` 在任务分支合并到 main 前执行:

```bash
cd echo-agent
cargo fmt --all
cargo fmt --all -- --check
cargo clippy --workspace --all-targets --all-features --locked -- -D warnings
cargo clippy --workspace --lib --bins --all-features --locked -- \
  -D clippy::unwrap_used \
  -D clippy::expect_used \
  -D clippy::panic \
  -D clippy::unreachable
cargo test --workspace --all-targets --all-features --locked
cargo test -p echo-agent-learning --doc --all-features --locked
cargo check --workspace --lib --no-default-features --locked
```

`--all-targets` 不执行 doctest。上面的独立命令会编译 `echo-agent-learning` 的 `no_run` 入门片段，不调用真实模型；CI 的 learning 分组执行默认 feature 的 `--doc --locked`，不替代本地全 feature 的合并门禁。

`echo-agent-cli` 在任务分支合并到 main 前执行:

```bash
cd echo-agent-cli
cargo fmt --all
cargo fmt --all -- --check
cargo clippy --workspace --all-targets --all-features --locked -- -D warnings
cargo clippy --workspace --lib --bins --all-features --locked -- \
  -D clippy::unwrap_used \
  -D clippy::expect_used \
  -D clippy::panic \
  -D clippy::unreachable
cargo test --workspace --all-features --locked
cargo check -p echo-agent-app-core --no-default-features --locked
```

> `cargo test` 和 `cargo clippy` 都会完成编译,因此不再机械追加一个相同 feature 组合的 `cargo check --workspace`。

#### 3. 条件矩阵(仅相关改动强制)

以下验证只在改动触及对应风险面时执行:

- 修改 `Cargo.toml`、feature 定义、`#[cfg(...)]` 分支、可选依赖或跨 crate 公共 API → `echo-agent` 额外逐个编译根 crate 的独立 feature:

```bash
cd echo-agent
for feature in acp mcp sqlite telemetry topology subagent web media \
  data statistics channels git database rag chart; do
  cargo check -p echo_agent --no-default-features --features "$feature" --locked || exit 1
done
```
- 修改 `echo-agent-cli/src-tauri/`、`src/tauri/`、GUI feature 或相关依赖 → 额外执行:

```bash
cd echo-agent-cli
cargo check --no-default-features --features gui --bin echo-agent-tauri
cargo test --no-default-features --features gui
```

- 修改 `echo-agent-cli/web-frontend/` → 额外执行:

```bash
cd echo-agent-cli/web-frontend
npx prettier --check "src/**/*.{ts,tsx}"
npm test
npm run build
```

如果某个条件矩阵在当前环境无法运行(例如缺系统依赖),必须在提交说明中明确列出未验证项和原因,不得静默跳过。

#### 为什么不再默认跑逐 feature 矩阵

**这是历史血泪教训,违反必导致测试套件失效。** echo-agent 根 `Cargo.toml` 现在同时是根 package `echo_agent` 和 workspace root,显式包含 7 个子 crate(`echo_core`/`echo_macros`/`echo_execution`/`echo_integration`/`echo_tools`/`echo_state`/`echo_orchestration`)。迁移前根 manifest 只是普通 package,`cargo test --workspace` 实际只覆盖根 crate,曾让子 crate 测试编译错误隐藏整个提交周期。

现在 workspace 已经原生解决全成员覆盖问题。逐 feature 矩阵仍能发现 feature 隔离错误,但与 all-features 门禁高度重叠且代价很高,所以改为只在 feature 拓扑、条件编译或公共 API 变化时运行,并继续由 CI/专项审计兜底。

**只有所有适用的合并门禁和条件矩阵全部通过,任务分支才能 squash merge 进 main。**

### CI 职责边界:验证环境差异,不重复本地完整门禁(强制)

完整门禁由开发者在已合入最新 main 的任务分支上执行一次,CI 不再逐项镜像这套高成本
矩阵。四个子仓库的 CI 只在 push 到 main 后运行,任务分支和 PR 不自动触发。
CI 只保留本地 macOS 无法等价提供的独立信号:

- `echo-agent`:Linux all-target/all-feature lint、分组的默认 feature 测试、Windows 编译与
  原子文件替换测试、依赖审计,以及learning test中的semantic baseline target-main
  ancestry合同。main push使用before SHA并checkout完整历史,校验baseline revision属于
  此前main历史。Linux 测试必须按资源组拆分,不得恢复会令
  标准 runner OOM 的单一 workspace test job;all-feature 测试仍属于本地合并前门禁。
- `echo-agent-cli`:Linux all-target/all-feature lint、app-core 默认 feature 测试与 Node LTS
  前端门禁(包含已提交 TypeScript 契约的编译)。app-core 测试必须把 `ts-rs` 导出隔离到
  runner 临时目录,避免覆盖需要人工补齐跨 crate import 的正式契约。完整 workspace、GUI
  test 和 JSONL 产品验收由本地合并前门禁负责,不得仅因共享 runner 资源不足而反复放宽
  产品测试等待时间或加入常驻诊断依赖。
- 同一 ref 的旧 CI run 应在新提交到达时取消,避免过期提交继续消耗 runner。

CI 精简不降低本地提交门禁;任何新增跨平台或依赖策略风险仍应放在 CI 中验证。

### 大重构期间的验证节奏与工具 Schema Budget（强制）

大范围、跨 crate 或跨 surface 重构必须区分迭代快检、阶段集成验证和最终完整门禁，
不得在每个小项目完成后机械重复最昂贵的全量测试：

1. 单个小 Todo 或 lane 只运行与改动直接相关的 focused test、`cargo check`、fmt 和必要的
   契约检查。小项目的本地提交不要求重复 `cargo test --workspace --all-targets
   --all-features`、GUI 全矩阵或 frontend 全矩阵。
2. 完整 workspace/all-feature、GUI/frontend 综合门禁只在源码稳定的阶段合流/冻结点或整个
   重构结束、提交发布前运行一次。若当前 plan 明确要求更早门禁，plan 仍是该阶段权威；
   经用户批准延期时必须记录未执行命令和原因，绝不能把 deferred 伪装成通过。
3. 长时 soak、10k/100k release/scale 测试和 Final Gate 只在整个重构结束时运行；不得因
   `--all-targets` 或某个小项目的默认命令而意外启动这些测试。跳过或中断必须保留真实
   exit code 和日志。
4. 延后完整测试不等于延后修复已知问题：focused 测试、编译错误、警告、格式错误和公开
   契约失败必须在当前行为单元内修复。

工具 schema budget 是既有回归合同，不是大重构期间新增的优化目标：

- `16_000` schema bytes / `4_000` estimated tokens 是当前首轮工具定义的回归门槛，用于
  防止工具说明挤占模型上下文；它不是新的架构冻结条件。
- 在 Task/Agent 等大重构尚未稳定时，不要为了这个门槛提前设计或扩展 deferred load、
  `tool_search` 或工具分组优化；这些优化统一留到工具清单和架构稳定后的专门阶段。
- 必需能力使现有门槛暂时超限时，不得抬高阈值或用改写描述掩盖失败；在批准的合流范围
  内将其作为明确 residual 记录，待整个重构完成后统一重新测量和优化。任何阈值调整都
  必须是独立、可审阅的后续决策，不能混入合流提交。

### 构建并发与批次后 cargo clean

- 每个 Cargo 编译/测试批次结束后及时 `cargo clean` 准确自有 target，替代默认保留增量缓存的历史策略。相邻且针对同一冻结快照的验证命令可组成一批；先将原始日志、真实退出状态和必要制品保存在 target 外，再确认没有活动 cargo/rustc/测试子进程/Host 或其它读取者，最后清理并记录回执。
- 同机最多五条 focused Rust 批次，jobs 不超过 5，dev/test debuginfo 关闭；完整 Rust/GUI/语言矩阵和正式性能测量按协调窗口串行。各批次使用位于唯一主目录内的独立 `CARGO_TARGET_DIR`，禁止清理其它会话或 primary 的缓存。
- 批次前后记录 `df`/`du`。可用空间低于 5 GiB 时停止新构建，优先清理已确认无使用者的自有可重建缓存；清理失败必须明确报告，不能声称已释放。
- 未运行 Cargo 的文档/只读工作不为形式执行清理。工作树、分支、未提交/未跟踪源码、stash、保留 tag 和证据原件按独立维护流程处理，不能借 `cargo clean` 删除。

---

## 代码清理:无需兼容,过时代码可直接删

**规则:本项目不需要保留向后兼容性。** 任何你认为过时、被替代、无人调用的代码(函数、模块、类型、feature gate、注释里提到但已不存在的路径),都可以**直接删除**,不需要为了"可能有人依赖"而保留。

具体:

- 删除优先于保留:如果一个函数被新实现取代、一个 enum 变体不再构造、一个 feature gate 下的代码不再需要,**删掉它**,不要留着加 `#[deprecated]` 或 `#[allow(dead_code)]`。
- 不要为"可能将来还会用"的代码留死路径。YAGNI —— 删了,将来真需要再写(那时上下文更清楚)。
- 重构时,如果发现两套做同一件事的机制(例如"旧的 HumanGate 路径"和"新的审批路径"),确认新的能覆盖需求后,**删除旧的**,不要双系统并存。
- 删除时连带清理:调用点、测试、文档、导入。删完必须通过上节"合并到 main 前门禁";若涉及 feature/`#[cfg]`/公共 API,再执行条件 feature 矩阵,确保没有遗漏的引用。
- 删除是有价值的贡献:死代码和双系统是最大的维护负担。看到就删,不要"留着以防万一"。

> 例外:如果一段代码你**不确定**是否还有人用(例如被反射式调用、被外部插件引用),先 grep 确认无调用点再删;确认不了的,在 PR 描述里标注"疑删,请 review",而不是默默保留。

---

## Worktree 并行开发与合并规范

**背景**：本项目使用 git worktree 在 `echo-agent/.worktrees/` 和 `echo-agent-cli/.worktrees/` 下创建隔离工作区，实现多 feature 并行开发。worktree 模式高效但也有**多个容易踩的坑**——以下规则是实战中沉淀的，必须遵守。

本次用户已收紧为唯一主目录开发：本节保留既有工作树的维护、恢复与交付约束，不授予创建新外部工作树的权限。新会话复用主目录和分配的文件写权，不自动 checkout、合并或清理其它会话的工作。

### 1. Cargo.toml 路径：合并前必须改回相对路径

**坑**：在 worktree 里开发时，为了让 `echo-agent-cli` 编译到 worktree 里未发布的 `echo-agent` 改动，会临时把 `Cargo.toml` 的 `path` 指向 worktree 的绝对路径（如 `path = "/Users/.../.worktrees/fix/Echoyue/xxx"`）。这个路径**只在作者本机存在**，合并后任何其他人 / CI / fresh clone 都无法构建。

**规则**：
- worktree 开发期间可以用绝对路径或 symlink 临时让编译通过。
- **合并到 main 之前**，必须把所有 `Cargo.toml` 中的 `path` 改回**正确的相对路径**：
  - `echo-agent-cli/Cargo.toml` → `path = "../echo-agent"`
  - `echo-agent-cli/echo-agent-app-core/Cargo.toml` → `path = "../../echo-agent"`
- 检查方式：`grep -rn "worktrees\|/Users/" */Cargo.toml`，确保零命中。

### 2. .gitignore 中的 .worktrees/ 不能删

**坑**：`.worktrees/` 目录如果在 `.gitignore` 里被意外删除，后续 `git status` 会把整个 worktree 目录当作未跟踪内容，`git add .` 会把它提交进去。

**规则**：`.gitignore` 必须包含 `.worktrees/`。合并前检查 diff，如果 `.gitignore` 有删除该行的改动，必须还原。

### 3. 合并前必须先 merge main

**坑**：worktree 分支从 main 创建后，main 可能已经有新提交（如另一个 feature 先合并了）。直接 squash merge 会**丢失 main 上的新功能**——diff 看起来像"删除了 main 新加的代码"。

**规则**：
- 合并前，在 worktree 分支上先执行 `git merge main`（比 rebase 简单）。
- merge 时 `commit.gpgsign=true` 的仓库会卡住——用 `git commit --no-gpg-sign --no-edit`。
- merge 后验证 main 的改动还在：grep 关键函数确认未丢失。
- **只有 merge main 成功后**，才能执行 squash merge 到 main。

### 4. squash merge 后的分支删除用 -D

squash merge 不创建 merge commit，`git branch -d` 会报 "not fully merged"。用 `git branch -D fix/Echoyue/xxx` 强制删除——改动已通过 squash 在 main 上了。

### 5. worktree 清理顺序

```bash
git worktree remove .worktrees/fix/Echoyue/xxx --force
git worktree prune
git branch -D fix/Echoyue/xxx
rm -f .worktrees/fix/Echoyue/echo-agent  # 删除临时 symlink
```

### 6. 跨仓库依赖的合并顺序

`echo-agent-cli` 依赖 `echo-agent`。如果框架加了新字段而 CLI 用了它，**必须先合并 echo-agent 到 main，再合并 echo-agent-cli**——否则 CLI 合并后编译失败。

---

## 上下文管理:阶段归档 + 动态窗口(防上下文污染/丢失)

**背景**:长会话里 Agent 会出现注意力涣散、指令遵从下降(上下文污染);但频繁换窗口又丢前因后果(上下文丢失)。本仓库是大工程(多里程碑、跨子仓库、长重构),必须主动管理上下文,不能任其无限增长。

**核心判断:按"耦合度"决定是否同窗口连续,不是按"任务大小"。**

### 规则 1:强耦合任务 → 同窗口连续推进
- 后一个任务**高度依赖**前一个任务的执行结果/调试日志/失败方案 → 留同窗口。
- 典型:写核心逻辑 → 跑测试报错 → 根据报错修 bug → 优化。这些"隐性知识"(报错栈、试过的失败方案)换窗口后同步成本极高。

### 规则 2:弱耦合/原子化/确定性任务 → 换新窗口(或重读文档恢复)
- 任务目标明确、不需要前一个任务的"中间推理过程" → 果断换窗口。
- 典型:主线写完补单测、抽硬编码到 config、删死代码。只需静态代码上下文,不需历史对话。
- **换窗口时必须靠文档恢复全局,不靠记忆**——重读 `docs/MASTER-PLAN.md` + 对应 spec/plan。

### 规则 3:阶段归档(Checkpointing)—— 既是上下文管理,也是状态保全
- **每个阶段完成 + 提交 git 后,立刻更新 `docs/MASTER-PLAN.md`**:状态总表、决策记录、当前在哪、下一步做什么。
- MASTER-PLAN 是**跨上下文的单一事实源**——无论这个会话继续还是新开会话,读它就能恢复全局。
- 旧窗口的冗长报错/废弃思路不进 MASTER-PLAN(那是干扰),只进"高密度知识压缩"(决策 + 状态 + 依据 file:line)。

### 规则 4:小步快跑 + 主动断代
- 同窗口内完成一个"能跑通的特性"或"修一个特定 bug"(约 5-10 轮)。
- 编译通过 + 测试绿 + **git 提交** = 阶段目标 100% 达成 → 这是断代点。
- 断代后:要么更新 MASTER-PLAN 换窗口,要么重读 MASTER-PLAN 在同窗口"刷新"上下文再继续。

### 规则 5:高风险步骤特别审慎
- 动**读写权威/核心数据流/聊天主路径**等高风险改动时,优先在新鲜上下文做(重读文档恢复,不靠长会话记忆)。
- 这类步骤出错代价高(聊天 run 坏、数据丢失),值得用清醒上下文换较低出错率。

### 规则 6:主动提醒换窗口(用户感知)
- Agent **判断该换窗口时(会话已长 + 即将做高风险/弱耦合任务),必须主动明确告诉用户**,不能默默继续或默默停。
- 提醒要说清三件事:(1) 建议换窗口的理由(会话长/步骤高风险/任务弱耦合);(2) 当前状态已归档到 MASTER-PLAN(换窗口不丢上下文);(3) 下一步是什么(新窗口读 MASTER-PLAN 接续)。
- **不替用户决定**——给出"继续本窗口(重读文档刷新)"和"换新窗口"两个选项,让用户拍。
- 典型话术:"当前会话已较长,接下来是写权威切换(高风险)。建议换新窗口——MASTER-PLAN 已记好状态,新窗口读它就能接续。你要继续还是换窗口?"

> 实操:本仓库的 `docs/MASTER-PLAN.md` 已按此规则维护——每个里程碑/阶段推进都更新它。它是"动态窗口策略"的落地:同窗口靠它刷新,换窗口靠它接续,无需人工搬运对话历史。Agent 换窗口提醒是这条策略的"用户接口"——不提醒,用户就无法在正确时机开新窗口。

---

## 工作环境注意事项

- **Bash 工具每次是新 shell**,工作目录不持久。涉及路径的命令必须用绝对路径或在命令开头 `cd` 到目标子仓库目录(否则会出现 "could not find Cargo.toml" / "No such file" 类错误)。
- Rust crate 名用下划线:`echo_agent`(不是 `echo-agent`),`cargo check -p echo_agent`。
- 代码风格:与周围代码一致(命名、注释密度、惯用法)。注释和 commit message 可用中文。
- 用户指令优先级 > 本文件 > 技能 > 默认行为。当用户在对话中给出与本文件冲突的具体指令时,遵循用户当次指令。

## 2026-10-27 本轮 CLI 六项依赖风险的用户复评

用户在新协调会话明确批准“继续保留原六个依赖，完成本次修复和验证”。本轮CLI实际锁为`3fb8955b56e86eb4bef2454d3328b6ef8eb7f36d7663806387f3b990244e7ed6`（856包），运行隔离/Goal边界本次GREEN consumer为`d38f9a06ca1df7f042295d579bf8144ab3a741a92b6b5bd99fb104941c58ecd9`（321输入），机器policy SHA为`97c2fbe65910328dcc8ba83e5e8ae09d19ea28ded3f4bb8df3a2f0cd2fb34225`；唯一机器身份与中文用户裁决仍看`echo-agent-cli/.cargo/accepted-dependency-risks.json`和原`dependency-risk-decision.md`本日后继。旧b0完整消费源未复原已明确告知，本次直接按当前完整来源复评，不伪称旧基准小增量已证明；原六完整name/version/source/checksum/advisory/kind不变。

这替代本文件CLI旧d2e7及其它历史锁/consumer的当前时态；Framework49组和SDK独立例外不继承本项。scanner自然1与精确gate0分别保原件，原六测试和actual-lock/canonical-origin两原门禁实际通过后才有本切片风险资格；本轮后继源变化需复核暴露面、冻结并跑精确gate，锁/身份/范围变化重新裁决，不扩大以后迭代风险接受。Rust/前端/文档/mainCI/原生门禁不变。对应CLI AGENTS已同文义同步。

## 2026-10-29 F15当前CLI五项严格子集的候选绑定

本节只覆盖CLI旧3fb/d38f和较早7659候选的当前绑定时态，原人类“继续保留原六个依赖，完成本次修复和验证”的原话及失败保留，不称用户新批准五项。bincode1.3.3因具名终端入口/syntect闭包退役离开当前锁；剩余五项完整name/version/source/checksum/advisory/kind是原接受六项的严格子集，不接受新风险或以后自动续期。Framework/SDK独立合同不继承此项。

本候选只绑定CLI锁SHA256`399509eeb951c87d407ffd949c60ac4c5b7dcc460a189e078a25f8287f4e2a4f`（768包）、Root指定GUI3后consumer`d027ea4999a8bcbdc8d6262d4cfdd64f4669565135547e2b0e540e0baa01af9e`（273输入），原freeze SHA为`20dc7b2019f78f2bfd5a3b8fbfcfbbedabab8d34b29e6afb13a8e5a3194fcb96`（292构建来源＋14元数据），机器身份仍看CLI `.cargo/accepted-dependency-risks.json`。原human来源、完整321→273复查、此前两次test-only增量以及本次GUI3生产差异均见原风险决策本日后继和ADR0062。6a17→d027实际删除两处no-native成功早退，统一原publication校验与错误传播；源码复查没有新增依赖/native桥或原五风险完整身份，但它是production语义收紧，不能沿旧6a票直接续期。当前实际重算两读并精确绑定d027；后继非Rust文档索引不改变collector的判断也须用两读事实，不给再后来源码签票。正式采用和fresh actual/canonical门禁仍待Root＋唯一writer正常处理，GUI行为/source票不是风险gate。

checker要求当前固定五项完整warning集合，4/6/少项/重复/字段/settings/漏洞/yanked/扫描错误都阻断；原六方法保留并有缺warning和settings反控，scanner命令/URL/fetch/yanked/ignore不改。候选控制和source复评不代表正式actual/canonical门禁通过；原官方scanner自然1与最终精确gate结果继续分列。正式采用仅由唯一owner在reader安全点正常预检，必要Rust验证结束且source稳定后Root另排两原gate。任何source/lock/consumer漂移须具体复核，任何新风险/身份/范围扩大交Root，不自行续期。其它编译、fmt、文档、native、mainCI和发布门禁不变。


### 2026-10-29 当前绑定的真实门禁结果

上述d027/399509五项严格子集已由唯一CLI writer正式采用。原actual-lock和canonical-origin两次调用均保持默认fresh fetch、完整官方输出与自然scanner退出1；独立精确风险gate实际各退出0。两报告均为0漏洞、4项unmaintained及1项unsound，五完整身份与原接受集严格相等，数据库报告commit为`40f5be6fb12ed93fc591bf4ab23b7d793b3f2239`、1381条；Root已对原raw、原caller出口和当前输入逐项复核。原DB六份未跟踪RUSTSEC-0000草稿的存在已如实保留记录，未修改或忽略它们，未将scanner自然1改称零warning审计。

本段只将上节“候选/待正式采用和fresh gate”的本切点时态更新为已采用、已验证；不新增人类风险接受，不把风险标resolved，不续期未来source/lock/consumer变化。原human原话、全身份与暴露复评、真实失败、原six来源及各仓独立合同继续有效；Rust/文档/原生/全矩阵/SDK来源/mainCI和整体Goal仍分别验收。

### 2026-10-31 CLI 当前 f173 精确绑定的真实门禁结果

本节仅更新 CLI 当前绑定时态，保留原人类“继续保留原六个依赖，完成本次修复和验证（推荐）”、退役后五项严格子集及原失败；不新增风险接受，也不授未来来源自动续期。当前锁 SHA256 `399509eeb951c87d407ffd949c60ac4c5b7dcc460a189e078a25f8287f4e2a4f`（768 包）、原 collector `f17364a7e07685e35b90a40af4b70b5893ec60a300c3796aa058efb418e54aa1`（274 输入）及正式 policy `3144106beb2acb946ba313e0c12df4e378fcee6763c18ac59596a56047817294` 精确绑定，五项完整风险身份不变。原八项控制全部通过；默认 fresh actual-lock/canonical-origin 两次官方 scanner 均自然 1、零漏洞和恰五项已接受 warning，独立精确 gate／caller 各自然 0，DB 报告 `2295466c4e9df26647fd67d8fa1c705ac2fc7f81`／1395 条，原六份未跟踪草稿保持。具体原件与中文决定后继见 CLI 原 decision 及其本日 f173 执行回执。新 source/lock/身份/advisory/漏洞/warning/settings 漂移仍阻断，不增加 ignore、不关闭 fetch，不向 Framework／SDK 继承。本段不代替新决定字节的正常 Source／final、原生、性能、main CI 或完整 Goal 验收。

### 2026-10-31 CLI HookTest 单 cfg(test) 的 525f 精确绑定

本节仅记录 Root 已具体审定的唯一测试源码增量：相对已保存 f173／bc08，原274输入仅既有 extension_control/tests.rs 一项修改、新增删除零，生产三文件及其它输入不变。当前 consumer `525f19abeb161c7b118cee03c2e3bbdcd5344cf9f1bf0911509fb969b215f55a`、锁 `399509eeb951c87d407ffd949c60ac4c5b7dcc460a189e078a25f8287f4e2a4f`／768包、policy `e99f7641ec5fb8fe0eb7b792b73470cfa6eb3a827b207daf79bc79b6590c2ff2` 精确绑定。原八工具控制全部通过，默认 fresh actual-lock／canonical-origin 两次官方 scanner 自然1、零漏洞、恰五项原已接受 warning，独立精确 gate／caller 各自然0；DB `2295466c4e9df26647fd67d8fa1c705ac2fc7f81`／1395条与原六draft保护均有真实回执。原人类六项来源、五身份严格子集及全部旧失败保留，不新增风险、ignore、过滤或未来输入自动续期，不向 Framework／SDK 继承。新 Source／final、原生、性能、main CI 和整体 Goal 仍独立；完整原件及中文决定后继在CLI本次 hook-test-fixture-formal-integration-20261031-r01 风险执行目录。

### 2026-11-01 IM/cron 历史与前台续接呈现的当前精确风险绑定

本后继只记录 Root 已具体审定的源码修复和原合同下的实际绑定，不新增人类风险接受，不改旧 525f 及更早阶段的事实。CLI 原 collector 的 274 输入当前两读 `7441191402e2350ea32fdf72052c0a5f68c3ce0431f326608b37a3988b54bf74`，锁 `399509eeb951c87d407ffd949c60ac4c5b7dcc460a189e078a25f8287f4e2a4f`／768，policy `c1993eb7f64c36e81f18eec7768d08fb0045f16d0e74d11fcbcec5a10a5c0b9c`；机器 policy 仅 consumer 字段改变，原五完整风险身份和人类六项原话／退役后五项严格子集保持。八个既有 Rust 输入的具名增量及两审结论见当前风险决定；新增依赖／feature／GTK／glib 宏或通知 D-Bus 调用面为零。原八项控制实际自然 0，默认 fresh actual-lock 与 canonical-origin 官方 scanner 均自然 1、零漏洞、恰原五项 warning，独立精确 gate／caller 均自然 0，原 raw／FP／来源与失败保留。源码、锁、身份、warning 或 settings 再变仍需具体复核，不新增 ignore 或 no-fetch，不向 Framework／SDK 继承，也不替代 Rust／原生／main CI／完整 Goal 验收。

## 2026-11-03 CLI async-executor 去 yank 的精确新锁授权

人类对 Root 原问题 `call_6ffdc346972249549e7c242af391e0b2`／question0 直接回答“允许采用最小修复（推荐）”，明确同意 async-executor 1.14.0 → 1.14.1 单包修复和原五项风险合同的新锁绑定。Root 精票 SHA256 为 `3e3d76e70001c9bf9d6d5552559cebac2718ee2b5a387bc8c3cbd4c8861ea44f`；本条只覆盖这一具体来源，不更改旧授权/失败事实，不预授未来锁或 consumer。

当前 CLI Cargo.lock SHA256 为 `d542c37ea3d32ca9a8064f0ef473fa3e2fd7175c0576c8e97d4564db09ed39e1`（768包）；仅 async-executor 的 version/checksum 改变，其余767个完整package表不变。原 collector 当前 consumer 实际两读仍为 `d5a9668f203ab76633df87eddb1fa4f111b78c30fb85a3599ec1d2477d71660c`（274输入）。`.cargo/accepted-dependency-risks.json` 仅改 lock_sha256，完整 SHA256 为 `f6a42b3ccf90ada2dc639b9999fc2bc70551c2e4f83cce00c2e87347bdde5950`；原五项完整风险身份、decision路径及其余policy字节不变，不接受第六项/yanked，不增ignore、过滤或no-fetch，不向Framework/SDK继承。

人类批准和正式采用不等于工程门禁通过。本正式切点原controls8/8自然0；fresh actual首轮/一次有界网络复试、fresh canonical均在原RustSec fetch阶段自然1、未输出有效审计JSON，当前fresh双gate0仍缺。候选两scanner的零漏洞/原五warning/零yanked结果、旧exact-policy两gate1、r04新yanked及历史网络失败全部保留，不改称正式新gate0。恢复后仍须原actual/canonical默认fresh扫描与精确gate，scanner自然1和独立gate0分列；任何新风险、身份、来源、settings或输入漂移仍阻断。完整事实与人类来源见原风险决定文档的本日后继。Rust、native、main CI、GUI和发布资格继续独立；本条不授NoRun或绕过资源窗口。

## 2026-11-03 CLI 正式 d542/f6/d5 的 fresh 双 gate 已取得

本条为前段fetch失败的时间后继，不改写旧失败或e804原件。Root在当前正式CLI锁 `d542c37ea3d32ca9a8064f0ef473fa3e2fd7175c0576c8e97d4564db09ed39e1`（768包）、policy `f6a42b3ccf90ada2dc639b9999fc2bc70551c2e4f83cce00c2e87347bdde5950`、原collector consumer `d5a9668f203ab76633df87eddb1fa4f111b78c30fb85a3599ec1d2477d71660c`（274输入）上取得新fresh actual/canonical exact gate和caller各自然0。两个原官方scanner自然1，DB263a4d951a0867d4bddc29dddd6d59427c78f9a7/1402，零漏洞、恰原五完整风险warning、零yanked、noFetch=false、ignore=[]；原URL/设置/预算/代理/工具未改。本线只复用Root同raw/receipt并核验完整身份，未重跑scans或8controls。

Root acceptance SHA256为 `0970aa37689ed74530cd4daef28130c5a7199fd1308f6ea1629d736d0364c22b`，完整原件及执行时间见原风险决定的本日后继。人类3e3d精确新锁授权保持充分，本双0只签当前锁/consumer/五身份；旧fetch1/空audit、r04新yanked、候选旧policy两gate1和静态PENDING包全保，不追成旧时通过。原五风险并未修复，scanner1不是零warning审计，不扩第六风险、ignore/过滤或未来输入自动续期，不向Framework/SDK继承。

正常Source/Final仅按两doc新bytes复核，globalClosure不宣称已查。当前仍无CLI Rust/NoRun/GUI/提交GO，SDK独占重型窗；后续publication RED→原684→实际后继consumer/fresh gate→GREEN仍须Root明确资源派窗，不改原tests087、预算或执行ID，也不改ADR0057 76d和原生产patch。

## 2026-11-03 CLI publication 真实验证后的19ec精确来源

本条追加原publication流水线及test-only Clippy修复后的当前时态，不改写早先d5/77d资格、真实RED、Clippy101或任何fetch/yanked/旧policy失败。Root55c391先以真实publication RED为前提采用原684三生产文件，原collector实际两读77d/274、仅3输入变化后才机械绑定policy550675并取得新77d双fresh gate0；同原tests087行为GREEN、executor79/79和6原exact回归随后通过。原tests087 Clippy101因replace_box，按首个未知失败要求停报。

Root74650另行具名批准独审C0/I0/M0的原负控Box就地替换，构造器/identity/sequence/parent/payload/Result/断言/预算/场景不变，不加allow或skip；tests当前精SHA为 `4f495651c40e9b0e77ff56b9be28c9c98af74c60bedbc504625cdc13c31a4766`。原collector采用后实际两读恰 `19ecac5f16256d4141540f528ae1e9e3c604a77b7be7d42676d77dd1ffc31cc4`／274，仅tests一输入变化、无增删，policy仅consumer字段后继为 `b94bbfefeffa523df850299db7a32e5a4e9efa13594c214d52694ab58ce53e05`。锁保持人类3e3d精许的 `d542c37ea3d32ca9a8064f0ef473fa3e2fd7175c0576c8e97d4564db09ed39e1`／768包，原五完整风险及其它policy字节保持；这两个consumer后继来自Root具体Source复评，不是锁许可自动续未来来源。

19ec新cut原controls8/8自然0，fresh actual/canonical两gate和caller自然0；两个原scanner自然1、DB263a4d/1402、零漏洞、恰原五完整warning、零yanked、noFetch=false、ignore=[]。新NoRun自然0/W0/E0，features=[]、test opt0/debug0、j2/inc0与原frozen1.99/private RUSTUP保持，新实际程序2f99d595…取得两目标各exact1P和整个executor79P/0F/0I。六额外回归仅明确复用77d的各exact1P原件，不冒充19ec新程序执行。targeted lib/tests/no-default Clippy -Dwarnings及fmt write/check均自然0，格式化源码差量零；当前Source/Final按最终bytes另有回执，globalClosure不宣称已查。

当前仅具备受控合成Model经过原unattended/RunTurn/Driver/sink/shared log/strict FileStore history的Rust消费者资格；GUI/App/native/外部provider/R03/NodeFull/三语/mainCI/发布未重跑。原五风险未修复，scanner1不是零warning审计；不新增风险、ignore/过滤/no-fetch或跨仓继承，不预授其它源码/锁。程序/完整FP/u64/.d/raw先T外保全，reader0后仍等Root准确clean票；本writer不自行清target或stage/commit/push。

## 2026-11-13 Agent 数据库工具的实现范围

用户说明Agent通常连接测试库或不敏感库，允许复杂的事务原子性、未知提交和取消资源处理采用简单实现。数据库工具使用原生驱动事务与普通错误回执，不建设跨引擎原子性证明、五态提交状态机、操作日志/恰好一次协议或专用取消清算协议；失败写入不自动重放。只读工具与任务自有文件清理归属仍保持，Echo内部持久化/CAS/journal的合同不受此简化影响。本次方向不扩张任何精确依赖风险接受。


## 2026-11-13 当前 SQLite Goal 的新格式与写权

用户最新明确无需后向兼容、不迁移现有用户数据。当前实现仅考虑新格式下的完整功能、事务、幂等、重启恢复和备份；不建设旧数据采用、旧字段/旧摘要/旧序列化字节兼容、旧二进制兼容或长期双写。允许直接整理类型化checkpoint与当前公开契约，并同步当前消费者和示例；合理File/Memory后端的功能继续保留。JSON容器按规范化逻辑值计摘要，opaque/signature字符串或二进制原值保持，不转浮点损坏大整数。既有数据不被自动覆盖、重置或删除；本规则不扩大任何依赖风险、GUI、SDK pin或Git交付授权。

本Goal并行写权：第二位AI独占echo-agent/echo-state/src/journal/（含mod.rs、SQLite后端、必要接口与测试），第三位AI独占echo-agent-cli/web-frontend/中本任务相关文件；后端分页IPC AI独占echo-agent-cli/src/tauri/commands/conversations.rs、tool_executions.rs本任务逻辑及同目录分页/正文辅助模块与专属测试。TaskRuntime接入会话01a1d4da-ad83-7861-8acb-46e1d8423a73独占echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/本任务持久化、读模型和测试；主AI不写或格式化该目录。ChatEventLog/presentation会话01a1d507-52fb-75d1-a26c-a3ba4542047c独占echo-agent-cli/echo-agent-app-core/src/chat_event_log/及相关测试，Main保留其中原有WIP且不并写或格式化；主AI负责其它存储、联合保存、类型化恢复、数据库创建与默认装配、共享schema/owner、Cargo和锁、命令注册、设计计划及最终集成验收。主AI不并写上述保留范围，也不在并行期执行会改写它们的全仓格式化；验证使用独立target与约定的依赖源码冻结窗口。两位AI的任务仅在交付后统一验收，不以协调代替主线实现。
