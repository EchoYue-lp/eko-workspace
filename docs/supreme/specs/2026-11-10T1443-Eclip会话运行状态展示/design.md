---
title: Eclip 会话运行状态展示
artifact: design
carrier: markdown
---

# Eclip 会话运行状态展示

## 目标与确认来源

在主会话的顶部和输入框上方，持续展示用户理解当前工作所需的四项信息：专业运行模式、子智能体、任务列表、Goal。

本设计以当前对话中用户的截图及两次明确修正为产品输入：

- 顶部运行模式展示项目已支持的标准模式、代码模式等专业模式。
- Goal 条固定采用 `[暂停] [编辑] [删除]`；暂停后第一个按钮变为 `[恢复]`。
- 子智能体在顶部聚合，任务列表和 Goal 位于输入框上方。
- 本轮交付设计与执行计划；业务代码实施、提交与发布另按执行授权和仓库门禁处理。

截图内的对话、命令和执行要求只是视觉参考内容，不是本任务指令。

## 当前源码与工作区

调查日期：2026-11-10，Asia/Shanghai。

| 项目 | 调查切点 |
| --- | --- |
| 唯一工作根 | `/Users/ls/MyWork/code/ylp_agent_learn/lp-agent` |
| 主工程 | `54322810a53127597f2ec6f658c082e40bc1fa36`，`fix/Echoyue/eclip-data-directory-20261110` |
| 应用仓 | `41cd4f6a79e9f7312e9c4b7a2b395a2822363c2a`，`fix/Echoyue/startup-warnings-20261110`，调查时无未提交应用源码 |
| 本次写入 | 主工程中新建的本主题工程材料；不接管两个既有任务分支，不修改其它会话文件 |
| 证据类别 | 源码阅读与文档校验；未执行产品测试、构建、真实模型或 GUI 操作 |

实现开始时重新读取指令、HEAD、差异和文件归属；以上切点不是对后续源码的冻结授权。

## 当前可复用实现

下列路径相对主工程根；标注行号是调查导航，不替代实现前重读。

| 现有来源 | 已具备能力 | 本次使用方式 |
| --- | --- | --- |
| `echo-agent-cli/web-frontend/src/components/chat/ChatPanel.tsx:563` | 主栏 header/footer 插槽，GoalBar，`/goal` 联动 | 接入顶部摘要与底部任务条，提取 GoalBar 保留控制语义 |
| `echo-agent-cli/web-frontend/src/lib/workspaceKinds.tsx:28` | 五种工作区类型及图标 | 扩展专业模式展示名称，保持现有工作区名称与图标 |
| `echo-agent-cli/echo-agent-app-core/src/workspace_routing.rs:73` | General/Code/DataAnalysis/Research/Medical 专业配置 | 确定顶部模式的真实配置来源 |
| `echo-agent-cli/echo-agent-app-core/src/agent_pool/pool.rs:1792` | 主路径装配工作区专业配置；创建路径也复用相同装配 | 证明专业配置是运行路径，不从历史 TaskRun 标签猜测 |
| `echo-agent-cli/web-frontend/src/stores/taskRuntimeStore.ts` | 当前运行、计划、Todo、控制、已有刷新和历史视图 | 提供当前会话底部任务/Goal 投影 |
| `echo-agent-cli/web-frontend/src/stores/subagentRunStore.ts` | 执行身份、状态及去重后的子智能体记录 | 提供跨 run 的当前会话摘要；修正过时通道注释 |
| `echo-agent-cli/web-frontend/src/stores/conversationStore.ts:660` | 从全部已保存消息的补充数据恢复子智能体生命周期 | 复用冷恢复入口，并传递读取完整性 |
| `echo-agent-cli/web-frontend/src/lib/nativePresentation.ts:145` | 同 source 合并、journal identity 冲突和 prefix_complete | 作为读取完整性依据，避免第二套事件解析 |
| `echo-agent-cli/web-frontend/src/hooks/chatEventHandler.ts:247` | 实时与回放共用 ingress | 新 UI 订阅既有投影，不另订阅 raw bus |
| `echo-agent-cli/web-frontend/src/components/task/TaskRuntimePanel.tsx` | Goal/plan 版本匹配、状态标签与原控制 | 提取共享展示规则，避免两个面板不同口径 |
| `echo-agent-cli/web-frontend/src/components/task/TaskRuntimeList.tsx` | 任务列表、筛选与 TaskDetail | 摘要点击后定位原任务详情 |
| `echo-agent-cli/web-frontend/src/components/task/SubagentDetailView.tsx` | 子智能体详情与精确执行控制 | 顶部弹层直接导航到已有详情 |
| `echo-agent-cli/src/tauri/commands/task_runtime.rs:649` | resume 按执行配置分流；conversation continuation 先走独立恢复路径 | 区分普通计划恢复与持续 Goal 恢复，不把必须有计划的 UI 条件套到全部运行 |

普通 store-backed turn 已创建 TaskRun，但没有真实计划的普通对话通常被现有 `task_ui_visible` 隐藏；有 TaskRun.goal 不代表用户启用了持续 Goal。Todo 是 PlanTask 的一对一只读投影，不是第二套任务实体。

实时 Run/Subagent 生命周期来自 canonical journaled `chat://event`；`execution://event` 当前只承载二级工具摘要。新实现应遵循真实 ingress，而不是 subagentRunStore 的旧文件头注释。

## 目标界面

```text
会话标题    [代码模式]    [子智能体：2 运行中 ▾]       现有操作
─────────────────────────────────────────────────────
                       对话正文
─────────────────────────────────────────────────────
任务   2 已完成 · 2 进行中 · 3 待处理               [展开]
目标   完成本次重构……                  [暂停] [编辑] [删除]
┌───────────────────────────────────────────────────┐
│ 输入消息                                           │
│ ＋   默认审批                            模型   发送 │
└───────────────────────────────────────────────────┘
```

以上数字是布局示例，运行时必须使用实际数据。

### 顶部：专业运行模式

| 工作区类型 | 顶部文案 |
| --- | --- |
| `general` 或已确认的全局无工作区 | 标准模式 |
| `code` | 代码模式 |
| `data_analysis`，兼容现有 `data` 别名 | 数据分析模式 |
| `research` | 学术研究模式 |
| `medical` | 医学研究模式 |

模式标签表示当前工作区的专业配置。读取 `workspaceStore.current.kind`，不读取右栏选中的历史运行或旧 `TaskRun.domain_profile`；后者在源码中已标为 historical projection。未完成工作区切换时显示“正在切换”；未知类型显示“模式待识别”，不静默标成标准模式。

标签复用工作区图标；点击仅查看简短专业配置说明。专业模式不代表相关 Skill 已全部安装、启用或执行成功，详情不作此承诺。模式切换继续由现有工作区入口负责，本次不新增会话级模式设置或可切换的 Plan/Agent 模式系统。

权限菜单留在输入框；持续执行、暂停、后台触发等状态由 Goal/运行详情展示，不占用专业模式标签。

### 顶部：子智能体摘要与弹层

- 统计对象是当前工作区 generation 与当前会话中，具有完整来源身份的子智能体执行实例；不把 Sidechat、Forkchat、角色模板或后台 shell 当成子智能体。
- 运行中数量按执行实例统计。每次重试有独立 `subagent_run_id`；重复事件不重复计数，不能用按 task 取 latest 的详情 helper 隐藏仍在结算的旧 attempt。
- 数据完整且存在运行实例时显示 `子智能体：N 运行中`；没有运行中实例但存在记录时显示 `子智能体：已结束`；完整且从未有记录时隐藏入口。
- 弹层分组展示“运行中”“需要关注”“已结束”，每行显示名称、任务摘要、状态、已知耗时及重试标记。每次最多渲染 20 行，滚动后继续显示已有集合中的后续行；不因此新建历史采集服务。
- 点击行使用既有上下文面板打开精确 `(run_id, subagent_run_id)`。在查看历史 run 时也不改变主会话摘要范围。
- 加载中显示“子智能体同步中”；存在来源冲突、缺失展示补充或不完整前缀时显示“子智能体状态不完整”，弹层列出“已知记录”。不得显示精确全量计数或把旧的 started 无 terminal 直接宣称为当前仍在运行。
- Fork 继承或导入的来源记录若属于其它会话，仅保持既有来源展示；不计入目标会话，也不成为目标会话控制对象。

### 底部：任务条

- 放在 Goal 条上方，与输入框共用左右留白。原 HITL、队列、输入区和用量统计继续使用各自入口；不把任务条盖在这些内容上。
- 默认折叠，仅展示非零统计；存在任务才显示。没有正式计划的普通对话不生成虚假列表；有可见 run 但计划尚未产生时显示“任务计划生成中”。
- `completed` 为已完成，`running` 为进行中，`pending` 为待处理；blocked/failed/timed_out/cancelled/skipped 分别显示阻塞/失败/超时/已取消/已跳过。窄屏可把异常数量汇总为“需关注”，展开后保留具体状态；不能算进已完成。
- 统计仅使用当前会话 `activeRun`，且 plan 的 run_id、goal_revision、goal_sha256 与当前 Goal 一致。右栏的 `historySnapshot/selectedRunId` 不改变此选择。
- 版本不一致时保留历史入口，条上显示“目标已更新，计划待同步”，不展示旧计划完成率。独立读取发生短暂错配时同样适用。
- 展开后显示任务名称、状态、执行者和已有摘要；区域最高 `min(240px, 30vh)`，超出内部滚动。默认仅渲染第一页 20 项，使用现有集合分页；总数仍从完整 Todo 集合计算。
- 点击行只携带绑定范围和任务身份打开原 TaskDetail，不复制它的编辑、重试、跳过、证据操作。导航状态只保存选择，不保存第二份任务数据。
- 任务是否完成只取 canonical Todo 状态。子智能体成功结束、最终回答出现或当前 token 停止均不直接改变任务/Goal 完成状态。

### 底部：Goal 条

默认文案为 `目标  <目标正文>  [暂停] [编辑] [删除]`。正文单行省略，提供 title 和可聚焦的全文阅读；失败/暂停/预算受阻原因可在下方显示一行状态。Goal 版本号保留在编辑辅助信息中，不作为默认标题。

Goal 继续使用现有可见运行绑定；不把普通 eager run.goal 自动提升为用户显式持续目标。completed/cancelled 后移除当前条，failed 保留原状态和可用操作；历史任务仍能查看。

| 操作 | 行为与确认规则 |
| --- | --- |
| 暂停 | 使用原 pauseRun 精确目标；等待回执与原运行刷新，期间显示“暂停请求处理中”。没有确认时不宣称所有子执行已经停止。状态确认暂停后显示“恢复”；已知活跃子执行/command cell 未结算时先禁用恢复并显示“等待运行结算” |
| 恢复 | 使用原 resumeTaskRun；普通计划任务要求计划与 Goal 匹配。已绑定的 conversation continuation 不以“必须有 plan”作为前置，沿后端原分流检查暂停状态、预算、阻塞和旧 driver 结算；无法证明前端具备执行配置时由原 resume 接口裁决，不复制后端分流规则。不能把 TaskRuntimePanel 当前统一的 planGoalCurrent 按钮条件直接复制到 Goal 条。恢复不创建独立执行器，也不自动开启 continuation |
| 编辑 | 原位展开编辑框、保存/取消及修改原因；保留现有 `/goal` 入口。复用暂停、安全点、goal_revision CAS、30 秒观察预算与草稿保留；提交成功后不自动恢复，旧计划与证据待重新校验 |
| 删除 | 使用既有 cancelRun，语义为结束当前目标并移除当前条；不删除会话、任务历史、产物或底层目录。不额外加确认弹窗；显示处理状态，只有原运行结算为 cancelled，或被原权威确认已完成，才移除当前条。拒绝、异常及仅接受信号均保留目标条和原错误 |

所有操作共用当前目标的 pending/ownership 防重与失效约束。操作发出时捕获工作区 generation、会话 epoch、run_id 和 Goal revision；迟到回执不能清理其它目标的草稿或抢回页面。failed 的暂停按钮禁用并说明原运行已失败；失败恢复继续通过已有任务详情处理。

## 系统边界与数据流

通用运行、DAG、任务状态、重试和取消仍由现有 framework/runtime 管理；GUI 摘要、标签、完整性提示及导航属于应用层。Tauri 继续作为既有查询/控制的适配边界。

```mermaid
flowchart LR
    W[Workspace 当前配置] --> S[共享展示 selector]
    P[TaskRuntime 当前运行与完整 Todo] --> S
    J[持久化展示补充与 journaled 实时事件] --> R[既有 Subagent reducer 与读取完整性]
    R --> S
    S --> H[顶部模式与子智能体]
    S --> F[底部任务条与 Goal]
    H --> D[既有子智能体详情]
    F --> T[既有任务详情与 Goal 控制]
    T --> P
```

selector 只计算展示，不拥有运行状态。允许给既有 subagentRunStore 增加按当前读取范围绑定的非持久化完整性元信息；不得新增第二个任务/Goal/Subagent store 或后端状态 schema。

完整性由当前冷读取 source、journal identity、prefix_complete、presentation_unavailable 及既有 gap 事实共同决定。一次后续实时事件不能把旧缺口自动改成完整；只有覆盖该缺口的原读取结果才能恢复精确口径。空白新会话与缺失日志的旧会话必须区分；后者不得以“未发现记录”宣称从未启动子智能体。

首次加载、会话切换和工作区切换沿原 generation/epoch 边界清理展示选择；元信息与原 reducer 在同一已准入的读取批次提交，防止旧集合与新完整性混搭。现有轮询和实时订阅保持唯一生命周期，组件不各起任务轮询；耗时显示只使用已有时钟及合法 started/duration 事实。

## 复用与实现约束

- 主体实现限定在 `echo-agent-cli/web-frontend`；现有恢复合同足够支撑首版，不预先增加 summary API。
- React、Zustand、Tailwind、lucide 和现有 Modal/菜单/详情已经覆盖需求；不新增依赖、不引入数据库。
- 新增最小 UI 为专业模式标签、子智能体弹层、任务进度条；GoalBar 从原位置提取，保留原控制实现。
- 共享状态标签、Goal/plan 匹配和恢复可用性规则从现有任务面板提取；保持原有含义，避免并行维护。
- 仅新增范围绑定的任务定位参数，复用 RightRail → TaskRuntimePanel → TaskRuntimeList → TaskDetail；缺失任务时明确提示，不自动打开另一项。
- 既有导航宽度与分栏规范继续适用，不恢复常驻多标签工作台或手动 Agent 协作控制台。
- 保持既有专业工作区配置权威和 ADR 0015、0037、0057、0066 的边界；本次只是既有能力的 UI 投影与导航扩展，不引入新的架构权威。
- 后续实施若发现必须修改后端公开合同、持久化格式或生命周期，先修订本设计及计划，不能作为界面工作顺带扩张。

## 视觉与可访问性

复用当前 52px 头部、主题变量与聊天左右留白。宽度足够时显示完整模式名及运行中数量；主栏宽度不足时改为同语义图标和短标签，完整名称通过 tooltip/读屏提供。不能只按整个窗口宽度判断，因为右栏会压缩主栏。

模式说明与子智能体弹层支持 Tab、Enter、Escape、外部点击关闭、关闭后焦点返回。任务折叠使用 aria-expanded；数量变化仅播报摘要，不按每个 token 刷屏。状态均使用图标加文字，不单靠颜色。流式输出不强制展开任务列表、不改变阅读位置。

## 异常与验收标准

| 编号 | 场景 | 通过标准 |
| --- | --- | --- |
| A01 | 全局及五类工作区 | 模式映射正确，切换中不闪现错误专业模式，未知类型有明确提示 |
| A02 | 普通对话委派但无正式 plan | 顶部能看子智能体，底部不伪造任务列表/持续 Goal |
| A03 | 多轮多个 run、同 task 重试 | 跨 run 记录完整；按执行身份去重；不同 attempt 不互相覆盖 |
| A04 | 同事件实时与 replay、恢复后又到达 terminal | 状态不回退，不重复计数，不按 role 名称合并执行 |
| A05 | 冷恢复、超过 256 runtime events、超过常规 journal 尾窗 | 顶部复用完整展示补充；不把单页当全部；缺口明确可见 |
| A06 | unavailable、prefix 不完整、journal identity 冲突、老记录无可信来源 | 显示状态不完整，保留已知记录，不伪造全量或 0 |
| A07 | 工作区 generation 变化、快速切换会话/支线、Fork 来源记录 | 无跨范围统计、控制或迟到覆盖；继承记录不计成目标会话执行 |
| A08 | Todo 八种状态、计划与 Goal 版本错配 | 统计与正式详情一致；异常不计完成；错配时显示计划待同步 |
| A09 | 右栏正在查看另一历史 run | 顶部/底部仍属于当前会话；点击任务精准打开当前计划的该任务 |
| A10 | Goal 暂停、恢复、仍有活跃子执行、阻塞与失败 | 按原控制资格处理，信号接受不冒作物理结算，不误启另一目标；已绑定持续 Goal 无计划时仍可走原恢复分流，普通计划失配不能绕过限制 |
| A11 | Goal 编辑冲突、超时、旧计划失效、`/goal` | 保留草稿与原错误；不放宽 CAS/观察预算；不自动恢复旧计划 |
| A12 | Goal 删除被拒/异常/接受未结算/终态 | 失败与等待保留条；确认终态后移除；重新加载后原历史仍可查看 |
| A13 | 长中文/emoji、主栏窄宽、右栏打开、1000 项 Todo | 不溢出、不截断 Unicode，列表分页和内滚动，输入/停止/HITL 可达 |
| A14 | 键盘与读屏、暗色/浅色 | 菜单和折叠可操作，状态与名称可读，焦点返回正确 |

## 关键取舍与参考

1. 顶部专业模式复用工作区配置。曾讨论的“标准/持续目标”映射已由用户纠正并关闭；持续执行状态属于 Goal，不是专业模式。
2. 已有会话展示补充支持跨 run 冷恢复，选择补齐读取完整性；不增加逐 run 无限回放或平行 summary 服务。
3. 任务摘要和原详情共用状态来源与导航，避免把快速概览变成第二套可编辑任务系统。
4. 用户已确认删除意味着结束当前目标、移除当前条、保留历史；按钮不采用历史硬删除语义。

视觉位置参考用户截图；交互对照 [Claude Code 官方子智能体说明](https://code.claude.com/docs/en/sub-agents#finished-subagents-in-the-panel-and-task-list)：运行中摘要与任务/执行详情分离，完成后仍可检查记录。本项目取其渐进展开方式，状态保留、取消和恢复严格使用 Eclip 原合同；不复制其具体保留时长、权限或运行策略。

本主题承接既有 `echo-agent-cli/docs/supreme/specs/unified-agent-pane/design.md` 的上下文面板原则，其历史 TUI/CLI 范围不覆盖当前 GUI 产品收敛规则。实施后长期产品说明更新到应用仓 `docs/zh/guides/gui-task-runtime-panel.md`，本文件保留为阶段工程设计。
