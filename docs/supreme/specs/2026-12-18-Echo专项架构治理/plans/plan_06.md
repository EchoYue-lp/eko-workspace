# 06　应用和渠道解耦

[总计划](roadmap.md) · [写入边界](../parallel/ownership.md) · [接口](../contracts/interfaces.md) · [验收](../validation/matrix.md)

**未启动 · 4～6 人日**。缩小服务依赖，按生命周期拆分大型入口。每步只替换一个调用方向。共享文件改动由 I 按集成清单落地。

[设计 05](../design/05-runtime.md) · [设计 04](../design/04-delivery.md)

阶段编号表示工作领域。按任务依赖和建议批次领取，允许不同阶段交错。路径组为将来可申请的最大范围，实际派发只取必要文件。00～02 只做分析、接口草案与隔离实验。计划文件以 R01 为基线，实际进展由 I 另记。

<a id="06a"></a>
## 06a　统一真实工具目录装配

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W05 · R 执行与工具 · 1～1.5 人日 · 实现与定向验证 |
| 先取得 | [X1](plan_X.md#x1) |
| 责任文件组 | [R0](../parallel/ownership.md#r0) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C02](../contracts/interfaces.md#c02) · [C12](../contracts/interfaces.md#c12) |
| 验收 | [V03](../validation/matrix.md#v03) · [V04](../validation/matrix.md#v04) |
| 交给 | [04c](plan_04.md#04c) |

1. 列出全局启动、工作区独立 primary、池化继承、插件刷新、子角色路径。
2. 抽取可重复装配函数，按真实目录身份只安装一次；给 I 提供注册参数及调用点。
3. 在最终模型请求测预算，按需延迟暴露，保持 tool_search 可发现性。

**交付判定**　六个定时工具在允许的主角色真实可用，禁用和子角色上界有效。实际完整装配满足 16000 B 与 4000 估算 token。

**失败处理**　退回原目录装配，缺失能力明确报错，不从全局借用目录。

<a id="06b"></a>
## 06b　拆出应用装配及作用域访问

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W05 · I 集成与装配 · 1～1.5 人日 · 实现与定向验证 |
| 先取得 | [X1](plan_X.md#x1) |
| 责任文件组 | [I1](../parallel/ownership.md#i1) · [I0](../parallel/ownership.md#i0) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C02](../contracts/interfaces.md#c02) · [C12](../contracts/interfaces.md#c12) |
| 验收 | [V03](../validation/matrix.md#v03) · [V10](../validation/matrix.md#v10) |
| 交给 | [06c](plan_06.md#06c)、[07a](plan_07.md#07a)、[06d](plan_06.md#06d) |

1. 按启动顺序提取工作区访问、全局连接与服务持有，保留作用域租约。
2. 定义共享文件补丁顺序，保留原弱引用发布、回滚及停机行为，阶段内用旧实现接线。

**交付判定**　原工作区与全局数据库不串，旧 AppState 调用者可继续通过门面运行，骨架独立可编译。

**失败处理**　恢复原装配顺序，按单个服务退出新适配。

<a id="06c"></a>
## 06c　拆分渠道运行时

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W06 · M IM 与投递 · 1～1.5 人日 · 实现与定向验证 |
| 先取得 | [05c](plan_05.md#05c)、[06b](plan_06.md#06b) |
| 责任文件组 | [M0](../parallel/ownership.md#m0) · [M1](../parallel/ownership.md#m1) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C07](../contracts/interfaces.md#c07) · [C08](../contracts/interfaces.md#c08) · [C12](../contracts/interfaces.md#c12) |
| 验收 | [V08](../validation/matrix.md#v08) · [V09](../validation/matrix.md#v09) · [V10](../validation/matrix.md#v10) |
| 交给 | [06d](plan_06.md#06d) |

1. 先分离测试与命令解析，再提取入站、会话协调、输入泵和恢复。
2. 保留已有 management、outbound、input_pump 模块与原状态，统一转交注入的接纳上下文。

**交付判定**　同一输入只领取一次；重连、发送、取消和退役顺序符合原约束，旧 handler 无法操作新实例。

**失败处理**　每次提取仅一类职责，退回转发入口，不新建第二条消息循环。

<a id="06d"></a>
## 06d　切换真实组合根与退出顺序

| 执行信息 | 约定 |
|---|---|
| 批次、责任及工作量 | W09 · I 集成与装配 · 1～1.5 人日 · 实现与定向验证 |
| 先取得 | [06b](plan_06.md#06b)、[06c](plan_06.md#06c)、[07a](plan_07.md#07a)、[07b](plan_07.md#07b)、[07c](plan_07.md#07c)、[07d](plan_07.md#07d)、[08d](plan_08.md#08d)、[05d](plan_05.md#05d)、[05e](plan_05.md#05e) |
| 责任文件组 | [I0](../parallel/ownership.md#i0) · [I1](../parallel/ownership.md#i1) · [I2](../parallel/ownership.md#i2) |
| 对接 | [C01](../contracts/interfaces.md#c01) · [C02](../contracts/interfaces.md#c02) · [C06](../contracts/interfaces.md#c06) · [C07](../contracts/interfaces.md#c07) · [C10](../contracts/interfaces.md#c10) · [C11](../contracts/interfaces.md#c11) · [C12](../contracts/interfaces.md#c12) |
| 验收 | [V01](../validation/matrix.md#v01) · [V03](../validation/matrix.md#v03) · [V07](../validation/matrix.md#v07) · [V08](../validation/matrix.md#v08) · [V10](../validation/matrix.md#v10) · [V14](../validation/matrix.md#v14) |
| 交给 | [X2](plan_X.md#x2) |

1. 统一写入共享文件，先安装启动资源和能力，再开放新调用，接入原启动恢复。
2. 按已接纳的原实例排空、超时和失败回滚路径核对；移除已替代的重复注册和过期路由。

**交付判定**　真实工作区、GUI、IM、定时、后台同源装配均通过。不得要求 UI 投影完成才结算。

**失败处理**　仅在旧程序可读取原数据时退回旧组合；新根继续隔离，绝不错误开库。
