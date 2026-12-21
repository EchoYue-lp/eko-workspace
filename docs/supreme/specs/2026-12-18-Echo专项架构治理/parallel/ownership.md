# 写入范围与共享文件归属

[并行规则](coordination.md) · [工作卡](../plans/roadmap.md) · [任务图与路径原件](work.json)

所有路径相对 lp-agent。下列文件是责任上限，单卡只修改实现该卡所需的子集。候选新文件需先检查是否已有同义实现和文件冲突。未列路径、SDK、锁、生成物和新 ADR 编号的处理见并行规则。

| 组 | 责任 | 文件组 |
|---|---|---|
| I | 集成与装配 | [I0](#i0) · [I1](#i1) · [I2](#i2) · [I3](#i3) |
| Q | 基线、验收与计量 | [Q0](#q0) · [Q1](#q1) |
| D | 任务数据与查询 | [D0](#d0) · [D1](#d1) · [D2](#d2) |
| F | 框架机制 | [F0](#f0) · [F1](#f1) · [F2](#f2) |
| S | 应用调度 | [S0](#s0) |
| M | IM 与投递 | [M0](#m0) · [M1](#m1) |
| R | 执行与工具 | [R0](#r0) · [R1](#r1) |
| E | 记忆、自进化与内容 | [E0](#e0) · [E1](#e1) |
| U | Tauri 与前端 | [U0](#u0) · [U1](#u1) · [U2](#u2) |

<a id="i0"></a>
## I0　协调记录与应用工程接线

写入人组为 **I**。关联 [00b](../plans/plan_00.md#00b)、[X1](../plans/plan_X.md#x1)、[06b](../plans/plan_06.md#06b)、[06d](../plans/plan_06.md#06d)、[X2](../plans/plan_X.md#x2)、[09c](../plans/plan_09.md#09c)。

- `docs/supreme/specs/2026-12-18-Echo专项架构治理/progress.md` （本规划包提供初始文件）
- `docs/supreme/specs/2026-12-18-Echo专项架构治理/parallel/active.json` （本规划包提供初始文件）
- `echo-agent-cli/echo-agent-app-core/src/lib.rs`
- `echo-agent-cli/echo-agent-app-core/src/api/mod.rs`
- `echo-agent-cli/Cargo.toml`
- `echo-agent-cli/echo-agent-app-core/Cargo.toml`
- `echo-agent-cli/Cargo.lock`
- `echo-agent-cli/.cargo/cli-dependency-exposure.json`

<a id="i1"></a>
## I1　进程启动、运行装配和全局入口

写入人组为 **I**。关联 [02d](../plans/plan_02.md#02d)、[X1](../plans/plan_X.md#x1)、[06b](../plans/plan_06.md#06b)、[06d](../plans/plan_06.md#06d)、[X2](../plans/plan_X.md#x2)。

- `echo-agent-cli/echo-agent-app-core/src/runtime.rs`
- `echo-agent-cli/echo-agent-app-core/src/state/app_state.rs`
- `echo-agent-cli/echo-agent-app-core/src/state/config.rs`
- `echo-agent-cli/echo-agent-app-core/src/config.rs`
- `echo-agent-cli/echo-agent-app-core/src/workspace/runtime.rs`
- `echo-agent-cli/echo-agent-app-core/src/state/workspace.rs`
- `echo-agent-cli/echo-agent-app-core/src/state/mod.rs`
- `echo-agent-cli/echo-agent-app-core/src/state/composition.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/state/shutdown.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/state/workspace_service.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/state/agent_control.rs` （拟新增）

<a id="i2"></a>
## I2　应用格式、全表注册、备份与恢复

写入人组为 **I**。关联 [02d](../plans/plan_02.md#02d)、[X1](../plans/plan_X.md#x1)、[08d](../plans/plan_08.md#08d)、[06d](../plans/plan_06.md#06d)、[X2](../plans/plan_X.md#x2)。

- `echo-agent-cli/echo-agent-app-core/src/state/business_schema.rs`
- `echo-agent-cli/echo-agent-app-core/src/state/sqlite.rs`
- `echo-agent-cli/echo-agent-app-core/src/state/transcript/mod.rs`
- `echo-agent-cli/echo-agent-app-core/src/application_backup.rs`
- `echo-agent-cli/echo-agent-app-core/src/state/business_authority.rs`
- `echo-agent-cli/echo-agent-app-core/src/state/format_contract.rs` （拟新增）

<a id="i3"></a>
## I3　应用文档、站点投影与共享清单

写入人组为 **I**。关联 [09c](../plans/plan_09.md#09c)。

- `echo-agent-cli/docs/zh/architecture/sqlite-tables.md`
- `echo-agent-cli/docs/zh/architecture/overview.md`
- `echo-agent-cli/docs/zh/architecture/runtime.md`
- `echo-agent-cli/docs/zh/guides/scheduled-agent-tasks.md`
- `echo-agent-cli/docs/zh/configuration.md`
- `echo-agent-cli/docs/zh/features.md`
- `echo-agent-cli/docs/zh/README.md`
- `echo-agent-cli/docs/doc-parity-manifest.json`
- `echo-agent-cli/docs/zh/adr/0082-architecture-boundaries.md` （拟新增）
- `echo-website/docs-sync-manifest.json`
- `echo-website/src/docs/content/eko/zh/capabilities.md`
- `echo-website/src/docs/content/eko/en/capabilities.md`
- `echo-website/src/docs/content/eko/zh/getting-started.md`

<a id="q0"></a>
## Q0　新增跨模块行为与计量夹具

写入人组为 **Q**。关联 [00a](../plans/plan_00.md#00a)、[04d](../plans/plan_04.md#04d)、[09a](../plans/plan_09.md#09a)、[09b](../plans/plan_09.md#09b)。

- `echo-agent-cli/echo-agent-app-core/tests/architecture_contracts.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/tests/architecture_queries.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/tests/support/architecture_fixtures.rs` （拟新增）
- `docs/supreme/specs/2026-12-18-Echo专项架构治理/validation/results.md` （拟新增）

<a id="q1"></a>
## Q1　既有验收载体和端到端证据

写入人组为 **Q**。关联 [00a](../plans/plan_00.md#00a)、[04d](../plans/plan_04.md#04d)、[09a](../plans/plan_09.md#09a)、[09b](../plans/plan_09.md#09b)。

- `echo-agent-cli/echo-agent-app-core/tests/r4_app_core_modularization.rs`
- `echo-agent-cli/echo-agent-app-core/tests/sqlite_business_acceptance.rs`
- `echo-agent-cli/echo-agent-app-core/tests/sqlite_business_performance.rs`
- `echo-agent-cli/echo-agent-app-core/tests/support/tool_catalog_baseline.rs`
- `echo-agent-cli/examples/lh6_product_soak.rs`
- `echo-agent-cli/echo-agent-app-core/examples/lh6_concurrency_soak.rs`
- `echo-agent-cli/echo-agent-app-core/src/stream_storage_tests.rs`

<a id="d0"></a>
## D0　运行索引、头部、历史与恢复

写入人组为 **D**。关联 [01a](../plans/plan_01.md#01a)、[02a](../plans/plan_02.md#02a)、[03a](../plans/plan_03.md#03a)、[04a](../plans/plan_04.md#04a)、[04b](../plans/plan_04.md#04b)、[05e](../plans/plan_05.md#05e)。

- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/file_store.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/store/runtime.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/store/mod.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/store/workspace.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/store.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/shadow.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/authority.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/tests.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/mod.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/state.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/store/run_query.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/store/driver_supervision.rs` （拟新增）

<a id="d1"></a>
## D1　类型、会话与调用持久化、通知待处理

写入人组为 **D**。关联 [01a](../plans/plan_01.md#01a)、[02a](../plans/plan_02.md#02a)、[04a](../plans/plan_04.md#04a)、[04b](../plans/plan_04.md#04b)、[05e](../plans/plan_05.md#05e)。

- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/types.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/agent_invocation_store.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/work_arrangement.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/current_records.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/event_rebuild.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/restore_validation.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/mod.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/occurrence.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/invocation.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/result_notice.rs` （拟新增）

<a id="d2"></a>
## D2　聊天存储和模型窗口

写入人组为 **D**。关联 [07b](../plans/plan_07.md#07b)。

- `echo-agent-cli/echo-agent-app-core/src/chat_event_log/journal.rs`
- `echo-agent-cli/echo-agent-app-core/src/chat_event_log/chat_event_store.rs`
- `echo-agent-cli/echo-agent-app-core/src/chat_event_log/mod.rs`
- `echo-agent-cli/echo-agent-app-core/src/chat_event_log/projection.rs`
- `echo-agent-cli/echo-agent-app-core/src/chat_event_log/channel_delivery.rs`
- `echo-agent-cli/echo-agent-app-core/src/state/transcript/history.rs`
- `echo-agent-cli/echo-agent-app-core/src/state/transcript/conversation.rs`
- `echo-agent-cli/echo-agent-app-core/src/state/runtime/mod.rs`
- `echo-agent-cli/echo-agent-app-core/src/state/runtime/managed.rs`
- `echo-agent-cli/echo-agent-app-core/src/chat_event_log/retention.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/conversation_deletion.rs`

<a id="f0"></a>
## F0　框架时区、定义及合同出口

写入人组为 **F**。关联 [02b](../plans/plan_02.md#02b)、[05a](../plans/plan_05.md#05a)。

- `echo-agent/echo-orchestration/src/scheduler/cron_task.rs`
- `echo-agent/echo-orchestration/src/scheduler/runner.rs`
- `echo-agent/echo-orchestration/src/scheduler/mod.rs`
- `echo-agent/echo-orchestration/src/scheduler/schedule_sqlite.rs`
- `echo-agent/echo-orchestration/src/scheduler/schedule_store.rs`
- `echo-agent/echo-orchestration/src/scheduler/timezone.rs` （拟新增）
- `echo-agent/echo-orchestration/src/scheduler/definition_sqlite.rs` （拟新增）
- `echo-agent/tests/scheduler_sqlite_facade.rs`
- `echo-agent/echo-agent-learning/examples/demo70_scheduler.rs`
- `echo-agent/docs/zh/29-long-running-tasks.md`
- `echo-agent/docs/adr/0123-scheduler-contract.md` （拟新增）

<a id="f1"></a>
## F1　内容、检索及版本合同

写入人组为 **F**。关联 [02b](../plans/plan_02.md#02b)、[03b](../plans/plan_03.md#03b)、[08c](../plans/plan_08.md#08c)。

- `echo-agent/echo-state/src/sqlite/schema.rs`
- `echo-agent/echo-state/src/sqlite/content.rs`
- `echo-agent/echo-state/src/sqlite/backup.rs`
- `echo-agent/echo-state/src/sqlite/mod.rs`
- `echo-agent/echo-state/src/memory/sqlite_store.rs`
- `echo-agent/echo-state/src/sqlite/content_inventory.rs` （拟新增）

<a id="f2"></a>
## F2　通用渠道回执与准入原语

写入人组为 **F**。关联 [02b](../plans/plan_02.md#02b)、[05a](../plans/plan_05.md#05a)。

- `echo-agent/echo-integration/src/channels/types.rs`
- `echo-agent/echo-integration/src/channels/manager.rs`
- `echo-agent/echo-integration/src/channels/channels/mod.rs`
- `echo-agent/echo-integration/src/channels/channels/dingtalk/notification.rs`
- `echo-agent/echo-integration/src/channels/channels/qq/channel.rs`
- `echo-agent/echo-integration/src/channels/channels/feishu/channel.rs`
- `echo-agent/echo-integration/src/channels/channels/wecom/mod.rs`
- `echo-agent/echo-integration/src/channels/channels/weixin/channel.rs`
- `echo-agent/echo-core/src/agent/admission.rs`
- `echo-agent/echo-state/src/delivery.rs`
- `echo-agent/echo-agent-learning/examples/demo38_im_channels.rs`
- `echo-agent/docs/zh/15-im-channels.md`
- `echo-agent/docs/adr/0124-notification-outcomes.md` （拟新增）

<a id="s0"></a>
## S0　调度管理、触发和任务工具

写入人组为 **S**。关联 [01b](../plans/plan_01.md#01b)、[03d](../plans/plan_03.md#03d)、[05b](../plans/plan_05.md#05b)。

- `echo-agent-cli/echo-agent-app-core/src/scheduler/mod.rs`
- `echo-agent-cli/echo-agent-app-core/src/scheduler/definition_sqlite.rs`
- `echo-agent-cli/echo-agent-app-core/src/scheduler/schedule_sqlite.rs`
- `echo-agent-cli/echo-agent-app-core/src/scheduler/tools.rs`
- `echo-agent-cli/echo-agent-app-core/src/scheduler/tools/selection.rs`
- `echo-agent-cli/echo-agent-app-core/src/scheduler/runner.rs`
- `echo-agent-cli/echo-agent-app-core/src/scheduler/management.rs`
- `echo-agent-cli/echo-agent-app-core/src/scheduler/runtime_binding.rs`
- `echo-agent-cli/echo-agent-app-core/src/scheduler/notifications.rs`
- `echo-agent-cli/echo-agent-app-core/src/scheduler/service.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/scheduler/binding.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/scheduler/tools/schema.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/scheduler/service_tests.rs` （拟新增）

<a id="m0"></a>
## M0　渠道接纳、连接管理与收件选择

写入人组为 **M**。关联 [01c](../plans/plan_01.md#01c)、[03e](../plans/plan_03.md#03e)、[05c](../plans/plan_05.md#05c)、[06c](../plans/plan_06.md#06c)。

- `echo-agent-cli/echo-agent-app-core/src/channel_runtime.rs`
- `echo-agent-cli/echo-agent-app-core/src/channel_runtime/management.rs`
- `echo-agent-cli/echo-agent-app-core/src/channel_runtime/management/destinations.rs`
- `echo-agent-cli/echo-agent-app-core/src/channel_runtime/management/wecom.rs`
- `echo-agent-cli/echo-agent-app-core/src/channel_runtime/management/wecom_selection.rs`
- `echo-agent-cli/echo-agent-app-core/src/channel_runtime/management/weixin_auth.rs`
- `echo-agent-cli/echo-agent-app-core/src/channel_runtime/input_pump.rs`
- `echo-agent-cli/echo-agent-app-core/src/channel_runtime/outbound.rs`
- `echo-agent-cli/echo-agent-app-core/src/channel_runtime/lifecycle.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/channel_runtime/session.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/channel_runtime/ingress.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/channel_runtime/commands.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/channel_runtime/execution.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/channel_runtime/recovery.rs` （拟新增）

<a id="m1"></a>
## M1　通知合同转换、账本与恢复

写入人组为 **M**。关联 [01c](../plans/plan_01.md#01c)、[03e](../plans/plan_03.md#03e)、[05c](../plans/plan_05.md#05c)、[06c](../plans/plan_06.md#06c)。

- `echo-agent-cli/echo-agent-app-core/src/weixin_cron.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/weixin_delivery.rs`
- `echo-agent-cli/echo-agent-app-core/src/notifications/mod.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/notifications/service.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/notifications/destination.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/notifications/recovery.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/notifications/delivery.rs` （拟新增）

<a id="r0"></a>
## R0　工具装配与调用执行

写入人组为 **R**。关联 [01d](../plans/plan_01.md#01d)、[03c](../plans/plan_03.md#03c)、[06a](../plans/plan_06.md#06a)、[04c](../plans/plan_04.md#04c)、[07c](../plans/plan_07.md#07c)。

- `echo-agent-cli/echo-agent-app-core/src/agent_pool/pool.rs`
- `echo-agent-cli/echo-agent-app-core/src/agent_pool/admission.rs`
- `echo-agent-cli/echo-agent-app-core/src/agent_pool/tests.rs`
- `echo-agent-cli/echo-agent-app-core/src/infra/factory.rs`
- `echo-agent-cli/echo-agent-app-core/src/infra/tests.rs`
- `echo-agent-cli/echo-agent-app-core/src/tool_control.rs`
- `echo-agent-cli/echo-agent-app-core/src/tool_exposure.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/register.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/executor/limits.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/executor/run_contract_tests.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/command_cells.rs`
- `echo-agent-cli/echo-agent-app-core/src/tool_execution.rs`
- `echo-agent-cli/echo-agent-app-core/src/plugin_components.rs`
- `echo-agent-cli/echo-agent-app-core/src/tool_assembly.rs` （拟新增）

<a id="r1"></a>
## R1　输入、Turn、取消与结果

写入人组为 **R**。关联 [01d](../plans/plan_01.md#01d)、[04c](../plans/plan_04.md#04c)、[07a](../plans/plan_07.md#07a)、[07c](../plans/plan_07.md#07c)。

- `echo-agent-cli/echo-agent-app-core/src/chat_driver.rs`
- `echo-agent-cli/echo-agent-app-core/src/chat_resources.rs`
- `echo-agent-cli/echo-agent-app-core/src/conversation_input.rs`
- `echo-agent-cli/echo-agent-app-core/src/domain_plugin.rs`
- `echo-agent-cli/echo-agent-app-core/src/turn_context.rs`
- `echo-agent-cli/echo-agent-app-core/src/foreground_turn.rs`
- `echo-agent-cli/echo-agent-app-core/src/run_driver.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/service.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/turn_lifecycle.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/executor/dispatch.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/executor/events.rs`
- `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/executor/resume.rs`
- `echo-agent-cli/echo-agent-app-core/src/chat_driver/preparation.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/chat_driver/settlement.rs` （拟新增）

<a id="e0"></a>
## E0　记忆、审查和规则

写入人组为 **E**。关联 [02c](../plans/plan_02.md#02c)、[03f](../plans/plan_03.md#03f)、[08a](../plans/plan_08.md#08a)、[08b](../plans/plan_08.md#08b)。

- `echo-agent-cli/echo-agent-app-core/src/evolution/mod.rs`
- `echo-agent-cli/echo-agent-app-core/src/evolution/review_integration.rs`
- `echo-agent-cli/echo-agent-app-core/src/evolution/rule_promoter.rs`
- `echo-agent-cli/echo-agent-app-core/src/evolution/managed_memory.rs`
- `echo-agent-cli/echo-agent-app-core/src/evolution/evidence.rs`
- `echo-agent-cli/echo-agent-app-core/src/evolution/sqlite_ops.rs`
- `echo-agent-cli/echo-agent-app-core/src/evolution/background_review_owner.rs`
- `echo-agent-cli/echo-agent-app-core/src/evolution/skill_lifecycle.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/evolution/projection.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/evolution/recovery.rs` （拟新增）

<a id="e1"></a>
## E1　应用内容遍历和空间报告

写入人组为 **E**。关联 [02c](../plans/plan_02.md#02c)、[08b](../plans/plan_08.md#08b)。

- `echo-agent-cli/echo-agent-app-core/src/state/content_inventory.rs` （拟新增）
- `echo-agent-cli/echo-agent-app-core/src/state/content_inventory_tests.rs` （拟新增）

<a id="u0"></a>
## U0　Tauri 与前端唯一公共出口

写入人组为 **U**。关联 [01e](../plans/plan_01.md#01e)、[05d](../plans/plan_05.md#05d)、[07d](../plans/plan_07.md#07d)。

- `echo-agent-cli/src/tauri/mod.rs`
- `echo-agent-cli/src/tauri/commands/scheduler.rs`
- `echo-agent-cli/src/tauri/commands/channels.rs`
- `echo-agent-cli/src/tauri/commands/task_runtime.rs`
- `echo-agent-cli/src/tauri/commands/chat.rs`
- `echo-agent-cli/src/tauri/commands/panels.rs`
- `echo-agent-cli/src/tauri/commands/application_backup.rs`
- `echo-agent-cli/web-frontend/src/api/endpoints.ts`
- `echo-agent-cli/web-frontend/src/api/scheduler-invoke-contract.test.ts`
- `echo-agent-cli/web-frontend/src/api/weixin-invoke-contract.test.ts`
- `echo-agent-cli/web-frontend/src/types/api.ts`

<a id="u1"></a>
## U1　定时与通知页面

写入人组为 **U**。关联 [01e](../plans/plan_01.md#01e)、[05d](../plans/plan_05.md#05d)。

- `echo-agent-cli/web-frontend/src/components/scheduler/SchedulerPanel.tsx`
- `echo-agent-cli/web-frontend/src/components/scheduler/SchedulerPanel.test.tsx`
- `echo-agent-cli/web-frontend/src/components/scheduler/NotificationPicker.tsx`
- `echo-agent-cli/web-frontend/src/components/scheduler/NotificationReceipt.tsx`
- `echo-agent-cli/web-frontend/src/components/scheduler/SchedulerHistory.tsx`
- `echo-agent-cli/web-frontend/src/components/scheduler/SchedulerHistory.test.tsx`
- `echo-agent-cli/web-frontend/src/components/scheduler/WeixinNotification.tsx`
- `echo-agent-cli/web-frontend/src/components/scheduler/WeixinNotification.test.tsx`

<a id="u2"></a>
## U2　会话、任务模式、记忆与自进化界面

写入人组为 **U**。关联 [01e](../plans/plan_01.md#01e)、[07d](../plans/plan_07.md#07d)。

- `echo-agent-cli/web-frontend/src/components/evolution/EvolutionPanel.tsx`
- `echo-agent-cli/web-frontend/src/components/evolution/EvolutionPanel.test.tsx`
- `echo-agent-cli/web-frontend/src/components/evolution/RuleSuggestions.tsx`
- `echo-agent-cli/web-frontend/src/components/evolution/SkillSuggestions.tsx`
- `echo-agent-cli/web-frontend/src/components/evolution/ManagedMemorySection.tsx`
- `echo-agent-cli/web-frontend/src/components/chat/ChatInput.tsx`
- `echo-agent-cli/web-frontend/src/lib/taskModes.ts`
- `echo-agent-cli/web-frontend/src/components/modes/TaskModeEditor.tsx`
- `echo-agent-cli/web-frontend/src/components/task/TaskRuntimePanel.tsx`
