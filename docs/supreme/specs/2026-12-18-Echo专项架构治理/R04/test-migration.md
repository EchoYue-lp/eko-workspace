# R04 测试迁移设计

R04-05 按 [输入冻结](R04-inputs.json) 中的 CLI 提交 `8e52397f` 盘点，后续改动另记最终测试索引。文件行号都指向冻结版，应用核心路径相对 `echo-agent-cli/echo-agent-app-core/`。本页记录可迁移性和验收入口，实际是否通过以本轮的测试日志和退出码为准。

## 源码统计

[清单](test-inventory.json)逐文件记录测试函数名称、首行与忽略位置。[统计脚本](inventory_tests.py)只读 Git 归档，逐行识别标准 Rust 与 Tokio 测试属性。可在本目录执行 `python3 -B inventory_tests.py --check` 比较冻结提交，或执行 `python3 -B inventory_tests.py --worktree` 输出当前源树。解压后有独立 CLI 仓时可指定 `--cli` 路径。

| 范围 | Rust 文件 | 单独的 `#[cfg(test)]` | 其中内联 / 外部模块 | 显式测试声明 | `#[ignore]` |
|---|---:|---:|---:|---:|---:|
| CLI 全仓 | 411 | 961 | 235 / 36 | 2738 | 20 |
| App Core 的 src | 333 | 902 | 210 / 29 | 2456 | 9 |
| App Core 的 tests，含 support | 19 | 0 | 0 / 0 | 48 | 6 |
| 其余路径，含桌面、示例 | 59 | 59 | 25 / 7 | 234 | 5 |

`cfg(test)` 还保护字段、语句、测试钩子、`include!` 和类型。表中只统计单独的该属性，模块列以之后第一个非注释、非属性行判断。显式声明统计 `#[test]` 与 `#[tokio::test]`，包含被特性和平台限制的用例。宏生成、文档测试、`include!` 的实际展开、子进程与跨目标重复编译均需另查 Cargo 测试列表及执行日志。源码计数不能当作实际运行数。

| 重点路径 | 测试声明 | 基线观察 |
|---|---:|---|
| `src/state/` | 159 | `app_state.rs` 内 14 处测试钩子、0 个测试声明，`state/tests.rs` 中有 89 个 |
| `src/tasks/task_runtime/` | 387 | `store/runtime.rs` 内 46 处测试钩子、0 个测试声明，`store/tests.rs` 中有 72 个 |
| 其中 `command_cells.rs` 与 `ordinary_command_cell_tests.rs` | 42 | 分别为 37、5，后者含实际 shell 和 Subagent 原始身份校验 |
| 其中 `executor/limits.rs` | 4 | 两个资源合同与两个事件序列化合同 |
| `src/tool_execution.rs` 与 `src/tool_execution_projection.rs` | 49 | 分别为 43、6，含内容完整性、并发写入与观察者无写入 |
| `src/chat_event_log/` | 206 | `tests.rs` 中 65 个，`journal.rs` 中 17 个，另有私有批次与历史证明测试 |
| `src/scheduler/` | 60 | `runner.rs` 中 20 个，`service_tests.rs` 中 8 个需 `channels` |

## 迁移顺序与合同

R04-06、07 交还各自文件后，R04-09 才能移动这些文件中的原测试。涉及执行器的测试由 R04-08 交还后移动。ChatEventLog 和 AppState 跟随 R04-10、11 串行接线。对同一行为优先移动原测试及断言，保留原函数名和原预算。表中用例是迁移候选，详细清单仍保留未列出的所有声明。

| 目标文件（相对 tests） | 原始入口或依据 | 迁移要求 |
|---|---|---|
| `command_cell_contracts.rs` | `command_cells.rs:4681` 的单次启动与完成，`:5346` 的长命令关闭，`:5418` 的同 Run 跨工作区 | 用生产 `CommandCellRuntimeService::new`、`scoped`、真实 TaskRuntime 和 ChatEventLog。先令命令实际进入等待，再验证取消、物理收尾、Run 事件次数、恢复摘要或聊天终态及他域没有写入。只依赖私有诊断的错误消息改从公开快照取值 |
| `tool_execution_contracts.rs` | `tool_execution.rs:3102,3929,3985,4086,4923` 及投影观察用例 | 验证跨库与会话游标、原始参数和富结果、类型化超时、UTF-8 分页跨行、终页和重开。保留 10 MiB 结果、artifact、流与正式结果分离、自投影不写正文的覆盖 |
| `resource_admission.rs` | `executor/limits.rs:508,558`、`executor/run_contract_tests.rs:872` | 框架测试申请、归还、取消和截止时间，应用通过生产构造链验证进程总额。保留五个 Subagent、四个写、一个 shell、四个模型槽位的产品默认值与跨 workspace 竞争。用原生子进程隔离共享配额用例 |
| `recovery_contracts.rs` | `store/tests.rs:4030`、`tool_execution.rs:4055`、`weixin_delivery.rs:1880,2032,2734` | 冷启动失主的 Run 标中断，显式接续使用新身份。原始结果回执可纠正未知状态，不能自动重放未知效果。通知分别检验未启动、已启动丢回执、尚未接纳的义务，保留原调用次数断言 |
| `task_runtime_contracts.rs` | `store/tests.rs:2864,3576,3655,4573` | 过期目标版本拒绝且无新事件，两个同时恢复只有一个胜者，恢复与 turn 领取原子，取消令牌释放不伪造最终状态。通过 `TaskRuntimeStore` 公开创建、读取和状态变更入口验证 |
| `event_replay_contracts.rs` | `chat_event_log/tests.rs:1952,1984`、`session_tests.rs:1419` | 用 `ChatEventLog::append` 和 `replay_for_generation` 核对原始事件、保留最早位置与返回最早位置、跨流拒绝、代次重置、删除后迟到写入。将框架游标规则与产品展示合同分开 |
| `app_state_composition.rs` | `runtime.rs:880,1270,2891`、`state/tests.rs:8558,9167,9361` | `AgentRuntime::bootstrap` 与 `ApplicationServices::compose` 在隔离根接线，核对开关、数据库作用域、启动回滚、普通恢复不接管 cron、关停完整回执。真机凭证和外部发送不进入夹具 |
| `architecture_boundaries.rs` | `r4_app_core_modularization.rs`、`f0_agent_control_characterization.rs`、`f10_agent_communication_matrix.rs` | 保持原有公开 API 可达与私有模块不可达的正反例，新查 AppState 只作组合、唯一执行 owner、产品库与执行库写入边界。结合实际消费测试与静态检查，单纯字符串命中无法证明实际行为 |

### 四类夹具

1. `support/runtime_fixture.rs` 持有 TempDir 和真实 `TaskRuntimeStore`。内存用 `new_in_memory`，需要持久化或多工作区时用 `open_for_workspace_sqlite`。用 `create_run` 与 `transition_run` 产生状态。复用已有 `support/architecture_fixtures.rs` 中 `Joint04d` 的联合场景，保留 `detach`、`reopen`、子进程清单和 nonce 校验。
2. `support/execution_fixture.rs` 组装真实 sandbox、CommandCell、`ProductDataIoService::new` 和公开工具仓库。复用生产准入实例，明确 join 与释放顺序。基线 `command_cells.rs:2995` 逐字段重建服务，缺少生产构造器的启动恢复步骤，`limits.rs:485` 也重建信号量。需改用同一构造逻辑和可控配置，保留必要竞态注入。
3. `support/sqlite_fixture.rs` 通过 `api::infra::create_conversation_store_in` 与 `SqliteConversationTransaction::for_store` 获得应用库。工作区可复用 `test_utils::open_workspace_database`。框架裸库只用于独立模块。SQL 快照、损坏注入、外键核查、重开须作用于合成数据，禁止另写一套 schema 或模拟恢复算法。
4. `support/wire_fixture.rs` 复用 `EventIdentity::for_chat`、`EventEnvelope::new` 和原生事件构造，覆盖通用字段、代次和产品事件，生产序列化器生成字节。已有 `tests/support/sqlite_performance_space.rs` 继续负责 DB、索引、WAL、SHM 和外部文件的分项计量。

### 必须保留的断言与私有边界

- 生产实现可保留小型纯函数和私有不变量。较大的私有测试移入独立测试源文件，通过 `#[cfg(test)] mod` 引入。例子包括 `TaskRunBootReconciler::for_store` 的同一实例与 singleflight、关闭时刻闸门、提交前后失败注入、历史清理后的原事实校验、私有编码损坏及输出流回滚。不要为移动这些断言公开连接、测试屏障或内部状态。
- `explicit_run_cancel_stops_owned_cells_without_turn_token_coupling` 依赖私有 `stop_run` 和 `inner`，`cancel_request_retains_driver_ownership_until_registration_drop` 依赖 `finalize_run`。保留原断言，另用公开 `request_cancel` 和原 owner 完成路径覆盖生产入口，避免测试代替执行者生成终态。
- 框架 `echo-orchestration/src/tasks/command_cell.rs` 已有排队取消、启动期限、观察租约、未知后端保活和阻塞收尾合同。应直接补 owner 校验与 EOF 反例。应用只复核作用域、配额政策、投影和恢复。产品私有 watch 失败、交接和重试仍需原有竞态测试。

## 迁移中易失效的检查

- `tests/f0_agent_control_characterization.rs:28,92,285` 和 `tests/f10_agent_communication_matrix.rs:19,29,53` 用 `include_str!` 钉住 `state/app_state.rs`。移动 agent 控制行为时同步将正向断言指向新 owner，旧文件补负向断言。保留 `tests/r4_app_core_modularization.rs` 的旧聚合路径禁令和 `src/api/mod.rs` 的 `compile_fail`。
- `tests/support/architecture_fixtures.rs` 的快照、删除事件与触发器，以及 `tests/architecture_contracts.rs`、`architecture_queries.rs`、`sqlite_transcript.rs`、`sqlite_business_acceptance.rs`、`sqlite_business_performance.rs` 均引用旧业务表。迁移需要改真实表和索引，仍核对行数、字节、回执、原事务回滚和运行次数。历史图表缺席、格式 11 拒绝和其他明确的负例按原语义保留。
- `src/tasks/task_runtime/store/sqlite_authority_process_tests.rs:9`、`executor/run_contract_tests.rs:1681` 等写死精确子进程名。若迁移目标或模块，同步修改调用路径、`--exact` 选择器和对应进程环境，核验子进程实际命中。避免零命中以 0 退出被上层误判。
- `src/scheduler/service_tests.rs`、通知和本机渠道混压需 `channels`，`native_presentation_retention` 与 `native_usage_retention` 为清单显式要求 `test-utils` 的独立目标。集成测试编译依赖库时不会自动打开该库的 `cfg(test)`。保留无默认特性构建检查与启用 `channels,test-utils` 的合同验证。默认全量测试不会主动运行 ignored 驱动。

## 验收入口

使用本轮自有 target、隔离 HOME、临时目录、`EKO_DATA_DIR` 和 `TS_RS_EXPORT_DIR`，按工作区规则控制编译资源与磁盘。每次保留命令、源码与程序摘要、日志、自然退出码、耗时和峰值 RSS。库测试按 `--test-threads=1` 调度顶层用例，原场景内部竞争照常保留。以下均在 CLI 子仓执行，`BATCH` 指向主根 `.echo-semantic/local/` 下本轮专用绝对路径，`fresh` 与 `scale` 子目录必须尚不存在。

```sh
cargo test --locked -p echo-agent-app-core --features channels,test-utils --test architecture_contracts --test architecture_queries --test r4_app_core_modularization -- --test-threads=1
cargo test --locked -p echo-agent-app-core --features channels,test-utils --lib -- five_thousand_native_events_survive_completed_cold_restarts_once --nocapture --test-threads=1
env ECHO_SQLITE_ACCEPTANCE_ROOT="$BATCH/fresh" EKO_DATA_DIR="$BATCH/fresh/user" cargo test --locked -p echo-agent-app-core --features channels,test-utils --test sqlite_business_acceptance -- fresh_root_production_assembly --exact --ignored --nocapture --test-threads=1
```

空库装配驱动从两个真实 Git 仓列举生效的 Rust、Cargo 和配置输入，独立子进程执行备份恢复。性能必须在同一输入冻结后串行执行，按每条命令独立计量。配套报告绑定同源 `acceptance-report.json` 才包含实际公开驱动的写事务统计。两个内部 ignored 子进程由原父驱动调用。

```sh
env ECHO_SQLITE_PERFORMANCE_ROOT="$BATCH/scale" ECHO_SQLITE_PUBLIC_DRIVER_METRICS_REPORT="$BATCH/fresh/acceptance-report.json" cargo test --locked -p echo-agent-app-core --features channels,test-utils --test sqlite_business_performance -- representative_business_history_matrix --exact --ignored --nocapture --test-threads=1
cargo test --locked -p echo-agent-app-core --features channels,test-utils --lib -- long_run_single_commits_measure_writes_and_recover_earliest_facts --nocapture --test-threads=1
cargo test --locked -p echo-agent-app-core --features channels,test-utils --lib -- real_http_backlog_keeps_5000_events_and_next_execution_alive --nocapture --test-threads=1
```

1k、10k、100k 的背景规模采用真实模板在合成库中复制，报告需区分准备成本和实际产品读写。长 Run 按 10、100、1000 次提交验证写放大与恢复。5,000 事件正确性用例核对两次冷启动无模型与发送重放，混压单独保留 15、10、20 秒原约束。本机 HTTP、模拟模型、真实本地工具、页面或原生应用、外部平台分别记录。长 CommandCell、不同大小工具输出、多工作区竞争、进程 RSS 均须独立列出结果，不能用历史库规模代替。

## 2026-12-22 实施核对

原冻结清单保持不变。[独立合同迁移记录](contract-migration.json)列出第一批 47 项源码的原位置、目标、断言记号和双侧通过的实际选择器。lib02 中这 47 个原用例通过，同一批次的另外两个错误另有记录。contracts04 中这 47 个目标用例全部通过。仅统计 `assert!`、`assert_eq!`、`assert_ne!`、`ensure!`、`bail!`、`panic!` 的词法出现次数，283 处变为 309 处，无单个用例减少。资源等待保持原 10 秒上界，统一放在 `ExecutionFixture::wait_for`，要求收到实际排空的终态。词法统计用于防漏，不能代替语义检查和运行。

| 独立目标 | 第一批原用例 | 关注点 |
|---|---:|---|
| `command_cell_contracts` | 6 | 原启动、单次结算、取消与作用域 |
| `resource_admission` | 1 | 真实占槽、排队回执与收尾后释放 |
| `tool_execution_contracts` | 29 | 原始调用、完整结果、输出、制品、分页与状态 |
| `task_runtime_contracts` | 7 | 原事务、身份、续跑与当前事实 |
| `recovery_contracts` | 4 | 失主、恢复顺序和未知效果 |

其余合同包含新增反例及从聊天、启动模块迁出的用例。较大私有模块按[布局表](private-test-layout.json)单独存放，保留模块名、子进程选择器和测试权限。运行 `python3 -B check_migration.py` 可将实际源码与原 2738 条测试声明重新比对。格式相关外键清单从 `registry_matches_format_11_content_foreign_keys` 更名为 `registry_matches_format_12_content_foreign_keys`。原始测试总数基于源码属性，实际执行数取决于平台、特性、显式忽略和宏展开。
