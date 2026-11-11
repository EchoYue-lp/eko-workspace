---
schema_version: 1
artifact: delivery-map
design_ref: docs/supreme/specs/2026-11-10T1800-Eclip阅读体验与运行绑定修复/design.md
outcomes:
  control-binding:
    ships: 普通工作区查询复用正确的 Agent 控制工具绑定，避免重复拆装和注册日志刷屏，同时保留并发、代次与退出边界。
    depends_on: []
  result-contract:
    ships: 普通主会话不携带内部 Result 输出要求，明确任务调用仍有原结构化回执，可信回执与可读正文按来源分开展示。
    depends_on: []
  chat-typography:
    ships: 聊天正文、执行说明、工具行和代码在中英文混排及暗浅主题下采用统一、可读的字体层级与配色。
    depends_on: []
design_revision: sha256:560df7717d5707e5e7460ddd339c38af0e559bc5106efae80eb2bf6503bebed1
---
