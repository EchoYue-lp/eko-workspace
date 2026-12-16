---
title: Eclip 平铺活动流与事实摘要交付记录
artifact: delivery
carrier: markdown
date: 2026-11-11
status: implementation-done-local-gates-partial
---

# 平铺活动流与事实摘要交付记录

本文件记录按 [design.md](design.md) 与 [plan_01](plans/plan_01_交付平铺活动流与事实摘要.md)
实施的实际结果。实现位于应用仓 `echo-agent-cli`，未提交、未推送，也未操作用户正在运行的 App。

## 交付范围

- 运行中过程按原事件身份逐项平铺为活动行；六类短标签、确定性事实摘要和真实状态共用
  同一条左边界；最终正文发布后整轮折叠为“执行过程 · N 项活动”。
- 工具摘要来自应用边界从完整调用派生的有界 `display_detail`；旧记录回退到原名与
  `args_preview`，不解析截断 JSON，不额外读取日志。
- 思考行显示公开原文首段预览（96 字以内），完整 Markdown 默认收起。
- 计划提交通过原 `PlanRevisionCommitted` 生成独立任务行；没有聊天位置的目标更新进入
  明确标注运行与“轮次位置未记录”的运行活动区域。
- 真实人工请求/释放进入展示补充：主栏出现“提问”行，等待中的行可把同一份
  `HitlDialog` 切到该请求；提交回执只显示“回复已提交，等待确认”，释放只显示
  “请求已结束 · 结果未记录”。

## 主要改动

| 位置 | 改动 |
|---|---|
| `echo-agent-cli/echo-agent-app-core/src/tool_execution.rs` | `ToolExecutionSummary.display_detail`（`serde(default)` 兼容旧记录）、`tool_display_detail` 已知字段提取与 UTF-8 安全截断 |
| `echo-agent-cli/echo-agent-app-core/src/chat_event_log/presentation.rs` | `TaskRevision`/`QuestionRequest`/`QuestionReleased` 展示补充、问题预览上限与身份校验 |
| `echo-agent-cli/web-frontend/src/lib/activityPresentation.ts` | 六类标签、工具动作映射、状态文案、Unicode 安全预览 |
| `echo-agent-cli/web-frontend/src/lib/runActivityPresentation.ts` | `RunGoalUpdated` 目标活动投影 |
| `echo-agent-cli/web-frontend/src/components/chat/ActivityRow.tsx` | 统一活动行（图标/标签/摘要/状态/一次偏移的详情） |
| `NativeMessageTimeline.tsx` | 过程逐项平铺、按 cursor 插入任务与提问行、按事件 key 保持展开 |
| `InlineToolCall.tsx` / `ThinkingSegment.tsx` / `SubagentStreamBlock.tsx` | 接入活动行与事实摘要 |
| `ExecutionProcessGroup.tsx` / `ConversationTimeline.tsx` / `MessageBubble.tsx` | 移除多层缩进、整轮折叠计数、运行活动区域 |
| `chatStore.ts` / `HitlDialog.tsx` / `useTauriChat.ts` | 弹窗焦点、提交回执记录、只聚焦原队列内请求 |
| `types/api.ts`、`lib/nativePresentation.ts` | 新增展示补充联合类型与实时投影 |
| `docs/zh/guides/*.md`、`docs/zh/adr/0066-*.md` | 现行展示约定与 ADR 后继说明 |

## 已执行验证

| 命令 | 结果 |
|---|---|
| `cargo test -p echo-agent-app-core tool_execution:: --locked` | 16 passed / 0 failed |
| `cargo test -p echo-agent-app-core chat_event_log:: --locked` | 78 passed / 0 failed |
| `cargo fmt --all -- --check` | 通过 |
| `cargo clippy -p echo-agent-app-core --all-targets --all-features --locked -- -D warnings` | 通过 |
| `cargo clippy -p echo-agent-app-core --lib --bins --all-features --locked -- -D clippy::unwrap_used -D clippy::expect_used -D clippy::panic -D clippy::unreachable` | 通过 |
| `cargo check -p echo-agent-app-core --no-default-features --locked` | 通过 |
| `cargo test -p echo-agent-app-core --all-features --locked`（独立 `EKO_DATA_DIR`） | 2305 passed / 49 failed / 15 ignored |
| `npx prettier --check "src/**/*.{ts,tsx}"` | 通过 |
| `npm run lint` | 通过（0 warning） |
| `npm run test:unit` | 1180 passed / 4 skipped |
| `npm run build` | `tsc -b` + `vite build` 通过 |

原始日志位于应用仓 `.echo-semantic/local/eclip-flat-activity-20261111-r01/`。

### 49 项全量失败的分类

- 绝大多数是当前执行环境限制：`Sandbox unavailable: Isolation level process required`
  （无法建立 OS 隔离）与 `failed to open PTY: Operation not permitted`。这些用例在未修改的
  模块里，和本次展示改动无关。
- `tasks::task_runtime::store::tests::canonical_goal_host_refs_keep_legacy_and_user_versions_without_inventing_inputs`
  断言 canonical Goal artifact 位于 `<temp>/.eclip/artifacts`，与实际 `.eclip` 数据目录统一
  后的路径不一致；单独重跑仍失败，且本次改动不触及 artifact 配置，判为既有问题。
- 个别用例依赖并发时序（`deadline has elapsed`、background cell 顺序），属于共享机器负载下的
  不稳定项。
- 首次全量尝试使用共享 `target` 时，目录被并行会话清理，构建以
  `No such file or directory` 失败；随后全部改用独立 `target-eclip-flat/` 重跑，上面的结果
  来自该独立 target。

没有出现落在本次改动模块（`tool_execution`、`chat_event_log::presentation`）的失败。

## 未执行或待验

- 完整 workspace 门禁（`cargo clippy --workspace`、`cargo test --workspace --all-features`）
  与 GUI feature 条件矩阵未执行；本次只跑受影响的 `echo-agent-app-core`。
  `src-tauri/`、GUI feature 与前端 `dist` 之外的原生产物未重新验证。
- 受控浏览器 1440/520/320 宽度、浅/深主题、键盘与 reduced motion 的截图与人工可读性
  结论尚未取得。已用真实 `ActivityRow` 与已构建 CSS 生成受控页面
  （`.echo-semantic/local/eclip-flat-activity-20261111-r01/visual/{light,dark}.html`），
  但本机 headless Chromium 在该沙箱内先报
  `Failed to create headless user data directory`，改用工作区内 `--user-data-dir` 后挂起
  且不产出截图，因此没有把结构渲染冒充视觉验收。组件测试只证明行为与结构。
- 真实 Tauri/GUI、真实 provider、GUI/IM 并发答复与精确 main CI 未执行。
- `index.css` 未修改：该文件已有其它会话的未提交改动，本次统一对齐使用现有主题变量和
  Tailwind 工具类完成，未触碰共享样式文件。
- 运行 app-core 全量测试会触发 ts-rs 导出，覆盖 `web-frontend/src/generated/*.ts` 并新增
  少量未跟踪契约文件。本次已实际发生并恢复：`git checkout -- web-frontend/src/generated`
  并删除 4 个新增文件，恢复后 `tsc -b` 与 `vite build` 重新通过。后续在同一工作区跑
  app-core 测试前应把导出目录指向临时目录。
- 未提交、未推送、未合并；`target-eclip-flat/` 为验证用临时 target，验证结束后清理。

## 残留风险

- 提问行的“已提交”状态是本地提交回执的展示事实，不等于耐久答复结果；释放后统一显示
  “结果未记录”，与设计一致，但用户仍需从原运行结果判断最终处理。
- 历史任务活动只显示原提交的版本与总数；新增/移除计数没有结构化来源时不展示。
- 目标活动只覆盖当前已加载且 scope 校验通过的原运行事件；未加载的运行显示缺口，不猜位置。
