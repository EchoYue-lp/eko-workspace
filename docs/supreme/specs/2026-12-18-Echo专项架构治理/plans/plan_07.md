# 07　对话、执行与历史

[总计划](roadmap.md) · [写入边界](../parallel/ownership.md) · [接口](../contracts/interfaces.md) · [验收](../validation/matrix.md)

**未启动 · 4～6 人日**。统一终态消费，拆开历史、窗口、工具和观察服务。保持消息身份、调用顺序和取消监督，按同一批录制输入对照。

[设计 05](../design/05-runtime.md) · [设计 06](../design/06-history.md)

阶段编号表示工作领域。按任务依赖和建议批次领取，允许不同阶段交错。路径组为将来可申请的最大范围，实际派发只取必要文件。00～02 只做分析、接口草案与隔离实验。计划文件以 R01 为基线，实际进展由 I 另记。

<a id="07a"></a>
## 07a　统一对话执行和 Turn 结算

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W07 · R 执行与工具 · 1.5～2 人日 · 实现与定向验证 |
| 先取得 | [04c](plan_04.md#04c)、[06b](plan_06.md#06b) |
| 责任文件组 | [R1](../parallel/ownership.md#r1) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C04](../contracts/interfaces.md#c04) · [C08](../contracts/interfaces.md#c08) · [C12](../contracts/interfaces.md#c12) |
| 验收 | [V03](../validation/matrix.md#v03) · [V10](../validation/matrix.md#v10) · [V12](../validation/matrix.md#v12) |
| 交给 | [07b](plan_07.md#07b)、[07c](plan_07.md#07c)、[07d](plan_07.md#07d)、[06d](plan_06.md#06d) |

1. 把输入准备、模式核验、窗口与资源获取从 ChatDriver 分离。
2. 普通、后台、Cron 执行使用 AgentTurnDriver 与原 turn_lifecycle，统一异常和取消映射。
3. 验证暂停、追加输入、工具尾包和物理 EOF。

**交付判定**　保存真实结果和调用身份。队列接受不代表已处理，父 Turn 完成不覆盖子调用未知结果。

**失败处理**　每种入口独立回退，保留旧结算调用直至切换完成。

<a id="07b"></a>
## 07b　拆开写入、展示、回放和保留

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W08 · D 任务数据与查询 · 1～1.5 人日 · 实现与定向验证 |
| 先取得 | [05e](plan_05.md#05e)、[04d](plan_04.md#04d)、[07a](plan_07.md#07a) |
| 责任文件组 | [D2](../parallel/ownership.md#d2) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C03](../contracts/interfaces.md#c03) · [C08](../contracts/interfaces.md#c08) · [C10](../contracts/interfaces.md#c10) |
| 验收 | [V05](../validation/matrix.md#v05) · [V10](../validation/matrix.md#v10) · [V12](../validation/matrix.md#v12) · [V14](../validation/matrix.md#v14) |
| 交给 | [06d](plan_06.md#06d) |

1. 划分 transcript、checkpoint、chat_change 和 chat_control 的事实边界，分离维护与范围查询。
2. 核对事务内消息加窗口、发布确认、Fork/Side 转交与删除冲突，保持冻结位置和代次。

**交付判定**　切片等价，不出现重复正文，取消与未确认内容不会显示成功。损坏时拒绝错误恢复。

**失败处理**　保持原权威表和读取路径，对比失败时仅撤出新投影。

<a id="07c"></a>
## 07c　区分工具明细与诊断摘要

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W08 · R 执行与工具 · 0.75～1.25 人日 · 实现与定向验证 |
| 先取得 | [07a](plan_07.md#07a)、[04d](plan_04.md#04d) |
| 责任文件组 | [R0](../parallel/ownership.md#r0) · [R1](../parallel/ownership.md#r1) |
| 对接 | [C03](../contracts/interfaces.md#c03) · [C08](../contracts/interfaces.md#c08) · [C12](../contracts/interfaces.md#c12) |
| 验收 | [V04](../validation/matrix.md#v04) · [V10](../validation/matrix.md#v10) · [V12](../validation/matrix.md#v12) |
| 交给 | [06d](plan_06.md#06d) |

1. 在真实工具尝试路径保存唯一执行 ID、参数及结果，详情分块续读。
2. 列表只取所需摘要，确认观察事件、Trace、CommandCell 不拥有完成权。

**交付判定**　大输出 UTF-8 和二进制跨块一致，失败退出与未知均可回查，关闭 UI 不影响实际结果。

**失败处理**　保留原明细读取，禁止摘要代替输出原件。

<a id="07d"></a>
## 07d　界面按原作用域读写

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W08 · U Tauri 与前端 · 0.75～1.25 人日 · 实现与定向验证 |
| 先取得 | [05d](plan_05.md#05d)、[07a](plan_07.md#07a)、[08b](plan_08.md#08b) |
| 责任文件组 | [U0](../parallel/ownership.md#u0) · [U2](../parallel/ownership.md#u2) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C08](../contracts/interfaces.md#c08) · [C09](../contracts/interfaces.md#c09) · [C10](../contracts/interfaces.md#c10) |
| 验收 | [V09](../validation/matrix.md#v09) · [V11](../validation/matrix.md#v11) · [V12](../validation/matrix.md#v12) |
| 交给 | [06d](plan_06.md#06d) |

1. 为采纳、激活、规则操作传原作用域、候选版次与摘要。
2. 拆分确认状态与刷新，保留原始错误和冲突提示；检查旧类型和模式编辑回归。

**交付判定**　旧页面 A 的晚到请求不能改写页面 B，长历史分页不跳行，失败重试不制造重复变更。

**失败处理**　回退展示层，继续对不完整旧写入拒绝并刷新。
