# Echo 会话按模型调用保存的本地验收

2026-12-14。沿用 [原 Goal](../goal.md) 和五份活动计划。Framework 基于 75547f09，CLI 基于 27c8f442。两仓包含本地修改。没有采用用户旧数据，没有操作 GUI、调整 SDK pin 或提交代码。

## 调用边界

同一提问可以触发多次模型调用。每次进入 `run_think` 新建输出缓冲。Echo 的 `TranscriptStore` 选择在本次调用内合并相邻、同请求、同块、同阶段、同原生坐标的文本片段。工具边界、已完成块和不同协议载荷分开保留。独立 Framework 存储默认维持原公开行为。直播仍读取原流，消息和窗口接收组装后的结果。缺失或冲突的身份不靠文本相似度推断。

实测一次提问，两次独立请求都使用同一块 ID 和相同起始序号。关库重开后依次得到用户消息、助手“我先查一下”及 tool_search 调用、带原调用 ID 的结果、助手“查到了🙂”。若连请求 ID、块 ID 和序号也全部复用，内容不同则拒绝冲突。同一调用也可包含独立的思考与正文块。普通对照在 Driver 结束处测量，此时产品层尚未发布回合终态，确认数为 0。另测真实回合结束状态到达后确认数为 1。已确认答案优先读消息头，未确认的原生消息再核验来源。

`PackedMessage` 的可选引用字段让超过 1,024 字节的块文本、思考文本和带原生块的助手正文复用原文本池。短内容仍可内联，普通展示文本沿用原 64 KiB 限额。保留原始与批准视图、签名、opaque、来源和工具参数各自的语义。未变更 DDL，未自动迁移。原生定位与批准校验按实际发布的块和状态保留。旧数据及直接写入低层日志的独立消费者不会被重新折叠。

## 固定输出，改变传输切分

每组在独立临时库驱动一次提问、两次模型调用和一次真实工具执行。末次调用有一块思考和一块正文，每块分别切成表列份数，10,000 组共 20,000 个片段。正文含换行和 Unicode。原写入基线包含首屏空正文读取修复，四组均完成读回，随后不变性断言按预期失败，退出 101。新实现四组逐表相等，正文与思考逐值核对。每格按改造前 → 改造后排列。

| 每块份数 | DB 重开 B | 索引 B，已计入 DB | SQLite 行变更 | Chat 提交事务 | 原生块数 | Driver ms |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 966656 → 835584 | 389120 → 389120 | 297 → 294 | 21 → 21 | 2 → 2 | 546 → 534 |
| 100 | 2293760 → 835584 | 720896 → 389120 | 1890 → 294 | 25 → 21 | 200 → 2 | 362 → 230 |
| 1000 | 14630912 → 835584 | 3731456 → 389120 | 16350 → 294 | 53 → 21 | 2000 → 2 | 1895 → 237 |
| 10000 | 138125312 → 835584 | 33927168 → 389120 | 160957 → 294 | 335 → 21 | 20000 → 2 | 26110 → 235 |

| 每块份数 | 结算时 WAL B | SHM B | 首屏及来源核验 ms | 重新开库 ms | 完整消息读回 ms |
|---:|---:|---:|---:|---:|---:|
| 1 | 3160072 → 2879912 | 32768 → 32768 | 6.07 → 5.675 | 2.388 → 2.284 | 2.673 → 2.197 |
| 100 | 4655632 → 2879912 | 32768 → 32768 | 2.039 → 1.772 | 2.287 → 2.352 | 4.894 → 2.284 |
| 1000 | 6015232 → 2863432 | 32768 → 32768 | 2.338 → 1.661 | 2.676 → 2.315 | 28.207 → 2.316 |
| 10000 | 8520192 → 2859312 | 32768 → 32768 | 2.298 → 1.391 | 2.792 → 2.278 | 207.084 → 2.244 |

四组连续运行的测试进程峰值 RSS 从 602,800,128 B 降至 109,707,264 B，每个版本在一个进程中依次跑四组，包含模拟模型、测试框架和 SQLite。行变更取原 SQLite 连接 total_changes 差值，含更新和删除。Chat 提交数取实际成功的单条及批量事务。两者均不代表操作系统物理写盘次数。开库与完整读回分开计时，均含系统页缓存。以上为单次本地测量，未将此前 130/58 ms 的不同样本混入。

流中另用只读连接抽样，10,000 组 native_anchor_index 从 20,010 降到 12，native_display_witness 从 20,004 降到 6。新四组流中最后可观察到的上述两类控制数均为 12 和 6，内容池内精确完整的思考与正文各一份。抽样有间隔，不能据此证明每个瞬间或每种外部适配器的行为。

## 规模、恢复与混压

统一新根验收与矩阵源码标识为 `ea9bd12b22eb95e03f41f16faaa45c51b29b5fac9327602d3957f297c89db798`。合成窗口 5,292,436 B，153 个样本，总计 1665.417 秒。耗时按各操作五次的最大值报告，独立进程使用新 SQLite owner，保留系统页缓存。

| 历史条数 | 准备 s | 首屏 ms | 深页 ms | 进程打开与业务恢复 ms | 窗口还原 ms | DB B | 索引 B | WAL B | SHM B | 托管文件 B |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1000 | 0.563 | 2.02 | 1.353 | 108.021 | 41.804 | 15069184 | 3977216 | 11268232 | 32768 | 0 |
| 10000 | 13.526 | 1.624 | 1.361 | 139.528 | 69.862 | 106065920 | 37019648 | 92217992 | 196608 | 0 |
| 100000 | 1634.771 | 1.643 | 1.9 | 133.705 | 41.115 | 1019133952 | 370704384 | 920556352 | 1802240 | 0 |

回环 HTTP 混压实际输入 5000 次，持久化 1 个完整思考块，模型调用 7 次，原始工具结果 1 次，HTTP 发送请求 3 次。首轮结算 0.419126 秒，后继结算 0.240776 秒，发送等待 0.015376 秒，子场景总计 0.897253 秒。原 15/10/20 秒预算通过。独立正确性用例另核对 5,000 次原始输入的 SHA、合并后完整内容及两次冷重开不重复发送。

## 功能和失败处置

- Framework 的 echo_agent 全特性库测试 1,659 项通过，3 项原有忽略。初次 1,658 项通过，联合提交测试误将中间 pending 记录当作唯一写入标志，真实退出 101。独立测试改为对插入和更新的所有目标 checkpoint 检查延迟外键，单独提交仍须因外键失败，两次成功追加分别产生一次最终修订，且没有未结算消息。未改事务实现。
- 规模矩阵完成后，1,894 个 Rust 与 Cargo 输入中只有 `echo-agent/src/agent/snapshot.rs` 的上述测试发生变化。矩阵按原切点保留。用同一应用程序重导出四组历史和预览等数据及三组普通工作数据，再次运行前端全量、类型检查与构建，见 wire4、ordinary3、web4-wire、web4-types、web4-build。应用生产二进制的输入未改动。

- AppCore 全库 2,454 通过，9 项原有忽略。Tauri Rust 库 206 通过，5 项原有忽略。SQLite 窗口、会话及历史集成共 9 项通过。显式执行新根验收、备份恢复、原规模矩阵和导出用例，保留各自选择器。
- 前端以此次实际 Rust 输出运行，1,539 项通过，4 项原有跳过。TypeScript、Vite 构建和本轮修改的三份前端测试文件 ESLint 通过。GUI 资格限无窗口命令和前端测试。IM 使用本地 HTTP，cron 使用受控重复触发。
- 首轮缺失 content 的错误按 Message 的 Empty 合同修复。128 片用例原有批量提交断言按新要求改为普通片段零批量提交和一次完整正文。5,000 片原始值和哈希改在模型边界核对。窗口、原始参数、权限、人工确认、取消、工具真实结果、跨会话、Side、Fork、未知状态、外键和坏包检查保留。
- AppCore 首轮 14 项失败。格式 10 夹具、旧投影表和具体存储类型转换改用格式 11 真实接口。冷启动测试拦截读取时继续转发联合事务。普通助手取消隐式 Critic 后按真实分类及回答核对调用。原终态与 owner 断言保留。暂停测试用真实 pending 状态匹配物理 owner。恢复用例按应用快照校验。旧文本过早转引用造成的首屏回归已修复。
- 前端旧分页夹具已对齐 listPage、Side 列表和按需恢复。首次历史导出触发测试线程栈溢出，保留原 SIGABRT。使用 RUST_MIN_STACK=33554432 重开测试进程后取得真实导出，未改生产栈或计时预算。
- 没有自动操作桌面、连接真实模型或手机，未执行 SDK Host、线上、发布和 main CI 验收。工作树保持未提交。项目自有代码复核集中在块身份、原始与批准数据、展示门禁、原始 owner、权限和恢复，不代表第三方依赖风险清零。

## 复查

证据位于主根 `.echo-semantic/local/stream-20261214-r01/`。前后程序为 before.bin 与 final2.bin，对应 SHA256 为 `8a25431a56038e2d3fa15e6c51a605226201fadb3b513e6f05bac746a252fa96`、`baa891b5f7a85f7bba727067b3da8569a501802ca711a6249c94e5c291755cba`。实际命令、日志和退出码分别见同名前缀的 cmd、log、exit。主要对照为 pre-rss、final2-splits，流中观察见 observe-before 和 observe-final2。新根和矩阵详见 acceptance-final2/acceptance-report.json 与 performance-final2/performance-report.json。正文确认另见 final2.log，终端混压见 final2-http.log。错误命令及先前失败只代表对应切点。

在 CLI 仓使用独立 CARGO_TARGET_DIR、EKO_DATA_DIR 和 TMPDIR，关闭增量构建及 dev/test 调试信息，限制编译并发 5。执行 `cargo test --locked -p echo-agent-app-core --features channels,test-utils --lib -- stream_storage --nocapture --test-threads=1`。重测单进程 RSS 时直接对测试二进制使用 `/usr/bin/time -l` 及过滤器 `transport_granularity`。

## 各表行数

独立新库的结算和关库重开读数一致。前四列为原写入，末列为新写入的四组共同值。仅列 Echo 业务表。

| 表 | 1 | 100 | 1,000 | 10,000 | 改造后各组 |
|---|---:|---:|---:|---:|---:|
| `echo_agent_agent_group` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_agent_inbox_target` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_change_entry` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_chat_change` | 21 | 219 | 2019 | 20019 | 21 |
| `echo_agent_chat_control` | 23 | 419 | 4019 | 40019 | 23 |
| `echo_agent_chat_publication` | 16 | 412 | 4012 | 40012 | 16 |
| `echo_agent_chat_turn` | 1 | 1 | 1 | 1 | 1 |
| `echo_agent_chat_usage` | 5 | 5 | 5 | 5 | 5 |
| `echo_agent_content_blob` | 121 | 720 | 6148 | 60430 | 120 |
| `echo_agent_content_hash_window` | 2 | 2 | 6 | 49 | 0 |
| `echo_agent_conversation` | 1 | 1 | 1 | 1 | 1 |
| `echo_agent_conversation_delete_operation` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_conversation_handoff` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_conversation_visibility` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_database_metadata` | 1 | 1 | 1 | 1 | 1 |
| `echo_agent_delivery` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_delivery_attempt` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_evidence_candidate` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_im_output` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_internal_turn_message` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_internal_turn_receipt` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_memory_kv` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_memory_kv_fts` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_memory_kv_fts_config` | 1 | 1 | 1 | 1 | 1 |
| `echo_agent_memory_kv_fts_content` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_memory_kv_fts_data` | 2 | 2 | 2 | 2 | 2 |
| `echo_agent_memory_kv_fts_docsize` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_memory_kv_fts_idx` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_memory_kv_head` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_message` | 4 | 4 | 4 | 4 | 4 |
| `echo_agent_mutation_operation` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_review_operation` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_runtime_checkpoint` | 1 | 1 | 1 | 1 | 1 |
| `echo_agent_runtime_checkpoint_message` | 6 | 6 | 6 | 6 | 6 |
| `echo_agent_runtime_scope` | 1 | 1 | 1 | 1 | 1 |
| `echo_agent_schedule` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_schedule_occurrence` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_task_operation_receipt` | 8 | 8 | 8 | 8 | 8 |
| `echo_agent_task_record` | 16 | 16 | 16 | 16 | 16 |
| `echo_agent_task_run` | 1 | 1 | 1 | 1 | 1 |
| `echo_agent_tool_execution` | 1 | 1 | 1 | 1 | 1 |
| `echo_agent_tool_output_chunk` | 3 | 3 | 3 | 3 | 3 |
| `echo_agent_trace_event` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_trace_run` | 0 | 0 | 0 | 0 | 0 |
| `echo_agent_work_todo` | 0 | 0 | 0 | 0 | 0 |
