---
schema_version: 4
slug: eclip-reading-runtime-repair/chat-typography
outcome:
  summary: 聊天正文、执行说明、工具行和代码在中英文混排及暗浅主题下采用统一、可读的字体层级与配色。
  acceptance:
    - 设计 U01–U08 在浅色/深色、中文英文数字 emoji、长路径与代码、主栏宽度变化下取得明确验收结果；真实窗口与读屏的未执行项单独保留。
    - 在 web-frontend 执行 npx prettier --check "src/**/*.{ts,tsx}"、npm test、npm
      run build 自然通过；同时检查实际改动 CSS 的格式及构建产物样式，不能用字符串断言代替视觉判断。
    - GUI 指南同步字体层级、英文黑色、代码块主题与局部影响边界；examples/website/SDK 影响给出明确结论。
out_of_scope:
  - 新增持久化格式、第二套任务/工具/投递权威或工作区模式。
  - 修改 framework/SDK 公共 API、依赖锁、依赖风险 policy 或用户真实历史原件。
  - 擅自操作用户 GUI、推送/合并 main、删除旧分支或清理其它会话缓存。
  - 恢复行内英文蓝色强调、引入远程字体/新语法高亮系统、全局放大所有控件或改内置终端/Diff 配色。
design_ref: docs/supreme/specs/2026-11-10T1800-Eclip阅读体验与运行绑定修复/design.md
design_sections:
  - ref: design.md § 系统边界与不变量
    digest: sha256:c3d05cc501a8a19ef5cf173a71e206603c67de2cd2fe370503db8f96856e39a4
  - ref: design.md § 排版配色：统一聊天阅读层级
    digest: sha256:87bba8acd29adc4cc1571987d732ae997318a05ff2e019229af36226d457c456
  - ref: design.md § 复用约束与交付影响
    digest: sha256:0eb3a6b70bab368ddf8cd8716414e681c7a0dcdc08a64c47196bc6eab881c464
delivery_ref: docs/supreme/specs/2026-11-10T1800-Eclip阅读体验与运行绑定修复/plans/delivery-map.md#chat-typography
todos:
  - id: unify-chat-reading-typography
    summary: 在现有聊天范围内落实系统字体、明确中文回退和正文/过程/工具/参数的字号层级。
    files:
      - echo-agent-cli/web-frontend/src/index.css
      - echo-agent-cli/web-frontend/src/components/chat/MessageBubble.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ThinkingSegment.tsx
      - echo-agent-cli/web-frontend/src/components/chat/NativeMessageTimeline.tsx
      - echo-agent-cli/web-frontend/src/components/chat/InlineToolCall.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ExecutionProcessGroup.tsx
    acceptance:
      - 接续已有未提交的颜色修复，保留已确认的黑色展示语义和原验证来源；正文与公开过程说明采用 14px/1.6，工具标题普通系统字体
        13px，参数和原文按设计等宽显示。
      - 中文/英文不按语言染不同颜色；行内代码约0.95em，避免当前0.88em过小；时间/耗时等辅助信息使用中性灰，不扩大侧栏和设置页。
  - id: theme-chat-code-and-links
    summary: 让浅色聊天代码块、链接和行内代码采用一致黑色阅读配色，同时保证深色主题可读。
    files:
      - echo-agent-cli/web-frontend/src/index.css
      - echo-agent-cli/web-frontend/src/components/common/MarkdownContent.tsx
      - echo-agent-cli/web-frontend/src/components/subagent/SubagentOutcomeView.tsx
      - echo-agent-cli/docs/zh/guides/gui-task-runtime-panel.md
    acceptance:
      - 浅色聊天代码块为浅灰底、黑字，深色为暗底浅字；聊天局部变量/类不污染内置终端、Diff 和其它工具共享代码主题。
      - 链接保留下划线、键盘焦点和打开行为，代码复制与水平滚动可用；真实错误/阻塞图标和语义提示仍能识别。
  - id: verify-real-window-readability
    summary: 用实际聊天样例完成主栏与分栏视觉验收，核对功能回归并同步产品说明。
    files:
      - echo-agent-cli/web-frontend/src/components/chat/MessageBubble.rendering.test.tsx
      - echo-agent-cli/web-frontend/src/components/chat/ThinkingSegment.test.tsx
      - echo-agent-cli/web-frontend/src/components/chat/InlineToolCall.test.tsx
      - echo-agent-cli/web-frontend/src/components/chat/NativeMessageTimeline.test.tsx
      - echo-agent-cli/web-frontend/src/components/common
      - echo-agent-cli/web-frontend/src/index.css
      - echo-agent-cli/docs/zh/guides/gui-task-runtime-panel.md
    acceptance:
      - 样例覆盖自然语言、路径、行内代码、长JSON/代码块、展开过程、工具失败、内部结果详情；1440px主窗口和右栏打开后约520px主栏均不挤掉输入/停止/HITL。
      - 暗浅主题分别验收，键盘可操作链接/复制/折叠；检查侧栏、设置页、终端和Diff未受聊天样式污染。
      - 已有功能测试与构建通过后保留前后截图及人工观察结论；不为纯颜色/字号写与实现逐字镜像的测试，不把DOM类名检查冒作视觉通过。
artifact_id: plan:d549ea6d-84ed-400b-b35e-dfeddf71165d
lifecycle: ready
---

## Notes

当前 index.css 与 GUI 指南的两项未提交颜色修复是本计划输入，不能回滚或当作其它会话垃圾。只调整聊天范围，不自动执行用户窗口操作。

本计划没有技术依赖，推荐最后进行，以便用修复后的消息与回执界面验收完整阅读体验。真窗口/读屏验收需要相应实际证据；没有证据时保持待验，不能把本次原有1126项测试结果直接当作新排版通过。

2026-11-11 后继字号裁决：正文14px、代码块和工具原始参数/输出11px，行高1.6。
