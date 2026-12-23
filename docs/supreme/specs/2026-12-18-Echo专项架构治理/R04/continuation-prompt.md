# R04 新会话续接说明

## 2026-12-23 更新

原暂停已由后续执行请求解除。R04 的设计、实施、删除与本地复验已推进到[交付报告](delivery.md)所列的最终切点。需要确认合并状态时请查看[子仓主线提交和 CI](mainline.json)。再次核查请从 [progress.md](progress.md)、[最终验收](qualification-after.json)和[证据索引](evidence-summary.json)进入。不要对最终工作树重新执行旧交接中关于格式 11、迁移和删重的操作。

## 历史续接文本

下文保留原交接时的任务原文与现场，旧断点已由[续接记录](resumption.md)逐项处理。

---

**当前已停在交接点。** 用户最后要求停止实施和派发、等已有验证自然结束、保留修改和原始结果、生成交接文档后停止。未授权提交、推送、回退、合并、上线或操作真实数据。只有用户另行明确要求继续 R04 后才执行下文的实施和验证步骤。若只要求查看交接，保持只读。

## 新会话可直接使用的任务描述

在顶层仓库主目录续接 R04 薄宿主与通用执行内核重构。先读根目录 [AGENTS.md](../../../../../AGENTS.md)、[框架指南](../../../../../echo-agent/AGENTS.md)和[应用指南](../../../../../echo-agent-cli/AGENTS.md)。本目录 [plan.md](plan.md) 是用户原始计划，保留了所有工作包、并行范围、依赖、删除条件和验收要求。以 [progress.md](progress.md) 的现场记录为起点，先识别仍在主目录中的未提交修改，再沿现有代码接续。不要按原计划中的旧 SHA 切换、重置、整树复制或重新开始。

目标是让框架持有执行身份、租约、资源、命令、模型和工具的收尾、分页与回放原语。应用保留工作区和权限、Run、Goal、Todo、定时调度策略、通知、聊天、审核与备份。保持一个物理执行者、一套当前状态和一个事件事实来源。外部效果未知时保留 unknown，不自动重发。开发库可采用新格式，现有用户库不自动读取、转换、删除或覆盖。真实账号、GUI、IM 实发、部署等需按新会话的授权判断。

执行边界见 [owner-matrix.md](owner-matrix.md) 与 [compatibility-removal.md](compatibility-removal.md)。同一文件保持一名写入者。AppState、TaskRuntime store、ChatEventLog 的修改及后续验收按计划串行。交接时没有在途验证或未结束的分工。旧的任务脚本、代理分工和归档目录仅作为证据，不继承旧的外部操作授权。

## 先核对工作树

```sh
cd "$(git rev-parse --show-toplevel)"
ROOT="$(pwd -P)"
R04="$ROOT/docs/supreme/specs/2026-12-18-Echo专项架构治理/R04"
EVID="$ROOT/.worktrees/r04-local-20261221"
for repo in . echo-agent echo-agent-cli echo-agent-sdk echo-website
do
    git -C "$repo" rev-parse HEAD
    git -C "$repo" -c core.quotePath=false status --short --branch -uall
    git -C "$repo" diff --cached --stat
done
df -k "$ROOT"
```

- 顶层 main 为 `37c1cf3`，框架 `51889770`、应用 `8e52397f`、SDK `388fb08`、官网 `ae7f512` 均为 detached HEAD。完整提交见 [R04-inputs.json](R04-inputs.json)。框架、应用各有 23 和 29 个本轮工作树文件。未跟踪的源码、测试和规划文档都属于交接内容。只看 git diff 会漏掉新文件。
- [进度](progress.md)末尾逐项列出 52 个文件及 SHA-256。若出现交接后变化，先按文件区分当前用户或其他会话的修改。不要覆盖未知差异。原计划提到的 UI 修改已包含在实际 CLI 提交中，15 个文件已单独记录，包含归档删除后清理过时标记的修复。
- `$EVID/logs/` 为本机原始验证证据，包含 21 次验证、6 次原始失败及后续重跑。原目录被 Git 忽略，不能仅凭仓库检出重建。保留该目录、测试移交单（本地 `.worktrees/r04-local-20261221/test-handoff.md`）和所有输入副本。不要重放临时编辑脚本或把副本覆盖到主树。即使离开本机，进度文件也包含测试名称、命令范围、原始失败、结果和文件摘要。
- 最后一次组合检查为 `combined-02.log`。它只编译检查当时 44 个变更文件对应的组合，退出 0。之后才写入 5 个 CLI 集成目标及 3 个夹具。没有当前 52 文件整体运行、全量功能、性能、真实平台或远端 CI 通过的结论。

## 获准继续后的执行顺序

### 1. 先完成新库接线与 R04-08、09 复验

这是接续的第一项。先比对 [事务合同](transaction-contract.md)、[执行 DDL](execution.sql)、[产品草案](product.sql) 和 `echo-agent-cli/echo-agent-app-core/src` 下的实际注册。**不要直接执行 product.sql 替代生产构造器。** 当前格式常量仍为 11，目标为新的开发格式 12。联合 check 无法发现 SQL 在运行时找不到表或列的问题。

| 真实入口 | 需要完成的核查和修改 |
|---|---|
| `state/transcript/mod.rs`、`state/sqlite.rs`、`state/business_schema.rs` | 同步格式、创建、重开、只读发现、旧版本拒绝、快照校验和前缀约束。校验新库实际表、索引和外键，拒绝缺损或混合格式，合成旧库拒绝前后字节保持一致 |
| `tasks/task_runtime/business_tables/{mod,store,shadow}.rs` | 迁移产品 Run、Goal、Todo、记录及操作回执。保留作用域、修订 CAS、原结果、删除墓碑、列表分页、恢复和写入成本约束。新用例已查询 echo_product_task_operation_receipt，旧生产路径仍写 echo_agent_task_operation_receipt |
| `tool_execution.rs`、`state/content_inventory.rs`、`tasks/task_runtime/restore_validation.rs`、`application_backup.rs` | 工具头实际为 echo_product_tool_execution，invocation_key 去重，detail_ref 指向执行身份。与草案和旧引用逐项对齐。框架已有 echo_exec_output_chunk，需覆盖引用关系、原始字节、artifact、损坏拒绝、删除和还原后再次备份 |
| `scheduler/`、`agent_router/`、`chat_event_log/`、`tasks/task_runtime/weixin_delivery.rs` | 框架已有原子调度和投递实现，定义与 occurrence、发送与回执共用原 owner。明确产品表绑定与独立框架后端边界。核对所有独立初始化入口、触发接纳、通知义务、原尝试和未知效果，不能只改应用 DDL |
| 框架 `echo-core/src/execution.rs`、`execution/lifecycle.rs`、`echo-state/src/sqlite/{execution,tool_execution}.rs`、`src/agent/react/run/phases/think.rs` | 分清模型容量准入、实际请求、EOF、提前丢弃、取消、失败和重试。核对同进程重开、旧代次失主、Subagent 暂停与结算、命令投影丢失、工具未知效果是否正确传到用户可见状态 |
| `tests/support/architecture_fixtures.rs`、`tests/sqlite_business_{acceptance,performance}.rs` 和跨模块测试 | 同步原始 SQL 证据和损坏夹具，保留原规模、超时、同源校验及完整断言。不要把测试副本中使用的额外建表补丁重复加到正式路径 |

R04-09 的 47 个同名迁移候选、5 个新增场景和原模块清理点见 [进度](progress.md) 和 测试移交单（本地 `.worktrees/r04-local-20261221/test-handoff.md`）。先验证新目标可编译、实际非零命中且对原失败场景覆盖等价，再移除重复用例。原模块私有断言和真实故障注入仍需保留。

### 2. 串行完成 R04-10、11、12

1. 从 [边界报告](boundaries.md) 的事件章节追到 `chat_event_log/{journal,event,chat_event_store,projection,session}.rs`。下沉流身份、序列分配、代次比较、游标重置、回放窗口、晚到与跨流拒绝。在同一个读快照验证保留起点、实际返回起点和冻结上界。补 `tests/event_replay_contracts.rs` 和 `tests/support/wire_fixture.rs`。
2. 用 [调用清单](callers.json) 和 [边界报告](boundaries.md) 定位 AppState 领域方法，包含其他文件中的 impl。把行为迁给实际服务，切换桌面、渠道、运行时和测试全部使用方，检查启动失败回滚与关闭顺序。避免新增纯转发层。补 `tests/app_state_composition.rs`、`tests/architecture_boundaries.rs`。
3. 核对 `file_store.rs`、`current_records.rs`、旧别名、调度构造器、工具适配和公开调用。旧 file_store 仍做真实 SQL 查询，不能直接删除。计划第九节要求删除前满足八项条件，其中包含全量功能和性能。先完成替代与候选验证，满足门槛后才删除旧接口，对最终版本重验。保留框架独立 File、InMemory、SQLite、可选 DAG 和 SDK 独立版本策略。

### 3. 本地验证与交付

以下是后续命令参考，交接阶段未执行这些重跑。先确认目录归属、在途批次、磁盘和新会话权限。Rust 每批最多 5 jobs，同机最多五批定向验证，完整矩阵与性能串行。使用主目录下独立 target，关闭 dev/test 调试信息。可用空间不足 5 GiB 暂停新构建。使用独立 HOME、EKO_DATA_DIR、临时目录与 TS_RS_EXPORT_DIR，保持工具链路径可达，不读取用户数据。仅在命令自然结束并保留原始输出、退出码、源码摘要和必要制品后解除对应输入冻结。

原验证包装脚本（本地 `.worktrees/r04-local-20261221/run`）与清理脚本（本地 `.worktrees/r04-local-20261221/clean`）可供核对隔离方法。下次另建批次及证据目录，避免向原日志目录追加或覆盖。原脚本中的日志路径相对脚本所在目录，原 `snapshot.py` 仅适用于当时的冻结基线。大规模验收需要真实 Git 输入，检查脚本如何列举未跟踪文件，不能将旧归档、不同特性或改动后的输入混用。

在已完成上述隔离的应用仓中，先分别记录这些定向命令的自然结果。

```sh
cargo check -p echo-agent-app-core --locked --features channels,test-utils --tests
cargo test --locked -p echo-agent-app-core --features channels,test-utils --test command_cell_contracts --test resource_admission --test tool_execution_contracts --test task_runtime_contracts --test recovery_contracts -- --test-threads=1
cargo test --locked -p echo-agent-app-core --features channels,test-utils --test architecture_contracts --test architecture_queries -- --test-threads=1
cargo test --locked -p echo-agent-app-core --features channels,test-utils --lib -- tasks::task_runtime::command_cells:: tasks::task_runtime::ordinary_command_cell_tests:: tasks::task_runtime::project_environment_tests:: tool_execution:: tool_execution_projection:: --test-threads=1
```

在独立隔离的框架仓中复跑执行合同和命令观察用例。

```sh
cargo test --locked -p echo_state --features sqlite --test execution_store_contract --test tool_execution_contract -- --test-threads=1
cargo test --locked -p echo_orchestration --features sqlite --test command_cell_contracts -- --test-threads=1
cargo test --locked -p echo_orchestration --features sqlite --lib -- tasks::command_cell:: --test-threads=1
cargo clippy --locked -p echo_orchestration --features sqlite --all-targets -- -D warnings
```

- R04-13 按两仓指南执行完整适用矩阵、GUI 编译与测试、真实 Rust 回放及受影响前端检查。框架入口为 `scripts/verify.sh`，跨 crate API 需分别核对最小特性。应用另跑 `sqlite_business_acceptance` 中的 `fresh_root_production_assembly`，用此前不存在的 ECHO_SQLITE_ACCEPTANCE_ROOT 与对应隔离用户根，明确选择 `--exact --ignored --nocapture --test-threads=1`。验证生成的 acceptance-report.json 和还原包。保留原始退出和未知结果。
- R04-14 在相同源码与配置下配置新的 ECHO_SQLITE_PERFORMANCE_ROOT，将同源 acceptance-report.json 传给 ECHO_SQLITE_PUBLIC_DRIVER_METRICS_REPORT，运行 `sqlite_business_performance` 的 `representative_business_history_matrix`。另核对 `five_thousand_native_events_survive_completed_cold_restarts_once`、`real_http_backlog_keeps_5000_events_and_next_execution_alive`、长 Run、长命令、工具大输出、多工作区、冷启、最大 RSS 和事务写放大。原阶段[运行说明](../validation/runbook.md)仅供查入口，旧报告不计入 R04。保全后检查读取者，按指南仅清理已确认归属的自有批次。
- R04-15 同步 ADR、中文文档、示例、适用的官网内容和验证。生成最终交付报告、实际 DDL、测试索引、删除和保留清单、可解压的源码与规划备份。包含新增未跟踪源码，避免打入用户数据、凭据、缓存或 target。解压后比对文件清单和摘要，分别说明本地、真实环境和远端验证到哪一步。未经新授权不提交、不推送、不合并、不发布。
