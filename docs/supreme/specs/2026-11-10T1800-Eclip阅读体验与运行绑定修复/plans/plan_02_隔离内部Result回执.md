---
schema_version: 4
slug: eclip-reading-runtime-repair/result-contract
outcome:
  summary: 普通主会话不携带内部 Result 输出要求，明确任务调用仍有原结构化回执，可信回执与可读正文按来源分开展示。
  acceptance:
    - 设计 J01–J10 的 prompt 装配、调用清理与展示回归取得通过结果：普通主会话无内部 Result 要求，真实任务/Subagent
      的原合同及权威终态保留。
    - 真实或受控模型边界证明同 Agent 的任务→普通聊天在完成/失败/取消后均不泄漏输出策略；仅 prompt 字符串单测不能替代该结论。
    - 前端 npx prettier --check "src/**/*.{ts,tsx}"、npm test、npm run build，以及触及
      Rust/GUI 的适用门禁在正确冻结切点自然通过；实际原生显示与真实 Provider 验收分别记录。
out_of_scope:
  - 新增持久化格式、第二套任务/工具/投递权威或工作区模式。
  - 修改 framework/SDK 公共 API、依赖锁、依赖风险 policy 或用户真实历史原件。
  - 擅自操作用户 GUI、推送/合并 main、删除旧分支或清理其它会话缓存。
  - 更改 Result contract_version、framework 解析协议或允许模型 JSON 决定终态；批量改写旧主会话或全局隐藏任意
    JSON 代码块。
design_ref: docs/supreme/specs/2026-11-10T1800-Eclip阅读体验与运行绑定修复/design.md
design_sections:
  - ref: design.md § 系统边界与不变量
    digest: sha256:c3d05cc501a8a19ef5cf173a71e206603c67de2cd2fe370503db8f96856e39a4
  - ref: design.md § 结果回执：按真实调用隔离输出约定
    digest: sha256:e4a67125613eb393488c19da118e170b4978e669984103fcd0303a9f6309368b
  - ref: design.md § 复用约束与交付影响
    digest: sha256:0eb3a6b70bab368ddf8cd8716414e681c7a0dcdc08a64c47196bc6eab881c464
delivery_ref: docs/supreme/specs/2026-11-10T1800-Eclip阅读体验与运行绑定修复/plans/delivery-map.md#result-contract
todos:
  - id: scope-result-policy-to-real-assignment
    summary: 将结果约定从普通 primary 常驻 profile 移到真实任务 execution 的现有动态投影，保留 Subagent 合同。
    files:
      - echo-agent-cli/echo-agent-app-core/src/subagent_prompt.rs
      - echo-agent-cli/echo-agent-app-core/src/turn_context.rs
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/executor/unattended.rs
      - echo-agent-cli/echo-agent-app-core/src/infra/factory.rs
    acceptance:
      - 先复现普通 Primary profile 被要求追加 JSON 的问题；修改后普通 profile 与禁用工具后的重装均无强制
        Result，真实 Subagent 仍有原合同。
      - Primary assignment 由 compile_primary_invocation/真实执行入口授权投影，不按用户文本的
        task_context/Result 字符串猜测模式；用户原文和 run.goal 不被追加协议指令。
      - 任务策略和 prepared project 由同 execution 的一个当前注册保有，结束/失败/取消/撤回均释放；旧 guard
        不移除新注册，后续普通请求与压缩/Fork 恢复不激活历史任务指令。
  - id: separate-trusted-envelope-from-readable-output
    summary: 扩展原 outcome 展示适配，按可信任务来源处理完整内部尾部，保持用户 JSON 与原始记录可读。
    files:
      - echo-agent-cli/web-frontend/src/utils/subagentOutcome.ts
      - echo-agent-cli/web-frontend/src/utils/subagentOutcome.test.ts
      - echo-agent-cli/web-frontend/src/components/subagent/SubagentOutcomeView.tsx
      - echo-agent-cli/web-frontend/src/components/chat/SubagentStreamBlock.tsx
      - echo-agent-cli/web-frontend/src/components/task/SubagentDetailView.tsx
      - echo-agent-cli/web-frontend/src/components/subagent/SubagentNativeEvent.tsx
      - echo-agent-cli/web-frontend/src/components/chat/NativeMessageTimeline.tsx
      - echo-agent-cli/web-frontend/src/components/common/MarkdownContent.tsx
    acceptance:
      - 完整内部回执须匹配原执行身份及解析结果；相同展示投影用于摘要、右栏和原生最终内容，默认正文不重复展示内部协议，详情保留原文/复制。
      - 内部 Result 跨流式分块时不闪出协议尾部；缺失/错误/不匹配时保留原文和未识别状态；不同 attempt 的结果不能互相覆盖。
      - 用户请求 JSON、协议示例、只有 summary/contract_version 的普通代码和无可信来源的旧回答均不能被通用
        Markdown 过滤；既有 canonical 原件与用户复制内容不丢失。
  - id: verify-result-contract-lifecycle
    summary: 验证任务执行、普通追问及冷恢复链路，并同步提示装配与 GUI 展示说明。
    files:
      - echo-agent-cli/echo-agent-app-core/src/subagent_prompt.rs
      - echo-agent-cli/echo-agent-app-core/src/turn_context.rs
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/executor/tests.rs
      - echo-agent-cli/web-frontend/src/utils/subagentOutcome.test.ts
      - echo-agent-cli/web-frontend/src/components/task/SubagentDetailView.test.tsx
      - echo-agent-cli/web-frontend/src/components/chat/SubagentStreamBlock.test.tsx
      - echo-agent-cli/web-frontend/src/components/chat/NativeMessageTimeline.test.tsx
      - echo-agent-cli/docs/zh/adr/0030-unified-subagent-prompt-architecture.md
      - echo-agent-cli/docs/zh/adr/0057-native-messages-and-progress-policy.md
      - echo-agent-cli/docs/zh/guides/gui-task-runtime-panel.md
    acceptance:
      - 受控请求记录覆盖成功、失败、取消后的任务→普通聊天和压缩/冷恢复；检查真实出站模型请求以及任务解析结果，不伪造终态或放宽断言。
      - 展示验证覆盖 J05–J09，尤其 JSON status=completed 但运行
        failed/cancelled；文档说明内部详情、原件保留和旧无来源回答不自动处理。
      - 检查 consumer 指纹影响及 examples/website/SDK 适用性，按最终源码进入原正式门禁；不能沿旧风险例外自动签本次新源码。
artifact_id: plan:0532c6b3-907c-4f8a-89cf-31eacf435abf
lifecycle: ready
---

## Notes

本文件独立交付内部回执隔离，推荐在控制工具绑定修复后执行；两者没有技术依赖。使用本文件的精确路径进入 build，不能凭 plan 编号替代执行来源。

原普通主会话中的旧 JSON 没有可靠内部回执来源时保持原文，这是本次明确边界。正文显隐不改变 Framework 解析器和 canonical 历史；实现发现必须新增 wire 字段或改变协议时先回设计，不用字段启发式补丁规避边界。
