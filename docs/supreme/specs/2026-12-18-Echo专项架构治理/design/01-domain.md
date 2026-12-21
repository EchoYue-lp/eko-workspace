# 01　领域对象、身份与状态

[总设计](../design.md) · [合同 C01](../contracts/interfaces.md#c01) · [完整关系](../database/relations.md) · [计划 01](../plans/plan_01.md)

## 对象到数据的映射

| 实体及现有入口 | 唯一事实与键 | 写入或转换规则 | 展示及清理 |
|---|---|---|---|
| Workspace、ScopedChatRuntime | 物理 database_id、workspace_id、product_data_generation；活动 host_generation 独立 | 原 host 打开、租约在执行期有效。恢复时重新验证原持久身份 | GUI 选中项不得改变已接纳工作 |
| Conversation | database + conversation_id + epoch；history_generation 控制历史页 | 重建会话推进 epoch，归档与删除分开 | 归档保留，删除分步骤可重开 |
| ConversationInputPayload、RunInputSnapshot | 原地址、input_id、revision、payload_sha256、来源 | 录入原文本、附件和模式，排队编辑沿原版本 CAS | 排队成功不能推断某个工具已中断 |
| Message、PackedMessage | 会话 epoch、message_key、canonical_ordinal、原模型调用来源 | 单次模型调用内合并，保留有序块及原始、批准成员 | 可见页只读批准与确认后的内容，窗口引用可复用 |
| TaskRun | Run ID、原会话、根消息、工作区、revision | Run 的当前状态由执行路径保存；目标及其修订独立 | 列表读取摘要，详情按需校验 |
| AgentSession | 原业务作用域、稳定 session_id、首个 owner、角色 | 同会话可继续多次调用，不因父 Run 更新而换身份 | 不根据名称或 GUI 焦点重新归属 |
| AgentInvocation | execution_id、session_id、parent_run_id、可选 parent_execution_id、producer_epoch | 接纳、执行、结果和回执由原身份条件更新 | 禁止用工具调用 ID 代替子调用 ID |
| ToolExecution | execution_id 与平台 tool_call_id 按原调用关联，detail_ref 定位 | 每次实际尝试分别保存，详情按流和位置取回 | UI 可只读摘要。失败和原退出值不可丢失 |
| Todo | conversation_id、todo_id、revision | 会话内修订，与某个 Run 可分离 | 勾选不签执行、目标或通知成功 |
| Schedule / Occurrence | 稳定 schedule_id、定义代次、控制修订、触发时刻；物理 attempt 独立 | 原版本择时，任务更新不改过去的触发 | 历史保留原快照，退休不清掉已接纳任务 |
| Notification / Delivery | 原运行、冻结目标、消息 ID、尝试 ID | 由现有投递表记录尝试，收件人变更只能影响后继触发 | 平台接受、收到和已读不能互相推导 |
| Evidence / Rule / Skill | 作用域、候选标识、版本、源摘要、原变更 ID | 审核前重新核对，写入与投影结果分别记录 | 冲突时展示差异，原记录保留 |

## 数据形状

业务对象保留业务语义，存储行只承载查询所需字段及原始细节定位，接口投影按实际读者裁剪。例为 `TaskRun → RunHeader/RunDetail → RunSummary`。原代码已经有 RunHeader，先复用；不能再造一份平行状态。列表不应为展示一个名称解码所有工具结果。未对外暴露的内部 ID 不直接用于授权。

### 最新任务模式

当前 `conversation_input.rs` 和 `domain_plugin.rs` 已保存显式 TaskMode 及其封存配置。排队编辑保留原模式，未选模式保留原摘要。内置模式按已有稳定枚举读取，不能附带自定义配置；显式领域插件与模式互斥。自定义模式的技能、MCP、插件、Hook 与工具清单只引用既有能力，不改变权限。用户编辑模板不能修改已接纳输入。任务从 GUI 项目切到全局、从 IM 追加或从定时触发时不得隐式继承当前页面的模式。定时任务的模式继承是独立产品决定，本计划保持已有行为。

### 持久化和传输

- 在同一协议中区分缺省、显式空、false 和未知。字节、签名、原生工具参数、opaque 载荷和数组位置必须无损。
- 有序 u64 按当前大端 8 字节 BLOB 合同保存。已有 INTEGER 字段维持有符号有效范围，不能整库机械转换。新 IPC 使用十进制字符串或不透明游标，旧数值只读安全区间。
- 活动身份依赖租约；数据库持久身份可跨重启。运行开始后不重新解析当前工作区，不能以旧账号签名验证新账号。
- 原错误分为输入无效、权限拒绝、版本冲突、暂不可用、数据损坏、未确认副作用。每类必须有可观察的结果。冲突能刷新重选，未知结果先查原事实。

## 设计输出

01a～01e 各组返回对照表，每行至少包括生产函数、实际状态归属、写入键、读取函数、原始错误、重试准则、退出条件和负向用例。I 对齐后给下游一个版本，禁止各消费方自行补默认值。
