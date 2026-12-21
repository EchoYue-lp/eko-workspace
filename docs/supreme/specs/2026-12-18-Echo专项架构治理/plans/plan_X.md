# X　跨组联调与交接

[总计划](roadmap.md) · [写入边界](../parallel/ownership.md) · [接口](../contracts/interfaces.md) · [验收](../validation/matrix.md)

**未启动 · 1 人日**。解决共享装配、格式选择、接口偏差和接手问题。不另建产品调度器。这两个节点只安排开发工作。

[设计 01](../design/01-domain.md) · [设计 05](../design/05-runtime.md)

阶段编号表示工作领域。按任务依赖和建议批次领取，允许不同阶段交错。路径组为将来可申请的最大范围，实际派发只取必要文件。00～02 只做分析、接口草案与隔离实验。计划文件以 R01 为基线，实际进展由 I 另记。

<a id="x1"></a>
## X1　接口冻结与第一批集成

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W04 · I 集成与装配 · 0.5 人日 · 联调 |
| 先取得 | [02d](plan_02.md#02d)、[03a](plan_03.md#03a)、[03b](plan_03.md#03b)、[03c](plan_03.md#03c)、[03d](plan_03.md#03d)、[03e](plan_03.md#03e)、[03f](plan_03.md#03f) |
| 责任文件组 | [I0](../parallel/ownership.md#i0) · [I1](../parallel/ownership.md#i1) · [I2](../parallel/ownership.md#i2) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C02](../contracts/interfaces.md#c02) · [C03](../contracts/interfaces.md#c03) · [C04](../contracts/interfaces.md#c04) · [C05](../contracts/interfaces.md#c05) · [C06](../contracts/interfaces.md#c06) · [C07](../contracts/interfaces.md#c07) · [C08](../contracts/interfaces.md#c08) · [C09](../contracts/interfaces.md#c09) · [C10](../contracts/interfaces.md#c10) · [C11](../contracts/interfaces.md#c11) · [C12](../contracts/interfaces.md#c12) |
| 验收 | [V01](../validation/matrix.md#v01) · [V02](../validation/matrix.md#v02) · [V03](../validation/matrix.md#v03) · [V06](../validation/matrix.md#v06) · [V07](../validation/matrix.md#v07) · [V11](../validation/matrix.md#v11) |
| 交给 | [04a](plan_04.md#04a)、[05a](plan_05.md#05a)、[05c](plan_05.md#05c)、[06a](plan_06.md#06a)、[06b](plan_06.md#06b)、[08a](plan_08.md#08a) |

1. 收齐各组最小用例和类型差异，确定目录、版本、签名、错误码及原字段兼容范围。
2. 用真实上游和下游各接一条调用，编译必要共享导出并登记 11 路径及候选分支。

**交付判定**　发布 C01～C12 冻结版本、场景分配与有限切换决定。任一未决接口只冻结直接依赖它的任务。

**失败处理**　保留前一可编译切点，冲突退给唯一写入人，不能替换他人的修改。

<a id="x2"></a>
## X2　合并前接口联调和移交

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W10 · I 集成与装配 · 0.5 人日 · 联调 |
| 先取得 | [06d](plan_06.md#06d) |
| 责任文件组 | [I0](../parallel/ownership.md#i0) · [I1](../parallel/ownership.md#i1) · [I2](../parallel/ownership.md#i2) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C02](../contracts/interfaces.md#c02) · [C03](../contracts/interfaces.md#c03) · [C04](../contracts/interfaces.md#c04) · [C05](../contracts/interfaces.md#c05) · [C06](../contracts/interfaces.md#c06) · [C07](../contracts/interfaces.md#c07) · [C08](../contracts/interfaces.md#c08) · [C09](../contracts/interfaces.md#c09) · [C10](../contracts/interfaces.md#c10) · [C11](../contracts/interfaces.md#c11) · [C12](../contracts/interfaces.md#c12) |
| 验收 | [V01](../validation/matrix.md#v01) · [V02](../validation/matrix.md#v02) · [V03](../validation/matrix.md#v03) · [V07](../validation/matrix.md#v07) · [V08](../validation/matrix.md#v08) · [V09](../validation/matrix.md#v09) · [V10](../validation/matrix.md#v10) · [V11](../validation/matrix.md#v11) · [V12](../validation/matrix.md#v12) · [V13](../validation/matrix.md#v13) · [V14](../validation/matrix.md#v14) |
| 交给 | [09a](plan_09.md#09a) |

1. 收齐各组消费者证据、源摘要及删除清单；检查公开重导出、版本、旧序列化和生成文件。
2. 以真实组合根替换测试替身，阻断二次注册、双写和混用版本。

**交付判定**　发布可用于 09a 的不可变输入清单与未验证事项。接口未达成退回相关任务。

**失败处理**　保持最近可验证切点，不把局部通过扩为整体验收。
