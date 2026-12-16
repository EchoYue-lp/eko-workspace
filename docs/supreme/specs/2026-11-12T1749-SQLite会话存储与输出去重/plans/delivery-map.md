---
schema_version: 1
artifact: delivery-map
design_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/design.md
outcomes:
  driver-unification:
    ships: Framework 统一采用已修复的 rusqlite SQLite 绑定，数据库工具改用具体驱动且保留三种数据库查询能力，消除 SQLx
      SQLite 依赖冲突。
    depends_on: []
  agent-database-tools:
    ships: Agent 可在 Echo 中创建隔离测试库、建表造数并执行参数化读写与事务，也可按任务操作用户指定的
      SQLite/MySQL/PostgreSQL 连接。
    depends_on:
      - driver-unification
  storage-contracts:
    ships: Framework 以业务存储 trait 支持可注入后端，复用 SQLite 内容、会话与恢复基础，业务消费者不依赖通用 journal。
    depends_on:
      - agent-database-tools
  echo-business-tables:
    ships: Echo 全部结构化业务使用 SQLite 当前状态与必要历史表，移除所有 JSONL 持久化路径并保留原产品能力。
    depends_on:
      - storage-contracts
  fresh-validation:
    ships: Echo 在全新数据根完成完整功能、故障恢复、一致备份及代表性性能验收，最终同源资格与交付边界闭合。
    depends_on:
      - echo-agent-runtime
  echo-agent-runtime:
    ships: Echo 以主 Agent、Todo 和按需委派组织工作，全部结构化业务采用 SQLite 当前状态与必要历史，移除应用通用 DAG 和内部
      JSONL，保留可靠执行、恢复与目标验收。
    depends_on:
      - storage-contracts
design_revision: sha256:9aab0d88b4c6206394054d0dc27e92737b418a5145a5e8cadca71ed1a7abca66
---
2026-12-14 轻量化会话存储沿用原交付关系。plan_07 保持模型协议和窗口语义，plan_09 按完整消息与工具尝试切换读写，plan_06 验证不同切分下的写入量、中断和恢复。原执行结果仅覆盖原版本。

2026-11-22用户A已批准两兼容runtime入口及必要接线验收：旧合法default/初代/import保持，错hydrated窗口写明确拒绝；普通Root原base slot或canonical checkpoint family复用原CAS/index，其它合法Task/Frame generation保留，不加anchor证明链/表。原Outcome/身份/依赖/ready及旧源码失败不变；显式create真实Tombstoned101后继not_reached，r180局部25P/84P/14P不签新增源码。

2026-11-21会话权限身份修订：用户已明确批准DB内唯一/跨DB同原始ID独立、跨新Run稳定/删除重建新epoch、批准与denial同完整身份、原producer实际pin及最小ToolExecutionScope默认回调、物理copy/独立恢复copy隔离和默认child真实policy/service/HITL验收。原Outcome/ID/交付引用/依赖/ready保持；本次文档及官方绑定校验不签业务实现或运行通过。

2026-11-17当前合同：用户确认个人桌面轻量方案。原Outcome ID/ships/depends_on不变，原5活动计划原位修订验收/Todo，目标完成为主Agent判断、中断后新Run接续、默认备份包内应用数据；取消通用证明/普遍幂等/精确原调用及完整外部环境恢复。该修订不是实现完成，不新建替代Goal/计划，活动仍ready，历史原件保。

以下为历史修订切点，旧严格保证与最新Design冲突时不作为当前执行要求。

2026-11-14：本映射采用业务表路线。Framework 的可选 journal 不属于 Echo 接入依赖；原事件溯源及旧数据采用计划仅保留历史切点。已有代码和验证按实际可复用范围重新核对，不自动签最终交付。

2026-11-15：同一业务表 Outcome 内补齐 GUI/IM/cron 统一任务入口、一次捕获的执行上下文和轻量分阶段持久化；产品名按用户最新确认统一 Echo。原 Outcome 身份与依赖不变，执行要求写入活动 Plan 的机读 Todo；本次文档校验不签运行、GUI 或性能资格。

2026-11-16：同一业务表与即时流式Outcome内补齐默认关闭的typed GUI临时preview；原ships、outcome身份和依赖保持，不另建Plan。临时preview不进入SQLite/Task/历史/Trace正文/恢复/备份/投递权威；对应实现和真实EOF前显示、受限类别排除及scope/reset/canonical替换由原相关Todo验收。当前新根局部成功与两次代表性能失败保留原切点，不由Design绑定刷新签新增运行或性能资格。

2026-11-16 preview第二轮：原Outcome/ships/依赖保持，仅补观察代次退役、每request单来源锁定和真实foreground取消包装链与latecase；由原相关Todo验收，不另建迭代或状态权威。Design绑定刷新不签preview实现/行为，已取得quiet性能父矩阵结果与此前失败各保原切点。

2026-11-16 关系模型：同一原 Outcome 内明确工作安排、真实 Agent 调用、显式编排三层。普通方案/Todo/委派不强制 DAG；强约束复用原 TaskRuntime，SQLite 当前权威及取消/证据/UNKNOWN不变。仅原计划的实际相关 Todo/验收和绑定修订，交付结果和依赖不变，按功能开发、功能验收、性能验收顺序执行；文档不代实现。

2026-11-16 用户确认应用 DAG 退役：echo-business-tables 保留原 ships 仅供已 abandoned 的 plan_08 历史绑定，不是当前待交付结果；新 echo-agent-runtime 由 plan_09 承接无图自主执行、SQLite 当前权威及保留功能。driver-unification、agent-database-tools、storage-contracts、fresh-validation 原 ships 保持，最终验收改依赖新应用结果。文档的 depends_on 只表达开发交付关系，不代表产品运行时仍有 DAG。当前活动路径以 continuation-prompt.md 为准。

2026-11-27 本地安全验收覆盖项目自有代码与依赖接线。第三方漏洞治理及精确风险复签退出本地完成条件，正式发布资格适用对应规则。
