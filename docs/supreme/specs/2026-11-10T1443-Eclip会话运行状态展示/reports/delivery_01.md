# 交付记录：Eclip 会话运行状态展示

- 日期：2026-11-10（Asia/Shanghai）
- 分支：`echo-agent-cli` → `feature/Echoyue/eclip-runtime-status-20261110`（自 `main` `f9ef7265` 起）
- 设计：[design.md](../design.md)；计划：[plan_01_交付会话运行状态展示.md](../plans/plan_01_交付会话运行状态展示.md)

## 交付范围

应用前端新增四个展示面与一个一次性导航参数，未修改 framework/SDK、持久化格式、依赖或 IM/cron 合同。

| 提交 | 内容 |
| --- | --- |
| `ed72153a` | 统一会话运行状态的展示口径与读取完整性 |
| `cde35bd0` | 顶部专业模式与子智能体摘要 |
| `12069a21` | 输入框上方任务进度与任务定位 |
| `bea2e432` | Goal 条整合暂停恢复、编辑与删除 |
| `7853140d` | 两端一致性集成测试与中文产品说明 |

主要文件：

- `web-frontend/src/lib/conversationRuntimePresentation.ts`（新增，纯 selector）
- `web-frontend/src/lib/nativePresentation.ts`（新增 `assessPresentationRead`）
- `web-frontend/src/lib/taskRunPresentation.ts`（Goal 控制资格与暂停原因文案）
- `web-frontend/src/stores/subagentRunStore.ts`（范围绑定的读取完整性元信息）
- `web-frontend/src/stores/conversationStore.ts`（冷恢复时同批绑定完整性）
- `web-frontend/src/components/chat/ConversationRuntimeHeader.tsx`、`SubagentStatusPopover.tsx`、`TaskProgressStrip.tsx`（新增）
- `web-frontend/src/components/chat/ChatPanel.tsx`、`AgentPane.tsx`、`task/TaskRuntimePanel.tsx`、`task/TaskRuntimeList.tsx`、`layout/RightRail.tsx`、`stores/contextPaneStore.ts`
- `echo-agent-cli/docs/zh/guides/gui-task-runtime-panel.md`（新增“会话运行状态”一节）

## 实际执行的检查

在 `echo-agent-cli/web-frontend`，全部自然成功：

| 命令 | 结果 |
| --- | --- |
| `npx prettier --check "src/**/*.{ts,tsx}"` | `All matched files use Prettier code style!` |
| `npx eslint . --max-warnings 0` | 退出 0，无输出 |
| `npx vitest run` | 115 个文件通过、1 个跳过；1130 通过、4 跳过、0 失败 |
| `npm run build`（`tsc -b && vite build`） | `✓ built in 4.46s` |

构建产物中可确认容器查询样式已生成（`@container`、`@container not (min-width:620px)`、`@container not (min-width:560px)`），窄主栏收起的是文字标签而不是整个入口。

## A01–A14 对应验证

| 编号 | 覆盖位置 | 结论 |
| --- | --- | --- |
| A01 | `ConversationRuntimeHeader.test.tsx` 五类模式 + data 别名 + 未知类型 + 切换中 | 通过 |
| A02 | `ConversationRuntime.integration.test.tsx`（普通对话无计划） | 通过 |
| A03/A04 | 同上（重试独立计数、重复投递幂等）+ `subagentRunStore` 既有测试 | 通过 |
| A05 | `nativePresentation.read.test.ts`（前缀不完整）+ 既有冷恢复测试 | 通过（前端口径） |
| A06 | `nativePresentation.read.test.ts`、`ConversationRuntime.integration.test.tsx` | 通过 |
| A07 | 集成测试切换会话、`subagentRunStore.readBinding.test.ts` | 通过 |
| A08 | `conversationRuntimePresentation.test.ts`（八种状态、版本错配）、集成测试 | 通过 |
| A09 | 集成测试（任务定位、子智能体详情）+ `TaskRuntimeList.test.tsx`（越界 run、缺失任务） | 通过 |
| A10 | `taskRunPresentation.test.ts`、`ChatPanel.controls.test.tsx`（暂停/恢复/未结算/失败） | 通过（不含真实后端） |
| A11 | `ChatPanel.controls.test.tsx` 既有编辑用例（CAS、超时、草稿保留） | 通过 |
| A12 | `ChatPanel.controls.test.tsx` 既有删除用例（拒绝、接受未结算、确认后移除） | 通过 |
| A13 | 任务条分页与内滚动、中文/emoji 断言、容器查询构建产物 | 部分通过（缺真实窄窗视觉） |
| A14 | 弹层/模式说明的 Tab、Enter、Escape、焦点返回 | 部分通过（缺真实读屏与暗浅主题） |

## 未执行与待验

- **原生视觉验收未执行**：未在真实 Tauri 窗口检查 1440px 主窗口与右栏打开后约 520px 主栏、长中文、暗色/浅色主题。A13、A14 的视觉与读屏部分仍为待验，本文不宣称通过。
- **真实后端/真实模型未执行**：所有结论来自前端 store/ingress 集成场景，不替代 App、原生窗口或精确 main CI。
- **Rust 门禁未在本轮执行**：本次只改前端，未触及 `src-tauri/`、GUI feature 或 Rust 源码；按仓库“条件矩阵仅触及对应风险面”规则，Rust 全量门禁留到任务分支合并前执行。合并前仍须 `git merge main` 后在任务分支跑完整本地门禁。
- **文档影响核对**：`examples`、`echo-website`、SDK 合同无需同步（无公共 API、依赖或协议变化），理由已写入产品说明。

## 已知取舍

- 顶部与底部只在 `echo-agent-cli/web-frontend` 内投影，未新增后端 summary 接口。
- 任务定位新增 `contextPaneStore.openTask(focus)` 一次性参数，只携带范围与身份，不保存第二份任务数据。
- 读取完整性跟随冷恢复批次；后续单个实时事件不把旧缺口改成完整。
