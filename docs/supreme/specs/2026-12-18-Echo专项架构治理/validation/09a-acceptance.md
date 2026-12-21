# 09a 固定版本统一功能验收（Q）

此页是首轮原始材料。复跑和补充结论见 [最终记录](delivery.md)。

> 后继记录于 2026-12-19。本文保存 R01-X2-1 的历史结果。主实例继续修复已发现缺口，输入已另冻结于 `09a/remediation-01/inputs.json`，09a 尚未完成。下文「实测已完成」仅指本文列出的首轮命令，不能代表整个专项或后继源码通过。

**执行** 2026-12-19 · **实例** Q@q-09a（W11）· **输入** R01-X2-1 → R01-X2-2 draft（173）· **状态** **INTERIM：09a 未通过/未签**（外部并发漂移 + `chat_event_log` 165/37/2 失败；R01-X2-3 未冻结）

[验收矩阵](matrix.md) · [验证操作说明](runbook.md) · [X2 输入冻结](x2-inputs.md) · [结果记录](results.md)

- 证据根：`.echo-semantic/local/architecture-work/coordination/w10-check-01/`（`results-summary.json` 为机器可读汇总；同名 `*.log` / `*.exit` / `*.seconds` 为原出口）
- 交接：`.echo-semantic/local/architecture-work/09a/batch-01/handoff.md`
- 机器可读映射：[`09a-acceptance.json`](09a-acceptance.json)

> **读法**：`通过` 只用于本轮同源实测覆盖了该 V 整行要求的子项；`部分` = 已跑子项 + 明列缺口；`未验` = 没有可签证据。本轮 **0 个 V 整行通过**（V14 子项覆盖最高，仍限 global 单作用域）；V15 属 09b。
> **20:18 冻结漂移**：20:01–20:17 的冻结核验 exit 0；20:18–20:23 并行的文档收口改了 **13 个清单外 docs/website 文件**（149 个源码文件 SHA 仍一致、锁未动）。按 X2 §9.1「清单外任何产品文件改动 → V01 fail，停止并重定 input」，**R01-X2-1 文档侧已不成立**；详见 §1.3 与 `w10-check-01/freeze-drift.md`。重冻前，本文件的功能结论只对 20:17 前的 R01-X2-1 源码冻结成立。
> **21:03 收尾（lead 指示）**：外部 Codex 会话 20:24–20:59 持续改源码、21:02 仍在编译，未稳定。**09a 未通过/未签**，原因 = 外部并发漂移 + R01-X2-2 draft 下 `chat_event_log::` 165 passed / 37 failed / 2 ignored（exit 101）。待外部 remediation 停止后重冻 **R01-X2-3** → 重跑 `chat_event_log::` + 受影响组 → 再判（§5）。

<a id="a0-interim"></a>
## 0. INTERIM 存档：R01-X2-2 draft 与 20:43 失败（2026-12-19 21:03 收尾；09a 未通过/未签；待 R01-X2-3）

> **本节是 interim 存档，不是 09a 通过结论。** 20:40–20:42 另一个外部 Codex 会话仍在改 `chat_event_log/*.rs`；随后 20:43–20:59 又改 `chatEventSequencer.ts`、`tauri/commands/panels.rs`、`application_backup.rs`、`channel_runtime/lifecycle.rs`、`evolution/skill_lifecycle.rs`、`tool_assembly.rs`、`notifications/delivery.rs` 等。按 lead 约定等了 20 分钟仍未稳定（21:03 时相对 R01-X2-2 已有 14 文件再变、新增 19 路径，`cargo check` 仍在跑）→ **未冻结 R01-X2-3，09a 记「未通过（外部漂移/失败）」**。**下文 §1–§5 的 R01-X2-1 结果为 20:17 前首轮，不追认为终版。**

- **20:18–20:23 漂移 A（09c docs closeout）**：13 个清单外 docs/website 文件（echo-agent-cli docs 9，含新增 `docs/zh/adr/0082-architecture-boundaries.md`；echo-website 4）。
- **20:27–20:42 漂移 B（G08/replay 等外部修复）**：`R01-X2-1` 149 中 5 个文件 SHA 变（`chat_event_log/{chat_event_store,journal,projection}.rs`、`tool_assembly.rs`、`web-frontend/src/types/api.ts`）；新增 24 文件（13 docs/website + 11 源码：`chat_event_log/{event,native_anchor_refs,native_display,presentation_tests,tests}.rs`、`chat_preview.rs`、`tauri/commands/chat.rs`、`chatEventSequencer.ts`、`chatEventSequencer.test.ts`、`useTauriChat.ts`、`conversationStore.ts`）。
- **20:42:17 重建 R01-X2-2（draft）**：173 文件 = 144 不变 + 5 changed + 24 new；10,505,696 B；`r01-x2-2/input-sha256.txt` SHA-256 `a90ac852cae93aba745b00889afff19aeb012c52c7d852eb03addaa83c31c391`。`verify-refreeze.py` exit 0；`shasum -c` 173/173 OK；git status == manifest；heads 一致；锁 clean。20:33 初建稿（`*.draft-2033.*`）保留。
- **20:43 独立实测失败（中间态）**：`cargo test --locked --offline -p echo-agent-app-core --no-default-features --features channels,test-utils --lib -- chat_event_log:: --test-threads=1` → **exit 101；165 passed；37 failed；2 ignored**（`w10-check-01/x2-2-chat-event-log.log`、`.failures.txt`、`x2-2-failures.md`）。32 项 `native source differs from its retained original digest`，4 项 `hitl_current` 断言缺 `journal_generation`，1 项 session 断言。并发会话自己的 `09a/remediation-01/chat_event_log__.log` 同样 exit 101 / 165 / 37 / 2。**因该时刻外部仍在写，只作 interim 失败记录，不签最终结论。**
- R01-X2-2 编译门：`cargo test … --features channels,test-utils --lib --no-run` exit 0（9m13s，`09a/remediation-01/build.log`）；`tool_assembly::tests::` 11 passed（含 2 新）、前端 chat 2 文件 138 passed、tsc exit 0（并发日志）。
- **21:03 cutoff**：`09a/remediation-02/` 20:51 起有新快照，其 `build.exit=101`（E0422）；`site-verify` 非 0；相对 R01-X2-2 draft 14 文件再变、19 路径新增（git status 192 路径），`cargo check` 仍在跑（`cutoff-2103.log`）。**R01-X2-3 未创建。**

<a id="a1"></a>
## 1. 输入冻结、环境与漂移（V01）

<a id="a1-1"></a>
### 1.1 R01-X2-1 校验（20:01–20:17，通过）

| 校验 | 命令 | exit | 结果 | 证据 |
|---|---|---:|---|---|
| 冻结 SHA 表 | `shasum -a 256 -c .echo-semantic/local/architecture-work/X2/batch-01/input-sha256.txt` | 0 | 149 行；149 OK / 0 mismatch；表 SHA-256 `2cdc8335…919c7` | `input-sha256.log` |
| 独立输入核对 | `python3 -B …/w10-check-01/verify-inputs.py` | 0 | 4 仓 head 一致；manifest 149 == git status 149（extra=0, missing=0）；`Cargo.toml`/`Cargo.lock` clean | `inputs-verify.log` |
| 规划离线检查 | `python3 -B validation/verify.py` | 0 | 1262 内部链接；格式 11 普通表 39 / 字段 303 / 外键组 52；43 卡 | `verify.log` |
| 带源码根检查 | `python3 -B validation/verify.py --root $ROOT` | 1 | **预期**：94 个 source.json 源文件与 R01 基线不同；94/94 都在 149 manifest 内（换源范围可追溯） | `verify-root.log` |
| 协调清单检查 | `python3 -B validation/verify.py --board parallel/active.json` | 1 | **协调记录瑕疵**：09a.writePaths 含 `validation/x2-inputs.md`，不在 Q0/Q1 许可组（见 §1.4） | `verify-board.log` |

- 4 仓 HEAD：`47ecbb11`（顶层）/ `dade7edf`（echo-agent）/ `0315259d`（echo-agent-cli）/ `04a63b63`（echo-website）。
- manifest 149 文件、9,201,518 字节；`git status --porcelain -uall -z` 的 149 条与 manifest 集合完全相等；无清单外改动（20:17 时）。
- `echo-agent-sdk` gitlink `79fde442` vs 本地 `aa968a16` 是 R01 前既有差异，未触碰（顶层 ` M echo-agent-sdk`）。
- 实际锁：`Cargo.lock` SHA-256 — echo-agent `9ada36d1…7827`、echo-agent-cli `9eb6d30b…0d9a`；`Cargo.toml` `d4049102…e63d`、`37861945…c14f1`。**全部 cargo 命令带 `--locked`**，未改锁；`CARGO_NET_OFFLINE=true`。
- 工具链：cargo/rustc `1.99.1`；`CARGO_TARGET_DIR=…/04a/batch-08/target`（W05–W09 共享 warm target）；`CARGO_BUILD_JOBS=5`、`CARGO_PROFILE_DEV_DEBUG=0`、`CARGO_PROFILE_TEST_DEBUG=0`；隔离 `HOME/TMP/EKO_DATA_DIR/TS_RS_EXPORT_DIR` 在 `coordination/w10-check-01/` 下；全程串行（运行前 `ps` 无 cargo/rustc）。
- 资源：磁盘可用 46,076,084 KiB（20:01）→ 38,790,196 KiB（20:25）；共享 target 30G→38G。**未清理共享 target**（属 W05–W09 共用，非本批自有）；无其他读者/构建者。

<a id="a1-2"></a>
### 1.2 同源实测命令（49 个留证检查）

`results-summary.json` 记录了 49 个检查（含输入/规划 5、固定功能/编译 15、终态同源组回归 18、feature matrix 11）：**47 个 exit 0**，2 个非零（`verify-root` 预期偏差、`verify-board` 协调清单瑕疵）。另有 20:26 的漂移后复验 `inputs-verify-post` exit 1（§1.3）与 1 次 harness 调用错误（§1.5）。

<a id="a1-3"></a>
### 1.3 20:18–21:03 冻结漂移与重冻（V01：**未通过**，外部漂移/失败）

- **20:01–20:17（R01-X2-1 前缀）**：`inputs-verify` exit 0；149/149 SHA OK；149 status == manifest。
- **漂移 A（20:18–20:23，09c 文档收口）**：13 个清单外 docs/website 文件（echo-agent-cli docs 9，含新增 `docs/zh/adr/0082-architecture-boundaries.md`；echo-website 4）。20:26 复验 `inputs-verify-post` exit 1：extra=13, missing=0，149 源文件 SHA 仍一致。
- **漂移 B（20:27–20:42，外部 G08/replay 等修复）**：149 内 5 个 SHA 变（`chat_event_log/{chat_event_store,journal,projection}.rs`、`tool_assembly.rs`、`web-frontend/src/types/api.ts`）；新增 24 文件（13 docs/website + 11 源码）。**20:42:17 R01-X2-2 draft**：173 文件 = 144 不变 + 5 changed + 24 new，10,505,696 B，`r01-x2-2/input-sha256.txt` SHA-256 `a90ac852…c391`；`verify-refreeze.py` exit 0、`shasum -c` 173/173 OK；20:33 初建稿（`*.draft-2033.*`）保留。
- **20:43 interim 失败**：`chat_event_log::` → **exit 101；165 passed；37 failed；2 ignored**（详见 §0 与 `w10-check-01/x2-2-failures.md`）。20:40–20:42 外部会话仍在改 `chat_event_log`，故此结果不是终版。
- **漂移 C（20:43–20:59，外部修复继续）**：`chatEventSequencer.ts`(20:43:37)、`tauri/commands/panels.rs`(20:44:13)、`application_backup.rs`(20:45:37)、`channel_runtime/lifecycle.rs`(20:46:08)、`evolution/skill_lifecycle.rs`(20:48:19)、`tool_assembly.rs`(20:49:56)、`sync-docs.test.ts`(20:54:48)、`llms-full.txt`(20:55:37)、website `README.md`(20:57:57)、`notifications/delivery.rs`(20:59:16) 等继续被改；`09a/remediation-02/` 20:51 起有新输入快照，20:57 其 `build.exit=101`（E0422），`site-verify` 也非 0。
- **21:03 cutoff**：相对 R01-X2-2 draft **14 文件已再变、新增 19 路径**（git status 192 路径）；`cargo check --locked --offline -p echo-agent-app-core` 仍在跑。**未冻结 R01-X2-3**（按 lead 约定：20 分钟仍不稳 → 09a 记「未通过（外部漂移/失败）」，下一轮继续）。
- 判定：**09a 未通过**（V01 冻结前提在外部漂移下始终未稳定；R01-X2-2 draft 的 `chat_event_log` 37 失败为中间态失败）。保留所有原 exit 与日志，未改源码、未回退外部改动。明细见 `w10-check-01/freeze-drift.md`、`cutoff-2103.log`。

<a id="a1-4"></a>
### 1.4 协调清单瑕疵（lead 已修）

原 `python3 -B validation/verify.py --board parallel/active.json` → exit 1，`路径越界或读写冲突 docs/…/validation/x2-inputs.md`（09a writePaths 含 x2-inputs.md，不在 Q0/Q1 许可组）。**lead 已把 09a.writePaths 改为只留 `validation/results.md`**；重跑 `verify-board.postfix` 已不再报路径越界（当时只差本报的 `09a-acceptance.json` 链接，现已补；终态复跑见 §5）。

<a id="a1-5"></a>
### 1.5 保留的异常（未修改、未覆盖）

| 项 | exit | 说明 |
|---|---:|---|
| `fw-orch-all-list.harness-error` | 127 | 首次调用的外层 shell 未 source env，`$CARGO` 为空；当次立即改名保留，随后重跑 `fw-orch-all-list` exit 0（127 listed）。 |
| `verify-root` | 1 | 预期：R01 源文件相对 source.json 基线 94 处变化，94/94 在 manifest；runbook 要求「明确列出偏差」，不是产品失败。 |
| `verify-board` | 1 | §1.4 协调清单 `writePaths` 越界。 |
| `inputs-verify-post` | 1 | §1.3 冻结后文档漂移。 |
| `ignored`（未计入通过） | — | `tool_exposure::tests::performance_baseline::performance_baseline_tool_catalog`；`chat_event_log::tests::native_history_io_failed_load_is_not_counted_as_success`、`native_history_same_head_io_attempts_and_successes_diagnostic`；`application_backup::tests::restore_child_probe`（父测试的子进程探针，由父进程以环境变量启动）。 |

<a id="a2"></a>
## 2. 本轮实测结果

<a id="a2-1"></a>
### 2.1 runbook 固定功能与编译门

| 检查 | 命令（摘要） | exit | 结果（原 `test result`） |
|---|---|---:|---|
| `fw-orch-all-list` | echo-agent: `cargo test --locked -p echo_orchestration --all-features --lib -- scheduler --list` | 0 | 127 tests listed |
| `fw-orch-all-scheduler` | echo-agent: 同上去掉 `--list`，`--test-threads=1` | 0 | **127 passed; 0 failed; 0 ignored**（482 filtered） |
| `fw-orch-default-scheduler` | echo-agent: `-p echo_orchestration --lib -- scheduler` | 0 | 95 passed; 0 failed; 0 ignored |
| `fw-orch-sqlite-scheduler` | echo-agent: `-p echo_orchestration --features sqlite --lib -- scheduler` | 0 | 127 passed; 0 failed; 0 ignored |
| `app-contracts-groups` | echo-agent-cli: `cargo test --locked -p echo-agent-app-core --features channels,test-utils --lib -- scheduler:: weixin_cron:: weixin_delivery:: tool_exposure:: stream_storage --test-threads=1` | 0 | **101 passed; 0 failed; 1 ignored**（2543 filtered） |
| `app-r4-modularization` | `cargo test … --test r4_app_core_modularization -- --test-threads=1` | 0 | 3 passed; 0 failed |
| `tauri-gui-check` | `cargo check --locked --no-default-features --features gui --bin echo-agent-tauri` | 0 | Finished dev profile（0.88s warm） |
| `docs-parity` | `node scripts/check-docs-parity.mjs` | 0 | 99 zh pages / 70 reviewed en / 1 engineering（**20:07:53，漂移前**） |
| `sqlite-acceptance-fresh-root` | `env ECHO_SQLITE_ACCEPTANCE_ROOT=…/fresh EKO_DATA_DIR=…/fresh/user cargo test … --test sqlite_business_acceptance -- fresh_root_production_assembly --exact --ignored --nocapture --test-threads=1` | 0 | **1 passed; 0 failed**（1 filtered；显式 `--ignored` 驱动；test 5.93s；`--nocapture` 输出 69K） |
| `native-events-5000` | `cargo test … --lib -- five_thousand_native_events_survive_completed_cold_restarts_once --nocapture --test-threads=1` | 0 | **1 passed; 0 failed**（2644 filtered；1.98s） |
| `fw-consumer-scheduler-sqlite-facade` | echo-agent: `cargo test --locked -p echo_agent --no-default-features --features sqlite --test scheduler_sqlite_facade -- --test-threads=1` | 0 | 3 passed |
| `fw-scheduler-contract` | echo-agent: `-p echo_agent --no-default-features --test scheduler_contract` | 0 | 3 passed |
| `fw-channel-receipt-contract` | echo-agent: `-p echo_agent --no-default-features --features channels --test channel_receipt_contract` | 0 | 2 passed |
| `state-delivery-store-contract` | echo-agent: `-p echo_state --features sqlite --test delivery_store_contract` | 0 | 5 passed |
| `fw-integration-channels-lib` | echo-agent: `-p echo_integration --no-default-features --features channels --lib` | 0 | 525 passed; 0 failed |
| `echo-state-sqlite-lib` | echo-agent: `-p echo_state --features sqlite --lib -- --test-threads=1` | 0 | **592 passed; 0 failed; 0 ignored** |

`sqlite-acceptance-fresh-root` 关键输出（`sqlite-acceptance-fresh-root.log`）：`elapsed_ms 5307.8`；新根 `w10-check-01/fresh`（此前不存在）；`source_snapshot_sha256` 前后一致；`source_database_original_path_unavailable:true`；独立进程恢复 `pid 15291`；`rebackup` → 二次恢复 `restore-r2-read` exit 0 → `second_restore_receipt`；`lifecycle.clean:true`；`old_effects_replayed:false`；`external_dependencies` 真实出现（attachment_reference_scope / channel_credentials / workspace_execution_environment 等）。

<a id="a2-2"></a>
### 2.2 终态同源组回归（W07/W08 组在当前 R01-X2-1 源码上重跑）

全部 `cargo test --locked -p echo-agent-app-core --features channels,test-utils --lib -- <filter> --test-threads=1`，**exit 全 0**：

| 检查（filter） | 结果 | 检查（filter） | 结果 |
|---|---|---|---|
| `chat_event_log::` | 202 passed; 2 ignored | `chat_driver::tests::` | 57 passed |
| `state::transcript::` | 9 passed | `tasks::service::` | 4 passed |
| `tool_execution::` | 43 passed | `run_driver::` | 6 passed |
| `application_backup::tests::` | 27 passed; 1 ignored | `tasks::task_runtime::task_tools::execution_scope_tests::` | 12 passed |
| `state::sqlite::tests::` | 7 passed | `tasks::task_runtime::business_tables::` | 42 passed |
| `tasks::task_runtime::restore_validation::tests::` | 4 passed | `tasks::task_runtime::agent_invocation_store::` | 21 passed |
| `tasks::task_runtime::executor::` | 25 passed | `evolution::` | 103 passed |
| `chat_resources::tests::` | 20 passed | `extension_control::` | 34 passed |
| | | `state::content_inventory::tests::` | 16 passed |

（`application_backup::tests::restore_child_probe` 是被父测试以子进程驱动的 ignored 探针，不是漏跑。）

<a id="a2-3"></a>
### 2.3 feature matrix（有限 11 项，compile check）

均 exit 0（`--locked`、离线）；未跑 `--all-features` 全 workspace，也不代表全组合矩阵。

| 检查 | 结果 | 检查 | 结果 |
|---|---|---|---|
| app-core `--no-default-features` | exit 0 | echo_agent `--features sqlite` | exit 0 |
| app-core `--no-default-features --features channels` | exit 0 | echo_agent `--features channels` | exit 0 |
| echo_agent `--lib --no-default-features` | exit 0 | echo_orchestration default | exit 0 |
| echo_orchestration `--features sqlite` | exit 0 | echo_integration default | exit 0 |
| echo_integration `--features channels` | exit 0 | echo_state default | exit 0 |
| echo_state `--features sqlite` | exit 0 | | |

<a id="a2-4"></a>
### 2.4 复用的 W05–W09 定向证据（仅参考，不替代 V 验收）

来源：`coordination/w05-check-01/results-summary.json` … `w09-check-01/results-summary.json`（原始 cases/log 在各自目录）。W05 26 / W06 29 / W07 15+04d 13 / W08 23 / W09 3 共 109 个按名新选择器；组回归与前端/Tauri 定向见各 summary。**W05/W06 早于 06d 切点，未统一重跑**；W07/W08 的 18 个组本轮已重跑（§2.2）。W05–W09 的失败与修正（如 04d 9/13→12/13→13/13、W06 28/29→29/29）保留在原目录。

<a id="a2-5"></a>
### 2.5 收尾复跑（21:04–21:06，文档改动后）

| 检查 | 命令 | exit | 结果 |
|---|---|---:|---|
| `verify-final` | `python3 -B validation/verify.py` | 0 | 1274 内部链接（含新 09a 文件） |
| `verify-board-final` | `python3 -B validation/verify.py --board parallel/active.json` | 0 | lead 修正 active.json 后；可选任务「无」 |
| `verify-root-final` | `python3 -B validation/verify.py --root $ROOT` | 1 | 预期：source.json 基线漂移（含 docs/source 变化） |
| `docs-parity-r2` | `node scripts/check-docs-parity.mjs` | 0 | 100 zh / 70 reviewed en / 1 engineering |
| `website-verify-r2` | echo-website: `npm run verify` | 1 | format/lint/shell/site:check（discovery 380 routes）/docs:check/vitest **65 passed**/build 通过；**test:e2e 16 failed：隔离 HOME 缺 Playwright browser**（环境限制，非断言失败） |

外部 `09a/remediation-03/` 21:02–21:05 仍活动（`check.exit` 0 @21:05）；21:05:58 latest mtime 仍 20:59:16、cargo 0。**未再冻结 R01-X2-3。**

<a id="a3"></a>
## 3. V01–V16 场景映射

**状态口径**：`通过` = 本轮同源实测覆盖了该 V 整行要求；`部分` = 已跑子项 + 明列缺口；`未验` = 无证据。**本轮 0 个整行通过：V01–V14、V16 记部分（V14 子项覆盖最高），V15 未验（09b）。**

<a id="a3-summary"></a>
### 3.1 速览

| V | 场景 | 状态 | 本轮主要证据（exit） |
|---|---|---|---|
| V01 | 源码和唯一写入 | 部分 | `input-sha256`(0), `inputs-verify`(0), `verify`(0), `verify-root`(1 预期), `verify-board`(1 协调), feat 11×(0), `inputs-verify-post`(1 漂移) |
| V02 | 格式与身份约束 | 部分 | `reg-application-backup`(0, 27p/1i), `reg-state-sqlite`(0, 7), `reg-restore-validation`(0, 4), `echo-state-sqlite-lib`(0, 592), fresh-root(0) |
| V03 | 装配和作用域 | 部分 | `app-r4-modularization`(0, 3), `app-contracts-groups`(0, 101p/1i), fresh-root(0), `tauri-gui-check`(0) |
| V04 | 资源与上限 | 部分 | `reg-execution-scope`(0, 12), `reg-chat-driver`(0, 57), fresh-root(0) |
| V05 | Run 查询和调用 | 部分 | `reg-business-tables`(0, 42), `reg-run-driver`(0, 6), `reg-tasks-service`(0, 4), `reg-agent-invocation-store`(0, 21), `reg-executor`(0, 25) |
| V06 | 调度语义 | 部分 | orch scheduler all-features 127 / default 95 / sqlite 127 (0), scheduler 组 59（0, 属 101），`scheduler_sqlite_facade` 3 / `scheduler_contract` 3 (0) |
| V07 | 绑定与崩溃 | 部分 | weixin_delivery 21 / weixin_cron 6 / binding 4 / runner 20 / service 7 / notifications 1（0，属 101），fresh-root(0), `reg-executor`(0, 25) |
| V08 | 平台与回执 | 部分 | `fw-integration-channels-lib`(0, 525), `fw-channel-receipt-contract`(0, 2), `state-delivery-store-contract`(0, 5), weixin_delivery 21 / weixin_cron 6 (0) |
| V09 | 双入口和界面 | 部分 | `tauri-gui-check`(0), `app-r4-modularization`(0, 3), `docs-parity`(0)；前端/wire 复用 W07/W08 定向 |
| V10 | 物理收尾 | 部分 | `reg-chat-driver`(0, 57), stream_storage 7, `reg-executor`(0, 25), `reg-chat-event-log`(0, 202p/2i), `reg-tool-execution`(0, 43), fresh-root(0) |
| V11 | 审核与模式 | 部分 | `reg-evolution`(0, 103), `reg-extension-control`(0, 34)；W08 07d 前端定向 |
| V12 | 消息与输出 | 部分 | `native-events-5000`(0, 1), `reg-chat-event-log`(0, 202p/2i), `reg-tool-execution`(0, 43), `reg-state-transcript`(0, 9), `reg-chat-resources`(0, 20), fresh-root(0) |
| V13 | 检索和可达性 | 部分 | `echo-state-sqlite-lib`(0, 592), `reg-content-inventory`(0, 16), `native-events-5000`(0, 1), fresh-root(0) |
| V14 | 备份与恢复 | 部分（子项通过） | `sqlite-acceptance-fresh-root`(0, 1), `reg-application-backup`(0, 27p/1i), `echo-state-sqlite-lib`(0, 592) |
| V15 | 固定规模性能 | 未验（09b） | 未跑 |
| V16 | 交付边界 | 部分 | `docs-parity`(0，漂移前), `tauri-gui-check`(0), feat 11×(0), `verify`(0)；W05–W09 定向 |

<a id="a3-detail"></a>
### 3.2 逐项：命令、exit、断言来源、缺口

**V01 源码和唯一写入 · 部分**
- 命令 / exit：`shasum -a 256 -c …/input-sha256.txt` → **0**（149/149 OK）；`python3 -B …/verify-inputs.py` → **0**（20:17）；`verify.py` → **0**；`verify.py --root $ROOT` → **1**（94 漂移，94/94 ∈ manifest）；`inputs-verify-post` → **1**（extra=13 文档漂移）；11 个 feat-* → **0**。
- 断言来源：`inputs-verify.log`、`verify*.log`、`feat-*.log`、`freeze-drift.md`；`Cargo.lock`/`Cargo.toml` SHA 与 clean 状态在 `inputs-verify.log`。
- 缺口：**20:18 后清单外文档漂移使冻结前提失效（待重冻）**；「故意交叠/同组双派/在读修改拒绝」未做故障注入；`verify-board` exit 1；未跑全 workspace `--all-features`；无远端 CI。

**V02 格式与身份约束 · 部分**
- 命令 / exit：`reg-application-backup` → **0**（27 passed / 1 ignored）；`reg-state-sqlite` → **0**（7）；`reg-restore-validation` → **0**（4）；`echo-state-sqlite-lib` → **0**（592）；`sqlite-acceptance-fresh-root` → **0**（1）。
- 断言来源：`application_backup::tests::manifest_version_format_and_identity_matrix_rejects_without_writing`、`old_database_format_is_rejected_without_changing_the_source_package`、`installed_capture_requires_the_original_database_identity_and_safe_manifest_shape`、`backup_memory_v2_restores_current_files_and_rejects_damage`（均在 27 项内）；`tasks::task_runtime::restore_validation::tests::` 4；`state::sqlite::tests::` 7。
- 缺口：未做「当前格式 × 候选新根 × 旧格式 × 不完整组件 × 未知版本 × 错库 × 错代次」统一交叉矩阵；04a 的 V02 子集（W05）未在新切点重跑；拒绝前后字节对照只在现有定向断言内。

**V03 装配和作用域 · 部分**
- 命令 / exit：`app-r4-modularization` → **0**（3）；`app-contracts-groups` → **0**（101 passed / 1 ignored，其中 tool_exposure 7、scheduler::tools 16 等）；`sqlite-acceptance-fresh-root` → **0**（1，真实生产装配）；`tauri-gui-check` → **0**。
- 断言来源：`r4_app_core_modularization` 3；`tool_assembly::tests::*` 与预算（W05：chat 14914 B / 3728 tokens、task-run 14228 B / 3557 tokens，限 16000/4000）；`runtime::tests 245`、`state 161`、`tool_assembly 9`、`agent_pool 85`、`workspace::runtime 19`（W09 同切点）；06d `compose_installs_scheduler_and_control_capabilities_before_opening_cron_gate`；06a 三域 primary 装配（W05）；`fresh_root_production_assembly`。
- 缺口：三域同名任务真实动态流、模式/工具策略刷新、真实 `ChatRequest` 录制、只读子角色、user MCP、插件 reload 未统一复验；预算来自 snapshot 断言（G11）。

**V04 资源与上限 · 部分**
- 命令 / exit：`reg-execution-scope` → **0**（12）；`reg-chat-driver` → **0**（57，含 stream_storage E1–E3 7 项）；`sqlite-acceptance-fresh-root` → **0**。
- 断言来源：`tasks::task_runtime::task_tools::execution_scope_tests::` 12；`chat_driver::tests::stream_storage::cross_workspace_write_admission_shares_the_process_governor_peak_and_returns_to_zero`；04c/04d E3（W06/W07 13/13）。
- 缺口：LLM 饱和、Shell 1、子调用 5、写入 4、模型 4 的完整上限、多工作区峰值/排队拒绝/取消释放/外部指标一致未跑（G17）；仅 governor 子集同源重跑。

**V05 Run 查询和调用 · 部分**
- 命令 / exit：`reg-business-tables` → **0**（42）；`reg-run-driver` → **0**（6）；`reg-tasks-service` → **0**（4）；`reg-agent-invocation-store` → **0**（21）；`reg-executor` → **0**（25）；`sqlite-acceptance-fresh-root` → **0**。
- 断言来源：`tasks::task_runtime::business_tables::` 42、`agent_invocation_store` 21、`run_driver` 6；W05 04a broad 121/121；W07 04d `architecture_queries` 4；W08 `chat_event_log` 202（本轮）。
- 缺口：1k/10k/100k 无关 Run、0/1/2 匹配、已删除 Run、跨 session 重号、长 Run 10/100/1000 更新未统一复跑（G16）；04a 的 1000 次长 Run 为单次采样、非性能结论。

**V06 调度语义 · 部分**
- 命令 / exit：`fw-orch-all-scheduler` → **0**（127 passed / 0 ignored）；`fw-orch-default-scheduler` → **0**（95）；`fw-orch-sqlite-scheduler` → **0**（127）；`app-contracts-groups` 中 scheduler:: 59（runner 20、tools 16、service 7、management 5、definition_sqlite 4、binding 4、tests 2、notifications 1）；`fw-consumer-scheduler-sqlite-facade` → **0**（3）；`fw-scheduler-contract` → **0**（3）。
- 断言来源：`scheduler::timezone::tests::*` 10 项（`preview_cron_is_strictly_after_now_and_uses_standard_weekdays` 含 0/7/SUN 与严格边界；`preview_cron_projects_the_next_instant_in_a_fixed_offset`；`preview_distinguishes_invalid_cron_from_expired` 含闰日 2028-02-29；`preview_interval_reuses_alignment_rules_and_rejects_90`；`preview_accepts_only_the_existing_timezone_syntax` 含 local/UTC/Z/±offset/无效）；`scheduler::runner::tests::*` 39（tick/occurrence、`evicted_terminal_occurrence_cannot_repeat_after_tick_or_restart`、`readded_definition_is_not_suppressed_by_prior_tick_reservation`、`run_once_does_not_bypass_disabled_status`）；`definition_sqlite::tests::revision_above_js_safe_integer_round_trips_and_increments_once`；`scheduler::binding::tests::*` 4。
- 缺口：DST gap/overlap 的 `AmbiguousLocalTime`/`NonExistentLocalTime` 无直接断言；跨日、停机跳过、旧 tick 失效、同名选择、插件隔离、GUI 与工具下一次时刻一致未作统一矩阵（G20）；127 项里无 `dst` 命名测试。

**V07 绑定与崩溃 · 部分**
- 命令 / exit：`app-contracts-groups` → **0**（101 passed / 1 ignored：weixin_delivery 21、weixin_cron 6、scheduler::binding 4、runner 20、service 7、notifications 1）；`sqlite-acceptance-fresh-root` → **0**；`reg-executor` → **0**（25）。
- 断言来源：W07 新增 15 项（05e 9、05b 4、07a 3）——`failed_result_notice_obligation_recovers_once_after_crash_before_admission`、`failed_obligation_recovery_does_not_backfill_legacy_failed_runs`、`failed_cron_run_recovers_its_original_notification_after_terminal_commit_crash`、`terminal_settlement_writes_one_result_notice_for_completed_and_failed`、`update_schedule_with_stale_expected_writes_nothing`、`admitted_manual_before_first_run_blocks_clear_and_rebind`、`old_slot_without_run_never_uses_later_target_or_reopened_owner`；本轮 `scheduler::binding::tests::*` 4 与 05e 组重跑。
- 缺口：选择后取消、配置版本变化、正文与绑定之间写失败、提交回执丢失、旧触发延后到达、终态后投递前中断未统一注入；**G02** 绑定仍 YAML 事务外、无 binding_revision。

**V08 平台与回执 · 部分**
- 命令 / exit：`fw-integration-channels-lib` → **0**（525）；`fw-channel-receipt-contract` → **0**（2）；`state-delivery-store-contract` → **0**（5）；`app-contracts-groups` → **0**（weixin_delivery 21、weixin_cron 6、scheduler::notifications 1）。
- 断言来源：`notifications::delivery::tests::settlement_separates_not_sent_rejected_accepted_unknown`、`five_channel_evidence_maps_to_one_outcome_shape`、`qq_acceptance_and_missing_observation_are_unknown`、`notifications::destination::tests::*`（含 `legacy_weixin_serialization_goldens_cover_all_five_channels`，W05 6 新）；`channel_receipt_contract` 2；`delivery_store_contract` 5；`channel_runtime` 组（W06）。
- 缺口：五渠道双端隔离夹具（微信本人、企微私聊/群、钉钉 staff/群、飞书 open_id/群、QQ 原会话）、凭据变化、撤销、伪造地址、群可见性、跨渠道阻塞、重连退出、原发送已开始而回执丢失的重开未做（**G04**：`OutboundReceipt` 未被 app 消费）；真实账号/手机/平台未验。

**V09 双入口和界面 · 部分**
- 命令 / exit：`tauri-gui-check` → **0**；`app-r4-modularization` → **0**（3）；`docs-parity` → **0**（漂移前）；`app-contracts-groups` → **0**（101 passed / 1 ignored）。
- 断言来源：W07/W08 定向 — vitest 95（05d）、54+310+36（07d）、tsc/eslint/prettier/`npm run build` 0、`tauri::commands::scheduler` 7、`tauri::commands::panels` 30、gui check 0；本轮重跑 gui check 0；`definition_sqlite::tests::revision_above_js_safe_integer_round_trips_and_increments_once`（>2^53 版本）属 127 项。
- 缺口：本轮**未重跑** `scripts/capture-current-wire.py` wire capture、前端 vitest、Tauri lib 测试；**没有真实 Tauri IPC/GUI**（G15）；>2^53 旧游标、128 次关联、跨页、迟到响应、错工作区未统一复验。

**V10 物理收尾 · 部分**
- 命令 / exit：`reg-chat-driver` → **0**（57）；`reg-executor` → **0**（25）；`reg-chat-event-log` → **0**（202 passed / 2 ignored）；`reg-tool-execution` → **0**（43）；`reg-restore-validation` → **0**（4）；`app-contracts-groups` → **0**（stream_storage 7）；`sqlite-acceptance-fresh-root` → **0**。
- 断言来源：W07 04d 13/13（architecture_contracts 6：C1–C6；architecture_queries 4；stream_storage E1–E3 3）；W09 `state::shutdown::tests::shutdown_order_is_two_phase_and_never_skips_a_later_owner` 等 3 新；本轮 stream_storage 7 重跑。
- 缺口：HITL 超时、用户撤销、父观察者丢失、工具尾包、无终态 EOF、迟到结果的全矩阵未跑（G16）；取消/实际结果/排空/租约释放只在已有所选断言内。

**V11 审核与模式 · 部分**
- 命令 / exit：`reg-evolution` → **0**（103）；`reg-extension-control` → **0**（34）；`echo-state-sqlite-lib` → **0**（592）。
- 断言来源：W05 08a 5 个新选择器（`pending_skill_operation_is_reconciled_before_activation_reads_state` 等）、W06 evolution 103 / extension_control 34（本轮重跑）；W08 07d vitest 54+310+36、tauri panels 30（定向）。
- 缺口：**G01** evidence expected revision/fingerprint 只在 Tauri 预核、事务边界未重读（TOCTOU）；G07（技能草稿摘要同样预核）、G12；A/B 同名记忆、过期页面、文件被手改、技能换代、规则投影失败、撤销重复、模式冻结/排队编辑等未统一矩阵；无真实 IPC/GUI。

**V12 消息与输出 · 部分**
- 命令 / exit：`native-events-5000` → **0**（1 passed）；`reg-chat-event-log` → **0**（202 passed / 2 ignored）；`reg-tool-execution` → **0**（43）；`reg-state-transcript` → **0**（9）；`reg-chat-resources` → **0**（20）；`reg-executor` → **0**（25）；`sqlite-acceptance-fresh-root` → **0**。
- 断言来源：W08 23 个新选择器 — `state::transcript::conversation::slice_tests::slice_equivalence_keeps_one_body_for_1_100_1000_10000_blocks`、`tool_execution::tests::multibyte_utf8_and_control_bytes_survive_chunk_and_page_boundaries`、`chat_event_log::range_snapshot_tests::*`、`chat_resources::tests::original_scope_saves_failed_terminal_and_error_chunk_without_faking_success`；本轮 202/43/9/20 重跑；`five_thousand_native_events_survive_completed_cold_restarts_once`；fresh-root 真实 565000 B 工具输出（138 页）。
- 缺口：16384 B 边界、Fork/Side、上下文压缩、窗口与消息同事务回滚、opaque/签名/大整数、两次请求重用块 ID 未统一复验（G16）；`10000` 片只在 W08 选择器内（本轮未单跑该文件）。

**V13 检索和可达性 · 部分**
- 命令 / exit：`echo-state-sqlite-lib` → **0**（592）；`reg-content-inventory` → **0**（16）；`native-events-5000` → **0**；`sqlite-acceptance-fresh-root` → **0**。
- 断言来源：`state::content_inventory::tests::*` 16（`unknown_codec_blocks_candidates_and_is_retained`、`root_codec_mismatch_blocks_scan`、`scan_is_read_only`、`shared_block_counts_once_and_marks_shared`、`missing_nested_reference_blocks_scan` 等）；echo_state sqlite 592（content/backup/schema/db）；`five_thousand_native_events…`。
- 缺口：FTS 1k/10k/50k、rowid 错配、缓存损坏、重开索引恢复未在 09a 统一跑（属 09b 的规模项；03b 早轮）；**G05** 格式 11 candidate→cleanup 清理链未做、`content_inventory` 无生产调用/无删除 API；未知编码等仅 content_inventory 断言。

**V14 备份与恢复 · 部分（子项通过）**
- 命令 / exit：`sqlite-acceptance-fresh-root` → **0**（1 passed）；`reg-application-backup` → **0**（27 passed / 1 ignored）；`echo-state-sqlite-lib` → **0**（592）。
- 断言来源：fresh-root 真实输出（新根、原路径不可用、独立进程恢复 pid 15291、rebackup→二次恢复、`source_snapshot_sha256` 前后一致、lifecycle clean、old_effects_replayed:false、external_dependencies 实报）；`application_backup::tests::*` 27（`manifest_version_format_and_identity_matrix_rejects_without_writing` 含遍历路径/错身份/缺文件/错 SHA；`staging_publication_never_replaces_an_existing_directory`；`rebackup_rejects_missing_or_corrupted_inherited_files`；`restore_reports_unavailable_external_dependencies`；`restore_keeps_pending_invocation_notice_and_tool_records_without_recovery_or_effects`；`independent_process_restore_from_unavailable_source_then_rebackup_and_restore`）。
- 缺口：只覆盖 `manifest_scope: global` 单作用域，未做多工作区同时快照/一致性；受控 Mock，无真实模型/工具/平台副作用（测试含 `restore_keeps_pending...without_recovery_or_effects`）；G19 的 external_dependencies 显式断言未新增（只在真实 fresh-root 报告观察到）。

**V15 固定规模性能 · 未验（09b）**
- 未跑：`sqlite_business_performance::representative_business_history_matrix`、1k/10k/100k 历史、5292436 B 窗口、5000 次本地 HTTP 混压、15/10/20 秒预算、RSS/DB/WAL 指标。09a 未改动性能阈值或测量口径。

**V16 交付边界 · 部分**
- 命令 / exit：`docs-parity` → **0**（20:07:53，漂移前：99 zh / 70 en / 1 engineering）；`tauri-gui-check` → **0**；11 个 feat-* → **0**；`verify.py` → **0**。
- 断言来源：`docs-parity.log`、`verify.log`、W05–W09 各仓格式/文档/前端定向（W07/W08/W09：tsc/eslint/prettier/build 0，gui check 0）。
- 缺口：**G13** 文档/官网镜像未同步（zh 两篇 + ADR 0123–0125；20:18–20:23 文档收口正在处理，且改动使冻结漂移）；全量测试矩阵、examples/demo、clippy/rustfmt、依赖审计、git/CI、真实账号/手机/GUI/Provider/SDK Host/部署发布未验；无远端 CI。

<a id="a4"></a>
## 4. 缺口与未验（按 X2 G 编号）

| 编号 | 09a 判定 | 说明 |
|---|---|---|
| G01 | 仍 open | C09 evidence expected revision 事务边界未重读；本轮无修复、无新证据。 |
| G02 | 仍 open | C06 绑定仍 YAML 事务外、无 binding_revision；本轮无源码改动。 |
| G03 | 仍 open | capture_scope 仅 Channel 入口（源码未改）；V03 全矩阵未跑。 |
| G04 | 仍 open | OutboundReceipt 未被 app 消费；平台级回执未验。 |
| G05 | 仍 open | 格式 11 candidate→cleanup 链未做；content_inventory 无生产调用/无删除 API。 |
| G06 | 仍 open | workspace catch-up 安装失败仅 warning；未做 fail-closed 修复。 |
| G07 | 仍 open | 技能草稿摘要预核 TOCTOU；未验。 |
| G08 | 仍 open | replay cursor 不绑 generation / 迟到 append / DB confirmed 位；本轮未修复。 |
| G09 | 仍 open | 05d 未做 query_commit 自动分类。 |
| G10 | 仍 open | 旧 Tauri 调度路由 / run_driver 无生产调用方保留。 |
| G11 | 仍 open | V03 动态刷新/模型切换/真实 ChatRequest 与插件 reload 后重测未做；预算仅 snapshot 断言（本轮预算未重测，复用 W05）。 |
| G12 | 仍 open | 08a 已知限制（Unchanged receipt None 等）。 |
| G13 | 部分处理中 | 文档收口 20:18–20:23 已在改（13 清单外文件）；且引发冻结漂移，待重冻/回退。 |
| G14 | 部分缩小 | 本轮统一功能 49 检查已跑；全 V 矩阵仍未全签（各 V 有缺口）。 |
| G15 | 仍 open | 无真实 Tauri IPC/GUI/原 Rust wire capture；vitest 4 个既有环境失败未处理。 |
| G16 | 部分 | 5000 native events 已跑过；1k/10k/100k、10000 片、HITL 超时等未统一。 |
| G17 | 仍 open | V04 完整上限未跑。 |
| G18 | 仍 open | 07d 无真实 IPC/GUI 录制；部分 UI 未消费。 |
| G19 | 部分 | fresh_root 已重跑（external_dependencies 真实出现）；未新增显式断言。 |
| G20 | 部分 | 127 项 scheduler 含 0/7/SUN、fixed offset、闰日、90 拒、expired；DST gap/overlap 无直接断言、GUI/工具一致未验。 |

**未验（不得写为通过）**：V15 全项与 09b 性能；真实模型/Provider；真实 Tauri IPC / 原生 GUI / wire capture；手机与五渠道真实账号/双端；远端 CI；SDK Host；依赖审计/部署发布；全量 vitest；examples/demo；clippy/rustfmt；全 workspace `--all-features`；多工作区同名动态与真实压力矩阵。

<a id="a5"></a>
## 5. 边界与结论

- 本轮**未改产品源码**（也未改 Cargo.toml/lock、DDL、generated）；只写 `w10-check-01/`、`validation/09a-acceptance.*`、`validation/results.md`、`09a/batch-01/handoff.md`、`validation/x2-inputs.*` 的 R01-X2-2/3 附记。未 git 提交/推送；未清理/回退外部改动。
- **结论：09a 未通过/未签**（interim，21:03）。原因 = 外部并发漂移（20:18 文档、20:27–20:59 源码）使 R01-X2-1 失效；R01-X2-2 draft（173，20:42）下 `chat_event_log::` 165 passed / 37 failed / 2 ignored（exit 101）；21:03 仍未稳定，未冻结 R01-X2-3。
- 已取得：R01-X2-1 前 49 检查（47 exit 0；`verify-root` 预期 1、`verify-board` 协调 1）+ R01-X2-2 draft 校验（173/173、`verify-refreeze` 0）+ 中间失败。V 映射：V01–V14、V16 部分 / V15 未验；V01 在漂移后不成立；**0 个整行 V 通过，不是 V 全签或合入许可**。
- 下一轮（lead 指定）：等外部 remediation 停止 → 以当前完整树重建/冻结 **R01-X2-3**（shasum + inputs 校验 + `verify.py`/board）→ 用同一 target 编译并重跑 `chat_event_log::` 与受影响组（`tool_assembly`、`chat_preview`、tauri chat、前端 chat 相关；必要时全 app-contracts 组）→ 通过再以 R01-X2-3 更新 09a 结论；失败则记最终失败。
- 证据：`w10-check-01/results-summary.json`（R01-X2-1 49 checks）、`x2-2-chat-event-log.log`、`x2-2-failures.md`、`freeze-drift.md`、`cutoff-2103.log`、`r01-x2-2/`。
