# 08　记忆、内容和恢复

[总计划](roadmap.md) · [写入边界](../parallel/ownership.md) · [接口](../contracts/interfaces.md) · [验收](../validation/matrix.md)

**未启动 · 4～6 人日**。区分审核状态与投影，验证可达性及独立还原。空间治理默认只读，破坏性试验仅在可丢弃的合成副本。

[设计 07](../design/07-evolution.md) · [设计 06](../design/06-history.md)

阶段编号表示工作领域。按任务依赖和建议批次领取，允许不同阶段交错。路径组为将来可申请的最大范围，实际派发只取必要文件。00～02 只做分析、接口草案与隔离实验。计划文件以 R01 为基线，实际进展由 I 另记。

<a id="08a"></a>
## 08a　拆分审核和技能生命周期

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W05 · E 记忆、自进化与内容 · 1～1.5 人日 · 实现与定向验证 |
| 先取得 | [X1](plan_X.md#x1) |
| 责任文件组 | [E0](../parallel/ownership.md#e0) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C09](../contracts/interfaces.md#c09) |
| 验收 | [V11](../validation/matrix.md#v11) |
| 交给 | [08b](plan_08.md#08b) |

1. 把后台回顾、规则晋升、技能激活与提示词投影按所有者分开，沿用框架审计与 SkillMutationAuthority。
2. 提取幂等重试、部分文件冲突和旧操作恢复的测试。

**交付判定**　审批、规则文件、记忆值和界面刷新分别可观察，原文件被手改时不覆盖。

**失败处理**　回退各调用点，保持待处理操作和既有审核权限。

<a id="08b"></a>
## 08b　登记内容根与嵌套引用

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W06 · E 记忆、自进化与内容 · 1～1.5 人日 · 实现与定向验证 |
| 先取得 | [08a](plan_08.md#08a)、[02c](plan_02.md#02c) |
| 责任文件组 | [E0](../parallel/ownership.md#e0) · [E1](../parallel/ownership.md#e1) |
| 对接 | [C09](../contracts/interfaces.md#c09) · [C10](../contracts/interfaces.md#c10) |
| 验收 | [V11](../validation/matrix.md#v11) · [V12](../validation/matrix.md#v12) · [V13](../validation/matrix.md#v13) |
| 交给 | [07d](plan_07.md#07d)、[08d](plan_08.md#08d) |

1. 按 codec 组织消息、模型窗口、工具、记忆和运行数据枚举器，交给 F 签名对应的 visitor。
2. 输出可达、候选、保留、未知及原因。比较两次独立扫描。

**交付判定**　共享块计一次，旧版和未知 codec 安全保留，FK 未覆盖的正文仍可读。生产只读。

**失败处理**　任一解析失败则本次无删除资格，只报告失败。

<a id="08c"></a>
## 08c　内容池只读盘点与隔离回收试验

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W06 · F 框架机制 · 1～1.5 人日 · 实现与定向验证 |
| 先取得 | [05a](plan_05.md#05a)、[02c](plan_02.md#02c) |
| 责任文件组 | [F1](../parallel/ownership.md#f1) |
| 对接 | [C10](../contracts/interfaces.md#c10) · [C11](../contracts/interfaces.md#c11) |
| 验收 | [V02](../validation/matrix.md#v02) · [V12](../validation/matrix.md#v12) · [V13](../validation/matrix.md#v13) |
| 交给 | [08d](plan_08.md#08d) |

1. 框架暴露受作用域限制的只读访问，校验哈希、长度、内容窗口和外键。
2. 合成副本中验证分批清理与重开，对照全量扫描与逐项删除成本。无生产自动删除入口。

**交付判定**　保持原池去重与碰撞拒绝。读者、未知引用、待投递和不确定内容阻断清理。

**失败处理**　销毁本批可丢弃副本或保留为失败样本，原库始终只读。

<a id="08d"></a>
## 08d　拼接新根备份与独立恢复

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W08 · I 集成与装配 · 1～1.5 人日 · 实现与定向验证 |
| 先取得 | [08b](plan_08.md#08b)、[08c](plan_08.md#08c)、[05e](plan_05.md#05e)、[04d](plan_04.md#04d) |
| 责任文件组 | [I2](../parallel/ownership.md#i2) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C06](../contracts/interfaces.md#c06) · [C10](../contracts/interfaces.md#c10) · [C11](../contracts/interfaces.md#c11) |
| 验收 | [V02](../validation/matrix.md#v02) · [V07](../validation/matrix.md#v07) · [V12](../validation/matrix.md#v12) · [V14](../validation/matrix.md#v14) |
| 交给 | [06d](plan_06.md#06d) |

1. 核对应用格式和清单版本、数据库身份、托管附件、记忆文件、作用域依赖。
2. 源路径不可用时独立恢复到新目录，再备份再恢复。损坏与缺失依赖分别测试。

**交付判定**　坏包拒绝，恢复时不触发模型、工具、通知和历史补偿，凭据不随任务迁移。

**失败处理**　恢复目标不覆盖已有路径，保全旧包与原程序。
