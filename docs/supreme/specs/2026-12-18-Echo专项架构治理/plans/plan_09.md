# 09　综合验收与交付

[总计划](roadmap.md) · [写入边界](../parallel/ownership.md) · [接口](../contracts/interfaces.md) · [验收](../validation/matrix.md)

**R03 本地交付 · R01 预算 3～5 人日**。见 [本地验收](../validation/delivery.md) 与 [性能](../validation/performance.md)。固定最后版本，统一功能后串行测量，逐项说明未验证的外部事实。结果依赖的源码变化时按影响补跑。不能在计时中调整实现或阈值。

[设计 02](../design/02-storage.md) · [设计 06](../design/06-history.md) · [设计 07](../design/07-evolution.md)

阶段编号表示工作领域。按任务依赖和建议批次领取，允许不同阶段交错。路径组为将来可申请的最大范围，实际派发只取必要文件。00～02 只做分析、接口草案与隔离实验。计划文件以 R01 为基线，实际进展由 I 另记。

<a id="09a"></a>
## 09a　固定版本统一功能验收

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W11 · Q 基线、验收与计量 · 1～1.5 人日 · 串行验收 |
| 先取得 | [X2](plan_X.md#x2) |
| 责任文件组 | [Q0](../parallel/ownership.md#q0) · [Q1](../parallel/ownership.md#q1) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C02](../contracts/interfaces.md#c02) · [C03](../contracts/interfaces.md#c03) · [C04](../contracts/interfaces.md#c04) · [C05](../contracts/interfaces.md#c05) · [C06](../contracts/interfaces.md#c06) · [C07](../contracts/interfaces.md#c07) · [C08](../contracts/interfaces.md#c08) · [C09](../contracts/interfaces.md#c09) · [C10](../contracts/interfaces.md#c10) · [C11](../contracts/interfaces.md#c11) · [C12](../contracts/interfaces.md#c12) |
| 验收 | [V01](../validation/matrix.md#v01) · [V02](../validation/matrix.md#v02) · [V03](../validation/matrix.md#v03) · [V04](../validation/matrix.md#v04) · [V05](../validation/matrix.md#v05) · [V06](../validation/matrix.md#v06) · [V07](../validation/matrix.md#v07) · [V08](../validation/matrix.md#v08) · [V09](../validation/matrix.md#v09) · [V10](../validation/matrix.md#v10) · [V11](../validation/matrix.md#v11) · [V12](../validation/matrix.md#v12) · [V13](../validation/matrix.md#v13) · [V14](../validation/matrix.md#v14) · [V16](../validation/matrix.md#v16) |
| 交给 | [09b](plan_09.md#09b) |

1. 串行运行配置矩阵、框架消费者、受控应用与 wire 数据重放、备份恢复和坏包拒绝。
2. 保留每个命令原出口。核实 feature、锁、程序和输入后发布同源可复用证据。

**交付判定**　场景映射完整。未跑的真实模型、原生 GUI、手机和远端 CI 分项记录。

**失败处理**　失败保留并修复，重跑受影响功能后再测性能。

<a id="09b"></a>
## 09b　安静执行原规模性能

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W12 · Q 基线、验收与计量 · 1～2 人日 · 串行验收 |
| 先取得 | [09a](plan_09.md#09a) |
| 责任文件组 | [Q0](../parallel/ownership.md#q0) · [Q1](../parallel/ownership.md#q1) |
| 对接 | [C03](../contracts/interfaces.md#c03) · [C08](../contracts/interfaces.md#c08) · [C10](../contracts/interfaces.md#c10) · [C12](../contracts/interfaces.md#c12) |
| 验收 | [V12](../validation/matrix.md#v12) · [V13](../validation/matrix.md#v13) · [V15](../validation/matrix.md#v15) |
| 交给 | [09c](plan_09.md#09c) |

1. 同源程序验证切片、历史、窗口重建、5000 次本地 HTTP 输入与混压。对照查询次数、体积、WAL 和并发。
2. 复核预先约定的绝对预算与基线差异。异常另立样本并查因。

**交付判定**　保留 1k/10k/100k、5292436 字节、15/10/20 秒和所有内容校验。无功能先行失败、无竞跑。

**失败处理**　不能用小样本替代。任何修正后回到受影响的 09a 步骤。

<a id="09c"></a>
## 09c　整理交付和后续事项

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W13 · I 集成与装配 · 1～1.5 人日 · 串行验收 |
| 先取得 | [09b](plan_09.md#09b) |
| 责任文件组 | [I0](../parallel/ownership.md#i0) · [I3](../parallel/ownership.md#i3) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C11](../contracts/interfaces.md#c11) |
| 验收 | [V01](../validation/matrix.md#v01) · [V16](../validation/matrix.md#v16) |
| 交给 | 移交最终报告 |

1. 核对文档、ADR、示例及官网来源，确认数据库版本和兼容声明。
2. 发布实际结果、剩余边界、各仓状态、接口变更记录及回退说明。按已有授权决定 Git 操作。

**交付判定**　文档可追溯至对应源码与验收，所有未验项独立呈现，清理仅限自己的构建目录。

**失败处理**　发现源码漂移即撤回受影响结论；文档修正单独检查。
