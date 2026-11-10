---
schema_version: 4
slug: eclip-conversation-runtime-status/plan
outcome:
  summary: 在 Eclip 当前会话顶部与输入框上方交付准确、可恢复且可操作的专业模式、子智能体、任务和 Goal 展示。
  acceptance:
    - 设计 A01–A14 均有对应验证结果；两处 UI 在当前会话、冷恢复、历史详情、切换和操作失败后使用同一权威数据，覆盖缺口保持可见。
    - 在 echo-agent-cli/web-frontend 执行 npx prettier --check
      "src/**/*.{ts,tsx}"、npm test、npm run build，全部自然成功；最终应用分支执行其 AGENTS.md
      规定的适用完整本地合并门禁，保留真实失败与后继修复记录。
    - 完成中文产品说明同步及 docs/examples/website/SDK 影响核对；原生视觉验收结果单独记录，未实际执行的项目不得写成已通过。
out_of_scope:
  - 新增专业模式切换协议、恢复已删除的 Chat/Task/Auto 或 Plan/Agent 模式状态机。
  - 新增任务、Todo、Goal、Subagent 的第二套权威、持久化存储、轮询生命周期或后端 summary 服务。
  - 修改 framework/SDK 公共 API、依赖版本、风险接受 policy、用户 .eclip/.eko 数据或 IM/cron wire
    contract。
  - 删除任务与对话历史、增加手动 Agent 协作管理页面、重构其余工作台或重新引入已退役的浏览器能力。
design_ref: docs/supreme/specs/2026-11-10T1443-Eclip会话运行状态展示/design.md
design_sections:
  - ref: design.md § 顶部：专业运行模式
    digest: sha256:ad21e0e35b92b13b327b1eaa3288acb6663e66e78e5009436d5d14a4ff5971c1
  - ref: design.md § 顶部：子智能体摘要与弹层
    digest: sha256:2c9c21e2517e715971bfc580122962d1b3c1ea37442d678a0e0dc4f99b9f4aef
  - ref: design.md § 底部：任务条
    digest: sha256:f2bb50ba91eee7f803193fbb1601bfac36eb8432215c56d23098a8811d80ce26
  - ref: design.md § 底部：Goal 条
    digest: sha256:9367762adf9cc2e2dd59f8f9816ca3638e1a42820ab3bfa2a71e0e3b61ec2ff6
  - ref: design.md § 系统边界与数据流
    digest: sha256:55fb325f83bf7a936972d5bcb62c81b14de2e1264b413fb1de6f8797894f708f
  - ref: design.md § 复用与实现约束
    digest: sha256:d6c861fa2750dd5bbdfe359eb7501ada633e63fb2aa987eaa7f41b9e99d83771
  - ref: design.md § 视觉与可访问性
    digest: sha256:d3bfe6d9f0fb0fdbdb33f50665ad0dc013c7bec47bd48d179e5dddb8d9fcfe5c
  - ref: design.md § 异常与验收标准
    digest: sha256:6928ac3ae2533d4c16f9f3e3391b050982caa92e054339b21a75afd1817cb476
delivery_ref: null
todos:
  - id: scope-accurate-runtime-presentation
    summary: 让当前会话的子智能体与任务摘要在实时和冷恢复后保持正确范围、唯一身份及可解释的读取完整性。
    files:
      - echo-agent-cli/web-frontend/src/lib/nativePresentation.ts
      - echo-agent-cli/web-frontend/src/lib/taskRunPresentation.ts
      - echo-agent-cli/web-frontend/src/lib/conversationRuntimePresentation.ts
      - echo-agent-cli/web-frontend/src/stores/conversationStore.ts
      - echo-agent-cli/web-frontend/src/stores/subagentRunStore.ts
      - echo-agent-cli/web-frontend/src/stores/taskRuntimeStore.ts
      - echo-agent-cli/web-frontend/src/hooks/chatEventHandler.ts
      - echo-agent-cli/web-frontend/src/stores/conversationStore.test.ts
      - echo-agent-cli/web-frontend/src/stores/subagentRunStore.test.ts
    acceptance:
      - 从既有 supplement 与统一 ingress 计算多轮、多 run 和重试实例；相同事件 live/replay
        幂等，缺身份或来源会话不同的记录不进入当前会话精确统计。
      - 按当前 scope/generation/epoch 同批提交集合与读取完整性；unavailable、prefix 不完整、journal
        冲突和 gap 均不能退化成完整 0；后续单个实时事件不能抹去已有缺口。
      - 共享当前 Goal/plan 匹配与状态口径，保持右栏历史投影独立；超过一页事件不影响完整 Todo 统计，也不冒全量执行记录。
  - id: show-professional-mode-and-subagents
    summary: 在会话顶部展示五种专业模式及子智能体摘要，并从弹层打开原精确执行详情。
    files:
      - echo-agent-cli/web-frontend/src/lib/workspaceKinds.tsx
      - echo-agent-cli/web-frontend/src/lib/workspaceKinds.test.ts
      - echo-agent-cli/web-frontend/src/components/chat/ChatPanel.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ConversationRuntimeHeader.tsx
      - echo-agent-cli/web-frontend/src/components/chat/SubagentStatusPopover.tsx
      - echo-agent-cli/web-frontend/src/stores/contextPaneStore.ts
      - echo-agent-cli/web-frontend/src/components/task/SubagentDetailView.tsx
    acceptance:
      - General/Code/DataAnalysis/Research/Medical 展示已确认中文模式名；全局、切换中、data 别名和未知
        kind 有明确结果；查看历史 run 不改变顶部专业模式。
      - 普通对话无正式 plan 仍能显示子智能体；运行中、已结束、无记录和状态不完整四类展示互不混淆；弹层每批最多 20 行，能查看后续已加载记录。
      - 点击某行打开精确 run/attempt 的原详情；弹层支持键盘、外部点击与焦点返回，窄主栏不挤掉会话操作。
  - id: show-current-task-progress
    summary: 在输入框上方展示当前 Goal 计划的折叠任务统计，并让任务行定位已有任务详情。
    files:
      - echo-agent-cli/web-frontend/src/components/chat/ChatPanel.tsx
      - echo-agent-cli/web-frontend/src/components/chat/TaskProgressStrip.tsx
      - echo-agent-cli/web-frontend/src/components/task/TaskRuntimePanel.tsx
      - echo-agent-cli/web-frontend/src/components/task/TaskRuntimeList.tsx
      - echo-agent-cli/web-frontend/src/components/task/TaskRuntimeList.test.tsx
      - echo-agent-cli/web-frontend/src/stores/contextPaneStore.ts
      - echo-agent-cli/web-frontend/src/stores/contextPaneStore.test.ts
      - echo-agent-cli/web-frontend/src/components/layout/ContextPane.tsx
      - echo-agent-cli/web-frontend/src/components/layout/RightRail.tsx
    acceptance:
      - 八种 Todo 状态和 Goal/plan 版本错配结果正确；只有 canonical completed
        计入完成；无计划不生成任务，已有可见任务等待计划时提示生成中。
      - 折叠/展开、20 项分页与限定高度内滚动可用；任务数量多时输入框、停止、HITL 和队列仍可达；流式输出不强制展开或滚动跳转。
      - 任务定位请求只携带 scope/run/task 选择，经 RightRail 到原
        TaskDetail；历史详情切换、任务删除或版本失效时不打开其它任务，不复制任务控制实现。
  - id: make-goal-bar-controls-consistent
    summary: 将 Goal 条整理为暂停/恢复、编辑、删除三个操作，同时保留原版本、安全点与精确目标控制。
    files:
      - echo-agent-cli/web-frontend/src/components/chat/ChatPanel.tsx
      - echo-agent-cli/web-frontend/src/components/chat/GoalBar.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ChatPanel.controls.test.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ChatPanel.slash.test.tsx
      - echo-agent-cli/web-frontend/src/stores/taskRuntimeStore.ts
      - echo-agent-cli/web-frontend/src/components/task/TaskRuntimePanel.tsx
      - echo-agent-cli/web-frontend/src/lib/taskRunPresentation.ts
    acceptance:
      - 默认只显示目标正文及暂停/编辑/删除；暂停后变恢复；pending、已知未结算子执行、阻塞和失败给出原因。普通计划失配不可恢复，已绑定
        conversation continuation 无计划时仍可调用原 resume 分流；未知执行配置由后端裁决，不复制错误的统一
        planGoalCurrent 闸。
      - 提取原 Goal 编辑实现，/goal 联动保留；revision 冲突、CAS 拒绝及 30
        秒观察超时保留草稿和原错误，更新后保持暂停，不放宽预算或自动恢复。
      - 删除复用精确取消路径；仅接受信号时保留目标条，取消确认后移除；被拒绝、异常与迟到回执不隐藏目标、不修改新会话，重新载入仍可查看原历史。
  - id: verify-complete-conversation-experience
    summary: 验证两处展示组成完整会话体验，补充中文产品说明并给出分层交付证据。
    files:
      - echo-agent-cli/web-frontend/src/components/chat
      - echo-agent-cli/web-frontend/src/components/layout/ContextPane.test.tsx
      - echo-agent-cli/web-frontend/src/stores/conversationStore.test.ts
      - echo-agent-cli/web-frontend/src/stores/taskRuntimeStore.test.ts
      - echo-agent-cli/web-frontend/src/stores/subagentRunStore.test.ts
      - echo-agent-cli/docs/zh/guides/gui-task-runtime-panel.md
    acceptance:
      - 通过真实既有 store/ingress 连接的前端集成场景覆盖 A01–A14，尤其空 plan、多轮多
        run、超过256事件、Fork来源、快速切换与 Goal 删除结算；不能只用四个独立静态组件的通过结果替代。
      - 产品说明写明五种专业模式、任务与执行完成区别、数据不完整提示及删除的历史保留语义；对 examples/website/SDK
        给出适用或无需同步的具体理由。
      - 按仓库现有条件矩阵选取最终检查，记录 focused/完整前端/Rust/原生各自实际结果；人工视觉验收至少覆盖 1440px
        主窗口与右栏打开后约520px主栏、长中文和暗浅主题。
artifact_id: plan:bc105af5-c3ef-4507-96ca-ec07bb65ed83
lifecycle: ready
---
## Notes

本计划是单一 GUI Outcome，五个 Todo 是形成同一可交付会话界面的步骤，不另建 Delivery Map。

执行顺序为范围与恢复投影 → 顶部展示、底部任务 → Goal 操作整合 → 综合验证。顶部和底部实现均依赖第一项；同一文件由一个执行者串行写入，全部合流冻结后运行完整门禁。

写前在唯一主根重读两级 AGENTS、HEAD 与文件差异，核对其它会话的文件写权；当前存在的任务分支与主工程改动不由本计划接管。取得该目录写入归属后，在应用仓使用新的任务分支实施，不新建外部 worktree，不自行切换共享 checkout。无该写入归属时，保持源码不变并定位需要协调的具体文件。

源码事实对应 Design 的 41cd4f6a 应用切点；主要新增文件均限定在已确认的前端目录。新测试的准确文件名由实现时按现有测试组织确定，不能为了计划占位另造验证框架。

本轮只交付设计与计划。后续收到执行本计划的指令，唯一入口是本文件；届时按 build 工作流实施。合并/发布如获授权，仍须完成原本地门禁、PR流程及精确 main CI；本计划的 ready 仅表示计划可执行。
