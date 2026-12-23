# R04 薄宿主与通用执行内核重构进度

## R04 主线交付

R04-00 至 R04-15 依照[原计划](plan.md)执行，当前结论见[交付报告](delivery.md)、[最终验证](qualification-after.json)、[性能与恢复](performance.md)和[独立备份](backup.md)。[删除门槛](deletion-gate.md)与[前后调用核查](compatibility-removal.md)分开保留。[续接记录](resumption.md)和[验证台账](validation-20261222.json)含原始失败及复验。框架、应用与官网合并提交和对应 CI 见[主线核对](mainline.json)。本轮没有发布、部署或迁移用户数据。

## 原始交接快照

以下为续接之前保留的现场。暂停状态和未完成项只描述当时的版本。

---

**2026-12-22 交接，已按用户要求暂停实施。** 仅保留本地工作树，未暂存、提交、推送、合并或发布。交接时所有已派发工作均已结束，未见 R04 验证进程。21 次带开始记录的验证均有结束时间和退出码，其中 15 次退出 0，6 次退出 101。另有 3 次先前完成的清理。交接阶段没有新开构建、重跑测试、清理、回退或变更源码。

读 [续接说明](continuation-prompt.md) 可定位本机资料和后续步骤。任务原文已完整复制到 [plan.md](plan.md)，SHA-256 为 `abb5af498891abe65e427a1fc6b95908afceba7a3ca34031fb9e3ce993d15cc2`。本目录上一级的进度、验收和备份属于 R03 或更早阶段。

**当前最重要的限制**　执行机制已部分接入，应用数据库版本仍为 11。工具头已经切换为 `echo_product_tool_execution`，多数业务读写、盘点、备份相关查询以及旧测试仍使用原名。正式格式 12 尚未交付。现阶段只可用隔离的空根进行后续验证，不可将这份中间态用于现有用户库。

## 工作区与变更归属

根目录为顶层仓库主目录。以下是本地 Git 事实，没有刷新远端。表中改动包括未跟踪文件，均为工作树内容。顶层两个子仓显示内容变化，子模块指针未变。

| 仓库 | 交接 HEAD | 检出与文件状态 |
|---|---|---|
| 顶层 | `37c1cf3be46cdfb5c10aa7b6b204075dddc1e5bd` | main，R04 目录原有 14 个新文件，本次补充两份交接文档 |
| echo-agent | `518897705f382adc3025fe4da3ac759e87efbe35` | detached HEAD，12 个已跟踪文件修改，11 个新文件 |
| echo-agent-cli | `8e52397f99c5374b21d52ceadee6a67e24fdc05c` | detached HEAD，16 个已跟踪文件修改，13 个新文件 |
| echo-agent-sdk | `388fb08463bb891883b45454eef8bfeed3c2e4ea` | detached HEAD，干净，未改框架 pin |
| echo-website | `ae7f5129023cc793ec7786e58ba2586c1933dc0e` | detached HEAD，干净，未同步本轮变动 |

[冻结清单](R04-inputs.json)保存实际 HEAD、树、依赖锁、工具链及原计划基线。计划所列 `e1665d63`、`631da490`、`dcd7fd4`、`d72e6e3` 均可在本机解析，与检出提交历史不同。框架、官网树相同，顶层只差四个子仓指针。CLI 从计划基线到实际提交多出的 15 个文件已包含在归档和设置页提交中。开始时没有未提交 UI。交接时这些文件与所有冻结锁文件的摘要仍相符。后续改动 AppState 或 Tauri 调用方须保留归档删除和旧标记清理行为，不能按计划旧 SHA 回退。

## R04-00 至 R04-15

下表中框架路径相对 `echo-agent/`，应用源码路径相对 `echo-agent-cli/echo-agent-app-core/src/`。验证编号对应下方原始记录。静态盘点、实现、编译、实际测试和交付分开说明。

| 工作包 | 实际状态与变更 | 验证依据 | 已知问题、未完成事项与下次操作 |
|---|---|---|---|
| R04-00 输入冻结 | **完成**。已保存计划、[输入](R04-inputs.json)、[职责表](owner-matrix.md)、[删除门槛](compatibility-removal.md)和[基线](baseline.md) | `baseline-app` 在干净提交归档通过 6+4 项。交接重新核对 HEAD、锁和 UI 摘要 | 该基线早于改动。续接先核对本文的未提交文件清单和新增内容，保留其他会话后续修改 |
| R04-01 新存储模型 | **设计已交付，应用落地未闭合**。[执行 DDL](execution.sql)、[产品 DDL 草案](product.sql)、[事务合同](transaction-contract.md)、[框架 ADR 0127](../../../../../echo-agent/docs/adr/0127-execution-kernel.md) 已写 | 两组草案曾在空内存库执行，含 SQLite 内部及 FTS 对象的表计数 51，外键检查为空、完整性 ok。执行 DDL 与框架文件逐字节相同。该检查只有当时终端输出 | 格式仍为 11，草案工具列与实现不一致。先明确实际 schema、两个写入者和恢复合同，再从真实空根建库提取并比对 DDL |
| R04-02 CommandCell 框架化 | **框架实现及定向验证完成**。`echo-core/src/tools/cell.rs` 和 `echo-orchestration/src/tasks/command_cell.rs` 在原管理器加入按 owner 取消、持久准备与启动、观察租约、排空和异常终态。新增框架合同文件 | `cells-fw-07/08/09` 分别为 6 项独立合同、46 项单元测试和定向 Clippy 通过 | 原始继承管道超时与 Clippy 失败均保留。后续使用最终框架、CLI 同源重验，补失主后产品投影与失败债务检查 |
| R04-03 工具执行通用层 | **主体已实现，定向通过**。`echo-core/src/tools/tool_execution.rs` 管批量、预算、UTF-8 分页、结果和效果分类。`echo-state/src/sqlite/tool_execution.rs` 管调用、分块、结果与恢复 | `tools-fw-01` 4 项通过，含回滚、跨来源游标、行上限、效果未知 | 复核原 ReAct 执行路径、artifact 读取职责及同一逻辑调用在缓存、拒绝和未知时的投影。未对最终组合做完整验证 |
| R04-04 CLI 边界盘点 | **完成**。[边界报告](boundaries.md)、[调用清单](callers.json)、[生成脚本](inventory_callers.py) | 冻结版重建一致。盘点报告记录 176 个 AppState 非测试方法、436 处直接生产调用、48 个文件 | 仅静态基线，23 个未发现直接生产调用的方法仍须排查宏、示例及其他消费者。迁移后重查实际调用 |
| R04-05 测试组织设计 | **完成**。[迁移设计](test-migration.md)、[清单](test-inventory.json)、[统计脚本](inventory_tests.py) | 冻结 CLI 411 个 Rust 文件、2,738 个显式测试声明、961 个独立 cfg(test) 属性。曾与归档交叉核对 | 源码数量不等于 Cargo 实际运行数。最终用例索引和特性支持范围待重建 |
| R04-06 CLI 命令适配 | **主体已接，联合运行待验**。`tasks/task_runtime/command_cells.rs` 改用框架 prepare_persisted、drain_retained、cancel_in_scope，保留权限、Run/Chat 归属、watch 交付与修复。37 项原测试移入同名子目录 | `cells-cli-01` 42 项通过，扩大后失败，`04/05` 单例及 51 项重跑通过 | 通过的副本单独加了建执行表补丁。正式路径已在 business_tables/mod.rs 初始化，未以同等范围重跑。核对丢失回执的 Run/Chat 终态与重启 |
| R04-07 CLI 工具适配 | **主体已接，存在数据库断点**。`tool_execution.rs` 和 `tool_execution_projection.rs` 消费框架接口，保留产品详情与历史、作用域及备份引用。原测试分离为 4 个子文件 | `tools-cli-01` 49 项通过。只覆盖两个库内模块 | 原内容盘点和跨模块 SQL 仍指向旧头和分块表。对齐字段、损坏注入、备份、删除和未知效果，验证完整调用链 |
| R04-08 TaskRuntime 租约 | **部分完成**。新增框架 execution、lifecycle、llm/admission 和 SQLite 执行库。接入模型尝试、Subagent 事务、进程代次、资源保有、取消注册、续跑代次及恢复。CLI 保留配额政策、业务状态和独占根准入 | `kernel-02` 5 项在早期副本通过。`combined-02` 对当时的组合做了 check | 缺最终模型 EOF、取消、失主、并发续跑、原资源释放和冷启动的联合运行证据。查未知效果、旧产品物理意图、重试边界及新增合同 |
| R04-09 测试迁移 | **已写候选，未验收**。5 个集成目标和 3 个共享夹具。52 个声明含 47 个同名迁移候选及 5 个新增场景，原用例仍保留 | 交接清单报告 8 文件 rustfmt 通过。未见这 8 个文件的 Cargo 编译或执行记录 | 新旧 SQL 名称混用。先对齐生产与测试，再按下面的迁移索引逐项比对原断言、故障注入、时间和覆盖，验证后移除重复项。其余 3 个集成目标及 wire_fixture 未写 |
| R04-10 通用事件原语 | **已盘点，尚未实现**。ChatEventLog、journal、event、projection 没有本轮迁移变更 | 只有冻结版静态入口，无新合同 | 在同一原始日志上提取流身份、代次、递增、游标重置与回放窗口。保留产品 HITL、发布、保留、压缩及 GUI 格式 |
| R04-11 AppState 收缩 | **未实施**。当前 `state/app_state.rs` 仍为 7,481 行，`composition.rs` 未改 | 只有 R04-04 调用分析 | 串行将方法体迁入领域服务，迁移 Tauri、IM、调度和测试调用，复查所有实现块与对外 API，留组合、生命周期和切换协调 |
| R04-12 删除兼容路径 | **未实施，删除门槛未满足**。file_store、current_records 别名和旧 scheduler 接口仍在 | 盘点显示 FileTaskStore 有 30 处直接生产调用，承担实际 SQL 查询 | 先迁 SQL 分页、墓碑、作用域、代次和原始输入校验，迁调度测试。满足计划八项门槛后再删旧入口并复验，禁止提前删文件 |
| R04-13 统一功能验收 | **未运行完整矩阵**。已有分包定向结果及一次联合编译 | 下方台账，未覆盖交接树全量 | 从真实空根跑新库、回放、命令、工具、资源、通知恢复、备份还原和组合根，随后跑适用全矩阵。保留首个失败和重跑 |
| R04-14 性能与恢复 | **未运行**。本轮没有规模报告 | 现有日志的 time 数据包含编译，不能作性能验收。R03 历史数据不能沿用 | 同源、安静、串行测 1k/10k/100k Run、5,000 事件、工具大输出、长命令、冷恢复和多工作区，记录 RSS、写事务与写放大 |
| R04-15 文档与备份 | **部分完成**。已有设计、ADR、清单、本交接和短期证据目录 | 交接核对源码和日志。尚无最终交付包或解压核对 | 更新应用 ADR、正式 DDL、索引、删除清单、中文文档、示例及官网，按最后通过的源码生成可解压源码和规划备份，逐文件核对。未做远端交付 |

## 必须先处理的断点

1. **版本和旧库保护。** `state/transcript/mod.rs` 中 `FORMAT_VERSION` 仍为 11，`state/business_schema.rs` 已将 `EXECUTION_DDL` 放入应用 schema 注册。旧应用库可能因表缺失被拒绝。独立核心路径也能由 `ensure_*` 建表。新格式只用于空根，先在合成旧库验证拒绝前后文件不变。需要核对 `state/sqlite.rs`、`TranscriptStore::open`、只读发现、删除、重开、备份和恢复各路径。框架自身格式仍为 10，不能把独立消费者一并改版。
2. **产品表与索引。** `product.sql` 中的独立 Goal 表尚未接线。当前 `tasks/task_runtime/business_tables/{mod,store}.rs` 仍把 goal_content_id、goal_revision 放在 echo_agent_task_run。Run、Todo、回执、审核、会话和聊天表多为旧名。新测试 `tests/task_runtime_contracts.rs` 已查询 echo_product_task_operation_receipt，当前生产表为 echo_agent_task_operation_receipt。首要核对原子提交、读回、缺行损坏、列表查询和规模夹具，不能用第二份记录兜底。
3. **工具详情、内容池与快照。** 产品草案仍写 execution_id，实际产品头使用 invocation_key 去重，以 detail_ref 关联框架 execution_id。旧分块列 detail_ref、stream_kind、text_bytes、payload_content_id 对应新执行表的 execution_id、stream_id、byte_length、content_ref，另有 byte_offset 和 is_terminal。优先核对 `state/content_inventory.rs` 的引用集合、活动引用和 codec，`tasks/task_runtime/restore_validation.rs`、`application_backup.rs`、`state/business_schema_tests.rs`、`tests/support/architecture_fixtures.rs`、`chat_resources.rs` 和各故障注入 SQL。框架通用字节编码 `execution-bytes-v1` 也要纳入核查。两个读者需在同一快照得出一致结果。不得直接在应用生产 SQL 中写执行表。
4. **调度与通知。** `echo-state/src/delivery.rs`、`echo-orchestration/src/scheduler/{definition_sqlite,schedule_sqlite,runner}.rs` 仍按 echo_agent_delivery、echo_agent_delivery_attempt、echo_agent_schedule、echo_agent_schedule_occurrence 工作。应用 `scheduler/schedule_sqlite.rs` 重导出通用入口，另有独立 ChatEventLog、AgentRouter、Weixin 和恢复查询。产品表绑定方案尚未落地。复用原 claim、CAS 和事务，不复制调度器。处理通用存储与产品表的归属时保留原作用域、独立框架消费者和已开始效果未知不重发的约束。
5. **未知效果和收尾。** `echo-state/src/sqlite/tool_execution.rs::finish_in` 在效果为 Unknown 时将执行置 unknown，应用 `tool_execution.rs` 仍按 ToolExecutionStatus::from(result) 写摘要。可能存在失败类别掩盖效果未知的差异，需用实际写入和重开验证。Subagent 失主恢复仍可在会话层记 Interrupted，需区分调用中断与效果未知。检查 `ModelAttempt::drop`、模型重试、命令终态提交失败、取消与管道 EOF 的先后，验证同进程重开不误收活跃租约。上述为源码核查事项，未宣称已出现线上故障。
6. **事件和组合根。** 现有入口包括 `chat_event_log/projection.rs::stream_id`、`validate_event_stream_identity`、`journal.rs::address_from_stream_id`、`replay_for_generation`、`chat_event_store.rs::replay_window_bound` 与 `append_stream_changes`。保留同一快照的 head、retained floor、返回首条位置、截断和代次重置语义。AppState 另有 `manual_compression.rs`、`state/workspace_service.rs` 中的实现及 AgentControlAppOps，详细位置见 [边界分析](boundaries.md)。

## 本机验证证据

证据根为 `.worktrees/r04-local-20261221/`，相对工作区根。它是被 Git 忽略的本地目录。不要删除或覆盖。原始日志目录（本地 `.worktrees/r04-local-20261221/logs`）含命令、开始与结束时间、磁盘记录、退出码、原始输出及部分源码清单。按同名 `.cmd` 确认工作目录和参数。多个结果对应不同的隔离副本和重复选择器，不能相加成最终通过数。

- `src/` 是原始 Git 归档。其余 `focus-src/`、`cell-src/`、`tools-src/` 和 `combined-src/` 是分阶段验证输入。当前主目录是接续实现来源。禁止用这些副本覆盖主树。
- `cells-cli-01/02/04/05.open-bridge.patch` 分别保留在日志目录。该系列在副本的 store/runtime.rs 补了 ensure_execution_schema，主目录的注册点是 business_tables/mod.rs。分包测试不能替代正式接线复验。
- `combined-02` 于 2026-12-21 10:11:02 UTC 自然退出 0，执行 `cargo check -p echo-agent-app-core --locked --features channels,test-utils --tests`。其 44 文件清单（本地 `.worktrees/r04-local-20261221/logs/combined-02.json`） 与交接树对应文件哈希全部一致，另有 R04-09 的 8 个新文件。未运行联合测试，也未对这 8 个文件做 Cargo 检查。
- 早期 `kernel-02` 后执行库继续修改，`tools-cli-01` 和 `cells-fw-09` 等输入也与联合版本存在差异。怀疑版本问题时以每批 `.sources`、`.json`、原日志和实际文件哈希核对。此前工具链为 macOS aarch64、rustc 1.99.1。核查时磁盘约 60 GiB 可用。
- 早先 `baseline-clean`、`cells-cli-clean`、`cells-fw-clean` 均退出 0。保留的 target 为 `combined`、`kernel`、`tools-cli`、`tools-fw` 各自目录下的 target，约 640 MiB、428 MiB、1.8 GiB、430 MiB。交接未清理。后续按根指南确认归属、保全、无读取者后处理，不能复用或清理他人目录。
- 日志目录在交接时有 166 个普通文件。按文件名排序，对每个文件写成“内容 SHA-256、两个空格、文件名、换行”的 UTF-8 字符串，拼接再取 SHA-256 为 `737ba8c7dfd2870dfb6f95cc000378c58e315bea0dafcc21792ec2e080f12da8`。后续新增验证使用新目录，便于保留原证据。

### 原始失败与复验

| 原始日志 | 真实失败，均退出 101 | 后续记录 |
|---|---|---|
| `kernel-01.log` | E0277，rusqlite 缺少 u64 的 FromSql / ToSql，6 处编译错误 | 改为带范围检查的整数转换，kernel-02 通过 5 项 |
| `cells-fw-02.log` | 继承管道排空期间停止命令，原合同返回 Elapsed(())，4 过 1 败 | cells-fw-03 通过 5 项，后续 07 扩展至 6 项 |
| `cells-fw-04.log` | scheduler/timezone.rs 第 443 行触发 manual_is_multiple_of，严格 Clippy 未过 | 原取模判断改为 is_multiple_of，06 和 09 定向通过，未放宽检查 |
| `cells-cli-02.log` | 扩大项目环境回归后 50 过 1 败，project_environment_tests.rs 第 886 行 terminal 断言失败 | 03 单项复现，04 与 05 通过 |
| `cells-cli-03.log` | cancelled_scoped_cell_retains_original_guard_until_physical_receipt 精确单例仍失败 | 04 精确单例通过，05 同范围 51 项通过。使用前述独立建表补丁 |
| `combined-01.log` | E0616，CLI 直接读取 ExecutionResources 私有 state | 框架增加 is_active_and_confirmed，CLI 改用该方法，combined-02 编译检查通过 |

### 验证命令台账

依据各批次实际文件生成。编号链接到原始输出，命令链接到完整参数、源码副本、目标目录和工具链。通过数保持原测试目标的顺序。编译和静态检查未折算成测试数。

| 编号 | UTC 开始 / 结束（2026-12-21） | 退出码 | 范围及结果 | 原始日志 SHA-256 |
|---|---|---:|---|---|
| `baseline-app.log` | 08:32:45 / 08:39:58 | `baseline-app.exit` | architecture_contracts / architecture_queries（本地 `.worktrees/r04-local-20261221/logs/baseline-app.cmd`），6 过 0 败 0 忽略、4 过 0 败 0 忽略 | `097920e4ee9e75efc213dae8b3567a5bd37baa168ff0194d636d55c31fac7279` |
| `kernel-01.log` | 08:58:25 / 08:59:01 | 101（本地 `.worktrees/r04-local-20261221/logs/kernel-01.exit`） | execution_store_contract（本地 `.worktrees/r04-local-20261221/logs/kernel-01.cmd`），编译失败，未运行用例 | `132d738a488e973963ada226a87882412c6136fd7f6a4c5100a578f1034f9db2` |
| `kernel-02.log` | 08:59:51 / 09:00:12 | `kernel-02.exit` | execution_store_contract（本地 `.worktrees/r04-local-20261221/logs/kernel-02.cmd`），5 过 0 败 0 忽略 | `bc1a69be85734506f73deab7a3988d061cfdbfb919e444956d3805bcf5ad0c1d` |
| `cells-fw-01.log` | 09:02:42 / 09:04:17 | `cells-fw-01.exit` | 库内筛选（本地 `.worktrees/r04-local-20261221/logs/cells-fw-01.cmd`），46 过 0 败 0 忽略 | `5a9428ba9408114133e91e61d0829405d055c484ef6bdb4e7c4f426045571fd7` |
| `cells-fw-02.log` | 09:06:49 / 09:07:09 | 101（本地 `.worktrees/r04-local-20261221/logs/cells-fw-02.exit`） | command_cell_contracts（本地 `.worktrees/r04-local-20261221/logs/cells-fw-02.cmd`），4 过 1 败 0 忽略 | `21c2aac3a5eed6efa34112c5b18ebb2191241c4fcb9dcde3be587182ce607360` |
| `cells-fw-03.log` | 09:08:45 / 09:09:00 | `cells-fw-03.exit` | command_cell_contracts（本地 `.worktrees/r04-local-20261221/logs/cells-fw-03.cmd`），5 过 0 败 0 忽略 | `fe6aa205c1c971c3b4a0dbe25578917787deadaa72ba66adc65ac44614c3789a` |
| `cells-fw-04.log` | 09:09:37 / 09:10:01 | 101（本地 `.worktrees/r04-local-20261221/logs/cells-fw-04.exit`） | echo_orchestration Clippy（本地 `.worktrees/r04-local-20261221/logs/cells-fw-04.cmd`），失败 | `7aed96750c0723aecbcfbe33114e224b2a73cf722dfedd3eb47b4d3852e39d04` |
| `cells-fw-05.log` | 09:10:35 / 09:11:19 | `cells-fw-05.exit` | 库内筛选（本地 `.worktrees/r04-local-20261221/logs/cells-fw-05.cmd`），46 过 0 败 0 忽略 | `86032ccb4804ad8210336e9cba58aee06d3fb4f110085a2295f3f40c36220245` |
| `cells-cli-01.log` | 09:17:27 / 09:28:56 | `cells-cli-01.exit` | 库内筛选（本地 `.worktrees/r04-local-20261221/logs/cells-cli-01.cmd`），42 过 0 败 0 忽略 | `e9271af1b69e5b4a1043f59a0b8600f1fc7a3679e962802f8dfe970b10d608d6` |
| `tools-fw-01.log` | 09:25:27 / 09:26:31 | `tools-fw-01.exit` | tool_execution_contract（本地 `.worktrees/r04-local-20261221/logs/tools-fw-01.cmd`），4 过 0 败 0 忽略 | `17f3973145cd0ddeda5efcb2760f6ab8f204feaf0e125a0204b39f1ce139b1a9` |
| `tools-cli-01.log` | 09:27:34 / 09:42:22 | `tools-cli-01.exit` | 库内筛选（本地 `.worktrees/r04-local-20261221/logs/tools-cli-01.cmd`），49 过 0 败 0 忽略 | `1c0bb51da4ef781ca5c1733d2d9c7af5804a50d62689a07162e6e9ca59b34aae` |
| `cells-fw-06.log` | 09:29:36 / 09:29:49 | `cells-fw-06.exit` | echo_orchestration Clippy（本地 `.worktrees/r04-local-20261221/logs/cells-fw-06.cmd`），通过 | `3101513ed46e85bc33ec29ec8e7f7901cbcb1319a36b8a07fb6d76ca6cbe6dae` |
| `cells-cli-02.log` | 09:30:43 / 09:42:55 | 101（本地 `.worktrees/r04-local-20261221/logs/cells-cli-02.exit`） | 库内筛选（本地 `.worktrees/r04-local-20261221/logs/cells-cli-02.cmd`），50 过 1 败 0 忽略 | `c119d9de83edba54fba5c429d80d0761c122adabe76ec29959deae623a71f217` |
| `cells-cli-03.log` | 09:47:07 / 09:47:10 | 101（本地 `.worktrees/r04-local-20261221/logs/cells-cli-03.exit`） | 库内筛选（本地 `.worktrees/r04-local-20261221/logs/cells-cli-03.cmd`），0 过 1 败 0 忽略 | `a05c6134140f2db4229707992da5d44bc569480cf5952ceb43c01774a69f1858` |
| `cells-cli-04.log` | 09:48:43 / 09:56:51 | `cells-cli-04.exit` | 库内筛选（本地 `.worktrees/r04-local-20261221/logs/cells-cli-04.cmd`），1 过 0 败 0 忽略 | `34c93bdec8b649da8025c556cd794066ec76d476635aa7a70be7f299cdc1547f` |
| `cells-cli-05.log` | 09:56:51 / 09:57:09 | `cells-cli-05.exit` | 库内筛选（本地 `.worktrees/r04-local-20261221/logs/cells-cli-05.cmd`），51 过 0 败 0 忽略 | `2f90843127081946cd3195ce364dfb5cdeead60d28b1e7c61093de0d897aa3ba` |
| `cells-fw-07.log` | 10:00:24 / 10:00:39 | `cells-fw-07.exit` | command_cell_contracts（本地 `.worktrees/r04-local-20261221/logs/cells-fw-07.cmd`），6 过 0 败 0 忽略 | `1be4d0dc9995cb961c61dac7791657fbf80cc5004f238c0c9a5b37e576c2787a` |
| `cells-fw-08.log` | 10:00:39 / 10:01:29 | `cells-fw-08.exit` | 库内筛选（本地 `.worktrees/r04-local-20261221/logs/cells-fw-08.cmd`），46 过 0 败 0 忽略 | `ae650de55ff2c2b407964f27fd4c79d03ed6f652db86d5b0ea3e0d81efad140a` |
| `combined-01.log` | 10:00:47 / 10:05:50 | 101（本地 `.worktrees/r04-local-20261221/logs/combined-01.exit`） | 应用核心及测试编译（本地 `.worktrees/r04-local-20261221/logs/combined-01.cmd`），失败 | `e37663f69851a7d1e17aeeb8c05a48dc56762bc84a89587322a412f1c591e6e8` |
| `cells-fw-09.log` | 10:01:30 / 10:01:43 | `cells-fw-09.exit` | echo_orchestration Clippy（本地 `.worktrees/r04-local-20261221/logs/cells-fw-09.cmd`），通过 | `898bb7ab7c1faafb9fe0a10ad1ba34b29c1ff5adc56117419245fa69a4999e0e` |
| `combined-02.log` | 10:06:42 / 10:11:02 | `combined-02.exit` | 应用核心及测试编译（本地 `.worktrees/r04-local-20261221/logs/combined-02.cmd`），通过 | `e85c03cf4f75af7e6d09211515575e2276d36d4790bc5ae5fcfaa059ae08f5ed` |

### R04-09 迁移对照

下列名称来自本机测试交接单（本地 `.worktrees/r04-local-20261221/test-handoff.md`）。旧用例仍在。迁移完成前核对行为和断言，避免重复计数或丢失私有不变量。目录相对 `echo-agent-cli/echo-agent-app-core`。

- `src/tasks/task_runtime/command_cells/tests.rs` → `tests/command_cell_contracts.rs`，6 项。`task_runtime_store_fallback_records_one_start_and_one_finish`、`ordinary_chat_cell_uses_exact_conversation_and_root_message_journal`、`ordinary_chat_rejects_missing_owner_identity_before_process_start`、`phase_one_cancels_long_cell_before_operation_join`、`concurrent_shutdown_callers_share_one_stable_framework_settlement`、`duplicate_run_ids_in_two_workspaces_cannot_cross_write`
- `src/tasks/task_runtime/command_cells/tests.rs` → `tests/resource_admission.rs`，1 项。`occupied_product_slot_returns_recoverable_receipts_for_chat_and_run`
- `src/tasks/task_runtime/store/tests.rs` → `tests/task_runtime_contracts.rs`，7 项。`transition_run_appends_status_event_atomically`、`run_goal_update_rejects_stale_revision_without_an_event`、`competing_user_resumes_have_one_cas_winner`、`resume_task_run_transitions_paused_to_running`、`expected_resume_and_run_turn_claim_commit_in_one_frame`、`idle_long_horizon_run_accepts_pause_resume_and_cancel`、`cancelled_registration_drop_only_releases_in_memory_ownership`
- `src/tasks/task_runtime/store/tests.rs` → `tests/recovery_contracts.rs`，3 项。`boot_recovery_settles_planless_conversation_turn_without_deadlock`、`cold_ownerless_run_is_interrupted_and_requires_new_run`、`boot_recovery_rejects_finished_metadata_without_original_result`
- `src/tool_execution/tests.rs` → `tests/tool_execution_contracts.rs`，23 项。`detail_binding_rejects_other_database_conversation_and_cross_scope_cursors`、`start_commits_complete_parent_and_canonical_invocation_under_immediate_foreign_keys`、`invocation_chunk_failure_rolls_back_new_head_and_all_parts_before_retry_and_replay`、`display_manifest_defers_large_arguments_and_envelope_without_faking_an_empty_result`、`failed_terminal_head_update_rolls_back_every_canonical_part_then_retries_once`、`missing_terminal_body_rows_are_errors_instead_of_complete_empty_pages`、`two_repository_handles_admit_one_identity_and_never_recover_a_live_writer`、`ten_megabyte_result_has_one_body_and_bounded_pages_with_unrelated_settled_history`、`canonical_invocation_and_rich_result_survive_reopen`、`typed_failure_category_controls_terminal_status`、`replay_is_idempotent_but_identity_conflicts_fail_closed`、`compact_result_pages_preserve_full_text_with_strict_budget`、`running_stream_trace_is_paged_without_becoming_a_terminal_result`、`duplicate_replays_do_not_duplicate_chunks_or_terminal_rows`、`oversized_inline_result_is_chunked_and_never_truncated`、`artifact_reference_keeps_the_body_out_of_the_head_and_pages_it`、`page_budget_boundaries_do_not_report_a_remainder_as_complete`、`active_conversation_cannot_be_removed`、`identical_tool_identity_is_isolated_by_workspace`、`workspace_removal_keeps_other_workspace_tool_projection`、`production_database_owner_is_the_only_authority`、`multibyte_utf8_and_control_bytes_survive_chunk_and_page_boundaries`、`failed_exit_and_unknown_status_are_readable_without_fabricated_success`
- `src/tool_execution/tests.rs` → `tests/recovery_contracts.rs`，1 项。`restart_marks_running_execution_interrupted_and_terminal_replay_corrects_it`
- `src/tool_execution_projection/tests.rs` → `tests/tool_execution_contracts.rs`，6 项。`agent_projection_preserves_rewrite_and_rich_failure`、`agent_stream_notifications_do_not_write_tool_body`、`runtime_tool_output_notification_preserves_the_saved_owner`、`unowned_child_start_notification_does_not_create_a_tool_row`、`parent_terminal_notification_cannot_settle_a_physical_tool`、`duplicate_subagent_observers_do_not_reemit_the_same_projection`

新增场景包括以下 5 项。

- `tests/command_cell_contracts.rs` · `request_cancel_signals_active_driver_and_drains_original_cell_only`
- `tests/resource_admission.rs` · `queued_cancellation_and_timeout_cannot_start_or_release_another_workspace`
- `tests/task_runtime_contracts.rs` · `active_driver_owns_cancellation_until_drop_and_orphan_recovery`
- `tests/recovery_contracts.rs` · `failed_notification_preserves_started_and_completed_attempts_across_reopen`
- `tests/recovery_contracts.rs` · `previous_process_tool_effect_stays_unknown_in_both_recovery_orders`

通知用例使用模拟传输端，仍需 channels。新目标中有进程级配额和真实子进程测试，复验时保留原选择器与预算。后续清理旧模块时注意 command_cells 的私有诊断、store 的输入恢复辅助方法、工具测试导入和 projection 子模块。

## 交接源码清单

下列 52 个工作树文件按仓库列出，路径相对各仓根目录。M 为已跟踪修改，U 为未跟踪。44 项属于 combined-02 的改动清单，8 项为该次检查后新增。用摘要识别当前输入，不能据此推断已通过完整测试。

### echo-agent

| 工作树 | 相对路径 | combined-02 | SHA-256 |
|---|---|---|---|
| M | `echo-core/src/lib.rs` | 一致 | `bdbf964142ecb0dd8860e798c0ff8369d5f49da2bc569112f339db4ad2a9120c` |
| M | `echo-core/src/llm/mod.rs` | 一致 | `003444be8b878be48f44a9b0e9c24e19750c3d2ec9a63225a0466e274c73c01f` |
| M | `echo-core/src/tools/cell.rs` | 一致 | `24cfe08ae49066fb66ec22adb1f39ebd2f5c061e0161d60b6d959df9c729f92b` |
| M | `echo-core/src/tools/mod.rs` | 一致 | `41049bf62ed4ba973ed380c3cc896851ce6dbcc342c9cc85c735da8bb836fbfe` |
| M | `echo-core/src/tools/native_execution.rs` | 一致 | `88541a265fed692d30bbecdfbcf5622659632fad4c76bee0bf29211580434753` |
| M | `echo-orchestration/src/scheduler/timezone.rs` | 一致 | `ccffcc7ae3ced2828c44bb90dfb28fcfc41b7505dcd0bd78cec88ec3a4431e08` |
| M | `echo-orchestration/src/tasks/command_cell.rs` | 一致 | `3dd9ea8fdbcc5dcfb6a0aa666d686ec874bde3975781a2228e5a2718ac658fb3` |
| M | `echo-state/src/sqlite/mod.rs` | 一致 | `d9e734ba824724a65b7c8a2dbd2fa6e706692c3b3957b9e3652ff9893930933e` |
| M | `echo-state/src/sqlite/schema.rs` | 一致 | `f0bac0f472733716ab6e4f54121f1c6ce1f74a0116c669f674b1880e285dc4dc` |
| M | `src/agent/react/run/phases/think.rs` | 一致 | `5d902f832df934b75b63ba9725ce43348960ec7098094a93bbbe93a5a67310df` |
| M | `src/lib.rs` | 一致 | `1f25cecebecd8359002646470d4959015d04641d4800e24d89df71c56775dd0c` |
| M | `src/llm.rs` | 一致 | `4ddebb36da563a05ffeb4df94f1767f8949409aeb8c502a5c48dd915d48d6efb` |
| U | `docs/adr/0127-execution-kernel.md` | 一致 | `99cf99b5be89d4205aa6787737fa55a3714688f6856b70847c9c3fc77b90bcfc` |
| U | `echo-core/src/execution.rs` | 一致 | `3eb4c75c89967549ceedb804e8a2b040b57562257e45c8cbd28c0193b90bb7df` |
| U | `echo-core/src/execution/lifecycle.rs` | 一致 | `ab8543cc6e19622f998dd7a42413460896fbd12a4b5b0693ca80928408363d43` |
| U | `echo-core/src/llm/admission.rs` | 一致 | `2b2ada496fdc1f25c16c6987b52ed84804eb22772b55ae923be2f36f071205a4` |
| U | `echo-core/src/tools/tool_execution.rs` | 一致 | `5aaa468c6ccaad6ee823dd8a38f745cc263702ba32a5c9327a5193a11429a261` |
| U | `echo-orchestration/tests/command_cell_contracts.rs` | 一致 | `2f729aa26e9443637a5ba1a6ea6eed7a8b32232c254da89698035e6e052f2234` |
| U | `echo-state/src/sqlite/execution.rs` | 一致 | `476d0609e8a03a89da91f70d02afab0cfa8659756cc98974e7673ba8b15262d0` |
| U | `echo-state/src/sqlite/execution.sql` | 一致 | `f52aaa5ead7478f283ad1fa35f0f2eda754225a7e260e844d74aa460ae99373e` |
| U | `echo-state/src/sqlite/tool_execution.rs` | 一致 | `b3368631e9aeffbaac9334190df8846984fa109b32bb06fd02dd2b594f0f5724` |
| U | `echo-state/tests/execution_store_contract.rs` | 一致 | `cb9205e9a7e35a92446082998d78668afc7b997181b3436e896208b61ac41bb5` |
| U | `echo-state/tests/tool_execution_contract.rs` | 一致 | `60625f1d675c52981d707fb8fc06050668273eb56f18de6eec5be9ce4c4cd78a` |

### echo-agent-cli

| 工作树 | 相对路径 | combined-02 | SHA-256 |
|---|---|---|---|
| M | `echo-agent-app-core/src/agent_pool/admission.rs` | 一致 | `2694078f7f4adf1f3c0b6edeb02427ee9f41aa48e6e8a98414ef7bd8edcfc4f5` |
| M | `echo-agent-app-core/src/chat_resources.rs` | 一致 | `411b6050c6f1293c55f38a36e15ebc55bb5aaad622c85a5a42e7a7cb072ff003` |
| M | `echo-agent-app-core/src/infra/llm.rs` | 一致 | `81cbee6d21fc68d196c9035f24740bc258be91252dc5b6ea30bed213e4565fbb` |
| M | `echo-agent-app-core/src/state/business_authority.rs` | 一致 | `963950a9d8143c1cb5265913cefcbb9a6b4b184381b3a1df953bd313e72e9345` |
| M | `echo-agent-app-core/src/state/business_schema.rs` | 一致 | `51351ec797f408205a62264ca01597ed2c79ebf04e74193e08a40fc27fefbdff` |
| M | `echo-agent-app-core/src/tasks/task_runtime/agent_invocation_store.rs` | 一致 | `7e359a20927de73eb643a7fdd473563bb8eade6eabbfa79c45642ac0dbea6c21` |
| M | `echo-agent-app-core/src/tasks/task_runtime/business_tables/mod.rs` | 一致 | `2401bda5d7d9a05b432f1de851d6a28542d2c28da33aca92bb16dfd584854967` |
| M | `echo-agent-app-core/src/tasks/task_runtime/command_cells.rs` | 一致 | `a78b61c3b01955d6a5a62f6cafd6338fd1ecdc7d957ff8a51fc62c9b4a616045` |
| M | `echo-agent-app-core/src/tasks/task_runtime/continuation.rs` | 一致 | `fef24c1f2a9fcd58a2df066eb2d166a85ed8b2595f3a1ad22b1054a41bece03f` |
| M | `echo-agent-app-core/src/tasks/task_runtime/executor/limits.rs` | 一致 | `14efa4623523661cca69d7e5717e4eca30fc2c8214af6eb33ba1b63577e3cc62` |
| M | `echo-agent-app-core/src/tasks/task_runtime/root_authority.rs` | 一致 | `0f966d109a5b7b8ca5305c2baa2ab4e552b64253b96bc7fefcdbf288a139d6b4` |
| M | `echo-agent-app-core/src/tasks/task_runtime/store/runtime.rs` | 一致 | `56a3c8158f1d11a1a2ecc68066d6abf4043c8b93db86b706993e524136e5b755` |
| M | `echo-agent-app-core/src/tasks/task_runtime/store/workspace.rs` | 一致 | `47c0d169bda704bfb79b2a7f6de52d7be1d6ac4be23b1ee21164bfb7b58c0e0b` |
| M | `echo-agent-app-core/src/tasks/task_runtime/work_arrangement.rs` | 一致 | `d1b9fab9369cde4a0973f14cf913983bc600a6cb58d69e582bb5b0c5f205aed8` |
| M | `echo-agent-app-core/src/tool_execution.rs` | 一致 | `e5589c874171e67b5335d61b6ed5282637a60326f213e93c039e6f15a18871aa` |
| M | `echo-agent-app-core/src/tool_execution_projection.rs` | 一致 | `6a71010525601d9bd1139ed03d2673f64dec11ef5a90f54d25514f6d567a62c2` |
| U | `echo-agent-app-core/src/tasks/task_runtime/command_cells/tests.rs` | 一致 | `fac017cd411dd8757843f31e7919568be62a62ef345e99cbc741e362f53b7784` |
| U | `echo-agent-app-core/src/tool_execution/canonical_projection_integrity_tests.rs` | 一致 | `d356557c50cc3a81672715b296fecd7b8540e0fa3769c250329bcd7debea757e` |
| U | `echo-agent-app-core/src/tool_execution/pre_effect_admission_tests.rs` | 一致 | `b5bd00e9d71d0b9005da511403772d418b3c91303b422919fd7f7cd73c21cdb9` |
| U | `echo-agent-app-core/src/tool_execution/tests.rs` | 一致 | `e6c93a782b0f756b7d6ca7da04a15f357764b9cc2bfacdfccd15e3289d69e51a` |
| U | `echo-agent-app-core/src/tool_execution_projection/tests.rs` | 一致 | `b65e6e887db3810246d2f29cc11db4d81dc4038ca12ef799a0db2e1af40c7bdd` |
| U | `echo-agent-app-core/tests/command_cell_contracts.rs` | 未覆盖 | `2142be728688659c07b90a723f49bfc865d819434b6fb4f11885e482af90e999` |
| U | `echo-agent-app-core/tests/recovery_contracts.rs` | 未覆盖 | `41264939ff874177d998c9aaaabe5e224a0909fa30110560482ac45f904c8b26` |
| U | `echo-agent-app-core/tests/resource_admission.rs` | 未覆盖 | `06e5acdb26394efbd5f7aa8033683a940f83562c16c944aeb22ec1b43ca94ff0` |
| U | `echo-agent-app-core/tests/support/execution_fixture.rs` | 未覆盖 | `2690520baef8380699f87ff85206b1bac2fd96972471a4837ba009c19b9ebdbd` |
| U | `echo-agent-app-core/tests/support/runtime_fixture.rs` | 未覆盖 | `f367684a0f578dff9b467887281a7ad7bf600352fc583dad7e5effebcafba61f` |
| U | `echo-agent-app-core/tests/support/sqlite_fixture.rs` | 未覆盖 | `a69e1f2d5f94247cdc89659bf0b4a355c99b38909ee1f62d2725a102e911f3d7` |
| U | `echo-agent-app-core/tests/task_runtime_contracts.rs` | 未覆盖 | `59d2837f40daee6db8f42fa6ac12fc9cb262a9259216811018b655b757a99640` |
| U | `echo-agent-app-core/tests/tool_execution_contracts.rs` | 未覆盖 | `8ddf4b99eed5ddad8df6bebfb6baa758bee813c6f3305791e1edead35c5f78e5` |
