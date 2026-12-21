# 05　定时与通知

[总计划](roadmap.md) · [写入边界](../parallel/ownership.md) · [接口](../contracts/interfaces.md) · [验收](../validation/matrix.md)

**未启动 · 5～8 人日**。先交付上游能力，再收敛管理命令、收件人和通知回执。旧入口只做适配。任何外部发送都要有原始归属，未确认时停在可核对状态。

[设计 03](../design/03-scheduler.md) · [设计 04](../design/04-delivery.md)

阶段编号表示工作领域。按任务依赖和建议批次领取，允许不同阶段交错。路径组为将来可申请的最大范围，实际派发只取必要文件。00～02 只做分析、接口草案与隔离实验。计划文件以 R01 为基线，实际进展由 I 另记。

<a id="05a"></a>
## 05a　提供框架中立调度和发送接缝

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W05 · F 框架机制 · 1～1.5 人日 · 实现与定向验证 |
| 先取得 | [X1](plan_X.md#x1) |
| 责任文件组 | [F0](../parallel/ownership.md#f0) · [F2](../parallel/ownership.md#f2) |
| 对接 | [C05](../contracts/interfaces.md#c05) · [C06](../contracts/interfaces.md#c06) · [C07](../contracts/interfaces.md#c07) · [C11](../contracts/interfaces.md#c11) |
| 验收 | [V06](../validation/matrix.md#v06) · [V07](../validation/matrix.md#v07) · [V08](../validation/matrix.md#v08) |
| 交给 | [05b](plan_05.md#05b)、[08c](plan_08.md#08c) |

1. 复用时区解析并提供有类型的单次、间隔和下一次时间合同。
2. 引入可选按行定义更新与同事务扩展点，保留旧 Store 适配。补足主动发送的可确认结果，沿用已有枚举。
3. 独立消费者覆盖 SQLite 开关与默认配置，更新示例和 ADR。

**交付判定**　无 Echo 表名、工作区策略和界面依赖，单项更新不必反序列化所有定义。框架版本满足消费前置。

**失败处理**　保留上游兼容接口。下游未切换时不删除旧函数。

<a id="05c"></a>
## 05c　统一渠道目标和投递回执

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W05 · M IM 与投递 · 1～1.5 人日 · 实现与定向验证 |
| 先取得 | [X1](plan_X.md#x1) |
| 责任文件组 | [M0](../parallel/ownership.md#m0) · [M1](../parallel/ownership.md#m1) |
| 对接 | [C06](../contracts/interfaces.md#c06) · [C07](../contracts/interfaces.md#c07) |
| 验收 | [V07](../validation/matrix.md#v07) · [V08](../validation/matrix.md#v08) · [V09](../validation/matrix.md#v09) |
| 交给 | [05b](plan_05.md#05b)、[06c](plan_06.md#06c)、[05e](plan_05.md#05e) |

1. 用互斥类型表示目标和账号代次，给现存微信序列化建立金样。
2. 将原五渠道转换到已存在的通用结果，冻结目标并分离配置检查、账户验证、原始发送与事后观察。

**交付判定**　旧消息 ID、账号代次与群类型不变，网络前未发、平台明确拒绝、接受和未知有独立证据。与 05a 通过既有类型或假适配对接。

**失败处理**　保留兼容解码，旧记录找不到原 owner 时禁止发出。

<a id="05b"></a>
## 05b　统一任务管理和通知绑定

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W06 · S 应用调度 · 1.5～2.5 人日 · 实现与定向验证 |
| 先取得 | [05a](plan_05.md#05a)、[05c](plan_05.md#05c) |
| 责任文件组 | [S0](../parallel/ownership.md#s0) |
| 对接 | [C05](../contracts/interfaces.md#c05) · [C06](../contracts/interfaces.md#c06) · [C07](../contracts/interfaces.md#c07) |
| 验收 | [V06](../validation/matrix.md#v06) · [V07](../validation/matrix.md#v07) · [V09](../validation/matrix.md#v09) |
| 交给 | [05d](plan_05.md#05d)、[05e](plan_05.md#05e) |

1. 将工具改成输入转换和 HITL，管理规则进入 ScheduleService，批量取绑定摘要。
2. 用 05a 的已有事务提交定义、接收人版本和启停判定，触发携带原版本，接入删除及退休。
3. 补客户端取消与提交结果不明的精确查询，禁止无依据重建。

**交付判定**　两种时区写法与间隔结果一致，改绑、清除、同名、重复动作、插件监控和错过触发规则通过；保留原执行器唯一性。

**失败处理**　回到相容读端，复合编辑继续受 03d 限制。

<a id="05d"></a>
## 05d　Tauri 和 React 只消费统一结果

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W07 · U Tauri 与前端 · 0.75～1.25 人日 · 实现与定向验证 |
| 先取得 | [05b](plan_05.md#05b) |
| 责任文件组 | [U0](../parallel/ownership.md#u0) · [U1](../parallel/ownership.md#u1) |
| 对接 | [C05](../contracts/interfaces.md#c05) · [C06](../contracts/interfaces.md#c06) · [C07](../contracts/interfaces.md#c07) |
| 验收 | [V06](../validation/matrix.md#v06) · [V07](../validation/matrix.md#v07) · [V09](../validation/matrix.md#v09) |
| 交给 | [07d](plan_07.md#07d)、[06d](plan_06.md#06d) |

1. 命令改用应用服务。保持旧 IPC 路由兼容并增加精确版本，减少列表逐任务回查。
2. 编辑保留类型与时区，待绑定、过期、计划未启用、发送未知在 GUI 分开显示，历史按原版本关联。

**交付判定**　GUI 与 Agent 同一输入得到等价结果。无 JS 舍入，不串接历史目标，不展示不可管理的插件操作。

**失败处理**　先保留安全旧读取；旧写端缺版本时刷新，不发起无条件覆盖。

<a id="05e"></a>
## 05e　闭合终态到通知接纳的崩溃窗口

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W07 · D 任务数据与查询 · 0.75～1.25 人日 · 实现与定向验证 |
| 先取得 | [04b](plan_04.md#04b)、[05b](plan_05.md#05b)、[05c](plan_05.md#05c) |
| 责任文件组 | [D0](../parallel/ownership.md#d0) · [D1](../parallel/ownership.md#d1) |
| 对接 | [C03](../contracts/interfaces.md#c03) · [C06](../contracts/interfaces.md#c06) · [C07](../contracts/interfaces.md#c07) · [C11](../contracts/interfaces.md#c11) |
| 验收 | [V07](../validation/matrix.md#v07) · [V08](../validation/matrix.md#v08) · [V14](../validation/matrix.md#v14) |
| 交给 | [07b](plan_07.md#07b)、[08d](plan_08.md#08d)、[06d](plan_06.md#06d) |

1. 在工作区 Run 结算短事务中记录明确属于本次的新通知义务，复用 DeliveryStore 接纳身份。
2. 注入失败落盘后、投递建行前中断，证明仅补登记原义务，审查旧失败不会被补发。

**交付判定**　完成、失败、取消、未知、历史无义务五类重开符合矩阵。不得再运行模型或用当前联系人兜底。

**失败处理**　保留待处理记录和旧解码器，停用新增接纳，历史未知依旧禁止重发。
