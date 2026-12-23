# R04 执行与产品职责

基线见 [输入冻结](R04-inputs.json)。计划中的提交与本地 HEAD 拥有不同提交历史。框架、站点的树相同，顶层仅四个子仓指针变化。CLI 的 15 个文件已随归档管理提交，保留前端和归档删除语义。源码与测试从该提交起算，SDK 保留自身版本。

| 工作包 | 唯一写入边界 | 读者与交接 |
|---|---|---|
| 00、01 | 本目录输入、契约、DDL、框架决策 | 02、03、04、05 依次使用同一份设计 |
| 02、06 | 框架 cell、command_cell 及其测试，随后 CLI command_cells | 唯一进程 owner，应用绑定运行和展示 |
| 03、07 | 框架 tools 执行合同及其测试，随后 CLI tool_execution、投影 | 框架处理效果和分页，产品管理身份和历史 |
| 04、05 | 本目录边界清单和测试迁移表 | 不写生产文件 |
| 08 | 执行存储与资源机制、CLI executor、注册接线 | 临界区由同一执行者保有，产品提供配额 |
| 09 | CLI 合同与原模块测试迁移 | 前两项写入结束后接手 |
| 10 | 框架事件原语、应用 journal、产品库与执行库接线 | 串行统一数据库版本、内容与恢复 |
| 11、12 | 组合根、领域服务、调用点、旧兼容路径 | 串行迁移，按删除门槛保留仍有消费者的接口 |
| 13、14、15 | 功能、性能、证据与可解压备份 | 串行、合成数据，独立于用户根与生产服务 |

## 运行时职责与调用方向

下表描述实际生产入口。原方法的迁移去向可查[组合根方法索引](app-state-routes.json)。source 和 line 表示冻结位置，target 与 target_line 表示当前接收者位置。状态不随借用的服务对象复制。

| 能力 | 状态与执行者 | 应用入口与约束 |
|---|---|---|
| 生命周期 | [执行资源与取消注册](../../../../../echo-agent/echo-core/src/execution/lifecycle.rs)持有运行时资源、取消 token 和续跑代次。[执行存储](../../../../../echo-agent/echo-state/src/sqlite/execution.rs)持有身份、代次、租约和终态 | `TaskRuntimeStore` 判断 Run 接纳、工作区代次和可继续条件。原执行者归还资源，旁路观察者放弃等待不能释放 |
| 模型 | [配额接纳](../../../../../echo-agent/echo-core/src/llm/admission.rs)和 `ModelAttempt` 区分等待、实际请求、完整响应、EOF 与提前丢弃 | 应用配置进程共享额度，聊天和子调用传递原作用域。等待中取消不能计入物理请求 |
| 命令 | [BackgroundCommandManager](../../../../../echo-agent/echo-orchestration/src/tasks/command_cell.rs)负责进程、管道、输出位置、取消、等待和收尾。`CommandCellWatcher` 负责观察 | [命令适配](../../../../../echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/command_cells.rs)绑定 Run 或聊天权限、记录投影与通知。跨会话、跨代次及无原调用身份的访问不能读取 Agent 命令 |
| 工具 | [ToolExecutionRuntime](../../../../../echo-agent/echo-core/src/tools/tool_execution.rs)管理批次、预算与效果分类。[SQLite 工具合同](../../../../../echo-agent/echo-state/src/sqlite/tool_execution.rs)维护原调用、结果、分块与分页 | [工具仓库](../../../../../echo-agent-cli/echo-agent-app-core/src/tool_execution.rs)维护 workspace、run、conversation、调用去重与摘要。`detail_ref` 是执行关联键。展示和通知不写正文 |
| 任务 | [业务库](../../../../../echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/store.rs)管理 Run、Goal、Todo、当前事实、原操作回执和删除墓碑 | [查询](../../../../../echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/store/queries.rs)只读当前行。列表上界、工作区、代次、筛选与续页令牌绑定。恢复只补产品事实 |
| 调度与投递 | 框架按注入表名执行 `SqliteDefinitionStore` 的版本比较、`SchedulerRunner` 的触发接纳、`DeliveryStore` 的领取与结算 | [ScheduleService](../../../../../echo-agent-cli/echo-agent-app-core/src/scheduler/service.rs)维护目标、控制修订、插件策略和工作区。通知目标仍在原配置中，启动时不重发未确认的发送 |
| 事件 | [回放原语](../../../../../echo-agent/echo-core/src/execution/replay.rs)处理流地址、代次、序号、窗口与连续性 | [ChatEventStore](../../../../../echo-agent-cli/echo-agent-app-core/src/chat_event_log/chat_event_store.rs)持有唯一变更行和当前覆盖。聊天、HITL、压缩与界面含义由产品解释 |
| 装配 | [AppState](../../../../../echo-agent-cli/echo-agent-app-core/src/state/app_state.rs)持有组合对象和生命周期。模型、会话、任务、工作区、目录、投递、工具和扩展由借用服务执行 | Tauri、渠道、定时任务通过同一应用运行时访问各自原始资源。控制工具安装和关停由组合根排序。审核、备份及内容盘点保留应用策略 |

框架格式 10、独立存储后端和可选 DAG 沿用既有范围。完整应用格式 12 的建库、只读识别和备份验证共用注册源。通用框架不引用产品类型，业务注入的表名与通用基础表的用途见[事务合同](transaction-contract.md)。
