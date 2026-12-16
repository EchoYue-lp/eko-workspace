---
schema_version: 4
slug: eclip-reading-runtime-repair/control-binding
outcome:
  summary: 普通工作区查询复用正确的 Agent 控制工具绑定，避免重复拆装和注册日志刷屏，同时保留并发、代次与退出边界。
  acceptance:
    - 设计 L01–L07 由真实 AppState/workspace/ToolManager
      路径的隔离回归证明：同身份的重复与并发读取不重复绑定，合法替换和错误/取消恢复仍成立。
    - 设计 L08 取得明确的真实 GUI 观察时间窗，消息可见性保持且注册次数不随轮询增长；没有实际窗口证据时保留待验，不以静态日志级别修改冒通过。
    - 所触及 app-core 定向检查与适用仓库合并门禁按其阶段执行并自然通过，原失败与后继结果分开保存；更新 ADR0016/运行时说明并完成
      examples/website/SDK 影响核对。
out_of_scope:
  - 新增持久化格式、第二套任务/工具/投递权威或工作区模式。
  - 修改 framework/SDK 公共 API、依赖锁、依赖风险 policy 或用户真实历史原件。
  - 擅自操作用户 GUI、推送/合并 main、删除旧分支或清理其它会话缓存。
  - 通过调低日志级别、延长或关闭轮询来替代绑定幂等；移除查询前后 generation 校验。
design_ref: docs/supreme/specs/2026-11-10T1800-Eclip阅读体验与运行绑定修复/design.md
design_sections:
  - ref: design.md § 系统边界与不变量
    digest: sha256:c3d05cc501a8a19ef5cf173a71e206603c67de2cd2fe370503db8f96856e39a4
  - ref: design.md § 工具绑定：按 owner 生命周期幂等
    digest: sha256:27e009710b93d4788c9858fa9a1103c00e41210ca17e7368624852a55fe94173
  - ref: design.md § 复用约束与交付影响
    digest: sha256:0eb3a6b70bab368ddf8cd8716414e681c7a0dcdc08a64c47196bc6eab881c464
delivery_ref: docs/supreme/specs/2026-11-10T1800-Eclip阅读体验与运行绑定修复/plans/delivery-map.md#control-binding
todos:
  - id: prove-repeated-and-concurrent-binding
    summary: 取得重复读取、并发首次绑定与 bootstrap 更新的失败证据，并核定共享工具注册表的实际身份。
    files:
      - echo-agent-cli/echo-agent-app-core/src/agent_control.rs
      - echo-agent-cli/echo-agent-app-core/src/state/app_state.rs
      - echo-agent-cli/echo-agent-app-core/src/state/tests.rs
      - echo-agent-cli/echo-agent-app-core/src/workspace/runtime.rs
      - echo-agent-cli/src/tauri/commands/conversations.rs
    acceptance:
      - 对同工作区重复读取时观察实际安装/替换调用次数，而不只匹配 INFO 行；并发调用验证同一组十个工具和原 service 资源目标。
      - 覆盖 bootstrap 缺少正式 wake、正式 wake 到达、同 AgentHandle 更换 ToolManager、相同
        workspace_id 新 generation，以及 A→B→A 的反例。
  - id: bind-controls-on-owner-identity
    summary: 在现有 execution owner 内按实际绑定身份准入正式注册与必要更新，使无变化查询无注册副作用。
    files:
      - echo-agent-cli/echo-agent-app-core/src/workspace/runtime.rs
      - echo-agent-cli/echo-agent-app-core/src/state/app_state.rs
      - echo-agent-cli/echo-agent-app-core/src/agent_control.rs
    acceptance:
      - 工具注册表对象及 task/conversation/wake/app-ops 资源都匹配时直接复用，不创建新 service、取得 Agent
        写锁或重复 remove/add；不能用全局 bool 或仅工具名称替代身份。
      - 并发首次调用共享成功结果；失败/取消可重试；初始化不递归取得自身准入；必要更新保持原表和控制能力完整。
      - 注册日志仅在首次或实际更新出现，区分原因与真实新增/替换数量；工作区身份拒绝、Weak AppState 退出及 followup
        唤醒原行为不变。
  - id: verify-control-read-consumers
    summary: 对消息观察、用量/任务读取和 workspace 切换消费者完成定向验证，并同步原控制面文档。
    files:
      - echo-agent-cli/echo-agent-app-core/src/state/tests.rs
      - echo-agent-cli/echo-agent-app-core/src/workspace/runtime.rs
      - echo-agent-cli/echo-agent-app-core/src/agent_control.rs
      - echo-agent-cli/src/tauri/commands/conversations.rs
      - echo-agent-cli/src/tauri/commands/task_runtime.rs
      - echo-agent-cli/docs/zh/adr/0016-agent-control-tools.md
      - echo-agent-cli/docs/zh/architecture/runtime.md
    acceptance:
      - 隔离数据目录中覆盖 L01–L07，证明普通读取没有移除真实 generation 栅栏或转向错误存储；测试通过后再做 30 秒 GUI
        空闲日志验收。
      - 文档写明首次绑定、必要更新、bootstrap 过渡和查询复用；原日志失败记录保留，不改动已有精确依赖风险接受。
artifact_id: plan:12e22d4f-ac3c-4cea-b713-d8e02392d4bc
lifecycle: ready
---

## Notes

本主题三个结果均由用户要求完整规划；本文件独立交付控制工具绑定修复。推荐首先执行本文件；map 中无技术依赖不表示其它结果已经完成。

写前复核当前集成分支与 AppState/workspace/agent_control 文件写权；仅在唯一主根内实施，用户 GUI 正在运行时先确定源码冻结与验证窗口。测试计数只用于夹具取证，不新增长期生产诊断依赖。
