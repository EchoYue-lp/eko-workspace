# 01　领域和接口设计

[总计划](roadmap.md) · [写入边界](../parallel/ownership.md) · [接口](../contracts/interfaces.md) · [验收](../validation/matrix.md)

**未启动 · 3～4 人日**。把业务实体、所有者、状态转换与读取范围固定到合同。冻结的是操作语义，Rust 模块名可在不影响消费者的前提下调整。

[设计 01](../design/01-domain.md) · [设计 03](../design/03-scheduler.md) · [设计 04](../design/04-delivery.md) · [设计 05](../design/05-runtime.md)

阶段编号表示工作领域。按任务依赖和建议批次领取，允许不同阶段交错。路径组为将来可申请的最大范围，实际派发只取必要文件。00～02 只做分析、接口草案与隔离实验。计划文件以 R01 为基线，实际进展由 I 另记。

<a id="01a"></a>
## 01a　Run 与调用数据字典

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W01 · D 任务数据与查询 · 1～1.5 人日 · 规划与对照 |
| 先取得 | [00a](plan_00.md#00a)、[00b](plan_00.md#00b) |
| 责任文件组 | [D0](../parallel/ownership.md#d0) · [D1](../parallel/ownership.md#d1) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C03](../contracts/interfaces.md#c03) · [C04](../contracts/interfaces.md#c04) |
| 验收 | [V02](../validation/matrix.md#v02) · [V05](../validation/matrix.md#v05) |
| 交给 | [02a](plan_02.md#02a)、[02c](plan_02.md#02c)、[02d](plan_02.md#02d) |

1. 枚举 task_record 的生产读写和删除条件，核对额外字符串种类。
2. 绘制稳定 session、一次 invocation、父 Run、子结果及原入口重复检查，标记能由 SQL 保证的键。

**交付判定**　每个种类都有创建者、读者、竞争键、恢复和删除规则，含删除后晚到结果。

**失败处理**　无法证明可删除的字段保留并标记待量测。

<a id="01b"></a>
## 01b　定时命令与真值表

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W01 · S 应用调度 · 0.5 人日 · 规划与对照 |
| 先取得 | [00a](plan_00.md#00a)、[00b](plan_00.md#00b) |
| 责任文件组 | [S0](../parallel/ownership.md#s0) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C05](../contracts/interfaces.md#c05) · [C06](../contracts/interfaces.md#c06) |
| 验收 | [V06](../validation/matrix.md#v06) · [V07](../validation/matrix.md#v07) |
| 交给 | [02b](plan_02.md#02b)、[02d](plan_02.md#02d) |

1. 比较 Agent 和 Tauri 对创建、改绑、启停、手动执行的判断。
2. 区分未指定、保留、稍后、明确清除、无效选择，定义与插件监控的分界。

**交付判定**　交付两入口共用请求/回执样例和状态表，含任务与收件目标同时变更。

**失败处理**　暂不切换入口，仅提交差异列表。

<a id="01c"></a>
## 01c　五渠道协议差异

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W01 · M IM 与投递 · 0.5 人日 · 规划与对照 |
| 先取得 | [00a](plan_00.md#00a)、[00b](plan_00.md#00b) |
| 责任文件组 | [M0](../parallel/ownership.md#m0) · [M1](../parallel/ownership.md#m1) |
| 对接 | [C06](../contracts/interfaces.md#c06) · [C07](../contracts/interfaces.md#c07) |
| 验收 | [V07](../validation/matrix.md#v07) · [V08](../validation/matrix.md#v08) |
| 交给 | [02b](plan_02.md#02b)、[02d](plan_02.md#02d)、[03e](plan_03.md#03e) |

1. 从各原始入站消息追到可主动发送地址，核验原账号与会话类型。
2. 列出发送前拒绝、平台拒绝、接受与失联四类，确定哪个适配器能证明未发送。

**交付判定**　给 S、F、U 各一组无真实账号的正负样例，缺失平台事实按未知保留。

**失败处理**　保留现有平台独有回执，禁止用 bool 补全未知。

<a id="01d"></a>
## 01d　装配与实际执行点

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W01 · R 执行与工具 · 0.5～1 人日 · 规划与对照 |
| 先取得 | [00a](plan_00.md#00a)、[00b](plan_00.md#00b) |
| 责任文件组 | [R0](../parallel/ownership.md#r0) · [R1](../parallel/ownership.md#r1) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C02](../contracts/interfaces.md#c02) · [C12](../contracts/interfaces.md#c12) |
| 验收 | [V03](../validation/matrix.md#v03) · [V04](../validation/matrix.md#v04) · [V10](../validation/matrix.md#v10) |
| 交给 | [02b](plan_02.md#02b)、[02d](plan_02.md#02d) |

1. 追踪全局、独立项目、池复用、冷开及子角色注册。查清现有准入和上限。
2. 分别记录请求、真实写入、取消信号、最后一次读取和物理释放的函数与所有者。

**交付判定**　交付每类能力与许可的获取、复用、释放、失败表及预期观察值。

**失败处理**　缺少执行证据的统计先标未证实。

<a id="01e"></a>
## 01e　界面与 IPC 消费合同

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W01 · U Tauri 与前端 · 0.5 人日 · 规划与对照 |
| 先取得 | [00a](plan_00.md#00a)、[00b](plan_00.md#00b) |
| 责任文件组 | [U0](../parallel/ownership.md#u0) · [U1](../parallel/ownership.md#u1) · [U2](../parallel/ownership.md#u2) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C05](../contracts/interfaces.md#c05) · [C07](../contracts/interfaces.md#c07) · [C08](../contracts/interfaces.md#c08) · [C09](../contracts/interfaces.md#c09) |
| 验收 | [V09](../validation/matrix.md#v09) · [V11](../validation/matrix.md#v11) |
| 交给 | [02c](plan_02.md#02c)、[02d](plan_02.md#02d) |

1. 列出实际命令名、序列化大小写、旧字段和状态提示。
2. 准备跨工作区、超出 JS 安全整数、迟到回复与 stale 夹具。

**交付判定**　交付不依赖后端开发分支的 JSON 例对，约定错误可见性和兼容期。

**失败处理**　保留旧字段读取和旧捕获，不向生产写假数据。
