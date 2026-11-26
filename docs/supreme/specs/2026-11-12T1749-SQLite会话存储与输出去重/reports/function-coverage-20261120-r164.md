# 原 SQLite Goal 功能覆盖对账：r164 开发切点

本表对应原 plan_04/05/07/09/06 的 Todo，不改变 Outcome、验收要求或 ready 状态。唯一设计仍为原 design.md 的个人桌面轻量合同。r164 源码修正尚待新程序验证；下列 r163、r136 等结果只保各自源、feature、profile 和程序切点，不代当前统一功能或性能通过。

## 五份活动计划

| 原计划 / Todo | 实际覆盖入口或证据 | 当前缺口 |
| --- | --- | --- |
| 04 / exact-driver-graph | Framework/CLI 的 Cargo.toml、Cargo.lock、具体驱动和 sqlite3 links 图 | 最终源、锁和 feature 图再次核对；精确风险分别验收 |
| 04 / concrete-driver-query-adapter | echo-tools database 原查询、结构、分页、参数及原生三驱动测试 | 最终完整工具及 feature 验证 |
| 04 / driver-consumer-evidence | 原隔离 SQLite/MySQL/PostgreSQL 实际驱动回执、learning 示例 | 最终同源专项、示例和依赖门禁；不能由 SQLite 代签另外两引擎 |
| 05 / query-and-effectful-sql-tools | database_development、参数化执行、事务失败和未知 COMMIT 原回执 | 最终源专项及只读负控 |
| 05 / owned-sqlite-sandbox | 原 ToolContext、database_sandbox 与正常应用 factory 消费者 | 最终实际应用工具清单、跨调用和可信清理验证 |
| 05 / actual-agent-registration | 原 schema 预算、ToolPack、GUI/IM/cron 共用 factory；r163 readonly 工厂 2P | 完整应用和三入口上下文覆盖；手工 GUI/真实 Provider 资格独立 |
| 05 / three-database-behavior-and-docs | 原 r136 三引擎九项实际场景与公开示例 | 最终源复核及正式说明对账，不采用用户数据库 |
| 07 / business-contracts-and-injection | Framework 原可注入业务 trait；独立 DAG 195P 的历史切点 | 当前源完整 Framework、独立消费者和存储合同矩阵 |
| 07 / reuse-sqlite-content-and-runtime | 原内容/窗口/分页/短事务、ToolResult 执行路径保存；r163 executor 14P、shadow 28P | 当前统一数据保真、故障和运行生命周期验证 |
| 07 / framework-consumers-and-docs | 原 public examples、File/InMemory/SQLite 后端及 neutral host 合同 | 最终完整 feature、示例、静态、构建和 Review |
| 09 / retire-app-graph-consumers | 普通 Todo/委派真实 Rust 捕获及前端消费；原无图入口退出映射 | 最终全部应用入口、schema、提示词、IPC/UI 和隐藏旁路复核 |
| 09 / direct-work-and-goal-verification | r163 工具执行组与普通工作捕获；无消费者的执行保存回归 | 当前源完整终态/未启动波次/保存失败/Guard 原流隔离 |
| 09 / ordinary-delegation-lifecycle | r163 同子会话跨新 parent 三份实际 JSON；reliability 20P | 原角色/domain、物理 owner、前后台/HITL/取消与三入口完整对账 |
| 09 / current-tables-without-graph | 原 SQLite 当前行及会话 Todo；r163 occurrence 7P、weixin 12P、F6 5P | 当前完整 scope、FK、必要去重、删除/窗口和中断接续 |
| 09 / product-consumers-and-assertion-mapping | r163 OrdinaryWork.current-wire 5P；Scheduler 18P；旧要求逐项退出记录 | Preview/History 的当前 Rust wire、完整前端、正式说明和最终 Review |
| 06 / fresh-root-functional-rehearsal | r163 新根、Root 执行组及三份真实普通工作 wire | 所有保留域、实际入口和失败矩阵尚未统一通过 |
| 06 / new-format-recovery-and-backup | r163 完整 B1→R1→新增→B2→源/B1/R1不可用→R2 自然 0 | 最终固定源再验包文件不变、精确 counts/schema/FK、旧新引用/SHA与不重执行 |
| 06 / controlled-performance-and-space | 原性能规模和断言保持，未在本开发批次启动 | 仅统一功能通过后运行全部原计时压力并对账空间/准备/分项/总时 |
| 06 / final-sources-and-delivery | 原五计划与 delivery-map 官方绑定校验 0；局部独立源码审查另记 | 最终完整静态/feature/示例/构建/Review、精确风险与正式文档；不进行 Git 交付 |

## 本轮授权与原件

D1/D2 均由用户直接选择 A。r163 死锁的准确任务自有进程经身份复核后受控 SIGTERM，原回执为 exitCode=null、signal=SIGTERM，不能写成自然失败或通过。源码、程序、依赖清单、日志、任务自有数据和真实出口保存在主根 `.echo-semantic/local/sqlite-goal-20261113-r01/finalization-r01/desktop-light-r164/`。r164 对测试先关闭原 command cells 再 join 共享 IO；公开 store resume 复用已有原物理 owner 检查，不新增监督器、证明协议或全效果幂等。

其余增量修正真实 scope、producer identity、原数据库/产物根、调用 readiness、共享工具实际注册表及测试诊断副本寿命。仍成立的身份、权限、角色、深度、HITL、原始/批准/opaque/native、SHA/FK、物理 EOF、必要去重和预算不削弱。冷恢复的 Paused 原调用复活、通用 Goal 证明文案与旧恢复事件载体分别记需求替代，旧源码和失败原件保留，不宣称旧命令通过。

## 尚未执行的计时项与人工资格

1k/10k/100k、5,292,436B、5000 条真实 HTTP 混合载体和原 15/10/20 秒预算全部保留。原 lib 中 `real_http_backlog_keeps_5000_events_and_next_execution_alive` 必须在最后安静阶段执行；开发阶段的明确选择器分组不代表原完整 lib 命令已通过。独立 5000 正确性不代计时压力。

原 Goal 未完成。人工 GUI、真实 Provider、手机、SDK Host/三语、main CI 和 Git 交付均不由当前代码、Mock 或局部回归代签；不操作旧用户数据、不自动 GUI、不改 SDK pin、不 stage/commit/push/merge/发布。
