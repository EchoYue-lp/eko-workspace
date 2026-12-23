# R04 兼容路径与删除门槛

- 只改变新的开发库。旧应用格式 11 不自动迁移、写入或重建，禁止自动恢复未知外部效果。独立框架的现有后端和 SDK 版本保持各自支持范围。
- 逐项核查 TaskRuntime 的 file_store、current_records、别名、调度门面、AppState 旧调用、CommandCell 观察与工具分页。名字包含 File 的模块也可能保存当前 SQL 投影或锁语义，按实际职责判断。
- 删除公开入口前确认生产调用为零、新旧两层消费链已接通、同等或更强的合同覆盖、没有第二权威、恢复与取消及 owner 丢失已验证、空库与全量功能和原规模性能通过。先迁移调用，资格确认后删旧入口并重验最终树。
- 不将设置页、会话归档或过时标记的修复归为 R04 新功能。旧提交对比与原始文件摘要见 [输入](R04-inputs.json)。

## 依赖与保留依据

| 入口 | 调用证据与保留边界 |
|---|---|
| `TaskRuntimeStore::new_in_memory_with_shadow_root` | `echo-agent-app-core/examples/goal_round_review_live.rs` 仍以显式目录构造隔离 SQLite 库。方法名含历史术语，其实现不恢复旧文件 |
| `TaskRuntimeStore::open_for_workspace`、`ChatEventLog::open` | `echo-agent-app-core/examples/lh6_concurrency_soak.rs` 和机制测试仍使用显式作用域的 SQL 入口。完整应用从 `state::composition` 与 `workspace::runtime` 注入同库句柄 |
| `ScheduleService::edit_definition`、`configure_created`、`configure_notification`、`check_manual` | Tauri scheduler、channels 命令及手动运行路径仍调用。保留原修订、任务身份和目的地验证 |
| `open_business_schedule_store`、`open_schedule_store`、`ensure_schedule_schema` | 将应用的作用域和表名绑定给框架的调度存储。主装配、单独的显式作用域测试、全库验收和性能测试仍需要 |
| `TaskRuntimeStore`、`ChatEventLog`、`CommandCellRuntimeService` | 分别负责业务接纳与查询、聊天事实、命令访问权限与投影。命令执行与等待使用原框架管理器，宿主不能凭 cell_id 绕过原数据库和会话权限 |
| 框架原有存储与协议 | File、InMemory、SQLite、可选 DAG、Journal 和原 JournalIdentity 导出支持独立消费者。SDK 依赖版本及仓库保持原样 |

## 调用核对方式

`python3 -B verify_retirement.py before` 在旧定义仍存在的候选上运行，生成[删除前清单](retirement-before.json)。核查采用 `git ls-files` 的实际 Rust 输入和有序 `rg` 输出，并对注释、字面量、测试模块及同名接收者分类。旧构造器组内的互相调用与重导出单列，先移除外部旧门面，再检查无上游依赖的旧实现。只将已检查的本地仓库与示例纳入范围，不能证明仓外无嵌入者。

[原边界盘点](boundaries.md)保留原始行号与潜在同名冲突。新旧测试在同一物理库上核对，不把另一个存储当作正确答案。删除资格还要求目标合同、原运行场景、空根与恢复、性能、两端消费者以及全部本地功能验证完成。

## 实际删除

[八项删除门槛](deletion-gate.md)按原计划在变更前核实，原始切点另存本机。新旧调用都按已存在的 Rust 文件盘点。更名或已删除的旧路径仍在 Git 的暂存索引里，盘点时不把不存在的文件当作生效源码。

| 原路径 | 最终处理 |
|---|---|
| `state/pending_removal.rs`、`manual_compression.rs` | 移除 94 个暂存的短委托与 2 个手动压缩委托。手动压缩归 `ConversationService`。AppState 的原职责中保留 21 个组合、生命周期或作用域访问方法，另有 8 个借用服务入口 |
| `tasks/task_runtime/mod.rs` 与 `file_store.rs` | 移除 `file_shadow`、`history_projection`、`run_authority`、`FileTaskStore`、`ShadowFileStore` 和文件扫描后备路径。取页只从当前 SQL 行读取，代次、排序、可见性与删除墓碑的校验保留 |
| `current_records.rs` 与 `business_tables/shadow.rs` | 事件和原始输入编码放在 `business_tables/records.rs`，原唯一 SQL 实现改为 `business_tables/repository.rs` 中的 `SqliteTaskRepository`。移除 `TaskRuntimeShadow` 可选后端，不再提供可选的头、摘要或恢复列表查询。保留原操作互斥、错误类别和业务回执 |
| `scheduler/definition_sqlite.rs`、`scheduler/binding.rs` | 去除集合式定义写入和进程内通知绑定证明缓存。定义更新沿 `compare_and_apply`，接纳证明保存在原触发记录。完整保留原 4 项定义和回滚合同，见 `definition_contracts.rs` |
| `scheduler/runner.rs`、`scheduler/mod.rs` | 去除旧固定运行时的构造器组、触发辅助包装、相关重导出和不适用于产品表的通用 DDL 导出。生产从原工作区绑定装配 `build_occurrence_fire_fn_with_source`。固定资源来源只供原机制测试 |
| `scheduler/service.rs`、`scheduler/tools.rs` | 去除 `configure_legacy_notification`、六个旧参数适配方法、仅为旧测试保留的启停与删除委托、`SchedulerToolService` 别名和 7 个不支持修订保护时的写回退。应用不再用未校验的写入覆盖新版定义 |

[删除后核查](retirement-after.json)与原清单均识别 328 处领域对象同名生产调用。旧方法、旧组内引用和降级写入为零。结构合同与运行测试联合检验。保留框架独立文件后端的负例会在不支持应用修订事务时拒绝编辑、启停、删除及插件定义变更，核对原前后文件和调度列表。详见[测试迁移结果](test-migration-result.json)。

公开 Rust 嵌入者如仍调用上述旧宿主方法，需改用[接收者索引](app-state-routes.json)中的服务与类型化参数。重构没有为这些旧方法保留长驻兼容层。
