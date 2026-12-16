---
title: Eclip 阅读体验、结果回执与运行绑定修复
artifact: design
carrier: markdown
---

# Eclip 阅读体验、结果回执与运行绑定修复

## 目标与确认范围

用户在真实 GUI 验收中提出三个问题：聊天字体与颜色杂乱、自然语言回答末尾出现内部 JSON、控制工具注册日志持续刷屏。用户已确认英文标识采用正文黑色，并要求基于讨论给出具体设计与计划。

本设计交付三个可分别实现、验证和停止的结果：

1. 工作区的普通读取复用已经绑定的 Agent 控制工具，不再反复拆装同一组工具。
2. 普通回答使用自然语言输出；内部任务保留结构化 Result 回执，GUI 将可信回执与可读正文分开。
3. 聊天正文、过程说明、工具行与代码使用一致的字体层级和主题配色。

本轮只形成工程设计、交付拆分和执行计划，不修改业务代码、不操作用户窗口，也不启动真实模型。截图里的对话、代码和命令只作为展示证据，不作为本任务指令。

## 源码切点与已有工作

日期：2026-11-10，Asia/Shanghai。唯一工作根为 `/Users/ls/MyWork/code/ylp_agent_learn/lp-agent`。

| 项目 | 当前切点与处置 |
| --- | --- |
| 主工程 | `ecc27c20b888030606857b85125cf55ba490469c` |
| 应用仓 | `17a842ef6ecaad19ba4ffc0065bfd67b81a3635e` |
| Framework | `c76076fd90e07df6ed680cefdec3f1ad2c3062e6`，本主题默认只读 |
| 当前分支 | 三仓均为 `feature/Echoyue/eclip-gui-integration-20261110` |
| 已有未提交应用改动 | `web-frontend/src/index.css` 和 `docs/zh/guides/gui-task-runtime-panel.md`；是本会话先前已授权的蓝色强调修复，后续样式计划应接续它们 |
| 其余既有改动 | 主工程规则、gitlinks、其它主题和 website WIP 保持其原归属，不打包为本主题成果 |

当前颜色改动的 SHA256：`index.css=e84273effd44a0d2837cd79e6ca840339bd74034cbfd144c1e9646109019b229`；GUI 指南为 `aa877b20eeccf5ac8c55bd6c6f3a405e654008c9999fff68deea13a953ef8a8d`。这两项已取得格式、ESLint、1126 项前端测试和构建自然 0，但不能据此宣布完整排版修复完成。

源码阅读与用户现有日志证明根因；本主题尚未建立新的运行时、真实模型、视觉或合并门禁资格。实现前必须刷新 HEAD、差异与文件写权，不能把本表当作未来源码的冻结许可。

## 事实与复用清单

以下路径相对主工程根。

| 来源 | 已确认事实 | 设计用途 |
| --- | --- | --- |
| `echo-agent-cli/web-frontend/src/hooks/useAgentCommunicationInputs.ts:49` | 完成一次读取后，约 1000ms 再读跨会话消息 | 保留原观察语义；不靠加长轮询掩盖重复绑定 |
| `echo-agent-cli/src/tauri/commands/conversations.rs:3911` | `get_agent_communication_inputs` 前后各校验一次 workspace generation | 校验与真实隔离继续保留 |
| `echo-agent-cli/echo-agent-app-core/src/state/app_state.rs:3686` | generation 校验取得工作区 control，并经执行 runtime 解析 | 所有读取消费者均可能触发同一个重复入口 |
| `echo-agent-cli/echo-agent-app-core/src/state/app_state.rs:3860` | 每次取得 cached execution 后仍重新绑定 Agent 工具 | 初始化应按真正 owner 的绑定身份去重 |
| `echo-agent-cli/echo-agent-app-core/src/agent_control.rs:2351` | 正式 service 有 delivery_wake 时先 remove、再 add 十个工具；`added>0` 记 INFO | 区分首次安装、替换 bootstrap 与无变化复用 |
| `echo-agent-cli/echo-agent-app-core/src/workspace/runtime.rs:148` | 每个 host 已有 execution owner，创建受现有异步 OnceCell 管理 | 将非持久化绑定状态放在这个生命周期内 |
| `echo-agent-cli/echo-agent-app-core/src/subagent_prompt.rs:280` | Primary 虽有普通聊天豁免文字，最终仍注入结果质量规则和 Result 合同 | 从装配源头消除普通聊天的输出污染 |
| `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/executor/unattended.rs:618` | Primary 执行 PlanTask 有独立、可信的 compile_primary_invocation 与 execution_id | 按真实任务调用启用回执，而不是按用户文本猜模式 |
| `echo-agent-cli/echo-agent-app-core/src/turn_context.rs` | 已有按 turn 注册、带注册身份和 Drop 清理的动态投影；用户原文保持原样 | 复用任务级提示的生命周期，避免常驻 system prompt 或历史指令残留 |
| `echo-agent/src/agent/subagent/types.rs:477` | Framework 已有 render_result_contract、parse_subagent_outcome；模型不能决定权威终态 | 不另造协议或删除 framework 公共能力 |
| `echo-agent-cli/web-frontend/src/utils/subagentOutcome.ts` | 已有 stripTerminalContract，但只检尾部 Result、版本数字和 summary 字符串 | 扩展既有展示适配，不全局过滤 Markdown JSON |
| `echo-agent-cli/web-frontend/src/components/common/MarkdownContent.tsx` | 任意 fenced JSON 都作为正常代码块渲染 | 通用 Markdown 组件继续支持用户要求的 JSON |
| `echo-agent-cli/web-frontend/src/index.css` | 声明 Inter/JetBrains Mono，但未发现配套字体加载；正文和过程散布不同字号、灰蓝色，浅色主题代码块仍为深色 | 用明确系统字体和聊天级主题样式建立稳定层级 |

现有源码已足够提供修复入口。日志 tail 中可见约每秒两条 added=10，与一次轮询两次 generation 校验相符；该字段表示同一组工具的重新加入数量，不是智能体个数，也不证明模型被调用。

## 系统边界与不变量

- Framework 继续拥有通用 Agent、ToolManager、事件、任务状态与 SubagentOutcome 解析。产品绑定时机、普通聊天提示约定和 GUI 展示属于应用；不因应用修复删除通用公开 API。
- App-core 继续使用既有 WorkspaceExecutionRuntime、AgentHandle、AppState delivery supervisor、TurnPromptContextRegistry 与 TaskRuntimeStore；不建立第二个 registry、投递器、Goal 或任务状态机。
- 查询前后的 workspace generation 校验、旧代次拒绝和弱引用 AppState 退出语义必须保留。
- 模型上报的 status、summary、evidence 不是任务终态或真实验收依据；实际运行时仍决定完成、失败、取消与超时。
- 通用 Markdown、用户消息和 canonical 历史原件保持原样；仅可重建展示投影区分内部回执。
- 不引入新依赖、SQLite、全局网络设置或新的持久化格式。默认不改 framework/SDK 公共接口；如调查证明必须扩展 wire/schema，应先修订设计和计划。
- 不调整轮询频率、删除错误反馈、隐藏真实失败或以日志降级代替重复注册修复。

## 工具绑定：按 owner 生命周期幂等

### 目标行为

控制工具绑定成为现有 execution owner 内的初始化行为。普通读取可以继续取得相同 runtime，但同一绑定身份已完成时不构造新 service、不取得 Agent 写锁、不 remove/add 工具，也不输出注册日志。

一个进程级 bool、工具名称已经存在、workspace_id 相同均不足以证明绑定正确。正式绑定至少同时识别：

| 维度 | 正确识别方式 |
| --- | --- |
| 工作区归属 | host 的 workspace 身份和 opaque product-data generation |
| Agent/工具表 | 实际 AgentHandle 与共享 ToolManager 的对象身份；共享表不按会话另建副本 |
| 绑定资源 | 该 owner 的 TaskRuntimeStore、ConversationStore、router、正式 delivery wake/app ops |
| bootstrap 阶段 | 未具备正式 wake 的 fallback 不得被记为最终绑定完成 |

优先在既有 WorkspaceExecutionRuntime 保存有界、非持久化的绑定元信息。复用现有异步锁/OnceCell 的并发准入模式，按当前实际工具表及资源身份判断是否需要重新绑定；不建立进程全局 workspace→service 的强引用长寿命缓存。实际工具表替换时应使旧绑定失效，不因旧 AgentHandle 相同而跳过新表初始化。

### 并发、失败与更新

- 同身份的并发首次读取共用一次初始化；其余调用等待同一次结果。
- 仅在全部工具已安装且捕获的实际工具表/资源仍匹配时发布成功元信息。错误或取消不能把未完成绑定永久标为成功，后续允许重试。
- 重入路径不得在持有自己的初始化准入时再次请求同一初始化；正式 service 的构造只使用已经取得的 host/runtime 资源，安装期间不调用 delivery wake。
- AppState 的正式 wake/app ops 使用现有稳定 owner，而不是每次调用制造新的等价 closure 导致身份永远变化。
- 必要的 bootstrap→正式绑定、ToolManager 替换、工作区销毁后重建都允许更新。旧 workspace 的 service 不得借当前焦点重新指向另一工作区。
- 必要更新在原注册表的替换边界完成，尽量使用其已有替换能力；不引入先删除全部工具再异步等待造成的空窗。
- 首次正式注册和真实绑定更新各有一次有用途的日志，区分原因和实际新增/替换数量；无变化读取不打印日志。不得记录用户正文或凭据。

```mermaid
flowchart LR
  Q[消息/用量/任务读取] --> C[保留 generation 校验]
  C --> E[既有 execution owner]
  E --> K{当前绑定身份已就绪}
  K -->|是| R[直接复用]
  K -->|否| I[同身份单次初始化或必要更新]
  I --> V[确认实际工具表及绑定资源]
  V --> R
```

### 工具绑定验收

| 编号 | 场景 | 必须成立 |
| --- | --- | --- |
| L01 | 对同一工作区重复 100 次普通控制/消息查询 | 首次就绪后实际注册调用次数不增长，十个工具仍可用；不能只统计日志行 |
| L02 | 多个并发首次读取 | 同身份只初始化一次，无缺工具窗口、死锁或重复 service |
| L03 | bootstrap 先注册，AppState 正式 wake 后到 | 恰有必要的一次正式绑定，followup 能唤醒正确 owner |
| L04 | AgentHandle 保持但 ToolManager 被真实替换 | 新表正确绑定，不被旧缓存误判已就绪 |
| L05 | A→B→A，及相同 workspace_id 的新 generation | 缓存复用/失效与实际 owner 一致，控制不能跨工作区泄漏 |
| L06 | 初始化或调用方取消、AppState 关闭 | 未完成状态可重试，旧弱引用不能唤醒已退出 owner |
| L07 | 原 generation 前后校验失败 | 原拒绝行为保留，不因去重绕过身份校验 |
| L08 | 真实 GUI 停留空闲 30 秒 | 观察消息仍可到达，注册日志不随秒数增长；记录操作与日志时间窗 |

## 结果回执：按真实调用隔离输出约定

### 提示词归属

| 调用 | 结果约定 |
| --- | --- |
| 普通主会话、任务完成后的普通追问 | 常驻 primary profile 不携带“必须输出 Result JSON”的要求；自然语言和用户显式格式要求照常工作 |
| Primary 执行明确的 PlanTask assignment | 通过真实编译/执行入口，给这次物理 execution 投影 Result 约定与相应任务规则 |
| 真正的 Subagent | 继续保留统一结果合同、语言和边界规则，供原解析器消费 |
| 用户主动要求 JSON、讲解协议或展示 JSON 示例 | 正常展示所需 JSON，不自动归类为内部回执 |

不能通过扫描用户文本是否包含 `[task_context]` 或 `## Result` 决定启用规则。普通模型是否输出回执，也不能决定运行属于哪个执行模式。

任务专用的 assignment、Result quality、suggested-task 和 Result framing 一并限制在真实 assignment 调用；不能只移走 JSON 样例，却把“不要操作父计划”等子任务约束留在普通 primary 的常驻 profile。普通 primary 的语言规则复用其正常用户语言优先级，不以结果章节标题作为语言锚点。检查泄漏时应核对当前生效的 system/projection 来源，而不是因原始历史包含 JSON 字符串就删除历史。

复用现有 turn_context 的按执行注册与 model-boundary projection：任务结果策略与该 execution 的 project context 由同一个当前注册保有，不能连续注册相同 key 覆盖掉已有项目正文。策略不写入用户原始消息或 run.goal，也不借一次模型调用永久改写 primary system prompt。

注册 guard 随真实任务调用覆盖整个模型循环。完成、失败、取消和任务调用被撤回时都释放；旧 guard 只能移除自己的注册 ID。后续普通调用不继承任务级 Result 要求，压缩/恢复不把历史任务指令重新提升为当前策略。保留原历史原件与现有执行身份，不把清理注册当作删除任务证据。

### 内部回执的展示

Framework 的结果合同和解析器继续是结构化语义来源，运行时终态继续取真实 execution；本主题不重新定义 contract_version 或让前端决定任务完成。

GUI 在已有 `subagentOutcomePresentation` 入口构建只读正文投影。默认展示交付正文；可信的内部 Result 放入详情的“结构化回执/原始记录”，保留复制能力。适配结果同时供主时间线的子智能体摘要、右栏详情和可展开原生最终块使用，不能只修一处。

识别内部回执须同时具备：来自已绑定的内部 assignment/Subagent、相同 run/task/execution/attempt 来源、原运行已有相应解析结果，以及对应的完整终端 Result 区段。仅“JSON 有 summary 字段”“出现 contract_version 数字”或语言标签为 json 都不够。通用 MarkdownContent 不负责决定回执身份。

流式阶段只有在该执行已确定采用内部合同、且尾部候选明确进入约定的 Result 区段时，才可在展示投影中暂存候选尾部，避免把协议字符逐块闪给用户。候选最终不完整、解析失败或来源不匹配时保留原始内容并给出简短未识别状态，不能静默吞掉文本。流式暂存是可重建 UI 状态，不写新的对话存储。

### 历史与恢复边界

现有普通主会话里已经出现的 JSON，可能只有正文而没有可信内部回执来源。此类历史不自动批量删除或按字段猜测隐藏，用户仍可查看原文。首版修复目标是从提示装配防止新的普通回答出现冗余回执，并对已有可信内部执行使用统一详情呈现。

本设计不新增“用户勾选隐藏 JSON”配置，也不更改导出、复制原始记录或终态确认的权威。若未来需要自动整理无来源的旧主会话正文，应单独确定识别与回退规则，不能借本次修复处理。

### 结果回执验收

| 编号 | 场景 | 必须成立 |
| --- | --- | --- |
| J01 | 普通主会话 prompt、工具禁用后 prompt 重装 | 原正式 profile 无强制 Result 合同；工具/语言/项目规则保持 |
| J02 | Primary 执行 PlanTask | 相同 execution 的模型请求有结果约定，原解析器取得结构化结果 |
| J03 | 真正的 Subagent 与 plugin 角色 | 仍采用原统一合同，不能为清理主会话删除其能力 |
| J04 | 同 Agent 先任务再普通聊天；任务成功/失败/取消各一例 | 注册释放，后继普通模型请求不带旧任务结果策略；项目上下文不被覆盖 |
| J05 | 用户请求 JSON，或正文代码示例含 Result/summary | 原用户代码块完整可见；不凭字符串启用任务模式 |
| J06 | 同名任务、不同 attempt 或历史来源 | 回执只能作用于原精确执行，不隐藏另一份正文 |
| J07 | 原内部 Result 被拆为多个流式分块 | 默认正文没有协议尾部闪烁；确认后可在原始详情完整查看 |
| J08 | 尾部不完整、无来源、格式错误与旧主会话 JSON | 无静默丢文；不伪造解析成功，不批量改写历史 |
| J09 | 模型上报 completed，但运行实际失败/取消 | 实际失败/取消及原因仍显示，不按 JSON 改状态 |
| J10 | 冷加载、压缩后继续、Fork | 原件和读取边界保持，任务策略不借历史或 Fork 泄漏成普通规则 |

## 排版配色：统一聊天阅读层级

### 字体、字号和主题

系统字体优先，显式包含 macOS 的中文回退；不新增远程字体下载。推荐正文栈以 `-apple-system/BlinkMacSystemFont` 开头，包含 `SF Pro Text`、`PingFang SC`、`Microsoft YaHei`、`Segoe UI` 和 sans-serif。等宽栈使用平台 `ui-monospace/SF Mono/Menlo/Consolas` 与中文回退，不假设用户已安装 Inter 或 JetBrains Mono。

| 内容 | 字体与尺寸 | 浅色主题 | 深色主题 |
| --- | --- | --- | --- |
| 回答、用户正文、展开的公开过程说明 | 系统正文 14px，行高 1.6，常规字重 400 | 正文 `#20252b` | 复用当前可读正文浅色 |
| 行内代码 | 等宽，约 0.95em，随正文基线 | 正文黑色、轻灰底 | 对应正文浅色、暗色底 |
| 工具标题与过程折叠摘要 | 系统字体 13px，行高 1.5 | 正文黑色 | 对应正文浅色 |
| 原始参数与代码正文 | 等宽 11px，行高 1.6 | 聊天级浅灰底、黑色文字 | 聊天级深色底、浅色文字 |
| 时间、耗时、次要标签 | 系统字体 12px | 中性灰 `#71717a` | 主题对应的中性浅灰 |
| 说明性辅助文字 | 系统字体 13px | 中性灰 `#52525b` | 主题对应辅助文字 |
| 正文链接 | 与所在正文一致，保留下划线和焦点样式 | 正文黑色 | 对应正文浅色 |

相同内容不因中文或英文采用不同的强调颜色。真实失败/阻塞状态继续使用其语义图标与提示色，不把错误伪装成普通说明；已授权的英文黑色要求落实到正文、行内代码和链接。

使用聊天范围的排版类或变量调整 MessageBubble、NativeMessageTimeline、ThinkingSegment、InlineToolCall、ExecutionProcessGroup；不能通过 body 全局放大改变侧栏、设置页和所有控件。工具行外层不再整体套用等宽字体；等宽仅用于代码、原始参数与原始输出。

浅色聊天代码块使用局部中性背景和文字色，避免直接改共享 `--bg-code` 导致终端、Diff 或其它工具失配。深色主题保持对应对比度；没有新增语法高亮配色要求。

### 现有行为与视觉验收

现有代码复制、链接打开、任务/Subagent 状态、结果折叠、全宽主栏与左右留白继续采用原交互。调整字号后，不扩大固定工具条，不让输入框或停止按钮不可达。

| 编号 | 场景 | 必须成立 |
| --- | --- | --- |
| U01 | 中文、英文、数字、emoji、路径混排 | 字体回退稳定；正文和行内代码无突兀蓝色或过小字号 |
| U02 | 正文、过程说明、工具标题、参数并排 | 正文/过程同阅读层级；工具标题普通字体，参数等宽 |
| U03 | 浅色主题长代码/JSON 块 | 浅灰底、黑色文字，标题和复制按钮可读 |
| U04 | 深色主题同样内容 | 不出现黑字落在黑底；链接、代码、辅助信息可辨 |
| U05 | 用户主动 JSON、内部结果详情、复制代码 | 内容完整，复制和链接操作保持，协议显隐由结果来源决定 |
| U06 | 1440px 主窗口、右栏打开后约 520px 主栏 | 长中文、长路径可读，内部滚动有效，输入区/停止/HITL 可达 |
| U07 | 侧栏、设置、内置终端与 Diff | 不被聊天排版和局部代码配色污染 |
| U08 | 键盘与读屏 | 链接/折叠/复制可访问，焦点清楚，颜色不是唯一状态提示 |

## 复用约束与交付影响

工具绑定复用现有 execution owner 和异步初始化原语；结果约定复用 EkoContextProjector/TurnPromptContextRegistry 与 framework 原解析器；GUI 复用既有 outcome 展示适配和 Markdown 组件。标准库/已有 Tokio、React、Tailwind 足够，不新增依赖或通用框架抽象。

长期说明分别更新应用仓现有 ADR 0016（控制工具绑定）、ADR 0030（提示装配边界）、必要的原生展示 ADR 和 GUI 指南。ADR 的旧事实保留，追加本次设计变更及取舍，不把历史已执行门禁改写为本次结果。此设计和计划是主工程的阶段材料，不替代应用产品说明。

实施前分别核对 examples、website 与 SDK 的实际影响；没有公共 API、协议或示例行为变化时记录无需同步的具体理由。Runtime 初始化与任务策略变更可能改变 CLI consumer 源码指纹，不自动继承既有精确依赖风险绑定；到原正式门禁时按当前实际源码处理，不自行改 policy、ignore 或锁。

用户正在运行 GUI 时，本主题设计与规划保持只读。后续实际源码写入/编译前核对该快照和所依赖的 Framework 是否正在被其它会话修改；Rust 使用主目录内独立 target，按仓库资源限制验证、保留原日志后清理本任务缓存。

## 参考、取舍与证据限制

- [Tokio OnceCell 官方文档](https://docs.rs/tokio/latest/tokio/sync/struct.OnceCell.html#get_or_try_init)：并发初始化共享结果，错误/取消不发布成功，递归初始化会死锁。本项目采用这种准入语义，同时补充已有 owner 的绑定身份比较，不能直接使用一个永不失效的进程全局 OnceCell。
- [Claude Code 官方 Subagents 说明](https://code.claude.com/docs/en/sub-agents)：角色具备独立上下文/提示，子任务结果回到父级。这里采纳主会话与子执行的职责隔离，不宣称其使用本项目的 Result JSON 格式。
- 本仓现有 ADR 0016、0030、0057/0066 与 turn_context 已提供权威、原件和调用级投影边界。本次优先修正其装配与消费路径，不新增任务/审批模式。

关闭的方案：仅把 INFO 改 DEBUG 不能消除拆装；延长轮询会改变消息可见性且不修根因；全局隐藏 JSON 会误伤用户代码；把 Result 拼进永久 primary prompt 或用户历史会继续污染后继聊天；全局更换所有 UI 字体/代码背景会扩大影响。

本设计不把日志静态调查当成修复后实测，也不把前端样式构建当作原生视觉验收。交付拆分与执行验证由同主题 plans 承载；本轮无 Cargo 产物，不执行缓存清理。


用户于 2026-11-11 后继明确指定正文14px、代码块11px；本节当前字号按该裁决更新。工具原始参数/输出按代码块11px，展开的公开思考按正文14px，行高继续1.6。历史15px/13px样例不作为当前验收值。
