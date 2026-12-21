# 04　Run 和调用持久化

[总计划](roadmap.md) · [写入边界](../parallel/ownership.md) · [接口](../contracts/interfaces.md) · [验收](../validation/matrix.md)

**未启动 · 5～8 人日**。将业务对象与落库、列表对象解耦，控制长 Run 的全量重写。先在新根中做前后双读取对照，切换后仅一个生产写入者。

[设计 02](../design/02-storage.md) · [设计 05](../design/05-runtime.md)

阶段编号表示工作领域。按任务依赖和建议批次领取，允许不同阶段交错。路径组为将来可申请的最大范围，实际派发只取必要文件。00～02 只做分析、接口草案与隔离实验。计划文件以 R01 为基线，实际进展由 I 另记。

<a id="04a"></a>
## 04a　收敛 Run 头、详情与残余状态

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W05 · D 任务数据与查询 · 2～3 人日 · 实现与定向验证 |
| 先取得 | [X1](plan_X.md#x1) |
| 责任文件组 | [D0](../parallel/ownership.md#d0) · [D1](../parallel/ownership.md#d1) |
| 对接 | [C03](../contracts/interfaces.md#c03) · [C11](../contracts/interfaces.md#c11) |
| 验收 | [V02](../validation/matrix.md#v02) · [V05](../validation/matrix.md#v05) · [V12](../validation/matrix.md#v12) |
| 交给 | [04b](plan_04.md#04b)、[04c](plan_04.md#04c) |

1. 引入查询摘要与按需详情，核对旧完整对象、goal 引用和新元数据的无损转换。
2. 将持续增长的去重事实与活跃状态分开，复用已有事实身份。优先移除冗余读与可证实的无效重写。
3. 对同一长 Run 逐次采样更新字节、内容池新增字节、内存与写入行数。

**交付判定**　相同状态推进只改实际变化，1000 次调用保持精确去重，恢复无全量事件重放。若需格式变更只对新根验证。

**失败处理**　只读旧格式保持不动，先退读端再退新根写端。

<a id="04b"></a>
## 04b　落实 Agent 会话与调用身份

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W06 · D 任务数据与查询 · 1～2 人日 · 实现与定向验证 |
| 先取得 | [04a](plan_04.md#04a) |
| 责任文件组 | [D0](../parallel/ownership.md#d0) · [D1](../parallel/ownership.md#d1) |
| 对接 | [C04](../contracts/interfaces.md#c04) · [C11](../contracts/interfaces.md#c11) |
| 验收 | [V05](../validation/matrix.md#v05) · [V10](../validation/matrix.md#v10) · [V14](../validation/matrix.md#v14) |
| 交给 | [04d](plan_04.md#04d)、[05e](plan_05.md#05e) |

1. 按 02a 的结论选择兼容查询或新根候选约束。保持跨父 Run 的稳定会话原 owner。
2. 验证同 ID 冲突、同子会话继续、并发占用、结果晚到和父删除后的恢复，保留命令及原结果出处。

**交付判定**　同一次 execution 不能有两个 owner，结果唯一，原始输入、代次和终态无损。验证实际 SQL 与服务双层检查。

**失败处理**　未通过时保留原记录合同，拒绝第二套生产写入。

<a id="04c"></a>
## 04c　对接实际调用与资源结算

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W06 · R 执行与工具 · 1～1.5 人日 · 实现与定向验证 |
| 先取得 | [04a](plan_04.md#04a)、[06a](plan_06.md#06a) |
| 责任文件组 | [R0](../parallel/ownership.md#r0) · [R1](../parallel/ownership.md#r1) |
| 对接 | [C02](../contracts/interfaces.md#c02) · [C04](../contracts/interfaces.md#c04) · [C12](../contracts/interfaces.md#c12) |
| 验收 | [V03](../validation/matrix.md#v03) · [V04](../validation/matrix.md#v04) · [V10](../validation/matrix.md#v10) |
| 交给 | [04d](plan_04.md#04d)、[07a](plan_07.md#07a) |

1. 以冻结的调用合同注入原执行路径，绑定 session、execution、TaskMode 和授权，取消及 EOF 独立。
2. 在同步、后台、子会话继续和跨工作区并发中核对真实调用结果与许可。

**交付判定**　同一 execution 落库一次，未知效果保留，等待者退出不使实际执行提前释放。与 04b 并行使用约定样例，04d 才签联调。

**失败处理**　退回原调用适配，保留监督和真实结果。

<a id="04d"></a>
## 04d　验证调用链重启和交错

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W07 · Q 基线、验收与计量 · 1～1.5 人日 · 实现与定向验证 |
| 先取得 | [04b](plan_04.md#04b)、[04c](plan_04.md#04c) |
| 责任文件组 | [Q0](../parallel/ownership.md#q0) · [Q1](../parallel/ownership.md#q1) |
| 对接 | [C03](../contracts/interfaces.md#c03) · [C04](../contracts/interfaces.md#c04) · [C12](../contracts/interfaces.md#c12) |
| 验收 | [V03](../validation/matrix.md#v03) · [V04](../validation/matrix.md#v04) · [V05](../validation/matrix.md#v05) · [V10](../validation/matrix.md#v10) |
| 交给 | [07b](plan_07.md#07b)、[07c](plan_07.md#07c)、[08d](plan_08.md#08d) |

1. 固定 04b 与 04c 的联合输入，注入提交前后错误、取消、迟到输出、子会话重入。
2. 对比主库当前状态、原工具结果、事件与重开读取。若无隔离快照，等待同依赖写入停止。

**交付判定**　覆盖储存和执行两端，失败可定位到原操作。真实调用不会因恢复被重新启动。

**失败处理**　记录失败，撤回该批候选启用，修复交回 D 或 R。
