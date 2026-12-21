# Q 验收结果记录

> **R03 本地交付已完成。** [验收范围](delivery.md) · [实测数据](performance.md) · [命令、行号和摘要](qualification.json)

## 历史切点

> 以下是 2026-12-19 21:03 首轮 09a 未通过的记录。
> 逐项明细：[09a-acceptance.md](09a-acceptance.md) · 机器可读：[09a-acceptance.json](09a-acceptance.json) · [X2 输入冻结](x2-inputs.md) · [验收矩阵](matrix.md) · [runbook](runbook.md)。
> 本文件顶部是 09a 的统一验收映射（含真实 exit）；04d 历史记录原样保留在文末。

## 1. 09a 固定版本统一功能验收（R01-X2-2 draft；**未通过/未签**）

- **输入**：R01-X2-1（149 文件）20:01–20:17 校验通过 → **20:18 文档漂移**（13 docs/website）失效；20:27–20:42 外部再改 5 manifest 文件 + 24 新文件 → **R01-X2-2 draft 173 文件**（20:42:17；`input-sha256.txt` SHA-256 `a90ac852cae93aba745b00889afff19aeb012c52c7d852eb03addaa83c31c391`；`verify-refreeze` exit 0；`shasum -c` 173/173 OK）。20:43–20:59 外部继续改（21:03 相对 draft 14 文件再变、19 新路径、`cargo check` 仍在跑）→ **R01-X2-3 未冻结**。
- **实测**：R01-X2-1 首轮 49 个留证检查（47 exit 0；`verify-root` 预期 1、`verify-board` 协调 1）；R01-X2-2 draft 下 `chat_event_log::` **exit 101，165 passed / 37 failed / 2 ignored**（32 native digest、4 hitl_current、1 session）。
- **结论**：**09a 未通过/未签**（原因=外部并发漂移 + `chat_event_log` 失败）。V01–V14、V16 为「部分」，V15「未验」；**0 个整行 V 通过**，不得当 V 全签或合入许可。
- **下一轮**：等外部 remediation 停止 → 重冻 **R01-X2-3**（shasum/inputs/`verify.py`/board）→ 同一 target 编译并重跑 `chat_event_log::` + 受影响组 → 再判。

### 1.1 已取得检查（真实 exit 摘要）

| 组 | 检查（exit） |
|---|---|
| 输入/规划（R01-X2-1） | `input-sha256` 0（149 OK）；`inputs-verify` 0；`verify` 0（1262 links）；`verify-root` 1（预期：94 源文件漂移，94/94∈manifest）；`verify-board` 1（当时协调 writePaths 越界；lead 已修）；`inputs-verify-post` 1（漂移） |
| 固定功能（R01-X2-1） | orch all-features scheduler **127 passed** 0；default 95 0；sqlite 127 0；app-contracts **101 passed / 1 ignored** 0；r4 3 0；tauri gui check 0；docs-parity 0（99zh，漂移前）；sqlite `fresh_root_production_assembly` 1 passed 0；5000 native events 1 passed 0；scheduler_sqlite_facade 3 0；scheduler_contract 3 0；channel_receipt_contract 2 0；delivery_store_contract 5 0；integration channels 525 0；echo_state sqlite 592 0 |
| 组回归（R01-X2-1） | chat_event_log 202p/2i 0；tool_execution 43 0；transcript 9 0；application_backup 27p/1i 0；state::sqlite 7 0；restore_validation 4 0；executor 25 0；chat_resources 20 0；chat_driver 57 0；tasks::service 4 0；run_driver 6 0；execution_scope 12 0；business_tables 42 0；agent_invocation_store 21 0；evolution 103 0；extension_control 34 0；content_inventory 16 0 |
| feature matrix（R01-X2-1） | 11 项 compile check 全 0（app-core no-default/channels；echo_agent default/sqlite/channels；orch default/sqlite；integration default/channels；state default/sqlite） |
| R01-X2-2 draft（interim） | 173 文件 `shasum -c` 0；`verify-refreeze` 0；`--no-run` 编译 0（9m13s）；**`chat_event_log::` 101（165p/37f/2i）**；`tool_assembly::tests::` 11 passed（并发日志）；前端 chat 138 passed；tsc 0 |

### 1.2 V01–V16 场景映射（09a；逐项命令/exit/断言来源/缺口）

| V | 状态 | 命令（exit） | 断言来源 | 缺口 |
|---|---|---|---|---|
| V01 | 部分（漂移后不成立） | `shasum -c`(0,149)、`inputs-verify`(0)、`verify`(0)、`verify --root`(1 预期)、`verify --board`(1→已修)、feat 11×(0)、`inputs-verify-post`(1)、R01-X2-2 `verify-refreeze`(0,173) | `inputs-verify*.log`、`verify*.log`、`r01-x2-2/`、`freeze-drift.md` | 20:18 后外部漂移使 V01 冻结前提失效；21:03 未稳、R01-X2-3 未建；交叠拒绝未注入；无远端 CI |
| V02 | 部分 | `reg-application-backup`(0,27p/1i)、`reg-state-sqlite`(0,7)、`reg-restore-validation`(0,4)、`echo-state-sqlite-lib`(0,592)、fresh-root(0,1) | `application_backup::tests::manifest_version_format_and_identity_matrix_rejects_without_writing` 等 27；restore_validation 4；state::sqlite 7 | 未跑统一版本×错库×错代次交叉矩阵；04a V02 子集未同源重跑 |
| V03 | 部分 | `app-r4-modularization`(0,3)、`app-contracts-groups`(0,101p/1i)、fresh-root(0)、`tauri-gui-check`(0)；W09 245/161 等；W05 预算 | r4 3；tool_assembly 9（W05）；runtime 245 / state 161 / agent_pool 85（W09）；预算 14914B/3728tok、14228B/3557tok；06d compose | 三域同名动态、模式/策略刷新、真实 ChatRequest、user MCP、只读子角色未统一；G06/G11；X2-2 tool_assembly 只 11 项 |
| V04 | 部分 | `reg-execution-scope`(0,12)、`reg-chat-driver`(0,57)、fresh-root(0) | execution_scope_tests 12；`cross_workspace_write_admission…returns_to_zero`；04d E3（W07） | 完整上限（LLM/Shell/子调用 5/写入 4/模型 4）、排队拒绝、取消释放、外部指标未跑；G17 |
| V05 | 部分 | `reg-business-tables`(0,42)、`reg-run-driver`(0,6)、`reg-tasks-service`(0,4)、`reg-agent-invocation-store`(0,21)、`reg-executor`(0,25)、fresh-root(0) | business_tables 42；W05 04a broad 121/121；W07 04d queries 4 | 1k/10k/100k、0/1/2 匹配/删除、跨 session/父 Run、长 Run 100/1000 未统一；G16 |
| V06 | 部分 | `fw-orch-all-scheduler`(0,127)、default(0,95)、sqlite(0,127)、app-contracts scheduler 59(0)、facade(0,3)、contract(0,3) | timezone 10（0/7/SUN、fixed offset、闰日、90 拒、expired）；runner 39；definition_sqlite 13（含 >2^53）；binding 4 | DST gap/overlap 无直接断言；GUI/工具一致、同名/插件隔离未统一；G20 |
| V07 | 部分 | `app-contracts-groups`(0,101p/1i；weixin_delivery 21/weixin_cron 6/binding 4/runner 20/service 7/notifications 1)、fresh-root(0)、`reg-executor`(0,25) | W07 15 新（failed_result_notice…、failed_cron_run_recovers…、old_slot…、admitted_manual…）；binding 4 | 完整崩溃注入矩阵未跑；**G02** 绑定仍 YAML 事务外 |
| V08 | 部分 | `fw-integration-channels-lib`(0,525)、`fw-channel-receipt-contract`(0,2)、`state-delivery-store-contract`(0,5)、weixin_delivery 21/weixin_cron 6(0) | settlement 四态、five_channel_evidence…、qq…、legacy 五渠道金样；channel contract 2；delivery_store 5 | 五渠道双端/凭据变化/撤销/伪造/群可见/跨渠道阻塞/重连未做；**G04**；真实平台未验 |
| V09 | 部分 | `tauri-gui-check`(0)、`app-r4`(0,3)、`docs-parity`(0)；W07/W08 定向 vitest 95、54+310+36、tauri scheduler 7、panels 30 | gui check；W07/W08 vitest；`revision_above_js_safe_integer…`（>2^53） | 本轮未重跑 wire capture/前端/Tauri lib；真实 IPC/GUI 未做；G15；X2-2 前端改动未测 |
| V10 | 部分 | `reg-chat-driver`(0,57)、stream_storage 7、`reg-executor`(0,25)、`reg-chat-event-log`(0,202p/2i)、`reg-tool-execution`(0,43)、`reg-restore-validation`(0,4)、fresh-root(0) | W07 04d 13/13（C1–C6、E1–E3）；W09 shutdown 3 新；stream_storage 7 | HITL 超时/撤销/父观察者丢失/尾包/无终态 EOF 未统一；G16 |
| V11 | 部分 | `reg-evolution`(0,103)、`reg-extension-control`(0,34)、`echo-state-sqlite-lib`(0,592) | 08a 5 新（W05）；evolution 103；extension 34；W08 07d 前端定向 | G01 TOCTOU、G07、G12；A/B 同名/过期页/换代/投影失败未统一；无真实 IPC/GUI |
| V12 | 部分 | `native-events-5000`(0,1)、`reg-chat-event-log`(0,202p/2i)、`reg-tool-execution`(0,43)、`reg-state-transcript`(0,9)、`reg-chat-resources`(0,20)、`reg-executor`(0,25)、fresh-root(0) | W08 23 新（slice 1/100/1000/10000、chunk 边界、range snapshot）；202/43/9/20 重跑 | **R01-X2-2 `chat_event_log::` 101（165p/37f/2i）**；16384B/Fork/Side/压缩/回滚/opaque 未统一；G16 |
| V13 | 部分 | `echo-state-sqlite-lib`(0,592)、`reg-content-inventory`(0,16)、`native-events-5000`(0,1)、fresh-root(0) | content_inventory 16（unknown_codec/root_codec_mismatch/scan_read_only/shared_block…）；echo_state 592 | FTS 1k/10k/50k 未跑（09b）；**G05** 清理链未做；X2-2 chat_event_log 失败影响 |
| V14 | 部分（子项通过） | `sqlite-acceptance-fresh-root`(0,1)、`reg-application-backup`(0,27p/1i)、`echo-state-sqlite-lib`(0,592) | fresh-root（新根、原路径不可用、独立进程还原、再备份/再还原、lifecycle clean）；application_backup 27（manifest 矩阵、缺文件/错 SHA/遍历/既有目标/缺身份/损坏快照、external deps、无副作用） | 限 global 单作用域；未做多工作区快照；G19 显式断言未加；X2-2 application_backup 改动未测 |
| V15 | 未验（09b） | — | — | 全部性能项未跑 |
| V16 | 部分 | `docs-parity`(0，漂移前 99zh)、`tauri-gui-check`(0)、feat 11×(0)、`verify`(0) | docs index；verify 1262 links；W05–W09 定向 | **G13** 文档/官网收口未完成（`discovery:check` 失败）；全量测试/clippy/fmt/demo/依赖审计/CI/真实环境未验 |

### 1.3 未验与缺口（摘要）

- 未验：V15 全部性能（09b）；真实模型/Provider；真实 Tauri IPC / 原生 GUI / wire capture；手机与五渠道真实账号/双端；远端 CI；SDK Host；依赖审计/部署发布；全量 vitest（4 个既有环境失败）；examples/demo；clippy/rustfmt；全 workspace `--all-features`。
- 已知缺口仍 open：G01–G12、G15、G17、G18；部分：G13（文档收口进行中）、G14、G16、G19、G20。详见 [09a-acceptance.md](09a-acceptance.md) §4。
- **阻断**：外部 remediation 未停（21:03）；R01-X2-2 draft 的 `chat_event_log::` 37 失败为中间态失败。未签任何 V 整行。

---

# 04d 联合验证结果记录（Q）

> 本文件只写 **04d** 的 V03 / V04 / V05 / V10 子集（Q0 新增；其他工作卡证据见各自 handoff）。
> 规则：只记录实际运行过的命令、来源与退出码；未运行不写通过；`ignored` 单列。
> **当前状态（batch-03 修复后、待复跑）**：lead 首跑（batch-02，w07-check-01）编译通过，13 项新选择器 **9/13 通过**；
> 4 项失败已定位（2 项测试假定 duplicate Accepted 同值重放 Ok；1 项 E1 启动窗口读 page 过早；1 项 E2 MockAgent 脚本耗尽）。
> batch-03 已修测试，**复跑结果待回填**；本文件尚未有全通过的记录。

## 1. 来源与冻结

- 顶层：`47ecbb11057ad727825f42bb6272f4a4727b1bbf`
- `echo-agent-cli`：`0315259df643b3f0942c1c7a39d330c88796f196`
- `echo-agent`：`dade7edf4ba48345cafc12f748a4f08b3769011e`
- `echo-website`：`04a63b63c220fa818483296eee0f3507f505d8e6`
- 04d 重冻输入与产出快照：`.echo-semantic/local/architecture-work/04d/batch-02/after.sha256`（38 项）；batch-03 见 `04d/batch-03/after.sha256`
- 04d 设计（含 batch-02 修订）：`.echo-semantic/local/architecture-work/04d/batch-01/design.md`
- 构建参数（待实测记录）：`--locked --offline --jobs 5`；`--no-default-features --features channels,test-utils`；
  `CARGO_PROFILE_DEV_DEBUG=0`、`CARGO_PROFILE_TEST_DEBUG=0`；独立 `CARGO_TARGET_DIR` / HOME / TMP / EKO_DATA_DIR / TS_RS_EXPORT_DIR。

### 2.1 lead 首跑（batch-02；w07-check-01/cases/w07-04d，13 项，9 通过 / 4 失败）

- 编译：lead 修 `tests/support/architecture_fixtures.rs` 的 `column_names()`（rusqlite 返回迭代器，直接 `.map`）后通过。
- 运行：`w07-check-01/run-04d.py`（`--exact --test-threads=1 --nocapture --color never`，每 selector 一进程）；失败日志
  `cases/w07-04d/case-{004,006,011,012}/test.{stdout,stderr}`。
- 通过 9：C1、C3、C4、C6、Q1、Q2、Q3、Q4、E3。
- 失败 4 与定位（均为**测试/夹具问题**，非产品缺陷；batch-03 修）：
  1. C2 `post_commit_duplicate_retry…`：`Error: agent execution already has its original current owner; do not start another producer`。
     测试误以为 **Accepted** 同值重试返 Ok；实际 `record_call` 先做 Accepted duplicate 检查（`agent_invocation_store.rs:531-535`）
     → Err，调用方回读（04c `save_call` 的 `CallReadback::Duplicate`）→ 不启动第二次；**非 Accepted** 的 Running/Settled 才走
     `:549-556` 同值重放 Ok。→ 改 C2 断言：duplicate Err + 回读原 revision/状态 + 零写；Running/Settled 同值重放 Ok。
  2. C5 `second_process_cannot_join_live_owner…`：子进程 `continue` 中同一错误。→ 同 C2 修正：duplicate Err + 回读 + page 仍 1 条，再 Running→Settled。
  3. E1 `cancelled_child_invocation_stays_unsettled…`：`04d[E1] page: invalid plan: ordinary work read has no original Run`。
     启动窗口内 `drive_chat` 尚未创建 `taskrun:04d-cancel-turn`，轮询 `agent_invocation_page` 的 Err 被 `?` 提前返回。→ 轮询容忍该
     瞬态错误（记录 last_page_error，超时再报）。
  4. E2 `late_child_settlement_and_session_reentry…`：`04d[E2] second child invocation = Settled/Some(Failed)`。
     第二回合 `MockAgent` 只有一条脚本响应（`with_response("inspected once")`），共享队列耗尽 →
     `MockAgent::next_response` 报 `MockAgent response script exhausted` → 子调用 Failed。→ 改 `with_responses(["inspected once","inspected twice"])`。
- 复跑：batch-03 重编译后重跑 13 项，**12/13 通过**（`w07-check-01/run04d-b.log`）；仅 C5 失败，见 §2.2。

### 2.2 lead 复跑（batch-03；`run04d-b.log`，13 项：12 通过 / 1 失败）

- C2、E1、E2 已转绿；原 9 项仍通过。
- **C5 仍失败**：`Error: original invocation producer belongs to an earlier process; explicit owner recovery is required`
  （`cases/w07-04d/case-006/test.stderr`）。
  原因：`continue` 子进程（新 epoch）在 `c5_continue_child` 里直接 `record_call(running(EXE_FIRST,…), original.revision)`；
  04b `record_call` 的 epoch guard（`agent_invocation_store.rs:550`）拒绝新 epoch 推进旧 producer 的 call。按 04b 合同，
  旧 epoch 的 Accepted/Running 必须经 `AgentInvocationStore::recover_interrupted_calls(&runtime)` 显式恢复
  （→ `Settled/Interrupted`，`agent_invocation_store.rs:958-1015`），新 epoch 不能直接推进。
- batch-04 重设计 C5 `continue` 子流程：duplicate Err + 回读（保留）→ 断言新 epoch 直接写被 epoch guard 拒（零写）→
  `recover_interrupted_calls == 1`（旧 Accepted → Settled/Interrupted、producer_epoch 保留、revision=原+1、无 result）→
  旧 execution 再 Accepted Err → 同 session 新 `exe-2` 获准（owner=run-1、parent=run-2）→ settle Completed；
  父重开断言：`exe-1` Settled/Interrupted、`exe-2` Settled/Completed（owner=run-1）、page `[exe-1,exe-2]`、`inspect` 通过。
- 复跑：待 lead 用 batch-04 重编译 C5（+ 13 项）后回填。

## 2. 04d 新增选择器（13 项）

| ID | 验收 | 选择器 | exit | test result | 证据 |
|---|---|---|---|---|---|
| C1 | V05/V10 | `pre_commit_record_errors_roll_back_the_whole_call_and_retry_commits_once` | 待测 | 待测 | — |
| C2 | V05/V10 | `post_commit_duplicate_retry_replays_original_revision_without_a_second_start` | 待测 | 待测 | — |
| C3 | V05/V10 | `late_result_after_settlement_tombstone_and_event_deletion_keeps_original_result` | 待测 | 待测 | — |
| C4 | V05/V10 | `child_session_reentry_keeps_original_owner_link_and_execution_uniqueness` | 待测 | 待测 | — |
| C5 | V10 | `second_process_cannot_join_live_owner_and_reopens_without_a_second_start` | 待测 | 待测 | — |
| C6 | V10 | `cold_process_recovery_interrupts_old_epoch_calls_and_never_reaches_a_new_call` | 待测 | 待测 | — |
| Q1 | V05/V10 | `reopened_reads_match_original_rows_results_and_events_for_the_call_chain` | 待测 | 待测 | — |
| Q2 | V05 | `call_pages_and_parent_links_keep_owner_order_and_scope_after_reopen` | 待测 | 待测 | — |
| Q3 | V05/V10 | `raw_sql_snapshot_and_public_queries_agree_after_event_deletion_and_parent_tombstone` | 待测 | 待测 | — |
| Q4 | V03/V05 | `scope_mismatch_unknown_session_and_unrelated_run_queries_stay_zero_side_effect` | 待测 | 待测 | — |
| E1 | V10 | `chat_driver::tests::stream_storage::cancelled_child_invocation_stays_unsettled_until_original_model_returns_then_reopens_once` | 待测 | 待测 | — |
| E2 | V05/V10 | `chat_driver::tests::stream_storage::late_child_settlement_and_session_reentry_after_real_driver_keep_original_result` | 待测 | 待测 | — |
| E3 | V04 | `chat_driver::tests::stream_storage::cross_workspace_write_admission_shares_the_process_governor_peak_and_returns_to_zero` | 待测 | 待测 | — |

> 集成测试选择器调用：`cargo test … --test architecture_contracts -- <C1..C6 selector> --exact --nocapture --test-threads=1`；
> `--test architecture_queries` 同法。E1–E3：`cargo test … --lib -- <完整 module path> --exact --nocapture --test-threads=1`，
> 每次一进程（E3 依赖进程级静态 governor）。

## 3. 04d 复跑既有（待实测）

见 `04d/batch-01/design.md` §7.2 的精确名单（04b 新 6 / 04c 新 5 / 04b 旧组 / 03c 静态 governor 5+1 /
`execution_scope_tests` 真实路径 / `agent_pool` 后台租约等）。实测时逐组记录命令、exit、计数与日志路径。

## 4. 失败与修正

（待实测；原失败 exit/日志保留，不删。）

## 5. 未验证 / 不签

- V03 全矩阵（跨工作区工具策略刷新、模型切换、六工具真实请求重签）、V04 LLM 饱和 / shell / subagent 完整上限、
  V05 1k/10k/100k 与 1000 次长 Run 计时、V10 HITL 超时 / 用户撤销 / 工具尾包 / 无终态 EOF、真实 provider / 账号 / GUI /
  备份还原 / 规模性能，仍归 09a/09b/X2。
- 截至本记录：所有 04d 选择器尚未编译运行；`batch-02/handoff.md` 的「未验证项」为准。

## 6. Lead 最终确认（W07，2026-12-19）

- 04d 13/13 通过（lead 窗口重建后 `w07-check-01/cases/w07-04d/results.json`）：architecture_contracts 6、architecture_queries 4、chat_driver::tests::stream_storage 3（E1/E2/E3 逐项独立进程）。
- 中途失败和修正已按批次保留：首跑 9/13（C2/C5 假设、E1 轮询、E2 脚本）→ 12/13 → C5 改走显式 `recover_interrupted_calls` → 13/13。C5 的旧 epoch 由显式 recovery 结为 Interrupted，新 execution 才能在同一 session 继续；旧 call 不重跑。
- W07 其它卡：05e 9 新选择器 + weixin_delivery 21 + runner 20 通过；07a 3 新 + chat_driver 54 等；05d Tauri gui check exit 0 + tauri lib scheduler 7 + vitest 95；06c cfg 修复使 gui 无 test 构建成功。汇总见 `coordination/w07-check-01/results-summary.json`。
- 未签：V03～V14 整矩阵、全量 vitest、feature matrix、性能、真实 GUI/账号。以上 04d 记录不改变这一点。
