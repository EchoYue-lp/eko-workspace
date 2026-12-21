# 02　表设计与演进

[总计划](roadmap.md) · [写入边界](../parallel/ownership.md) · [接口](../contracts/interfaces.md) · [验收](../validation/matrix.md)

**未启动 · 3～5 人日**。核定查询、写放大和跨库边界，给出继续使用 11 或试验新格式的选择。变更脚本只在空库或合成副本试验。尚未通过格式决策时交付 11 兼容路径。

[设计 01](../design/01-domain.md) · [设计 02](../design/02-storage.md) · [设计 07](../design/07-evolution.md)

阶段编号表示工作领域。按任务依赖和建议批次领取，允许不同阶段交错。路径组为将来可申请的最大范围，实际派发只取必要文件。00～02 只做分析、接口草案与隔离实验。计划文件以 R01 为基线，实际进展由 I 另记。

<a id="02a"></a>
## 02a　运行表和查询方案

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W02 · D 任务数据与查询 · 1～1.5 人日 · 规划与对照 |
| 先取得 | [01a](plan_01.md#01a) |
| 责任文件组 | [D0](../parallel/ownership.md#d0) · [D1](../parallel/ownership.md#d1) |
| 对接 | [C03](../contracts/interfaces.md#c03) · [C04](../contracts/interfaces.md#c04) · [C11](../contracts/interfaces.md#c11) |
| 验收 | [V02](../validation/matrix.md#v02) · [V05](../validation/matrix.md#v05) |
| 交给 | [03a](plan_03.md#03a)、[03d](plan_03.md#03d) |

1. 在隔离库上重放 Run 列表、回调和恢复，分开计量数据库取行与 JSON 解码。
2. 比较沿用记录表加约束与独立实体表，验证重复身份、同 ID 不同 scope 和迟到命令。

**交付判定**　提交查询计划、写放大曲线、候选键表和两种方案取舍，明确是否需要改格式。

**失败处理**　先保留 11 原写入，候选库整目录隔离。

<a id="02b"></a>
## 02b　框架公开接缝

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W02 · F 框架机制 · 1～1.5 人日 · 规划与对照 |
| 先取得 | [01b](plan_01.md#01b)、[01c](plan_01.md#01c)、[01d](plan_01.md#01d) |
| 责任文件组 | [F0](../parallel/ownership.md#f0) · [F1](../parallel/ownership.md#f1) · [F2](../parallel/ownership.md#f2) |
| 对接 | [C05](../contracts/interfaces.md#c05) · [C07](../contracts/interfaces.md#c07) · [C10](../contracts/interfaces.md#c10) · [C11](../contracts/interfaces.md#c11) · [C12](../contracts/interfaces.md#c12) |
| 验收 | [V02](../validation/matrix.md#v02) · [V06](../validation/matrix.md#v06) · [V08](../validation/matrix.md#v08) · [V13](../validation/matrix.md#v13) |
| 交给 | [03b](plan_03.md#03b)、[03c](plan_03.md#03c)、[03d](plan_03.md#03d)、[03e](plan_03.md#03e) |

1. 核对已有 ScheduleStore、SqliteDatabase、OutboundSendObserver、ExecutionAdmission 与公开消费者。
2. 设计按行的定义操作和同事务宿主扩展点，比较直接复用和兼容补充。确认 FTS 修复和内容枚举接口。

**交付判定**　交付上游签名、特性开关、调用顺序、兼容测试和误用反例。不得引入应用表依赖。

**失败处理**　无法兼容时先使用应用内薄适配并保留公开旧 API。

<a id="02c"></a>
## 02c　内容引用与审核账本清单

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W02 · E 记忆、自进化与内容 · 0.5～1 人日 · 规划与对照 |
| 先取得 | [01a](plan_01.md#01a)、[01e](plan_01.md#01e) |
| 责任文件组 | [E0](../parallel/ownership.md#e0) · [E1](../parallel/ownership.md#e1) |
| 对接 | [C09](../contracts/interfaces.md#c09) · [C10](../contracts/interfaces.md#c10) |
| 验收 | [V11](../validation/matrix.md#v11) · [V12](../validation/matrix.md#v12) · [V13](../validation/matrix.md#v13) |
| 交给 | [03f](plan_03.md#03f)、[08b](plan_08.md#08b)、[08c](plan_08.md#08c) |

1. 遍历 SQL 外键与嵌套内容指针，逐一确认引用方向、编码和保留条件。
2. 核对规则、技能、候选、后台审核的操作 ID、部分成功与回滚边界。

**交付判定**　输出根集合及未知格式拒绝样例，确认恢复时需要的原文件和外部依赖。

**失败处理**　未知记录列入保留，禁止用年龄猜可删。

<a id="02d"></a>
## 02d　版本与跨库决策预案

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W02 · I 集成与装配 · 0.5～1 人日 · 规划与对照 |
| 先取得 | [01a](plan_01.md#01a)、[01b](plan_01.md#01b)、[01c](plan_01.md#01c)、[01d](plan_01.md#01d)、[01e](plan_01.md#01e) |
| 责任文件组 | [I1](../parallel/ownership.md#i1) · [I2](../parallel/ownership.md#i2) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C06](../contracts/interfaces.md#c06) · [C11](../contracts/interfaces.md#c11) |
| 验收 | [V01](../validation/matrix.md#v01) · [V02](../validation/matrix.md#v02) · [V14](../validation/matrix.md#v14) |
| 交给 | [X1](plan_X.md#x1) |

1. 盘点 open/create/inspect/backup/restore 的 schema 守卫，检查全局和工作区的持久代次。
2. 产出 11 兼容和新根试验两张切换清单，给 X1 核对。

**交付判定**　预案含新旧程序和库的四格矩阵、凭据缺失、原路径不可用和回退路径。

**失败处理**　未选格式前只做无 DDL 修复。
