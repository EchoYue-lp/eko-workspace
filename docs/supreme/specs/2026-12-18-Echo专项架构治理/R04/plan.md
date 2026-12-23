# R04 薄宿主与通用执行内核重构计划

本轮以当前提交版本为基线：

- `echo-agent`：`e1665d63`
- `echo-agent-cli`：`631da490`
- `echo-website`：`dcd7fd4`
- 顶层治理文档：`d72e6e3`

当前 CLI 还有未提交的设置页和会话页修改。R04 开始时应先冻结这部分改动，单独记录输入摘要，避免混入架构重构。

## 一、总体设计

目标结构如下：

```text
Tauri / React / IM
        │
Echo Product Services
        │
TaskRuntime、Schedule、Notification、Workspace、Review
        │
echo-agent Execution Kernel
        │
CommandCell、ToolExecution、ResourceLease、Cancel、Replay
        │
SQLite / File / Process / Provider
```

### `echo-agent` 负责通用能力

- 执行生命周期
- CommandCell
- 工具调用与输出分块
- 资源准入
- 取消、超时、EOF 和 owner 丢失
- execution lease
- 通用事件序列和回放游标
- 通用 artifact 与分页读取

### `echo-agent-cli` 负责产品能力

- TaskRun、Goal、Todo
- 定时任务和 Occurrence
- 通知目标和投递义务
- 工作区和权限
- GUI、Tauri、IM 投影
- Echo 的聊天事件和历史展示
- 自进化、备份和内容盘点

`AppState` 只负责组装、生命周期和工作区切换。

---

# 二、新存储模型

用户已经确认开发阶段可以推倒重来，因此 R04 使用新的开发数据库模型。

## 1. 框架通用表

建议使用 `echo_exec_*` 前缀。

### `echo_exec_execution`

保存一次通用执行。

| 字段 | 作用 |
|---|---|
| `execution_id` | 全局执行身份 |
| `scope_id` | 工作区或宿主作用域 |
| `parent_execution_id` | 父执行 |
| `producer_epoch` | 执行者代次 |
| `kind` | model、tool、command_cell、subagent |
| `status` | admitted、running、settled、cancelled、unknown |
| `terminal_reason` | 终态原因 |
| `revision` | 当前状态修订 |
| `started_at` | 开始时间 |
| `ended_at` | 结束时间 |
| `payload_ref` | 可选原始载荷引用 |

### `echo_exec_lease`

保存执行 owner 和资源租约。

| 字段 | 作用 |
|---|---|
| `lease_id` | 租约身份 |
| `execution_id` | 对应执行 |
| `owner_kind` | process、agent、subagent、command_cell |
| `owner_epoch` | owner 代次 |
| `state` | active、released、retained_unknown |
| `cancel_requested` | 是否收到取消 |
| `created_at` | 创建时间 |
| `released_at` | 释放时间 |

### `echo_exec_tool_call`

保存工具调用通用事实。

- `execution_id`
- `invocation_id`
- `tool_name`
- `arguments_ref`
- `result_ref`
- `effect_state`
- `status`
- `started_at`
- `ended_at`

### `echo_exec_output_chunk`

保存有序输出。

- `execution_id`
- `stream_id`
- `position`
- `byte_offset`
- `content_ref`
- `byte_length`
- `is_terminal`

### `echo_exec_command_cell`

保存 CommandCell 的通用状态。

- `execution_id`
- `cell_id`
- `command_kind`
- `phase`
- `exit_code`
- `signal`
- `total_output_bytes`
- `terminal_cause`

CLI 的 Run、Conversation 和 GUI 信息通过 `execution_id` 关联。框架不保存 TaskRun、Goal 或产品页面字段。

## 2. CLI 产品表

建议使用 `echo_product_*` 前缀。

- `echo_product_task_run`
- `echo_product_task_goal`
- `echo_product_task_todo`
- `echo_product_schedule`
- `echo_product_occurrence`
- `echo_product_notification_obligation`
- `echo_product_notification_attempt`
- `echo_product_chat_turn`
- `echo_product_chat_projection`
- `echo_product_review_candidate`

产品表只保存产品事实。通用执行表只保存执行事实。

## 3. 跨域一致性

框架和 CLI 可以共用一个物理 SQLite 文件，但使用两个逻辑 owner。

约束如下：

1. 框架只能写 `echo_exec_*`。
2. CLI 只能写 `echo_product_*`。
3. CLI 不能直接操作框架内部连接。
4. 框架不调用 CLI 类型。
5. 跨域关联只使用 `execution_id` 和 durable receipt。
6. 产品投影允许短暂落后，由 reconciliation 修复。
7. 外部效果未知时，产品状态只能标记 unknown，禁止自动重发。

这样可以避免引入一个同时理解执行、任务、通知和 GUI 的超级服务。

---

# 三、核心接口设计

## 1. `ExecutionStore`

放在 `echo-agent` 或 `echo-state`。

```rust
pub trait ExecutionStore: Send + Sync {
    fn admit(&self, request: ExecutionAdmission)
        -> Result<ExecutionLease, ExecutionError>;

    fn mark_started(
        &self,
        lease: &ExecutionLease,
    ) -> Result<ExecutionReceipt, ExecutionError>;

    fn append_output(
        &self,
        execution_id: &ExecutionId,
        chunk: OutputChunk,
    ) -> Result<OutputCursor, ExecutionError>;

    fn request_cancel(
        &self,
        execution_id: &ExecutionId,
        expected_owner: &ExecutionOwner,
    ) -> Result<CancelReceipt, ExecutionError>;

    fn settle(
        &self,
        execution_id: &ExecutionId,
        settlement: ExecutionSettlement,
    ) -> Result<ExecutionReceipt, ExecutionError>;

    fn reconcile_after_restart(
        &self,
        scope: &ExecutionScope,
    ) -> Result<Vec<ExecutionRecovery>, ExecutionError>;
}
```

## 2. `CommandCellRuntime`

框架提供唯一实现。

```rust
pub trait CommandCellRuntime: Send + Sync {
    fn launch(
        &self,
        request: CommandCellRequest,
    ) -> BoxFuture<'static, Result<CommandCellLaunchReceipt, CommandCellError>>;

    fn observe(
        &self,
        cell_id: &str,
    ) -> Result<CommandCellObservationLease, CommandCellError>;

    fn wait(
        &self,
        cell_id: &str,
        cursor: u64,
        budget: WaitBudget,
    ) -> BoxFuture<'static, Result<CommandCellDelta, CommandCellError>>;

    fn cancel(
        &self,
        cell_id: &str,
        expected_owner: &CommandCellOwner,
    ) -> BoxFuture<'static, Result<CommandCellCancelReceipt, CommandCellError>>;
}
```

CLI 只负责把结果投影到 TaskRuntime 和 ChatEventLog。

## 3. `ToolExecutionRuntime`

框架负责：

- 参数摘要
- 输出 chunk
- result/artifact 引用
- 结果状态
- 分页读取
- 资源 lease
- unknown 语义

CLI 负责：

- workspace 归属
- run 归属
- Tauri 投影
- 产品历史页面
- 备份和内容盘点

---

# 四、具体迁移范围

## A. CommandCell 下沉

当前框架已经存在：

```text
echo-agent/echo-orchestration/src/tasks/command_cell.rs
echo-agent/echo-core/src/tools/cell.rs
echo-agent/echo-core/src/tools/native_execution.rs
```

当前 CLI 适配主要集中在：

```text
echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/command_cells.rs
```

迁移后：

### 下沉到框架

- 进程启动
- stdout/stderr 读取
- 输出 cursor
- watcher
- cancellation
- terminal snapshot
- observation lease
- owner loss
- process resource admission

### CLI 保留

- RunCellScope
- ChatCellScope
- TaskRuntime projection
- GUI 展示结构
- 产品权限
- 恢复记录

目标是让 CLI 不再实现第二套等待、取消和输出终态判断。

## B. ToolExecution 下沉

当前 CLI 文件：

```text
echo-agent-cli/echo-agent-app-core/src/tool_execution.rs
```

迁移后：

### 下沉到框架

- chunk batching
- byte budget
- output cursor
- artifact reader contract
- execution result contract
- tool effect state
- unknown result handling

### 保留在 CLI

- SQLite 业务表
- `run_id`
- `conversation_id`
- workspace scope
- GUI projection
- history projection
- backup/content inventory

## C. TaskRuntime 收缩

TaskRuntime 不整体移动。

### 下沉通用执行机制

- ExecutionAdmission
- owner lease
- producer epoch
- cancellation
- timeout
- physical EOF
- terminal observation
- continuation lease

### 留在 CLI

- TaskRun
- Goal
- Todo
- Occurrence
- notification obligation
- scheduler binding
- Weixin/IM recovery
- TaskRuntime 查询和删除
- 产品备份

当前 `store/runtime.rs` 保持产品数据库 owner。它不再直接创建或维护 shell、model、subagent 的底层执行租约。

## D. 事件存储拆分

当前 CLI 的：

```text
chat_event_store.rs
journal.rs
event.rs
```

不整体移动。

### 下沉到框架

- stream identity
- sequence
- journal generation
- replay cursor
- cursor reset
- replay window
- late event rejection
- cross-stream rejection

### CLI 保留

- chat turn
- HITL
- publication
- compaction
- approval
- GUI projection
- 格式化产品事件
- SQLite 内容引用

---

# 五、AppState 收缩方案

当前 `AppState` 约 7,463 行，方法分布跨越模型、会话、工作区、调度、TaskRuntime、Agent control、审计、插件和恢复。

迁移目标是让以下方法从 `AppState` 消失：

| 当前职责 | 目标 owner |
|---|---|
| 模型和 provider 修改 | ModelConfigService |
| 会话创建与删除 | ConversationService |
| 工作区切换与删除 | WorkspaceService |
| 调度与通知 | ScheduleService、ChannelRuntime |
| Run 与 TaskRuntime | TaskRuntimeService |
| Agent control | AgentControlService |
| 工具开关 | ToolControlService |
| 审核和自进化 | ReviewIntegration |
| CommandCell 生命周期 | CommandCellRuntime |
| 事件存储 | ChatEventLog |
| 备份恢复 | ApplicationBackup |

迁移顺序：

1. 把方法体移动到已有 owner。
2. AppState 暂时保留短委托。
3. 修改所有调用方。
4. 通过 `rg` 确认旧方法没有生产调用方。
5. 删除委托。
6. 重新跑完整矩阵。

最终约束：

- `AppState` 不直接执行 SQL。
- `AppState` 不管理 TaskRuntime 业务状态。
- `AppState` 不等待 CommandCell。
- `AppState` 不处理工具输出。
- `AppState` 只做组合和生命周期。

---

# 六、测试代码治理

当前 CLI 有大量生产文件内的 `#[cfg(test)]` 模块，尤其集中在：

- `AppState`
- `TaskRuntime`
- `CommandCell`
- `ChatEventLog`
- `tool_execution`
- `scheduler`

目标目录：

```text
echo-agent-cli/echo-agent-app-core/tests/
  task_runtime_contracts.rs
  command_cell_contracts.rs
  tool_execution_contracts.rs
  event_replay_contracts.rs
  app_state_composition.rs
  resource_admission.rs
  recovery_contracts.rs
  architecture_boundaries.rs
  support/
    runtime_fixture.rs
    execution_fixture.rs
    sqlite_fixture.rs
    wire_fixture.rs
```

生产文件只保留：

- 纯函数测试
- 私有不变量
- 无法通过公开接口验证的极小测试

测试移动时不得复制第二套 authority。所有 fixture 必须调用真实生产构造器。

---

# 七、可并行工作包

## Wave 0，串行冻结

### R04-00 输入冻结

| 内容 | 说明 |
|---|---|
| 写入范围 | R04 规划目录和冻结清单 |
| 工作 | 记录当前四仓 HEAD、未提交 UI 修改、依赖锁、测试基线 |
| 依赖 | 无 |
| 产出 | `R04-inputs.json`、`owner-matrix.md`、`compatibility-removal.md` |
| 工期 | 1～1.5 人日 |

---

## Wave 1，最多五个并行包

### R04-01 新存储模型

| 内容 | 说明 |
|---|---|
| 写入范围 | `docs/supreme/.../R04`、框架 ADR |
| 工作 | `echo_exec_*` 和 `echo_product_*` 表、索引、状态机、恢复规则 |
| 依赖 | R04-00 |
| 禁止修改 | 生产代码 |
| 产出 | DDL、owner matrix、transaction contract |
| 工期 | 2～3 人日 |

### R04-02 CommandCell 框架化

| 内容 | 说明 |
|---|---|
| 写入范围 | `echo-agent/echo-core/src/tools/cell.rs`、`native_execution.rs`、`echo-orchestration/src/tasks/command_cell.rs` |
| 工作 | 统一 launch、wait、cancel、observe、terminal、owner loss |
| 依赖 | R04-01 接口草案 |
| 禁止修改 | CLI `command_cells.rs` |
| 产出 | 框架 API、框架合同测试 |
| 工期 | 4～5 人日 |

### R04-03 工具执行通用层

| 内容 | 说明 |
|---|---|
| 写入范围 | `echo-agent/echo-core/src/tools`、`echo-agent/src/agent/react/subsystems` |
| 工作 | 通用 invocation、chunk、artifact、result、unknown contract |
| 依赖 | R04-01 |
| 禁止修改 | CLI SQLite repository |
| 产出 | `ToolExecutionRuntime` 和分页合同 |
| 工期 | 4～5 人日 |

### R04-04 CLI 边界盘点

| 内容 | 说明 |
|---|---|
| 写入范围 | R04 只读报告 |
| 工作 | TaskRuntime、AppState、ChatEventLog 的依赖图和调用方列表 |
| 依赖 | R04-00 |
| 禁止修改 | 生产代码 |
| 产出 | 下沉清单、删除清单、风险清单 |
| 工期 | 2 人日 |

### R04-05 测试组织设计

| 内容 | 说明 |
|---|---|
| 写入范围 | R04 测试迁移设计 |
| 工作 | 统计 `#[cfg(test)]`、确定测试目标、建立 fixture 归属 |
| 依赖 | R04-00 |
| 禁止修改 | 生产代码 |
| 产出 | 测试迁移表和合同测试目录 |
| 工期 | 1.5～2 人日 |

---

## Wave 2，三个到四个并行包

### R04-06 CLI CommandCell 适配收缩

| 写入范围 | `echo-agent-cli/.../tasks/task_runtime/command_cells.rs`、CommandCell tests |
| 依赖 | R04-02 |
| 目标 | 删除 CLI 内部进程执行、输出等待和重复终态判断 |
| 工期 | 3～4 人日 |

### R04-07 CLI ToolExecution 适配收缩

| 写入范围 | `tool_execution.rs`、`tool_execution_projection.rs`、相关测试 |
| 依赖 | R04-03 |
| 目标 | 只保留 SQLite 产品投影和 workspace/run 关联 |
| 工期 | 3～4 人日 |

### R04-08 TaskRuntime lease 迁移

| 写入范围 | `tasks/task_runtime/executor`、`limits.rs`、`dispatch.rs`、`register.rs` |
| 依赖 | R04-02、R04-03 |
| 目标 | TaskRuntime 只记录产品事实，执行租约统一由框架维护 |
| 工期 | 4～5 人日 |

### R04-09 测试迁移第一批

| 写入范围 | `echo-agent-app-core/tests/`、原测试模块 |
| 依赖 | R04-06、R04-07 |
| 目标 | 迁移 CommandCell、ToolExecution、资源准入和恢复测试 |
| 工期 | 2～3 人日 |

---

## Wave 3，串行边界收缩

### R04-10 通用事件原语

| 写入范围 | `echo-agent/echo-core`、`echo-orchestration`、CLI `chat_event_log` |
| 依赖 | R04-02、R04-08 |
| 工作 | 下沉 sequence、generation、replay、cursor contract |
| 工期 | 3～4 人日 |

### R04-11 AppState 收缩

| 写入范围 | `state/app_state.rs`、`state/composition.rs`、已有 domain service |
| 依赖 | R04-06、R04-07、R04-08、R04-10 |
| 工作 | 把方法移入已有 owner，删除业务逻辑委托 |
| 工期 | 5～7 人日 |

### R04-12 删除兼容路径

| 写入范围 | `task_runtime/mod.rs`、`file_store.rs`、`current_records.rs`、旧 scheduler facade |
| 依赖 | R04-11 |
| 工作 | 删除旧 FileStore、旧转换层、旧 adapter、重复 facade |
| 工期 | 2～3 人日 |

---

## Wave 4，串行验收

### R04-13 统一功能验收

覆盖：

- CommandCell 生命周期
- tool output 分页
- 资源准入
- cancellation、EOF、unknown
- TaskRuntime settlement
- notification recovery
- Chat replay
- AppState composition
- fresh database initialization

### R04-14 性能与恢复验收

覆盖：

- 1k、10k、100k Run
- 5,000 事件混压
- Tool output 大小
- CommandCell 长任务
- 冷启动恢复
- 多 workspace 并发
- 最大 RSS
- 写事务数量和写放大

### R04-15 文档和备份

输出：

- R04 交付报告
- ADR
- owner matrix
- 删除路径清单
- 新数据库 DDL
- 迁移后的测试索引
- 可解压源码和规划备份

---

# 八、并行依赖图

```text
R04-00
 ├── R04-01
 │    ├── R04-02
 │    │    └── R04-06
 │    ├── R04-03
 │    │    └── R04-07
 │    └── R04-04
 └── R04-05

R04-02 + R04-03
 ├── R04-08
 └── R04-09

R04-06 + R04-07 + R04-08
 └── R04-10
      └── R04-11
           └── R04-12
                └── R04-13
                     └── R04-14
                          └── R04-15
```

## 并行写入边界

| 工作包 | 唯一写入范围 |
|---|---|
| R04-01 | R04 文档和 DDL |
| R04-02 | `echo-agent` CommandCell |
| R04-03 | `echo-agent` tool execution |
| R04-04 | R04 只读报告 |
| R04-05 | 测试迁移设计 |
| R04-06 | CLI CommandCell adapter |
| R04-07 | CLI ToolExecution adapter |
| R04-08 | CLI TaskRuntime executor |
| R04-09 | CLI tests |
| R04-10 | framework event primitives 和 CLI journal adapter |
| R04-11 | AppState 与领域 service |
| R04-12 | 旧兼容路径 |
| R04-15 | 文档、报告、备份 |

同一文件不得被两个工作包同时修改。AppState、TaskRuntime store 和 ChatEventLog 只能在串行阶段修改。

---

# 九、删除门槛

任何旧接口只有满足以下条件才能删除：

1. `rg` 显示生产调用方为零。
2. 新接口已经被框架和 CLI 消费。
3. 旧接口测试已迁移。
4. 新接口有独立合同测试。
5. 恢复、取消、unknown 和 owner loss 有测试。
6. 没有第二个状态 authority。
7. 新数据库从空根创建成功。
8. 全量功能验收和性能验收通过。

## 禁止新增的抽象

- 第二个 TaskRuntime
- 第二个 CommandCell manager
- 第二个执行 lease owner
- 第二个事件日志 authority
- 只转发的 ApplicationService
- 只为兼容旧格式增加的 adapter
- 只为测试复制的 fake storage authority

# 十、工期与关键路径

预计总量为 **20～28 人日**。

其中可以并行的工作量约为 12～16 人日。关键路径是：

```text
新存储模型
→ CommandCell / ToolExecution 框架接口
→ CLI adapter 收缩
→ TaskRuntime lease 迁移
→ 事件原语拆分
→ AppState 收缩
→ 删除兼容路径
→ 全量验收
```

推荐同时运行 4～5 个执行实例。AppState 收缩、兼容路径删除和最终验收必须串行。

本轮设计明确选择了新的开发数据库和新的框架执行表前缀，这是根据你确认的开发阶段策略做出的设计决定。当前未修改代码，也未处理现有未提交的 GUI 修改。