# 并行开发接口合同

[总设计](../design.md) · [接口样例](examples.json) · [验收](../validation/matrix.md) · [写入人](../parallel/ownership.md)

各条 v1 都是拟冻结的**语义**合同。函数名表示预期调用形状。优先映射既有类型和调用点，不能据本文件直接改公开签名。示例是离线联调用例，只覆盖本次交接所需字段，不能作为发布的 IPC JSON Schema。版本由 X1 记录，X2 在真实路径验证。

| 编号 | 语义负责组 | 消费或协作组 | 对齐输入 | 首次核对点 |
|---|---|---|---|---|
| [C01 作用域与输入身份](#c01) | I | D R S E M U | [01a](../plans/plan_01.md#01a) [01d](../plans/plan_01.md#01d) [01e](../plans/plan_01.md#01e) | [06d](../plans/plan_06.md#06d) |
| [C02 工具装配与可见性](#c02) | R | I S U | [01d](../plans/plan_01.md#01d) | [06a](../plans/plan_06.md#06a) |
| [C03 Run 查询和保存](#c03) | D | S R U | [01a](../plans/plan_01.md#01a) [02a](../plans/plan_02.md#02a) | [04a](../plans/plan_04.md#04a) |
| [C04 会话和调用](#c04) | D | R I | [01a](../plans/plan_01.md#01a) [01d](../plans/plan_01.md#01d) | [04d](../plans/plan_04.md#04d) |
| [C05 调度时间和命令](#c05) | S | F U I | [01b](../plans/plan_01.md#01b) [02b](../plans/plan_02.md#02b) | [05d](../plans/plan_05.md#05d) |
| [C06 接收人和定义原子更新](#c06) | S | M F I U D | [01b](../plans/plan_01.md#01b) [01c](../plans/plan_01.md#01c) [02b](../plans/plan_02.md#02b) | [05b](../plans/plan_05.md#05b) |
| [C07 通知义务、发送和回执](#c07) | M | F S D U | [01c](../plans/plan_01.md#01c) [02b](../plans/plan_02.md#02b) | [05e](../plans/plan_05.md#05e) |
| [C08 消息、窗口和工具历史](#c08) | R | D U E | [01d](../plans/plan_01.md#01d) [01e](../plans/plan_01.md#01e) | [07b](../plans/plan_07.md#07b) |
| [C09 建议与受审变更](#c09) | E | U I | [01e](../plans/plan_01.md#01e) [02c](../plans/plan_02.md#02c) | [07d](../plans/plan_07.md#07d) |
| [C10 内容可达性及恢复](#c10) | E | F D I U | [02c](../plans/plan_02.md#02c) | [08d](../plans/plan_08.md#08d) |
| [C11 模式版本和表注册](#c11) | I | F S D E Q | [02a](../plans/plan_02.md#02a) [02b](../plans/plan_02.md#02b) [02c](../plans/plan_02.md#02c) [02d](../plans/plan_02.md#02d) | [06d](../plans/plan_06.md#06d) |
| [C12 执行资源、取消和收尾](#c12) | R | I M D F | [01d](../plans/plan_01.md#01d) [02b](../plans/plan_02.md#02b) | [06d](../plans/plan_06.md#06d) |

## 共同规则

- 入口先取得原租约和持久身份。持久坐标 `Scope = {workspace_id, database_id, product_data_generation}`，会话坐标另带 `conversation_id, epoch`。全局任务定义另带调度库身份；禁止把两库的 database_id 相等当成必需条件。临时宿主代际、账号授权代次和请求 ID 各自独立。
- 内部 u64 按现有合同编码，跨 JavaScript 的新版本用十进制字符串或不透明游标。旧 number 只接受安全整数。无值、显式空、false 和未知分开。禁止从提示词、文件路径、GUI 焦点或回调字符串重建身份。
- 命令结果区分 `applied`、`unchanged`、`conflict`、`rejected`、`unknown`。错误应附稳定代码、可公开原因、已有事实和可重读的关联键。未发出副作用才允许受控重试。结果未知先读原记录，不能自动再次创建、改绑、执行或投递。上述是语义映射，沿用现有 typed receipt，不强制给每次操作套统一包装或创建通用流水表。
- 每个新合同要提供 Rust 生产者和至少一个真实消费者的字段级用例。当前 v1 样例只驱动产品边界测试，旧格式字节金样由 00a 从隔离库和现有 fixture 取得。

<a id="c01"></a>
## C01　原始执行作用域

`capture(entry, workspace, conversation, expected_generation) → ScopedChatRuntime + lease`。I 复用 `AppState::chat_runtime_for_scope` 和原执行租约，R 交给 ChatResources，S 记录任务创建时的持久身份，U 提供请求预期代次。后台与迟到操作不能回退到当前 GUI 会话。执行前复核原库与代次，失败返回 `scope_mismatch` 或 `owner_unavailable`，零副作用。跨重启只用持久坐标解析原库，再取得新的活动租约。Scope 不持有 GUI 和全局服务定位器。验收 V03、V10。

<a id="c02"></a>
## C02　工具目录

`install_primary(manager_identity, role, services, policy) → installed_names + schema_stats`。R 按实际 ToolManager 实例及其注册代次装配，I 负责 global 和 workspace 调用点，S 注入同一调度服务。共享目录复用已注册项，独立目录完整安装。Subagent 只得其角色许可的子集，禁止从父 Agent 复制可变资源。动态刷新及模型切换后重测实际模型请求，超过原预算先缩短描述或延迟发现，不能静默漏工具。验收 V03。

<a id="c03"></a>
## C03　运行查询与状态存储

`query(scope, conversation?, statuses, visibility, cursor?, limit, projection) → Page<RunSummary>`。基于 RunHeaderQuery，明确“未过滤”与“用户选中零个状态”的差异。游标绑定 scope、过滤条件、创建时间和 run_id。运行定位专用 `lookup_occurrence(scope, task_id, occurrence_id) → found | not_created | ambiguous | unavailable`，用原会话构造函数及两条上限。删除操作另走完整枚举。`commit(run_id, expected_revision, transition, changed_facts)` 在原事务内比较修订和原归属，更新头、必要事实和同库义务；拒绝迟到覆盖。列表只读摘要，详情仍核对原内容。验收 V05。

<a id="c04"></a>
## C04　稳定子会话与一次调用

`admit(session_key, execution_id, parent_run, parent_execution?, role, scope, producer_epoch) → lease | busy | duplicate | stale`。D 提供条件写入，R 先验角色、深度、权限和取消，再取得原会话活动槽。`settle(execution_id, expected_owner, outcome, result_ref?)` 复核 producer、执行及结果来源，只有原调用释放自己的活动槽。已启动但未确认写入不重放，Unknown 不能释放仍在执行的资源。认领后的系统中断沿原中断恢复。验收 V04、V05、V10。

<a id="c05"></a>
## C05　时间与定时管理

F 提供 `preview(schedule, timezone, now_utc) → normalized, next_utc, next_local, offset | invalid | expired`。输入三选一 `cron_expr | at | every_minutes`。持久化沿用兼容 CronTask，Echo 负责 kind 与工作区。S 统一 `create/list/update/set_enabled/remove/run_now/preview/history`，U 映射 `add_scheduler_task` 等现有命令，工具映射 `schedule_create/list/update/pause/delete/run`。读写带原 task_id、definition_id、control_revision 与作用域。GUI 有显式授权的跨工作区管理视图，Agent 只查当前作用域。成功创建可为暂停状态。手动触发返回原调度、运行和通知三类事实。插件 monitor 从普通编辑路径拒绝。验收 V06、V09。

<a id="c06"></a>
## C06　收件目标与定义变更

`resolve(choice, caller, scope, observed_config_revision) → VerifiedDestination | deferred | stale | denied`。M 验证原联系人、权限、账号代次与会话类型，S 处理选择与暂停。更新使用 `Keep | Clear | Replace(verified)`，新建的未选或稍后为 `Deferred`。同库新格式以 `compare_and_apply(expected_definition, control_revision, binding_revision, definition_delta, binding_change)` 一次提交。F 持有原写锁/事务并在成功后更新缓存；S 在同一事务处理产品表，不在其中询问用户、联网或再开数据库。仅在旧格式无法保证时拒绝复合变更，详见[调度设计](../design/03-scheduler.md)。验收 V06、V07。

<a id="c07"></a>
## C07　投递资格与发送

`freeze(occurrence, binding_version) → immutable_target`。D 将冻结目标和通知资格与 Run 关联。`deliver(original_claim, target, payload_ref) → receipt` 由 M 使用原适配器。优先复用框架 `OutboundSendOutcome` 四态。扩展回执只携带可选平台码、消息 ID、原 attempt、可公开原因和阶段，保留平台差异。`validated` 仅授权检查；`Accepted` 只来自原平台发送路径。`Unknown` 或已启动后回执丢失保持未确认，禁止自动重发。启动只读取明确的待处理义务。验收 V07、V08、V14。

<a id="c08"></a>
## C08　消息、工具和历史

`append(scope, conversation_epoch, call_identity, ordered_blocks, publication, expected_window_revision)` 由原消息与窗口事务写入，调用身份包含 provider 来源、请求和原生块坐标。`history(scope, frozen_head, before, limit, view)` 区分原始、批准和可见视图，保持原定位、顺序、签名及取消状态。`tool_detail(execution_id, detail_ref, stream_kind, offset, limit)` 核验归属、字节总长、SHA 和连续位置。失败区分定位失效、无权访问、内容损坏、已删除和空结果。投影只能读取已提交事实。验收 V10、V12。

<a id="c09"></a>
## C09　审核与采纳

`list_proposals(scope, kind, cursor) → {items, observed_scope, next} | read_failed`。`apply(scope, candidate_key, expected_revision_or_digest, action, content?)` 在原作用域和变更事务边界重读比对。规则还要核对规则路径内容摘要和候选源；技能草稿核对文件、候选版本与激活权限。产出 `mutation_state, projection_state, receipt, conflict?`。投影失败单独刷新，不重新应用已确认变更。U 不得把失败转成空列表；E 不能读取当前焦点重新选同名内容。验收 V11。

<a id="c10"></a>
## C10　内容与备份

`visit(snapshot, scope, codec, visitor) → roots, edges, unresolved, sizes`。F 提供同库只读基础遍历，D/E/R 逐域解释引用。E 输出 live、candidate、pinned、unknown，集合按数据库身份和内容 ID 隔离。未知格式、失去快照或并发变化时停止删除。I 复用原 manifest 与恢复 API；恢复策略独立于用户采用旧数据。恢复成功只表示数据可读，渠道需重新验证。验收 V12～V14。

<a id="c11"></a>
## C11　数据库格式与校验

`inspect(path, kind, scope) → recognized(version, owner) | missing | unsupported | damaged`。既有文件只读识别，再选择匹配的读者。`create_fresh(format, identity, domain_ddl)` 仅用于新根。I 独写应用注册，F 独写框架公共格式。备份清单版本与数据库版本独立。候选新格式不继承旧格式写权，变更 DDL 同步注册、校验、备份、恢复、测试与文档。验收 V02、V14。

<a id="c12"></a>
## C12　资源准入与物理结束

`admit(resource_class, execution_key, owner, cancellation, deadline) → permit | closed | cancelled | deadline`。在真实写入或调用点取许可，重入按已有执行键复用。R 记录持有、计量、最终释放，I 接收关停结果。取消请求、逻辑终态、输出排空、物理 EOF 与观察者退出分开。缺必要 owner 时禁止副作用，未确认的实际执行按原 supervisor 保活，InvocationResourceGuard 仅保活和校验身份。验收 V04、V10。

## 不可互换的状态

| 观察值 | 允许下一步 | 禁止推断 |
|---|---|---|
| 选择已验证 | 提交带版本的变更 | 已经发出消息 |
| 定义提交成功，未启用 | 绑定后显式启用 | 任务已在运行 |
| 调度接纳 | 查原 Run | 模型已产生正确结果 |
| 运行已完成 | 查原通知状态 | IM 成功、用户已读 |
| 副作用结果未知 | 只读核对原身份 | 自动再次操作 |
| 审核已写，投影失败 | 恢复投影 | 重写规则或重复激活 |
| 操作超时 | 区分提交前和提交后 | 超时等于取消成功 |
