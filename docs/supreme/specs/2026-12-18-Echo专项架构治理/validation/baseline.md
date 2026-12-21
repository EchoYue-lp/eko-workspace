# R01 复核切点与问题清单

[入口](../README.md) · [验收矩阵](matrix.md) · [可重放 SQL 对照](probe.py) · [来源清单](source.json)

2026-12-18 核对本地 Git、上游 main 及顶层 gitlink。下表是此次设计的来源，不是对远端 CI 的认证。官网单独核对。SDK 当前检出与顶层指针已有差异，不接管、不改 pin。具体文件 SHA256 见来源清单。

| 仓库 | 本地基线与当次远端 main |
|---|---|
| lp-agent | `47ecbb11057ad727825f42bb6272f4a4727b1bbf` |
| echo-agent | `dade7edf4ba48345cafc12f748a4f08b3769011e` |
| echo-agent-cli | `0315259df643b3f0942c1c7a39d330c88796f196` |
| echo-website | `04a63b63c220fa818483296eee0f3507f505d8e6` |

已纳入主线的能力包括 Echo 1.1.0 的任务模式、界面精简、移除应用内置搜索、六个 schedule 工具、调度时区和 SQLite 触发存储、五渠道接入与选择。按后继 ADR 0078～0081 解释入口。不要将旧分支已做过的功能重新列为从零建设。

## 问题到工作卡

路径以 A = echo-agent-cli/echo-agent-app-core/src，T = echo-agent-cli/src/tauri，F = echo-agent 为前缀。行号只定位本切点，后续按符号核对。

| 风险 | 证据、反例和确认程度 | 对应卡 |
|---|---|---|
| 项目主目录可能漏装定时工具 | A/runtime.rs:1390 只调用一次注册，A/state/app_state.rs:2096 取全局 primary，A/agent_pool/pool.rs:543 建项目目录，A/tasks/task_runtime/register.rs:11 注册普通工具。真实项目可达性待验 | 01d、06a、06d |
| 工具预算覆盖不全 | A/tool_exposure.rs:260 的基础 builder 缺完整生产装配，单独通过不能证明带调度和动态工具请求满足预算 | 00a、06a |
| 复合改绑 | A/scheduler/tools.rs:448 先编辑再配置，A/weixin_cron.rs:391 独立更新配置。需在两次提交之间故障注入 | 03d、05b、05d |
| 跨渠道竞争 | A/channel_runtime/management.rs:308 在控制锁内等待，A/tasks/task_runtime/weixin_delivery.rs:874 可能把本地竞争作终态。并发行为待验 | 03e、05c、06c |
| Write/LLM 计数 | A/tasks/task_runtime/executor/limits.rs:16 定义许可，真实获取与统计对应关系待验。shell 和子调用沿现有上限 | 03c、04c |
| 定时管理重复 | T/commands/scheduler.rs 和 A/scheduler/tools.rs 直接调用 runner；列表逐项 describe 再读完整列表。A/scheduler/management.rs:47 与 F/echo-orchestration/src/scheduler/cron_task.rs:250 均解析时区 | 02b、05a、05b、05d |
| 查会话加载所有 Run | A/tasks/task_runtime/store/runtime.rs:4322 先 list_runs 再筛选，A/scheduler/management.rs:309 多次调用。内存 SQL 对照可重放 | 03a、04a |
| 长任务写放大 | A/tasks/task_runtime/business_tables/store.rs:1316 同时保存原 goal 与完整 Run，A/tasks/task_runtime/event_rebuild.rs:78 含多组可能增长的集合。真实写入量待测 | 02a、04a、04b |
| 跨 Run 调用唯一 | A/tasks/task_runtime/agent_invocation_store.rs:531 有事务内查重，通用表 PK 自身不阻止不同 Run 的同一调用。SQL 直写与真实 API 分开验 | 01a、02a、04b |
| 失败后尚未建投递行 | A/tasks/task_runtime/business_tables/store.rs:1700 的原恢复查询故意不补旧失败，A/scheduler/runner.rs:448 失败后再投递。ADR 0075 已说明窗口 | 05e |
| 规则采纳 | A/evolution/rule_promoter.rs:257 将读取错误变为空，T/commands/panels.rs:1418 只接 memory_key 再查当前作用域 | 03f、08a、07d |
| FTS 更新扫描 | F/echo-state/src/memory/sqlite_store.rs:2657、2697 按非索引列删除。用行号加原键对照 | 03b |
| 内容生命周期 | A/state/transcript/mod.rs:1549 内嵌引用不受 FK 完整覆盖，A/application_backup.rs 的过期托管文件清理不等于内容池回收 | 02c、08b、08c、08d |
| 物理格式 | A/state/business_schema.rs:67 比对注册对象，A/tasks/task_runtime/business_tables/mod.rs:122 严格核对组件。新增索引也要评估格式 | 02d、X1、08d |
| 运行职责过多 | A/state/app_state.rs、A/channel_runtime.rs、A/chat_driver.rs、A/evolution/review_integration.rs 同时混合多项服务。源文件长度含测试 | 06b、06c、07a、08a |

## 证据等级

当前基线允许断言实际声明、调用路径及合成 SQL 行为。隔离 SQL 用本机 Python SQLite，不代表 Rust 驱动、实际用户数据、启动延迟及设备性能。运行 `python3 -B validation/probe.py` 读取附带 DDL 后在内存复核，参考[本次原输出](probe-results.txt)。保留统计口径和环境版本。遇到 SQLite 优化器不同，先比较返回集合、计划和计数，再解释差异。

源码回看路径包括顶层 `docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/reports/stream-storage-20261214.md`、应用 `docs/zh/architecture/sqlite-tables.md` 和应用 ADR 0071、0072、0075、0078、0079、0080、0081。旧报告提供工作负载和历史切点，不能代签当前版本。应用表说明后半部分为历史格式 10。
