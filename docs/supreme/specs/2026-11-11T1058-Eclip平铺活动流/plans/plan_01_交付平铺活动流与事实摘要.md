---
schema_version: 4
slug: eclip-flat-activity-stream/flat-activity-stream
outcome:
  summary: GUI 主会话以统一左边界呈现思考、工具、任务、目标、子智能体和提问，摘要由真实数据确定生成，实时与历史一致，保留原操作和发布权威。
  acceptance:
    - 设计 A01–A16 各有实际结果；九类活动、普通正文、最终答案与待处理请求形成完整阅读路径，缺数据时明确回退。
    - 应用仓当前 AGENTS.md 规定的所有适用本地门禁及条件矩阵自然通过；Rust 展示来源变化按该仓当前机器 policy
      完成独立、精确的依赖风险验证，不继承旧 consumer 的通过。
    - 在 echo-agent-cli/web-frontend 执行 npx prettier --check
      "src/**/*.{ts,tsx}"、npm test、npm run build 自然通过，另校验本次实际修改的 CSS
      格式；保留原始失败与后继结果。
    - 使用受控数据验收浅/深主题、1440px 主窗口、约 520px 分栏与 320px 窄栏；保留截图和人工可读性结论。真实 App、GUI/IM
      并发答复及 native 未取得证据时分别标为待验，不能以组件测试代替。
    - 应用中文 GUI/HITL 指南和现行展示 ADR 同步；无额外摘要模型请求、新依赖、新业务权威或真实用户历史改写。
    - 用户真实GUI后继三项：正文间过程可折叠；历史正文可在Agent现场恢复完成前显示且发送受限；workspace直接展示全部未归档会话、无最近/管理归档标题及主连接竖线。
out_of_scope:
  - 改动 framework/SDK 公共 API、任务或 Goal 提交规则、HITL 回复协议、模型提示词及额外模型摘要调用。
  - 改依赖锁、自动续期精确依赖风险接受、修改 SQLite/持久化业务状态 schema，或另建日志与历史数据库。
  - 覆盖既有字体主题工作、内部 Result 修复、注册工具绑定修复和其它会话的未提交修改。
  - 将原 TaskRuntime 序列与聊天 cursor 当成同一时序，按名称或相邻时间补造 owner、成功、已回答或最终发布。
  - 自动操作用户正在运行的 App、使用真实数据进行视觉验收、提交推送合并、发布和清理其它会话制品。
design_ref: docs/supreme/specs/2026-11-11T1058-Eclip平铺活动流/design.md
design_sections:
  - ref: design.md § 工作区与已有设计边界
    digest: sha256:18a80fd5109703b7e7dccb540d14085f118bc40447ba504ecbfd0e0be22524bd
  - ref: design.md § 目标行为：平铺与阅读权重
    digest: sha256:586159aabfa273ad587875339ba6d5c8c9f4675f8e00ffeccc8ffc02689eeff7
  - ref: design.md § 分类与摘要规则
    digest: sha256:6527c8334ccb3917638df7450d2937aa524ae7cfea4051910c5d932347c6b320
  - ref: design.md § 系统边界与数据流
    digest: sha256:67d2052669e10abe0eabe00b16e374009a4b22c72c4f45a140cfdce93622667c
  - ref: design.md § 身份、排序、更新与去重
    digest: sha256:a2cd55df2b39aa11158592be6651544ad7e764bacf7d5e3a1aeb917b916c58ff
  - ref: design.md § 折叠、最终回答与异常
    digest: sha256:2f15195c6897c17be3cf53eafff497e0851679788858d564de3cd8f99524c619
  - ref: design.md § 提问交互
    digest: sha256:71df86f6cd4873e80f7b6b4d9409c66b212511240fc9d3fa408b4a45fbe62caa
  - ref: design.md § 复用与实现约束
    digest: sha256:efe47f4ba98d43d5a33a4cdb7232a0eb1e188d7475e1159edf8b4047724cf2c8
  - ref: design.md § 验收标准
    digest: sha256:32099e67107b0364491effb0c14487fbdbb9d1ec989765317fe7502a7562d7bb
  - ref: design.md § 2026-11-11 实际 GUI 后继：过程折叠与历史恢复
    digest: sha256:fedae2f5a0b720dddf8b7b8d1e7604f7c0e304ebb44888d72e6aa727263fd008
delivery_ref: null
todos:
  - id: derive-factual-tool-and-reasoning-previews
    summary: 让工具和思考在实时与历史中获得相同的事实摘要，并保留原执行状态和按需详情。
    files:
      - echo-agent-cli/echo-agent-app-core/src/tool_execution.rs
      - echo-agent-cli/echo-agent-app-core/src/tool_execution_projection.rs
      - echo-agent-cli/web-frontend/src/types/api.ts
      - echo-agent-cli/web-frontend/src/lib/activityPresentation.ts
      - echo-agent-cli/web-frontend/src/components/chat/InlineToolCall.tsx
      - echo-agent-cli/web-frontend/src/components/chat/InlineToolCall.test.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ThinkingSegment.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ThinkingSegment.test.tsx
    acceptance:
      - 在取得原完整调用的应用边界派生有界展示字段，复用原工具 summary/manifest 与事件传递；字段缺失的旧记录回退到工具名和
        args_preview，不重新批量下载完整日志。
      - 纯摘要函数提供九类短标签和精确工具动作映射；read_file、shell、grep、web_search、未知工具及 task_list
        等读操作的文案正确，工具别名不授予来源或成功资格。
      - 公开思考使用 96 个 Unicode 字符以内的首段预览并可查看全文；空内容、emoji、Markdown、截断 JSON 和不公开
        reasoning 数据不会导致异常或伪造内容。
      - 运行、失败、取消、超时、未知及耗时仍来自原
        ToolExecution；已有用途说明不能把正在执行渲染成成功。新增与真实数据相关的边界测试，不用类名或样式字符串替代行为验证。
      - "在受控自有 target 执行 cargo test -p echo-agent-app-core tool_execution::
        --locked；在前端执行 npm run test:unit --
        src/components/chat/InlineToolCall.test.tsx
        src/components/chat/ThinkingSegment.test.tsx，并补入实现时实际新增的纯摘要测试选择器。"
  - id: render-one-flat-activity-list
    summary: 把已有原生和恢复路径中的过程渲染成统一活动行，保留正文原序和整轮最终折叠。
    files:
      - echo-agent-cli/web-frontend/src/components/chat/ConversationTimeline.tsx
      - echo-agent-cli/web-frontend/src/components/chat/NativeMessageTimeline.tsx
      - echo-agent-cli/web-frontend/src/components/chat/MessageBubble.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ExecutionProcessGroup.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ToolExecutionGroup.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ActivityRow.tsx
      - echo-agent-cli/web-frontend/src/components/chat/NativeMessageTimeline.test.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ConversationTimeline.test.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ExecutionProcessGroup.test.tsx
      - echo-agent-cli/web-frontend/src/index.css
    acceptance:
      - 运行中的连续过程段拥有独立折叠入口，展开后显示平铺短标签活动行；commentary/partial/unknown
        正文保持原位置和阅读形式，兼容恢复路径也不保留另一套层层缩进。
      - 统一图标、标签、摘要、状态与详情对齐，工具/思考详情仅一次统一偏移；复用前一主题的聊天字体和主题变量，完整代码/Markdown 内部布局正常。
      - 同块 token 与同工具状态增量复用原行；分页沿用原事件身份、焦点和最近显式展开选择，流式更新不会抢回用户折叠选择。
      - 只有原确认最终正文触发整体默认折叠；摘要活动数仅计已恢复行，失败、待答、保存告警和最终正文始终可达，不根据工具成功或流结束改 TaskRun
        状态。
      - 前端 focused 命令为 npm run test:unit --
        src/components/chat/NativeMessageTimeline.test.tsx
        src/components/chat/ConversationTimeline.test.tsx
        src/components/chat/ExecutionProcessGroup.test.tsx；用现有 MessageBubble 和
        ToolExecutionGroup 测试补齐旧记录回退路径。
  - id: present-task-goal-and-subagent-facts
    summary: 让任务、目标和子智能体展示原提交与生命周期事实，且不会混淆事件时状态与当前任务进度。
    files:
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/presentation.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/presentation_tests.rs
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/revisioned_runtime.rs
      - echo-agent-cli/web-frontend/src/lib/nativePresentation.ts
      - echo-agent-cli/web-frontend/src/types/api.ts
      - echo-agent-cli/web-frontend/src/stores/taskRuntimeStore.ts
      - echo-agent-cli/web-frontend/src/components/chat/ConversationTimeline.tsx
      - echo-agent-cli/web-frontend/src/components/chat/NativeMessageTimeline.tsx
      - echo-agent-cli/web-frontend/src/components/chat/SubagentStreamBlock.tsx
      - echo-agent-cli/web-frontend/src/components/chat/SubagentStreamBlock.test.tsx
      - echo-agent-cli/web-frontend/src/components/chat/TaskProgressStrip.test.tsx
    acceptance:
      - 扩展原应用 presentation 补充，仅从原 PlanRevisionCommitted 与已验证运行事实投影有界字段；实时入口和原
        checkpoint 批次回放采用同一字段与校验，generation/coverage/裁剪缺口保持。
      - 计划提交行使用原 revision/task_count；任务读取不叫更新，CAS
        失败不显示已提交。没有结构化差异就不展示新增/移除计数；旧活动不读取今天的 todos 拼出完成数。
      - 原 Goal 更新 API 的成功回执和事件按原 workspace generation/run/版本呈现；没有聊天 cursor
        的更新进入明确标记轮次位置未记录的运行活动区域，失败和未提交文字不成为目标变更行。
      - 任务调用、提交事件、agent_tool 与子智能体生命周期只有在原 producer
        提供精确关联时合并主要入口；不可确认的关联保留区分后的调用/提交事实，不按名称、时间或相邻关系吞原记录。
      - 子智能体任务名、agent、状态和重试 attempt 复用原来源，行内结果预览与右侧详情保持可用；Fork 继承来源只读，不改变控制目标。
      - 使用现有 presentation_tests、NativeMessageTimeline、SubagentStreamBlock 与
        TaskProgressStrip 测试验证成功/拒绝、旧版本/当前版本、跨 run/跨 generation、重复回放和缺前缀。
  - id: present-questions-with-original-hitl-controls
    summary: 把真实人工输入、选择和操作确认接入提问活动，保留唯一表单与正确回复归属。
    files:
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/presentation.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/presentation_tests.rs
      - echo-agent-cli/web-frontend/src/lib/nativePresentation.ts
      - echo-agent-cli/web-frontend/src/types/api.ts
      - echo-agent-cli/web-frontend/src/hooks/chatEventHandler.ts
      - echo-agent-cli/web-frontend/src/hooks/chatEventHandler.hitlReplay.test.ts
      - echo-agent-cli/web-frontend/src/hooks/useTauriChat.ts
      - echo-agent-cli/web-frontend/src/hooks/useTauriChat.test.tsx
      - echo-agent-cli/web-frontend/src/components/chat/NativeMessageTimeline.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ChatPanel.tsx
      - echo-agent-cli/web-frontend/src/components/chat/HitlDialog.tsx
      - echo-agent-cli/web-frontend/src/components/chat/HitlDialog.test.tsx
    acceptance:
      - 从原 InputRequest/SelectionRequest/ApprovalRequest/HitlRequestReleased
        投影问题预览、种类、完整请求身份和原 cursor；冷恢复不会只有工具名而丢失已存在的问题记录，私有 context/完整
        args/答复正文不长期复制到摘要。
      - 活动行点击打开原
        HitlDialog，底部待办入口仍可达；只读活动与原队列共享请求身份，没有第二份表单、回复服务或审批状态机。普通问句仍为普通正文。
      - 使用原提交回执：submitted 与 response_target 匹配后原 pending
        正常移除，活动可保留提交提示；失败保留草稿和原请求重试，旧回调不影响新目标。
      - 释放只记录请求结束；没有真实答复结果时显示结果未记录，不能用本地回调或英文 ToolResult 文本补造已回答。关闭弹窗不批准请求，Fork
        源请求不可答复。
      - 前端 focused 命令为 npm run test:unit --
        src/components/chat/HitlDialog.test.tsx
        src/hooks/chatEventHandler.hitlReplay.test.ts
        src/hooks/useTauriChat.test.tsx；覆盖同 ID 不同
        response_target、释放/提交竞争、后续队列、取消与恢复。
  - id: accept-the-complete-reading-flow
    summary: 完成完整活动流的回放、可读性与操作回归，并同步现行产品说明。
    files:
      - echo-agent-cli/web-frontend/src/testing/nativeChatTimeline.tsx
      - echo-agent-cli/web-frontend/src/testing/nativeChatTimeline.test.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ConversationTimeline.test.tsx
      - echo-agent-cli/web-frontend/src/components/chat/MessageBubble.rendering.test.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ChatPanel.controls.test.tsx
      - echo-agent-cli/web-frontend/src/index.css
      - echo-agent-cli/docs/zh/guides/gui-task-runtime-panel.md
      - echo-agent-cli/docs/zh/guides/gui-hitl-dialog.md
      - echo-agent-cli/docs/zh/guides/hitl-replay-identity.md
      - echo-agent-cli/docs/zh/adr/0066-turn-presentation-and-usage-projection.md
    acceptance:
      - 用同一受控场景串起九类活动、普通说明、流式更新、工具失败、提问与最终发布；对比实时和原日志冷恢复/分页/Fork，身份、摘要、排序和折叠一致。
      - 检查长过程的重复回放不新增活动、首次摘要渲染不触发每行详情请求；展开只加载目标详情，同一目标迟到回包不跨绑定。
      - 对设计 A14/A15 保留受控浏览器截图、键盘结果和实际观察；类名断言不充当对齐/对比度通过。用户运行中 App 的手工待验项明确列出。
      - 更新中文指南和 ADR 的当前展示约定，说明本次替换运行时过程聚合、保留最终整轮折叠与回复权威；旧设计与历史验收不追改为本次成功。
      - 完成 Outcome 的适用全量门禁后核对最终 diff 与源码范围，报告本地实现、视觉、native
        和交付状态；计划在实现与实际验收完成前保持 ready。
  - id: restore-history-with-one-original-read-point
    summary: 批量恢复同一原发布读点并及时展示历史，保留Agent现场及导航接纳边界。
    files:
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/journal.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/event.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/tests.rs
      - echo-agent-cli/src/tauri/commands/conversations.rs
      - echo-agent-cli/web-frontend/src/stores/conversationStore.ts
      - echo-agent-cli/web-frontend/src/stores/conversationStore.test.ts
      - echo-agent-cli/web-frontend/src/components/chat/ChatPanel.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ChatInput.tsx
      - echo-agent-cli/web-frontend/src/components/layout/LeftSidebar.tsx
      - echo-agent-cli/web-frontend/src/components/layout/LeftSidebar.test.tsx
    acceptance:
      - 多条canonical消息共用同一原generation/冻结head与固定batch推进，原selector/barrier/取消/裁剪/换代拒绝不削弱；受控68条消息检查同步/覆盖确认次数不会逐条增长。
      - 普通历史正文先于Agent现场恢复完成显示，原上下文恢复失败保留只读提示；Fork/Side的自定义observer拒绝仍完整保留来源视图，发送不能抢在恢复之前。
      - 工作空间列表保留所有未归档会话及原Side关系，不按最近5条截断，不删除记录或退役全局归档服务；实际原生历史切换分别记录读取/恢复/首屏结果。
artifact_id: plan:e31095cf-28ab-44dd-b544-a167fcdb8a95
lifecycle: ready
---



## Notes

按 Todo 列表顺序实施，第一项建立可复用摘要输入，第二项统一行与折叠，第三、四项补齐领域事实和真实提问，最后验收完整阅读路径。它们共同形成一个 Outcome，不能只做 CSS 就声明九类活动已交付。

`lib/activityPresentation.ts` 与 `components/chat/ActivityRow.tsx` 是本计划明确拟新增的最小纯展示实现；其余主要文件来自当前源码。生成的应用 TypeScript 契约由真实 Rust 来源同步，不能修改框架/SDK 产物或伪造来源。

本主题与上一阅读体验主题共用 index.css、工具行及 GUI 指南。实施前协调单一文件写权并重新核对设计中的源码指纹；设计调查后的其它会话增量先做差异对齐，不重放旧整文件。没有取得共同快照时先做不冲突的已授权工作，不能覆盖正在修改的文件。

本轮授权为设计和计划。没有实施记录；没有运行产品测试、Cargo、App 或 GUI。后续执行入口仅为本文件的精确路径，不按 plan_01 编号选择其它主题。发布与合并状态继续按仓库授权和实际证据单独记录。

2026-11-11 用户已明确要求立即修复独立审查发现的七项问题，并澄清新增标签为读取、编辑、搜索；该后继授权覆盖本次修复、回归和复审。检查点恢复、来源归属、原生回执暂存、提问重开、目标覆盖、历史平铺和排版均属于当前 Outcome 的必要验收，不能延期宣称完成。

2026-11-11 后继字号裁决：正文14px、代码块和工具原始参数/输出11px，行高1.6。
