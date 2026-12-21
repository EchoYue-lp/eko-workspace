# Echo 专项架构治理

2026-12-18 · 规划基线 R01 · 总预算 **36～56 人日** · R03 本地交付于 2026-12-21

**当前进度**　[本地交付与未验范围](validation/delivery.md) · [原规模性能](validation/performance.md) · [验收证据](validation/qualification.json) · [R03 备份](BACKUP.md)

43 张卡已完成本地交付。设计、工作卡和离线排期图保留 R01 原始假设与工时。实施选择、兼容分支和具体未验项以 R03 记录为准。

本目录同时覆盖数据模型、SQLite、运行时和代码边界。阅读顺序取决于接手职责。备份解压后，只需本目录即可查看设计、任务、接口、表结构，并运行离线核对。源码定位均相对 lp-agent 根目录。

| 读者 | 先看 | 随后使用 |
|---|---|---|
| 决策与排期 | [目标和范围](goal.md) · [总设计](design.md) | [总计划和关键路径](plans/roadmap.md) |
| 统筹多个执行实例 | [并行协作](parallel/coordination.md) · [唯一写入人](parallel/ownership.md) | [派发与交接](parallel/dispatch.md) · [机器可读任务图](parallel/work.json) |
| 负责某个模块 | [接口合同](contracts/interfaces.md) · [交互样例](contracts/examples.json) | 在总计划查任务编号，进入对应计划的工作卡 |
| 数据与存储 | [现状和目标关系图](database/relations.md) · [逐表判定](database/decisions.md) | [字段、外键和索引清册](database/inventory.md) · [格式 11 原始 DDL](database/format-11.sql) · [变更草案](database/proposals.md) |
| 测试与验收 | [源码切点及复查](validation/baseline.md) · [验收场景](validation/matrix.md) | [验证命令](validation/runbook.md) · [离线检查器](validation/verify.py) |
| 新会话继续 | [续接说明](continuation-prompt.md) | [版本和备份说明](BACKUP.md) |

## 执行导航

[打开离线排期图](parallel/board.html) · [实际进度](progress.md) · [协调者登记表](parallel/active.json) · [交接模板](parallel/handoff-template.md)

排期图可按组或任务查询，选择工作卡即可查看前置、后继、验收与写入范围。图只展示 R01，实施进度由协调者记录。

## 详细设计

1. [业务实体、身份和状态归属](design/01-domain.md)
2. [Run、调用、查询与存储](design/02-storage.md)
3. [定时任务生命周期与单一管理服务](design/03-scheduler.md)
4. [IM 收件人、冻结与通知恢复](design/04-delivery.md)
5. [装配、工作区、工具与执行监督](design/05-runtime.md)
6. [会话、工具输出和历史投影](design/06-history.md)
7. [记忆、自进化、空间管理与备份](design/07-evolution.md)

## 细化计划

| 阶段 | 工作 | 阶段 | 工作 |
|---|---|---|---|
| [00](plans/plan_00.md) | 基线 | [05](plans/plan_05.md) | 调度与通知 |
| [01](plans/plan_01.md) | 领域和接口 | [06](plans/plan_06.md) | 应用与渠道解耦 |
| [02](plans/plan_02.md) | 数据库和版本 | [07](plans/plan_07.md) | 对话、执行与事件 |
| [03](plans/plan_03.md) | 正确性和查询修复 | [08](plans/plan_08.md) | 记忆、回收与恢复 |
| [04](plans/plan_04.md) | 运行和调用持久化 | [09](plans/plan_09.md) | 统一验证 |
| [X](plans/plan_X.md) | 两次跨组联调 | | |

## R01 原始启动安排

实施获授权后，先由 I 和 Q 分别接手 `00b`、`00a`。两个任务都能只读起步。第一轮可并行做五份领域设计，候选接口先在隔离夹具中联调，再分批替换真实调用方。新库格式、历史库采用、真实渠道发送、外部交付均有各自边界。

本目录是一个跨仓设计提案。本文的候选表、模块、接口和给定工时不代表已实现、批准升级或已经通过验收。原 SQLite 专项、现有 ADR 和以往测试结果保留各自版本。
