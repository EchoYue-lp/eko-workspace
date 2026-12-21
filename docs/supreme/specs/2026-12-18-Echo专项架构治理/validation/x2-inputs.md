# X2 合并前接口联调与移交：09a 不可变输入清单

**冻结 `R01-X2-1`** · 写于 2026-12-19 19:58 +08:00 · X2（I 集成与装配 · W10）

[接口合同](../contracts/interfaces.md) · [验收矩阵](matrix.md) · [验证操作说明](runbook.md) · [X1 交接](../parallel/x1.md) · [I 记录](../parallel/x2.md) · [计划 X2](../plans/plan_X.md#x2)

> **状态：X2 完成（只读联调 / 清单整理），发布 09a 的不可变输入清单 `R01-X2-1`。**
> 39/43 已验收（00a～03f + X1 + 04a～04d + 05a～05e + 06a～06d + 07a～07d + 08a～08d）；仅 X2 就绪，09a/09b/09c 待前序。
> X2 **没有修改产品源码、没有运行 cargo/构建/测试、没有 git 写操作，也没有访问用户数据库、真实账号、GUI 或 SDK**。本清单只汇总已经取得的定向证据并冻结输入；**X2 没有签任何 V 场景**，不得把本清单当作统一验收结果。
>
> 机器可读：[`validation/x2-inputs.json`](x2-inputs.json)（`r01.x2-inputs/v1`，含 149 文件全量清单、C01–C12、G01–G20、选择器名单与证据摘要）。

> **2026-12-19 21:03 重冻附记（Q@q-09a，lead 授权）：`R01-X2-1` 已被 `R01-X2-2` 取代，且 09a 未通过/未签。** 20:18–20:59 外部并发漂移使 R01-X2-1 失效；R01-X2-2 draft（173 文件，20:42:17）已校验，但 `chat_event_log::` 165 passed / 37 failed / 2 ignored（exit 101）；21:03 仍未稳定，未冻结 R01-X2-3。**详见 [§12](#x2-r01-x2-2)**。本文件的 R01-X2-1 清单（§1、§9）保留为历史；其中「用 `X2/batch-01/input-sha256.txt` 149 文件作 09a 冻结」的操作前提已被本附记取代。

<a id="x2-summary"></a>
## 0. 结论（给 09a）

- **可以进入 09a 统一功能验收，前提是先通过冻结校验**：`shasum -a 256 -c .echo-semantic/local/architecture-work/X2/batch-01/input-sha256.txt` 必须 149/149 OK，且三个子仓 HEAD 仍为 `47ecbb11` / `dade7edf` / `0315259d`。清单外出现任何产品文件改动 → **V01 fail**，停止并重定 input。
- **12 条接口都已有生产者和真实消费者接线**；其中 6 条（C02、C03、C04、C05、C11、C12）定向闭合、6 条（C01、C06、C07、C08、C09、C10）有具名缺口。**所有合同都只有定向证据，没有统一 V 验收。**
- 两个必须如实记账、不得被 09a 签成「完全满足」的已知缺口：**G01**（C09 evidence 的 expected revision/fingerprint 只在 Tauri 预核，未在变更事务边界重读；TOCTOU）与 **G02**（C06「定义 + 接收人版本 + 启停」同事务提交未做，无 `binding_revision` / 同库绑定表）。
- **09a 必须重跑 V01–V14 + V16 的统一功能验收**；V15 属 09b，V16 的文档/镜像收口部分属 09c。W05–W09 的 109 个按名新选择器与组回归只是**定向证据**，不能替代 V 场景。
- 文档/官网镜像尚未同步（**G13**：zh 两篇 DIFF、ADR 0123–0125 未镜像）→ V16 前由 09c 处理。
- 建议 09a 的阅读顺序：§1 冻结 → §2 合同结论 → §7 组合根/双写/版本 → §8 缺口 → §9 清单与重跑 → §10 证据索引。

<a id="x2-freeze"></a>
## 1. 冻结输入与基线

| 对象 | 值 |
|---|---|
| 顶层 HEAD | `47ecbb11057ad727825f42bb6272f4a4727b1bbf` |
| `echo-agent` HEAD | `dade7edf4ba48345cafc12f748a4f08b3769011e` |
| `echo-agent-cli` HEAD | `0315259df643b3f0942c1c7a39d330c88796f196` |
| `echo-website` HEAD | `04a63b63c220fa818483296eee0f3507f505d8e6` |
| 状态 | 39/43 已验收；06d 最后验收；仅 X2 就绪；09a/09b/09c 待前序（`parallel/active.json`） |

**工作树（R01 未提交改动）**：`echo-agent-cli` 119 个文件（`app-core/src` 94、`app-core/tests` 3、`src/tauri` 4、`web-frontend` 18），`echo-agent` 30 个文件（orchestration 7、state 3、integration 8、core 1、execution 1、tests 3、docs 5、examples 2）。合计 **149 文件 = 107 tracked 修改 + 42 新增（untracked）**，9,201,518 字节。diff 统计：cli +18,954/−24,336（85 tracked），framework +2,855/−304（22 tracked）。`Cargo.toml` / `Cargo.lock` 不在清单内（无依赖变更）。

**冻结清单（权威）**：
- 文本 SHA 表：`.echo-semantic/local/architecture-work/X2/batch-01/input-sha256.txt`（149 行，SHA-256 为 `2cdc8335f2632b04fdd7336bc36b4b2a0292965886aa1e7e385f332c146919c7`）
- 机器可读：`validation/x2-inputs.json` 的 `manifest.files`（path / sha256 / bytes / git 状态）
- 构建/核对脚本（只读，可重跑）：`X2/batch-01/build_inputs.py`、`check_inputs.py`；核对日志 `X2/batch-01/static-checks.log`
- 现状复核：manifest 149/149 重算一致、磁盘一致（mismatches: 0）；`06d/batch-02`、`06d/batch-03`、`06c/batch-04`、`07d/batch-02`、`05e/batch-04`、`08d/batch-03`、`08b/batch-04` 的最新交接 SHA 与当前树一致，其余较旧 manifest 的差异均已由后续卡取代（日志标 `SUPERSEDED-BY-LATER-CARD`）。

**基线说明**：
- 顶层 `echo-agent-sdk` 指针为 `M`（gitlink `79fde442` vs 本地 `aa968a16`）是 R01 开始前就有的检出差异（progress.md「失败和未验证」），**不属于 R01 改动**，X2 未触碰。
- 顶层未跟踪的 `docs/supreme/specs/2026-12-18-Echo专项架构治理/` 是本规划包自身；规划包内 X2 只写 `validation/x2-inputs.*` 与 `parallel/x2.md`，证据在 `.echo-semantic/local/architecture-work/X2/batch-01/`。
- 清单是**工作树内容**的冻结（三仓均无新 commit）；不是 commit 或 main 的冻结。09a 不能把本清单当「已合入」。

<a id="x2-contracts"></a>
## 2. C01–C12 联调结论

图例：`闭合` = 生产者 + 真实消费者 + 定向测试均已取得，仍有全矩阵未跑；`部分` = 合同字面有具名缺口（§8），不得签完全满足。

| 合同 | 生产者 → 真实消费者（主链） | 已取得的定向证据（摘要） | 结论 |
|---|---|---|---|
| [C01](../contracts/interfaces.md#c01) | `state/workspace_service.rs::capture_scope` → `channel_runtime/ingress.rs::ChannelBoundScope::capture/revalidate`；其余入口 `workspace_control_for_generation` / `chat_runtime_for_scope` | state::workspace_service 2 项；state::workspace_transition 34；channel_runtime 97 | **部分** — G03：capture_scope 仅 Channel 入口 |
| [C02](../contracts/interfaces.md#c02) | `tool_assembly::install_primary_tools` / `PrimaryToolBindingSlot` → runtime.rs:1056、`fork_for_workspace`、`register_run_tools_on_agent` | tool_assembly 9 项（含预算 14914 B/3728 token chat、14228 B/3557 token task-run）；agent_pool 1；infra 2；register 1 | **闭合**（V03 全矩阵未跑；G06/G11） |
| [C03](../contracts/interfaces.md#c03) | 04a RunSummary 投影 / `query_run_summaries` / `occurrence_candidates` / `recover_incomplete` → 调度定位与 Tauri | 04a broad 121/121；architecture_queries 4；04d 13 | **闭合**（V05 规模未跑） |
| [C04](../contracts/interfaces.md#c04) | `agent_invocation_store::record_call` / `recover_interrupted_calls` → 04c/04d、chat_driver | 04b new 6；04d architecture_contracts 6；E1–E3 3 | **闭合**（V10 全矩阵未跑） |
| [C05](../contracts/interfaces.md#c05) | `definition_sqlite::compare_and_apply` + `timezone.rs` → `scheduler/service.rs` → Tauri scheduler 8 路由 / 六工具 / 05d UI | 框架 1719；scheduler groups 16+5+20+7；tauri scheduler 7；vitest 95 | **闭合**（旧路由 / query_commit 分类未做，G09/G10） |
| [C06](../contracts/interfaces.md#c06) | `ScheduleService::configure_notification/configure_created` + `binding.rs::BindingAdmissionHost` → channels.rs / runner / weixin_cron | 05b new；05e 9；06c channel 组；05d 95 | **部分** — G02：绑定仍 YAML 事务外、无 binding_revision |
| [C07](../contracts/interfaces.md#c07) | `notifications/{destination,delivery}.rs` + `weixin_delivery` / `result_notice` → lifecycle / weixin_cron / runner | 05c new 6（含旧字节金样）；05e 9；channel 组；framework receipt contract 2 | **部分** — G04：F2 OutboundReceipt 未消费、平台细粒度证据缺 |
| [C08](../contracts/interfaces.md#c08) | `chat_event_log/journal.rs` / `chat_event_store.rs` / `retention.rs` + `tool_execution` / `chat_resources` → chat_driver、Tauri 历史 | 07b 11；07c 6；chat_event_log 202；state::transcript 9；tool_execution 43；chat_resources 20 | **部分** — G08：replay cursor 不绑 generation、G5 未改、G2 搜索排除 |
| [C09](../contracts/interfaces.md#c09) | `evolution/skill_lifecycle.rs` + `projection.rs` + `extension_control::publish_reviewed_curated_skill` → Tauri panels / EvolutionPanel | 07d vitest 54+310+36；Tauri panels 30（含 9 new）；08a evolution 103 / extension 34 | **部分** — G01：evidence TOCTOU；G07/G12 |
| [C10](../contracts/interfaces.md#c10) | `state/content_inventory.rs`（08b）/ `echo-state::content_inventory`（08c）/ `application_backup.rs`（08d） → Tauri backup 命令 | content_inventory 16 + 14；backup 6/27；08d 6 | **部分** — G05：盘点无生产调用/无删除、format 11 清理链未跑 |
| [C11](../contracts/interfaces.md#c11) | `state/transcript::FORMAT_VERSION=11`、框架 `FORMAT_VERSION=10`、备份清单 1→2、`application_backup` 校验 | 08d manifest 矩阵 6；state::sqlite 7；04a V02 子集 | **闭合**（V02/V14 全矩阵未跑） |
| [C12](../contracts/interfaces.md#c12) | `ToolExecutionScope::acquire_effect`（`echo-core`） + `ChatToolExecutionScope::acquire_effect` → executor / command cell / channel | 04c；04d E3；execution_scope_tests 12；05e/06a 相关 | **闭合**（V04 全矩阵未跑，G17） |

逐条细节（producer 符号、消费者、证据选择器、缺口编号）在 [`x2-inputs.json`](x2-inputs.json) 的 `contracts` 中。

<a id="x2-consumers"></a>
## 3. 各组消费者证据

- **I（I0/I1/I2）**：`runtime.rs` 组合根与门序（06d）；`state/{app_state,workspace_service,composition,shutdown,agent_control}.rs`（06b/06d）；`tool_assembly.rs` + `agent_pool/pool.rs` + `register.rs` 的 I 侧接线（06a）；`state/content_inventory.rs`（08b）与 `application_backup.rs`（08d）；`lib.rs`/`state/mod.rs` 模块声明与 `api/mod.rs` 既有 `scheduler`/`evolution` 重导出。测试证据：W09 3/3 + 7 组、W05 预算实测、W06 content/backup/schema/db、W08 08d 6。
- **D**：04a Run 查询与头部恢复（`business_tables/*`、`store/runtime.rs`、`file_store.rs`、`event_rebuild.rs`）；04b 调用持久化（`agent_invocation_store.rs`）；05e 终态 `result_notice.rs` 与恢复；07b `chat_event_log/*` + `state/transcript/conversation.rs`。定向：W05 04a 121、04b 6；W06 04c/05b/06c 跨组；W07 05e 9、04d 13；W08 07b 11 + 202。
- **R**：06a 工具装配（tool_assembly / pool / register / infra）；04c `ChatToolExecutionScope` 与资源准入；07a `chat_driver/{preparation,settlement}.rs` 拆分；07c `tool_execution` 明细与投影。定向：W05 new 26 的主体；W07 04d E1–E3、chat_driver 54；W08 07c 6、tool_execution 43、chat_resources 20、executor 25。
- **S**：05b `scheduler/service.rs`（compare_and_apply、批列表、typed 管理面）、`binding.rs`、`runner.rs`、`tools.rs`；05d 之前由 06d 接 `new_scheduler_runner_for_runtime`。定向：W05/W06 scheduler::binding/service_tests；W07 scheduler groups 16+5+20+7、Tauri scheduler 7；W09 scheduler 59。
- **E**：08a `evolution/{projection,skill_lifecycle,recovery,background_review_owner}.rs`；08b `state/content_inventory.rs`；03f 规则晋升沿用。定向：W06 evolution 103、extension_control 34、08a 新增 5；W08 content 14/16；W06 05b/04c 等。
- **M**：05c `notifications/{destination,delivery}.rs` + `channel_runtime/lifecycle.rs` + `weixin_cron.rs`；06c `channel_runtime` 拆分（commands/execution/ingress/lifecycle/recovery/session）；06c 的 `capture_scope` 消费（C01 唯一真实入口）。定向：W05 05c 6 + channels；W06 channel_runtime 97+19+6+3+1+29；W07 05e 9；W08 组回归。
- **U**：05d `src/tauri/commands/{scheduler,channels}.rs` + 调度前端 10 文件；07d `src/tauri/commands/panels.rs`（+665 行）、`src/tauri/mod.rs` 3 条新命令、evolution 前端 9 文件。定向：W07 vitest 95、Tauri gui check 0、tauri scheduler 7；W08 vitest 54+310+36、Tauri panels 30、gui check 0。
- **F**：05a 框架调度契约（`definition_sqlite.rs`、`timezone.rs`、`runner.rs`、`schedule_sqlite.rs`、`mod.rs`、`cron_task.rs`、新增 ADR 0123/0124）与 `OutboundReceipt`（`channels/types.rs`）；08c `echo-state/src/sqlite/content_inventory.rs`（+ ADR 0125）。定向：W05 框架 1719；W06 echo_state content_inventory 14、content 16、backup 6、schema 10、db 30。
- **Q**：04d `tests/architecture_{contracts,queries}.rs` 13 项、support fixtures；W05–W09 各 check-01 的 `--list`/逐项运行与保留失败（`coordination/w0*-check-01`）。

<a id="x2-sources"></a>
## 4. 源文件摘要（当前 SHA-256 / 变更范围）

完整 149 文件摘要见 §1 的 `input-sha256.txt` / JSON `manifest.files`；下列 59 个为关键文件。SHA 列只显示前 16 位（全长 64 位在 JSON `key_files` 与 `input-sha256.txt`）。路径去掉仓库前缀：`echo-agent-app-core/…`、`src/…` 属 `echo-agent-cli/`；`echo-orchestration/…`、`echo-state/…`、`echo-integration/…`、`echo-core/…`、`echo-execution/…` 属 `echo-agent/`。

| 文件 | 行 | 来源卡 | SHA-256（前16） | 变更范围 / 作用 |
|---|---:|---|---|---|
| `echo-agent-app-core/src/runtime.rs` | 4694 | 06d | acdbf54c31f51db5 | ApplicationServices::compose 真实组合根、门序与 fail-closed rollback |
| `echo-agent-app-core/src/state/app_state.rs` | 7480 | 06b/06d | 3d456f7a64701fad | start_scheduler_and_task_service 唯一入口；register_scheduler_tools 委派 + Result |
| `echo-agent-app-core/src/state/workspace_service.rs` | 928 | 06b/06d | fc4dcd06cefeac73 | C01 capture_scope / ScopeCoordinate / ExpectedScope；workspace 作用域访问 |
| `echo-agent-app-core/src/state/composition.rs` | 381 | 06b | 792bc3dd747cc4a1 | AppState::from_shared 组合体（GlobalDatabaseHoldings.open） |
| `echo-agent-app-core/src/state/shutdown.rs` | 459 | 06d | 68eeff761c7cf88d | 两阶段退出 begin_application_shutdown / join_application_lifecycle |
| `echo-agent-app-core/src/state/agent_control.rs` | 237 | 06d | bc7fcc4aa7dea193 | agent_control 工具安装 + 启动回执 |
| `echo-agent-app-core/src/state/mod.rs` | 27 | 06b/06d | 72b831d20fc35105 | state 子模块声明 |
| `echo-agent-app-core/src/state/tests.rs` | 9917 | 06d | 1248d444281dde8a | start_scheduler_and_task_service() 无参适配（1 行） |
| `echo-agent-app-core/src/state/content_inventory.rs` | 2200 | 08b | eb1ff1c9cb032361 | C10 格式 11 只读内容盘点（无生产调用者、无删除 API） |
| `echo-agent-app-core/src/application_backup.rs` | 5575 | 08d | 552dd3a0e879e6d0 | C10/C11 备份-恢复-再备份；manifest v1 读 / v2 写 |
| `echo-agent-app-core/src/lib.rs` | 143 | 06a/06c/05c | da8877a95ac6fe1b | recursion_limit=256；notifications/tool_assembly 模块声明；api 门面 |
| `echo-agent-app-core/src/tool_assembly.rs` | 1150 | 06a | beaaae1daf20ac2e | C02 install_primary_tools：identity+witness 复用、六工具安装、预算测量 |
| `echo-agent-app-core/src/agent_pool/pool.rs` | 2807 | 06a | 82383392389ace02 | workspace primary 继承 program；ensure_primary_tool_assembly |
| `echo-agent-app-core/src/tasks/task_runtime/register.rs` | 151 | 06a | d80604b69056782e | register_run_tools_on_agent 按真实 tool_names 幂等 |
| `echo-agent-app-core/src/scheduler/service.rs` | 1362 | 05b | f86cbef3da45f5e1 | C05/C06 ScheduleService：compare_and_apply、typed 管理面、批列表 |
| `echo-agent-app-core/src/scheduler/service_tests.rs` | 559 | 05b | 51e40ddf0fa37e2d | S 侧新测试（stale-expected 零写、query_commit、批列表） |
| `echo-agent-app-core/src/scheduler/binding.rs` | 457 | 05b | f9b5d87d9d50a048 | BindingAdmissionHost + host_snapshot proof；非同一事务绑定提交 |
| `echo-agent-app-core/src/scheduler/runner.rs` | 3321 | 05b/05e | aba8845fa0315dd9 | Runner 构造（new_with_sqlite_definitions）、恢复与通知 e2e |
| `echo-agent-app-core/src/scheduler/tools.rs` | 1201 | 05b | 93c9b4c948513409 | 六个 scheduler_* 工具（统一走 ScheduleService） |
| `echo-agent-app-core/src/scheduler/tools/schema.rs` | 372 | 05b | b1a51910545d0c87 | 输入 schema（ExpectedDefinition） |
| `echo-agent-app-core/src/scheduler/notifications.rs` | 384 | 05b | 18336adccb64d9b9 | 绑定摘要 / notification configuration 入口 |
| `echo-agent-app-core/src/scheduler/mod.rs` | 142 | 05b | cec1cc9519c9b254 | 调度模块公开出口 |
| `echo-agent-app-core/src/channel_runtime.rs` | 692 | 06c | 868e2499fcab2623 | 渠道运行时拆分 root（兼容 import 按 cfg(test) 拆分） |
| `echo-agent-app-core/src/channel_runtime/ingress.rs` | 762 | 06c | 32085ddee59651a2 | C01 唯一真实 capture_scope 消费者 |
| `echo-agent-app-core/src/channel_runtime/lifecycle.rs` | 916 | 06c/05c | 3c765f0434d862d5 | 准入许可 + 发送租约；SendEvidence 生成 |
| `echo-agent-app-core/src/chat_driver.rs` | 7046 | 07a | 5f00b13368520f2f | chat_driver 拆分 root（保留 re-export） |
| `echo-agent-app-core/src/chat_driver/preparation.rs` | 1000 | 07a | aa455fb5eac1cb9d | ChatDriver 准备阶段（scope/mode/tools 冻结） |
| `echo-agent-app-core/src/chat_event_log/journal.rs` | 4209 | 07b | 739ea37f5966ecd4 | C08 append FROZEN head / range snapshot / 读代次 |
| `echo-agent-app-core/src/chat_event_log/chat_event_store.rs` | 3393 | 07b | e3f1fcadcd883357 | C08 权威事件表、range read、head/tail 守卫 |
| `echo-agent-app-core/src/evolution/skill_lifecycle.rs` | 1574 | 08a | 90cd24fd830b720f | C09 技能候选/草稿/激活；ReviewedSkillDraft + 幂等 receipt |
| `echo-agent-app-core/src/evolution/projection.rs` | 785 | 08a | a651f5d2c1d553b7 | 规则/热记忆投影与 settlement |
| `echo-agent-app-core/src/evolution/review_integration.rs` | 4893 | 08a | 3edfd6ab2c34970e | ReviewIntegration 门面 + re-export（原 55 测试名保留） |
| `echo-agent-app-core/src/notifications/delivery.rs` | 369 | 05c | e4541874543f2e46 | C07 SendEvidence / AttemptReceipt / 四态结算（未接 F2 OutboundReceipt） |
| `echo-agent-app-core/src/notifications/destination.rs` | 661 | 05c | 2d6b1524e20e6981 | C07 FrozenDestination 五渠道归一 + 旧字节金样 |
| `echo-agent-app-core/src/tasks/task_runtime/weixin_delivery.rs` | 2928 | 05c/05e | 318f16d5cf4770b4 | 通知义务/恢复；终态 result notice 恢复 |
| `echo-agent-app-core/src/tasks/task_runtime/business_tables/result_notice.rs` | 661 | 05e | ed8691e90a8a189e | 终态 result_notice 同事务写入（Completed/Failed 各一次） |
| `echo-agent-app-core/src/tasks/task_runtime/agent_invocation_store.rs` | 3343 | 04b | d82923911fa49d4c | C04 record_call epoch/owner 守卫 + recover_interrupted_calls |
| `echo-agent-app-core/src/tool_execution.rs` | 6514 | 07c | 6476883104796511 | C08 工具详情分页与失败分类 |
| `echo-agent-app-core/src/chat_resources.rs` | 2920 | 04c/07c | 9c55d7c1f9e60641 | C12 ChatToolExecutionScope::acquire_effect；工具明细读取 |
| `src/tauri/commands/scheduler.rs` | 1116 | 05d | 067673a2831dd559 | 8 条调度路由全部经 ScheduleService；精确版本解析 |
| `src/tauri/commands/channels.rs` | 518 | 05d | 86d2012577a9a6cf | C06 绑定路由带 expected_version 预核 |
| `src/tauri/commands/panels.rs` | 3945 | 07d | 2f20365a31a977e4 | C09 U 侧 scoped evolution、scope/witness 预核、skill draft、projection 重试 |
| `src/tauri/mod.rs` | 480 | 07d | 8ec71a5ae9b360b9 | 新增 3 条命令注册 |
| `web-frontend/src/api/endpoints.ts` | 4260 | 05d/07d | be8c1e92e0002e1c | 调度/进化 API 调用与 witness 协调（additive） |
| `web-frontend/src/types/api.ts` | 1872 | 07d | 8533f9448d012690 | 新增 hand-written TS 类型（additive，未改 generated/） |
| `web-frontend/src/components/evolution/EvolutionPanel.tsx` | 1240 | 07d | 07516c07eb0acdf6 | C09 scope + witness 消费；unknown 回读；projection 重试 |
| `web-frontend/src/components/scheduler/SchedulerPanel.tsx` | 1015 | 05d | 4a9779321ba22b1c | 版本化调度 UI（typed spec、四类状态） |
| `echo-orchestration/src/scheduler/definition_sqlite.rs` | 1537 | 05a | e88d9f4f9590e369 | compare_and_apply + ExpectedDefinition + ScheduleAdmissionHost |
| `echo-orchestration/src/scheduler/timezone.rs` | 839 | 05a | a2e8a034635a3c6a | C05 timezone/preview（local/UTC/固定偏移） |
| `echo-orchestration/src/scheduler/runner.rs` | 4993 | 05a | e1f2b79fb2a3f63e | SchedulerRunner / occurrence admission / history |
| `echo-orchestration/src/scheduler/schedule_sqlite.rs` | 1662 | 05a | 567954e79dabc209 | schedule DDL / occurrence claim 唯一写入口 |
| `echo-orchestration/src/scheduler/mod.rs` | 76 | 05a | f0bdfe989f3af66c | 框架调度公开重导出 |
| `echo-state/src/sqlite/content_inventory.rs` | 3168 | 08c | 0b7828e3ba191900 | 框架 visit / VerifiedSnapshot（app 侧尚未消费） |
| `echo-state/src/sqlite/mod.rs` | 52 | 08c | 59868247abbd6be4 | 框架 sqlite 模块导出 |
| `echo-integration/src/channels/types.rs` | 1017 | 05a | d3e7ecbb7fb195ee | OutboundReceipt / SendPhase / SafeReason（app 侧 0 引用） |
| `echo-core/src/tools/mod.rs` | 2585 | 04c | 457e3ff7fa2c2406 | C12 ToolExecutionScope 合同 |
| `echo-execution/src/tools.rs` | 5902 | 04c | 02d97f07827294e4 | C12 acquire_effect 真实实现 |
| `echo-integration/src/channels/manager.rs` | 3100 | 05a | b73fb1d0ee489ac1 | C07 渠道 manager 观测/回执接线 |
| `echo-integration/src/channels/channels/dingtalk/notification.rs` | 393 | 05a | eaa5635170ce8b7b | notify_text_observed / OutboundReceipt 生产者 |

<a id="x2-replacements"></a>
## 5. 删除 / 替代清单

| 被删 / 被替换 | 替代 | 证据 |
|---|---|---|
| `runtime.rs::open_scheduler_store`、runtime 的 `scheduler_store` 块 | `AppState::start_scheduler_with_store` → `open_business_schedule_store`（全局库唯一调度库） | 06d/batch-02 §2.1；grep 仅注释；`runtime::tests::scheduler_uses_sqlite_and_never_reads_retired_file` |
| `start_scheduler_with_store(backend)` / `start_scheduler_and_task_service(backend)` 参数 | 无参；删除二份定义源 | 06d/batch-02 §2.1/§2.5；state/tests.rs:8584 |
| `AppState::register_scheduler_tools` 原内联六工具注册体 | `tool_assembly::install_scheduler_tools_for_app` 返回 Result，组合根 fail-closed | state/app_state.rs:1825；06a §3；06d §2.2 |
| `ScheduleService` 直调 `runner.edit_task/set_status/remove_task_exact/run_once_with_receipt` | `compare_and_apply(Create/Update/Retire)` / `run_once_if_current`（仅 `Unsupported` 回退旧构造器） | scheduler/service.rs；05b/batch-02 §2.2 |
| Tauri 调度命令直操作 runner | 8 条路由全部走 `ScheduleService` | src/tauri/commands/scheduler.rs；05d/batch-02 §3.1 |
| `NotificationAttempt`（M 三文件 29 处） | `AttemptResult::{Busy, Receipt(AttemptReceipt)}` + `SendEvidence` | 05c/batch-02 §2.2–2.3；grep = 0 |
| 单体 `chat_driver.rs` 的 preparation/settlement 逻辑 | `chat_driver/{preparation,settlement}.rs`；root 保留 re-export | 07a/batch-03；07a 交接 |
| 单体 `channel_runtime.rs` 主体 | `channel_runtime/{commands,execution,ingress,lifecycle,recovery,session,...}.rs`；root 兼容 import 按 cfg(test) 拆分；`channel_session_config` 回 root `pub(super)` | 06c/batch-02/03/04 |
| `review_integration.rs` 的投影/技能/恢复/后台回顾实现；`CuratedSkillArtifactCommit` | `evolution/{projection,skill_lifecycle,recovery,background_review_owner}.rs`；`CuratedSkillPublicationReceipt` 增 `mutation_state/receipt/projection_state` | 08a/batch-02 §1–2 |
| chat_event_log 维护/保留逻辑散落 | `chat_event_log/retention.rs` + range snapshot 读路径 | 07b/batch-02 §1–2 |
| `state/app_state.rs` 22 个作用域方法体、`from_shared` 组合体；runtime 的 `begin_shutdown/join_owned` 主体；app_state 的 `register_agent_control_tools` 内联体 | `state/{workspace_service,composition,shutdown,agent_control}.rs`（原签名门面保留） | 06b/batch-02；06d/batch-02 §2.3–2.4 |
| `state/content_inventory.rs` 无删除 API、无生产调用 | 只读盘点结果；清理仅 08c 框架格式 10 试验 | 08b/batch-02 §5；grep 仅 state/mod.rs 声明 |
| Tauri 旧 snake_case 参数 `run_id` / `candidate_id` / `skill_name`（静默回落 bug） | camelCase `runId` / `candidateId` / `skillName`，锁入契约测试 | 07d/batch-02 §2.1；evolution-invoke-contract 7 条 |
| 旧 `activate_skill_draft(name)` 直接 `publish_curated_skill` | 恒 `refresh_required` 零写；新 `activate_reviewed_skill_draft` | 07d/batch-02 §2.1；W08 panels 30 |
| 框架 `preview_schedule` 导出 | 框架 `timezone::preview` + app `scheduler/management::preview_schedule` | echo-orchestration scheduler/mod.rs；scheduler/management.rs:120 |
| 旧 `edit(expected, edit)` Tauri 路由 / `read_scheduler_history` 直读 runner / `run_driver.rs` 生产调用方（**未删除，只记录**） | 保留兼容期；`edit` 走 service.edit_definition；history 仍读 runner | 06d/batch-01 Q6/Q8；06d/batch-02 §7 |
| 旧 `WeixinCronDelivery::send`（**保留**，有损兼容）；`NotificationAttempt`（删） | `send_attempt` → `AttemptResult`；账本/证据不用旧 send | 05c/batch-02 §2.3、§6.5 |

<a id="x2-checks"></a>
## 6. 公开重导出、版本、旧序列化、生成文件（只读核对）

### 6.1 公开重导出
- `echo-agent-app-core/src/api/mod.rs` 本轮**未改**（不在 149 清单内），已有 `pub mod scheduler / evolution / chat_driver / chat_event_log / channel_runtime（channels 门）/ application_backup / state / runtime / tool_execution` 等；X1 已冻结「本切点不需要新增共享导出」。
- `evolution/mod.rs` 新增 `pub mod projection; recovery; skill_lifecycle;` 并公开重导出 `ReviewedSkillDraft, SkillFileState, SkillLifecycleConflict, SkillLifecycleReceipt, SkillMutationState, SkillReviewScope`；`review_integration` 保留 `MemoryProjectionSettlementReceipt/Status` 兼容 re-export。
- `scheduler/mod.rs` 公开重导出 `ScheduleService, TaskSnapshot, CommitQuery, ScheduleCaller, SqliteCronDefinitionStore` 与 `CreateInput, PauseInput, ScheduleSpec, SelectorInput, TaskSelector, UpdateInput`。
- `lib.rs`（对比 HEAD）只新增 `#![recursion_limit = "256"]`、`pub(crate) mod notifications`（channels 门）与 `pub(crate) mod tool_assembly`；`agent_control / chat_driver / channel_runtime` 等原本已有。`tool_assembly`、`notifications`、`state::content_inventory`、`state::workspace_service` 等仍为 crate 内，不进 api 公共面。
- 被移出的公开符号逐个 grep 仍在（`remove_conversation`、`remove_workspace`、`MemoryProjectionSettlementStatus/Receipt`、`skill_mutation_authority`、`BackgroundReviewPass/Settlement/operation_id`、`bind_rule_projection_primary`、`set_evolution_observer`、`begin_background_review_shutdown`、`preview_schedule`），未见丢失。
- 遗留兼容出口：`scheduler::open_schedule_store / open_business_schedule_store`、旧 Tauri 调度 `edit` 路由、旧 `WeixinCronDelivery::send`。

### 6.2 版本
- 应用 DB 格式 `state/transcript/mod.rs:30` **FORMAT_VERSION = 11**；框架 `echo-state/src/sqlite/schema.rs:20` **FORMAT_VERSION = 10**（均未改）。
- 备份清单 `application_backup.rs:32-33` **LEGACY_SCHEMA_VERSION=1 / SCHEMA_VERSION=2**：读允许 1|2、写 2。
- 接口合同 **R01 v1**（X1 冻结）；无 v2。
- 新增内部 occurrence JSON 版本 `host_snapshot v=1`（`scheduler/binding.rs:239`），未知版本拒绝。
- 本轮无 `Cargo.toml` / `Cargo.lock` 变化；diff 扫描无产品 `CREATE TABLE/INDEX/ALTER`（只有测试内 corrupt-schema 字符串）；无新表/新列。
- 三子仓基线 SHA 未变，无新 commit。

### 6.3 旧序列化
- 05c 保留 6 条旧 tuple 字节金样（微信本人/企微私聊/企微群+后台/钉钉单聊/飞书群/QQ 群）：序列化原文、SHA、`notification_id` 均一致，旧 tuple 仍可反序列化。
- 07d TS 只追加：旧 `RuleProposal` / `SkillCandidateInfo` / `EvidenceCandidate` / `TaskMode` 字段未改；旧 JSON 键 `success` / `candidate` / `projection_settlement` 保留；`ManagedMemoryMutation.projection` 与 `CuratedSkillPublicationReceipt` 新字段 additive/可选（`receipt` 有 `skip_serializing_if`）。
- 05d 旧 IPC 路由名/参数名保留；只追加 `binding` / `expired` / `schedule_kind` / `version` / `recent_notification_occurrence`；旧 `add` / `preview` / `edit(expected,edit)` / `list` / `history` 仍可用；旧写缺版本 → `refresh_required` / `Validation`（零写），旧 `edit(expected,edit)` 例外。
- 05c 旧 `WeixinDeliveryTarget` / `WecomRoute` / `FrozenWeixinAdmission` / `notification_id` / `target_key` 字段与算法一字未改。
- 06d 无 schema/数据/序列化变化（`state/tests.rs` 仅 1 行调用适配）；schedule list 行仍保留旧 numeric `control_revision`（新增字符串 `version.control_revision`）。
- 参数名 `runId/candidateId/skillName` 是修旧静默回落 bug，不是 breaking change。

### 6.4 生成文件
- `web-frontend/src/generated/` **221 个文件本轮均未改**（不在 manifest）。
- 本轮改动的 `#[derive(ts_rs::TS)]` 类型里，唯一新增字段的是**无 `#[ts(export)]`** 的 `CuratedSkillPublicationReceipt`（未生成）；新 TS 类型是 `web-frontend/src/types/api.ts` 手写追加。无新建/更新的生成文件；ts-rs 导出未重跑。
- **缺口 G13（09c/V16）**：`echo-website` 工作树干净，但 `echo-agent/docs/zh/15-im-channels.md`、`docs/zh/29-long-running-tasks.md` 与站点 zh 镜像 DIFF（en 相同）；ADR 0123–0125 未镜像（站点最新 0122）；`echo-website/docs-sync-manifest.json` 的 framework revision 仍 `dade7edf`。→ 09c 同步并跑 `npm run verify`。

<a id="x2-composition"></a>
## 7. 真实组合根、二次注册、双写、混用版本：完成状态

### 7.1 真实组合根替换测试替身（06d）

| 断言 | 状态 | 源码 / 测试证据 |
|---|---|---|
| `ApplicationServices::compose` 用真实 SQLite 调度库、真实 `ChannelRuntime`、真实技能/审核 owner；不是 test double | 定向通过 | `runtime.rs:1036→1056→1063→1075→1087→1090`；`runtime::tests::compose_installs_scheduler_and_control_capabilities_before_opening_cron_gate`；W09 3/3、7 组 |
| 门序：先装 `register_scheduler_tools` → ChannelRuntime + weixin_notifications.bind → agent_control 至少安装 → 最后 `cron_runtime.bind` → 恢复 | 定向通过 | `runtime.rs:1052–1090`；早到 cron 回调在 `CronRuntimeBinding::resolve` 等待门 |
| fail-closed：scheduler 工具或 agent_control 未装好 → rollback，不开门 | 定向通过（global） | `state/app_state.rs:1825` 返回 Result；`state/agent_control.rs::is_installed`；`runtime.rs:1056/1076`；**gap G06**：workspace catch-up 失败只警告 |
| 旧双定义源/旧 `scheduler_store` 删除：唯一存储 `open_business_schedule_store` | 定向通过 | `runtime.rs` 无 `open_scheduler_store` 体；`runtime::tests::scheduler_uses_sqlite_and_never_reads_retired_file`；`scheduler_corrupt_sqlite_fails_without_file_or_memory_fallback` |
| 作用域入口：`capture_scope` 接入渠道；GUI/Tauri 仍 `workspace_control_for_generation` 显式代次等价 | 部分（G03） | `channel_runtime/ingress.rs:58/86`；`state/workspace_service.rs:887`；`ScopeEntry` 仅 Channel 构造 |
| 06c 渠道单实例：compose 建 `ChannelRuntime` 一次、`weixin_notifications.bind` 一次 | 定向通过 | `runtime.rs:1063–1082`；W06 channel 组 97/19/6/3/1/29 |
| 退出：`state/shutdown.rs` 两阶段、不跳后续 owner、原 26 项顺序 | 定向通过 | `state::shutdown::tests::shutdown_order_is_two_phase_and_never_skips_a_later_owner`；runtime 245、state 161 |
| 测试替身边界：旧 `new_with_schedule_store`/内存 `BindingStore` 仅旧构造器/测试回退；生产 `new_scheduler_runner_for_runtime` 走 `new_with_sqlite_definitions` + `BindingAdmissionHost` | 记录 | `scheduler/runner.rs:645–665`；`scheduler/service.rs` `Unsupported` 回退仅旧构造器 |

### 7.2 阻断二次注册

| # | 断言 | 状态 | 证据 / 缺口 |
|---|---|---|---|
| DR1 | primary 工具按真实 ToolManager 实例 + program + task_runtime + 六 witness 判定 identity：相同 Reused；缺/换/删才 replace_tool；不 duplicate add | 定向通过 | `tool_assembly.rs` `PrimaryToolBindingSlot`/`Reused`/`replace_tool`；`primary_tool_binding_installs_six_once_for_a_real_catalog_identity`、`pooled_view_reuses_primary_schedule_registration_without_second_install`、`replaced_or_removed_tool_witness_triggers_reinstall` |
| DR2 | workspace primary：`fork_for_workspace` → ensure；每 workspace 独立六工具、不借别的目录 | 定向通过（G06 仅 catch-up fail-closed） | `agent_pool/pool.rs`；`workspace_primary_and_pool_inherit_scheduler_tools_once_per_catalog`；`independent_primaries_each_receive_six_scheduler_tools` |
| DR3 | work tools：`register_run_tools_on_agent` 先按真实 `tool_names()` 判断四工具，缺才 add | 定向通过 | `register.rs`；`repeated_registration_reuses_existing_work_tools_without_duplicates` |
| DR4 | agent_control：`OnceLock` 只发布一次；`is_installed()` 需两弱引用 + global 非 Failed；bootstrap 被正式 wake 替换恰一次 | 定向通过 | `state/agent_control.rs`；`startup_receipt_requires_both_weak_owners_and_non_failed_global_binding`；`bootstrap_binding_is_replaced_once_by_the_formal_wake`；`replaced_tool_manager_rebinds_exactly_once` |
| DR5 | 调度器只启动一次：runner.is_some() 早退；唯一入口 `start_scheduler_and_task_service`；旧 backend 参数删除 | 定向通过 | `state/app_state.rs:1710–1718/1858`；06d §2.1；state/tests.rs:8584 |
| DR6 | 技能 reviewed 激活幂等：确定性 request_id；重放 Unchanged、无第二 batch/第二次文件写 | 定向通过（G07） | `skill_activation_retry_is_idempotent_and_reports_receipt`；07d `activate` 二次调用落到 Unchanged |
| DR7 | 通知/终态：同一 claim 只结算一次；`AttemptReceipt::matches_claim`；终态 result_notice 每个 Run 恰一条 | 定向通过 | `notifications/delivery.rs`；`result_notice.rs` 5 项；05e 9；W07 21/20/7 |

### 7.3 阻断双写

| # | 断言 | 状态 | 证据 / 缺口 |
|---|---|---|---|
| DW1 | Tauri 调度写全经 `ScheduleService`（无 runner.add_task/edit_task/set_status/remove_task_exact/run_once_with_receipt） | 定向通过 | grep `src/tauri/commands/scheduler.rs` 旧方法 = 0；8 条命令；05d §3.1；**G09/G10** |
| DW2 | 定义写唯一：生产 runner `new_with_sqlite_definitions` → `compare_and_apply`；旧方法仅 `Unsupported` 回退旧构造器 | 定向通过 | `scheduler/runner.rs:645–665`；`scheduler/service.rs:321+`；`plugin_monitor_writes_use_the_definition_change_api`；**G02** |
| DW3 | 通知配置单一入口：三个 Tauri configure → expected_version 预核 → `ScheduleService::configure_*`；不直接写 YAML | 定向通过（G02） | `src/tauri/commands/channels.rs`；`scheduler/service.rs:604/613/593`；05d 95；W07 Tauri 7 |
| DW4 | 渠道回执单一：`NotificationAttempt` 删除（grep 0）→ `AttemptReceipt`；旧 send 有损仅兼容、不入账本 | 定向通过（G04） | `notifications/delivery.rs`；`weixin_cron::send_attempt`；05c §2.2–2.3 |
| DW5 | 规则/技能写单一：`SkillMutationAuthority` 唯一技能写；reviewed 冲突零写 | 定向通过（G01/G07） | `skill_lifecycle.rs`；`publish_reviewed_curated_skill`；`skill_activation_rejects_changed_draft_or_candidate_without_writes` |
| DW6 | chat event 写单一：`journal` 单事务 append；retention 单事务；工具明细只读观察不改终态 | 定向通过（G08） | `retention_prune_is_one_transaction_and_returns_floor`；`observation_reads_cannot_create_or_complete_a_tool_execution`；`primary_tool_detail_projection_failure_is_debt_not_turn_failure` |

### 7.4 阻断混用版本

| # | 断言 | 状态 | 证据 / 缺口 |
|---|---|---|---|
| MV1 | 调度版本：canonical u64 十进制字符串；缺 → `refresh_required` 零写；不等 → `definition_conflict`；service 内 `current(expected)` 再核 | 定向通过 | `exact_control_revision_accepts_only_canonical_u64_strings`；`missing_expected_version_requires_refresh_and_stale_versions_conflict`；`update_schedule_with_stale_expected_writes_nothing` |
| MV2 | occurrence 代次：definition_id/generation + control_revision + workspace 匹配才关联；旧 occurrence 不填当前卡 | 定向通过 | `occurrence_is_current` / `run_once_if_current`；`recent_notification_requires_the_current_definition_version`；`old_slot_without_run_never_uses_later_target_or_reopened_owner` |
| MV3 | `host_snapshot` v=1 + 身份校验：admission 写 proof；fire 时版本/身份不符 → `binding_unconfirmed` | 定向通过 | `binding.rs` `HOST_SNAPSHOT_VERSION=1`；`host_snapshot_round_trips_and_rejects_unknown_fields`；`host_snapshot_without_owner_fails_closed` |
| MV4 | 作用域代次：workspace_generation / database_id / product_data_generation 显式校验；scope mismatch 拒绝 | 定向通过（G03） | `capture_scope` / `workspace_control_for_generation`；`scope_access_errors_keep_canonical_codes`；06d design（GUI/Tauri 39 处） |
| MV5 | 格式版本：应用 11、框架 10、备份清单 v1 读 / v2 写；未知版本拒绝且不改原包 | 定向通过 | `FORMAT_VERSION=11/10`；`LEGACY_SCHEMA_VERSION=1/SCHEMA_VERSION=2`；`manifest_version_format_and_identity_matrix_rejects_without_writing`；无产品 DDL 新增 |
| MV6 | 审核/技能版本：SkillReviewScope + candidate/draft/active sha + lifecycle；不符 → typed conflict 零写；旧 `activate_skill_draft(name)` 恒 refresh_required | 定向通过（G01/G07） | `activate_reviewed_skill`；`skill_activation_rejects_changed_draft_or_candidate_without_writes`；`legacy_skill_activation_requires_refresh_without_a_runtime` |
| MV7 | 旧写请求零写拒绝；params 命名修正（runId/candidateId/skillName） | 定向通过 | `require_expected_version`；07d §5；`evolution-invoke-contract.test.ts` 7 条；W07 95 |

<a id="x2-gaps"></a>
## 8. 接口缺口与已知未验事项

完整结构化条目（含 owner、证据数组、09a 处置）在 JSON `gaps`。下表为摘要；**G01/G02/G13 在 09a 前没有修复，属已知缺口**。

| ID | 合同 | 类型 | 缺口 | 09a 处理 |
|---|---|---|---|---|
| G01 | C09 | known-gap | 07d evidence 的 expected revision/fingerprint 只在 Tauri 预核；`EvidenceStore::accept/undo` 只收 candidate_id；`edit/reject` 无 action 身份；无回执只读查询 → **C09 字面未完全满足** | V11 记 partial；不得签完全满足 |
| G02 | C06 | known-gap | 未做定义+接收人版本+启停同事务：无 binding_revision / 同库表，绑定仍 YAML 事务外；复合编辑仍 `non_atomic_update`；`Q1=B` | V07 记 partial；不签同事务 |
| G03 | C01 | known-gap | `capture_scope` 仅 Channel 入口；GUI/Tauri/scheduler/delivery/background 未切；`ScopeEntry` 四变体无构造点 | V03/V10 全入口核对 |
| G04 | C07 | known-gap | F2 `OutboundReceipt`/`notify_text_observed` 在 echo-agent-cli 0 引用；M 用本地 SendEvidence；飞书/QQ 细粒度证据缺；platform_code/message_id 不落库 | V08 不签平台级 |
| G05 | C10 | known-gap | 08b 盘点无生产调用/无删除 API；format 11 candidate→cleanup→restore 未做；app 仍 `visit_content_fallback`，未消费 F 的 visit | V13 清理为未验 |
| G06 | C02 | known-gap | 06d fail-closed 只覆盖 global receipt；workspace catch-up 失败只 warning | V03 按实际归因 |
| G07 | C09 | known-gap | 技能草稿 digest 仅 Tauri 预核（同类 TOCTOU）；activate 双调用靠幂等；list_skill_drafts 不分页；review_run 无 workspace 回显；get_review_receipt 无 UI 消费 | V11 按现有证据 |
| G08 | C08 | known-gap | 07b：replay cursor 不绑 generation（U 建议未做）；删除后迟到 append 未改；导入回复 DB confirmed=0、低层 content=None、搜索排除 | V12 记未验/部分 |
| G09 | C05 | known-gap | 05d 未做 query_commit 自动分类（只回 outcome_unknown）；旧 `edit(expected,edit)` / `read_scheduler_history` 直读保留 | V09 按实际覆盖 |
| G10 | C03 | known-gap | 旧 Tauri 调度路由与 `run_driver.rs` 无生产调用方仍保留（X2 未改；Q6/Q8） | 兼容期记录；V16 文档 |
| G11 | C02 | unverified | V03 动态刷新/模型切换/真实 `think.rs` 请求/插件 reload 后重测未做 | V03 全矩阵必跑 |
| G12 | C09 | known-gap | 08a：Unchanged 时 receipt=None；generate draft receipt=None；受管记忆投影无单测；recover 不调 reconcile_skill_load_policy | V11 记录限制 |
| G13 | V16 | known-gap | 文档/官网镜像：zh 两篇 DIFF；ADR 0123–0125 未镜像；docs-sync manifest 未更新 | 09c 同步；V16 前不可签 |
| G14 | V01–V16 | unverified | V 矩阵整体未跑；feature matrix / all-features / demo / acceptance / perf 未跑 | **09a 重跑 V01–V14+V16** |
| G15 | V09/V11/V12 | unverified | 真实 Tauri IPC/GUI/原 Rust 录制/wire 未做；全量 vitest 4 既有环境失败 | 09a 按 runbook 处理 |
| G16 | V03/V04/V05/V10/V12 | unverified | 规模/压力/竞态矩阵未跑（100k、1k/10k/50k、5000 事件、并发峰值等） | 09a/09b 重跑 |
| G17 | V04 | unverified | 完整资源上限矩阵未跑 | V04 重跑 |
| G18 | C09 | unverified | 07d 无真实 IPC/GUI 录制；review receipt 按钮未消费；unknown 回读只测 vitest | 不把 vitest 当 wire |
| G19 | C10 | unverified | 08d external_dependencies 运行时断言、Q1 fresh_root_production_assembly 未重跑 | 09a 重跑 acceptance |
| G20 | C05/C06 | unverified | V06 时间语义完整矩阵未跑（DST/闰日/跨日/90 分钟拒绝/停机跳过等） | V06 重跑 |

<a id="x2-09a"></a>
## 9. 09a 不可变输入清单

<a id="x2-09a-files"></a>
### 9.1 必需文件集（冻结 `R01-X2-1`）

- 以 `validation/x2-inputs.json` → `manifest.files` 的 **149 条** 为唯一必需改动集；文本校验表 `X2/batch-01/input-sha256.txt`（SHA-256 `2cdc8335…919c7`）。
- 清单外产品文件 = 三子仓 HEAD 基线（`47ecbb11` / `dade7edf` / `0315259d`），**不得**有未列改动（含新文件、`.lock`、DDL、generated、docs 之外的生成物）。
- 三个子仓 HEAD 与 `echo-website`（`04a63b63`）需一致；`echo-agent-sdk` 的既有 gitlink 差异（79fde442 vs aa968a16）要排除在 R01 归因之外。
- 核验命令（`lp-agent` 根）：
  ```sh
  shasum -a 256 -c .echo-semantic/local/architecture-work/X2/batch-01/input-sha256.txt
  # expect: 149/149 OK
  ```
  可重跑 `python3 -B .echo-semantic/local/architecture-work/X2/batch-01/check_inputs.py` 与 `build_inputs.py`（只写该证据目录；不会改产品文件）。
- 冻结只覆盖源码清单，不覆盖 `progress.md` / `active.json` / 本清单等协调记录（它们以后还可能被 I 追加）；若 09a 期间需要更新计划记录，不得改 manifest 内文件。

<a id="x2-09a-tests"></a>
### 9.2 测试集合（W05–W09 已跑的定向集合；09a 需自己复跑）

- 按名新选择器 **109** 条：w05 26、w06 29、w07 15 + 04d 13、w08 23、w09 3。完整名单在 JSON `new_selectors`；原始文件：`coordination/w0{5,6,7,8,9}-check-01/selectors-new.txt` 与 `w07-check-01/cases/w07-04d/results.json`。
- 已通过组回归（最终结果在 `coordination/*/cases/*/results.json`，摘要见 `results-summary.json`）：w05 groups 7、w06 groups 15、w07 groups 3、w08 groups 8、w09 groups 7，加各 wave 的框架/前端/Tauri 组。筛选名与结果计数在 JSON `group_filters`。
- 固定命令模板（来自 runbook）：
  - `cargo test --locked --offline -p echo-agent-app-core --no-default-features --features channels,test-utils --lib -- <selector> --exact --test-threads=1`
  - 框架：`cd echo-agent` 后按 runbook 的 `cargo test --locked -p echo_orchestration --all-features scheduler` / `--no-default-features --features sqlite --test scheduler_sqlite_facade` 等（`echo_state` / `echo_integration` 的 feature 以各交接为准）
  - `cargo check --locked --no-default-features --features gui --bin echo-agent-tauri`（W07/W08/W09 均 exit 0）
  - 前端：`web-frontend`，`vitest run … --no-cache --configLoader runner`；`tsc -p tsconfig.app.json --noEmit`；`npm run build`；eslint/prettier 定向。**09a 还须按 runbook 重新生成 wire capture**（`scripts/capture-current-wire.py`）。
  - 独立 `CARGO_TARGET_DIR`、`--jobs ≤5`、`CARGO_PROFILE_{DEV,TEST}_DEBUG=0`、隔离 HOME/TMPDIR/EKO_DATA_DIR/TS_RS_EXPORT_DIR；全矩阵与性能串行。

<a id="x2-09a-passed"></a>
### 9.3 已通过的定向验证（摘要，不是 V 验收）

| wave | 新选择器 | 组 / 其他 | 证据 |
|---|---|---|---|
| W05 | 26/26（04a broad 121/121；04b new 6/6） | 39 named reg；groups 7；框架 1719 | `coordination/w05-check-01/results-summary.json` |
| W06 | 29/29（首跑 28，`scan_is_read_only` 修复后） | groups 15；echo_state 14+16+6+10+30 | `.../w06-check-01/results-summary.json` |
| W07 | 15/15 + 04d 13/13 | groups 3（21/20/7）；tauri gui 0；tauri scheduler 7；vitest 95；tsc/eslint/prettier/build 0 | `.../w07-check-01/results-summary.json` |
| W08 | 23/23 | groups 8（202/9/43/27/7/4/25/20）；tauri gui 0；panels 30；vitest 54+310+36 | `.../w08-check-01/results-summary.json` |
| W09 | 3/3 | groups 7（245/161/59/19/85/9/433）；tauri gui 0；commands 203 passed / 5 ignored / 21 filtered | `.../w09-check-01/results-summary.json` |

说明：W06 首跑 28/29，`scan_is_read_only` 修复后通过；W07 首跑 11/15（后修 4 项）；W08 首跑 16/22 → 22/23 → 23/23；04d 13 项经 9/13 → 12/13 → 13/13 三轮。所有失败与重跑证据保留在 `coordination/w0*-check-01/cases/*` 与卡 batch 中，不得只引用最终绿色数字。

<a id="x2-09a-rerun"></a>
### 9.4 09a 必须重跑的统一验收

**09a（固定版本统一功能验收）**：**V01、V02、V03、V04、V05、V06、V07、V08、V09、V10、V11、V12、V13、V14、V16 全部重跑**（[matrix.md](matrix.md)）。**09b**：V12、V13、V15。**09c**：V01、V16。

| V | 验收 | W05–W09 的可复用起点 | 09a 仍需补 |
|---|---|---|---|
| V01 | 源码和唯一写入 | 本清单；三子仓 heads；manifest | dirty 路径/锁与特征/生成输入/命令与输出目录；放行与重叠拒绝 |
| V02 | 格式与身份约束 | 04a V02 子集；08d manifest 6 | 交叉矩阵所有版本/错库/错代次/拒绝前后字节对照 |
| V03 | 装配和作用域 | 06a 9；06b/06c/06d；07a | 三域同名任务、冷启动/复用/重开/模式与工具策略刷新、真实请求、只读子角色、user MCP、16000/4000 |
| V04 | 资源与上限 | 04c；04d E3 | 真实阻塞许可、多工作区峰值、排队拒绝、取消释放、指标与活动数 |
| V05 | Run 查询和调用 | 04a/04b/04c/04d | 1k/10k/100k Run、0/1/2 匹配、删除、跨 session/父 Run、长 Run 100/1000 更新 |
| V06 | 调度语义 | 05a/05b/05c/05d；W05 框架 | 固定 now 全枚举、DST/闰日/跨日、90 分钟拒绝、停机跳过、旧 tick 失效、同名、插件 |
| V07 | 绑定与崩溃 | 05b/05c/05e/06c/08d 子集 | 选择后取消/配置变更/写失败/回执丢失/旧触发/终态后投递前中断、原执行不重启 |
| V08 | 平台与回执 | 05c 四态/金样；05e | 五渠道双端夹具、凭据变化、撤销、伪造、群可见、重连退出、四态边界（G04） |
| V09 | 双入口和界面 | 05d/07d 定向；vitest | Agent 与 Tauri 同请求；>2^53 版本/旧游标/128 次关联/迟到响应；**真实 wire capture** |
| V10 | 物理收尾 | 04c/06c/06d/07a | HITL 超时、撤销、父观察者丢失、工具尾包、无终态 EOF、迟到结果 |
| V11 | 审核与模式 | 07d；08a；03f | A/B 同名记忆、过期页、手改、技能换代、投影失败、撤销重复、模式冻结（G01/G07） |
| V12 | 消息与输出 | 07b/07c/07d | 1/100/1000/10000 片、原生块、连续字节、opaque/签名/大整数、Fork/Side、压缩、同事务回滚 |
| V13 | 检索和可达性 | 08b 只读；08c 框架 10 | FTS 1k/10k/50k、rowid 错配、损坏恢复、多层引用、未确认投递、交接/备份、未知编码停 |
| V14 | 备份与恢复 | 08d 6；application_backup 27 | 新根、原路径不可用、独立进程还原、再备份/再还原、缺文件/错 SHA/恶意路径/既有目标 |
| V16 | 交付边界 | 本清单 §6；G13 | 文档/ADRs/示例/官网镜像与生成来源；真实账号/手机/GUI/Provider/SDK Host/部署单列 |

**09a 前置固定命令（runbook，尚未跑）**：
`sqlite_business_acceptance -- fresh_root_production_assembly`（`--ignored` 显式驱动）、`five_thousand_native_events_survive_completed_cold_restarts_once`、`real_http_backlog_keeps_5000_events_and_next_execution_alive`。V15 的 `sqlite_business_performance::representative_business_history_matrix` 留给 09b。

<a id="x2-09a-pre"></a>
### 9.5 进入 09a 前的注意事项

1. 先校验冻结（§9.1）；任何漂移 → V01 失败，停止并重定 input。
2. 不要把本清单当 V 验收；不要修改当前工作树、DDL、Cargo.lock、generated。
3. 09a 命令用锁定/离线、独立 target/临时目录、隔离 env；同机最多五批，串行矩阵/性能。
4. 先编译门（`channels,test-utils` 与 `--no-default-features`）再逐项；每项 `--list` 核对命中，0 命中不算过。
5. 每项保留原 exit、日志、证据路径与未测边界；失败保留，重跑受影响项。
6. 需要真实 GUI/Tauri IPC/wire 的 V09/V11/V12 按 `scripts/capture-current-wire.py` 流程；拿不到就记录「未验」。
7. 记录 G01/G02/G03/G04/G05/G08/G13 的 09a 判定（partial/未验），**不得**签「C06 同事务满足」「C09 字面满足」「V08 平台级已验证」「V13 清理通过」。
8. V14/恢复前确认无其他读者；使用隔离新根；不触碰用户数据库、真实账号、GUI、SDK 远端。
9. 任何修复都会超出 `R01-X2-1` 清单 → 重新冻结并更新清单；不得沿用本次冻结。
10. 结束时保留失败；只清理本批自有 target（记录 df 前后、读者为零）。

<a id="x2-unverified"></a>
### 9.6 未验证事项（09a 不得默认通过）

- V01–V16 统一验收（09a/09b/09c）全部未跑；本清单只收定向证据。
- feature matrix / all-features / examples(demo) / full vitest（4 个既有环境失败）/ clippy / 全量 rustfmt 未跑。
- `sqlite_business_acceptance`、`five_thousand_native_events…`、`real_http_backlog_keeps_5000_events…`、`sqlite_business_performance` 未跑。
- 真实 Tauri IPC / GUI / 账号 / 手机 / Provider / SDK Host / 外发 / 真实渠道回执未做。
- V03 动态刷新与真实请求、V04 资源上限、V05 规模、V10 收尾、V12 大参数/16384 B、V13 检索、V14 备份全矩阵未跑。
- 已知缺口 G01–G12、G13（文档镜像）、G18、G19、G20（见 §8）。

<a id="x2-evidence"></a>
## 10. 证据索引

**X2 证据目录**：`.echo-semantic/local/architecture-work/X2/batch-01/`
- `input-sha256.txt`（149 行冻结表）、`manifest.json`、`key-files.json`、`static-checks.log`
- `build_inputs.py`、`check_inputs.py`、`assemble_x2_inputs.py`（只读脚本；只写本证据目录 + `validation/x2-inputs.json`）

**W05–W09 核对**（`.echo-semantic/local/architecture-work/coordination/`）
- `w05-check-01/results-summary.json`、`w06-check-01/results-summary.json`、`w07-check-01/results-summary.json`、`w08-check-01/results-summary.json`、`w09-check-01/results-summary.json`
- `w0*-check-01/selectors-new.txt`；`cases/*/results.json`；`w07-check-01/cases/w07-04d/results.json`

**关键交接**（相对 `.echo-semantic/local/architecture-work/`）
- 06d：`06d/batch-01/design.md`、`06d/batch-02/handoff.md`、`06d/batch-03/handoff.md`
- 06c：`06c/batch-02/handoff.md`、`06c/batch-03/handoff.md`、`06c/batch-04/handoff.md`
- 06b/06a：`06b/batch-02/handoff.md`、`06a/batch-01/handoff.md`
- 05b/05d/05e/05c/05a：`05b/batch-02/handoff.md`、`05d/batch-02/handoff.md`、`05e/batch-04/handoff.md`、`05c/batch-02/handoff.md`、`05a/batch-03/handoff.md`
- 07a/07b/07c/07d：`07a/batch-03/handoff.md`、`07b/batch-02/handoff.md`、`07b/batch-05/handoff.md`、`07c/batch-04/handoff.md`、`07d/batch-02/handoff.md`
- 08a/08b/08c/08d：`08a/batch-02/handoff.md`、`08b/batch-02/handoff.md`、`08b/batch-04/handoff.md`、`08c/batch-03/handoff.md`、`08d/batch-02/handoff.md`、`08d/batch-03/handoff.md`
- 04d：`04d/batch-04/handoff.md`；X1：`X1/batch-01/handoff.md`、`X1/batch-02/handoff.md`
- `validation/results.md`（04d 联合验证结果）、`validation/runbook.md`、`validation/matrix.md`

<a id="x2-caveats"></a>
## 11. 边界与不可宣称

- X2 是**只读联调/清单整理**：未改产品源码、未跑 cargo/构建/测试、未 git 操作、未访问用户数据库/真实账号/GUI/SDK；所有「已通过」均引用他人已保存的原始 exit/日志，X2 自己只做 SHA 复算与源码阅读。
- 本清单**不是** V 验收，也不代表接口字面全部满足：C01/C06/C07/C08/C09/C10 有具名缺口（§8），尤其是 C09 evidence TOCTOU（G01）与 C06 同事务（G02）。
- 未验证就是未验证：V01–V16 未跑、feature matrix/all-features/demo 未跑、真实环境未做、规模性能属 09b。失败与部分通过不因最终清单而消失。
- 若 09a 需要修复任何缺口，先重新冻结（新建 `R01-X2-2` 或等价）并更新 `x2-inputs.*`；不得在 `R01-X2-1` 下悄悄改输入。

<a id="x2-r01-x2-2"></a>
## 12. R01-X2-2 重冻附记与 09a 未通过记录（2026-12-19 21:03，Q@q-09a）

> **本节由 lead 授权写入（Q 范围），不删改 `R01-X2-1` 的 149 文件清单、SHA 与 §2–§11 结论。09a 结论：未通过/未签（interim）。**

### 12.1 漂移事实（20:18–20:59）

- **20:01–20:17**：Q 按 R01-X2-1 校验通过（149/149 SHA；4 仓 heads；`git status`==manifest；`verify.py` exit 0）。
- **20:18–20:23 漂移 A（09c 文档收口）**：13 个清单外 docs/website 文件（echo-agent-cli docs 9，含新 `docs/zh/adr/0082-architecture-boundaries.md`；echo-website 4）。20:26 `inputs-verify-post` exit 1：extra=13、missing=0，149 源文件 SHA 未变。
- **20:27–20:42 漂移 B（外部 G08/replay 等修复）**：R01-X2-1 149 中 5 个 SHA 变（`chat_event_log/{chat_event_store,journal,projection}.rs`、`tool_assembly.rs`、`web-frontend/src/types/api.ts`）；新增 24 文件（13 docs/website + 11 源码）。**20:42:17 重建 R01-X2-2 draft**：173 文件 = 144 不变 + 5 changed + 24 new；10,505,696 B；`r01-x2-2/input-sha256.txt` SHA-256 `a90ac852cae93aba745b00889afff19aeb012c52c7d852eb03addaa83c31c391`；`verify-refreeze.py` exit 0、`shasum -c` 173/173 OK；20:33 初建稿保留（`*.draft-2033.*`）。
- **20:43 中间失败**：`chat_event_log::` **exit 101；165 passed；37 failed；2 ignored**（32 项 `native source differs from its retained original digest`；4 项 hitl_current 断言缺 `journal_generation`；1 项 session 断言）。外部会话 20:40–20:42 仍在改该组，故为中间态。
- **20:43–20:59 漂移 C**：外部继续改 `chatEventSequencer.ts`、`tauri/commands/panels.rs`、`application_backup.rs`、`channel_runtime/lifecycle.rs`、`evolution/skill_lifecycle.rs`、`tool_assembly.rs`、`notifications/delivery.rs`、website/docs 等；`09a/remediation-02` 20:51 快照后 20:57 `build.exit=101`（E0422）。
- **21:03 cutoff**：相对 R01-X2-2 draft **14 文件再变、19 路径新增**（git status 192 路径），`cargo check` 仍在跑；**未冻结 R01-X2-3**。按 lead 约定，09a 记「未通过（外部漂移/失败）」，下一轮继续。

**V01 判定**：R01-X2-1 在 20:18 漂移后失效（首轮 20:01–20:17 的通过不追认）；R01-X2-2 draft 在 20:42 时点校验通过，但 20:43 起外部继续改、且 `chat_event_log` 失败 → **09a 未通过/未签**。

### 12.2 R01-X2-2 draft 清单位置与校验

| 项 | 值 |
|---|---|
| 替代 | supersedes `R01-X2-1`；待 `R01-X2-3` |
| 清单 | `.echo-semantic/local/architecture-work/coordination/w10-check-01/r01-x2-2/input-sha256.txt`（173 行） |
| 机器可读 | `…/w10-check-01/r01-x2-2/manifest.json`（含 `files`/`delta_from_r01_x2_1`/`categories`） |
| SHA-256（清单文本） | `a90ac852cae93aba745b00889afff19aeb012c52c7d852eb03addaa83c31c391` |
| 字节 / 分类 | 10,505,696 B；144 `x2_1_unchanged` + 5 `x2_1_changed` + 24 `new` |
| 校验 | `verify-refreeze.py` exit 0；`shasum -a 256 -c` exit 0（173/173 OK）；heads 未变；Cargo.toml/lock clean；20:42 mismatch=0 |
| 历史 | R01-X2-1 的 `X2/batch-01/input-sha256.txt` 未改、保留；draft-2033 保留 |

**5 changed**：`echo-agent-cli/echo-agent-app-core/src/chat_event_log/{chat_event_store,journal,projection}.rs`、`echo-agent-cli/echo-agent-app-core/src/tool_assembly.rs`、`echo-agent-cli/web-frontend/src/types/api.ts`。
**24 new**：13 docs/website + 11 源码（`chat_event_log/{event,native_anchor_refs,native_display,presentation_tests,tests}.rs`、`chat_preview.rs`、`src/tauri/commands/chat.rs`、`web-frontend/src/hooks/{chatEventSequencer.ts,chatEventSequencer.test.ts,useTauriChat.ts}`、`web-frontend/src/stores/conversationStore.ts`）。

### 12.3 09a 完成后落

- 详细结果、V 映射、缺口与下一轮清单：`validation/09a-acceptance.md`（§0、§1.3、§5）与 `validation/09a-acceptance.json`。
- 证据：`…/w10-check-01/`（49 checks 的 `results-summary.json`；`r01-x2-2/`；`x2-2-chat-event-log.log` / `.failures.txt` / `x2-2-failures.md`；`freeze-drift.md`；`cutoff-2103.log`）。
- 交接：`.echo-semantic/local/architecture-work/09a/batch-01/handoff.md`。
- **下一轮**：待外部 remediation 停止后，以当时完整树重冻 **R01-X2-3** → 校验 shasum/inputs/`verify.py`/board → 同一 target 编译并重跑 `chat_event_log::` 与受影响组 → 通过才更新 09a；失败记最终失败。
