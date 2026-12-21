# 04　渠道、通知和故障恢复

[接口 C06](../contracts/interfaces.md#c06) · [接口 C07](../contracts/interfaces.md#c07) · [计划 05](../plans/plan_05.md) · [验收 V08](../validation/matrix.md#v08)

## 目标类型

现有 `WeixinDeliveryTarget` 用 source_im、wecom、context_ref 等组合表达五个渠道。保留旧结构作持久化解码边界。新内部结构可表示为公共身份加一个不可同时取多值的枚举。以下为拟定形状。

```text
FrozenDestination {
  owner_scope, definition_generation, binding_revision,
  account_id, credential_generation, destination
}
Destination =
  WeixinSelf { peer, original_context_ref }
  | Wecom { peer, chat_type }
  | DingTalk { staff_or_conversation, chat_type }
  | Feishu { open_or_chat_id, chat_type }
  | QqOriginal { peer, chat_type }
```

| 平台 | 地址来源及限制 | 发送和消费边界 |
|---|---|---|
| 个人微信 | 扫码本人私聊，原账号与原上下文引用 | 不获取较新 token 替代旧目标。未收到真实上下文时保持待配置 |
| 企业微信 | 原机器人、权限、交互事实，组合地址核对单聊/群聊后取原 peer | 群选择明确，口令一次性，非定时后台通知与每项定时绑定分开 |
| 钉钉 | 单聊 staff 身份，群聊 conversationId；不能从临时回复地址推导主动目标 | 原框架 notify_text 及平台回执。不使用已过期会话 URL |
| 飞书 | 单聊 open_id，群聊 chat_id；校验当前应用和凭据代次 | 不把 user_id 当作 open_id。支持经核验的目录及原会话 |
| QQ | 只沿已有原会话能力，单群地址分别处理 | 不默认加入通用桌面收件人列表。未知结果禁止自动重发 |

钉钉和飞书的近期接收位置沿原 SQLite 目录，按工作区和数据代次隔离，保留 512 项上限。目录只供选择，不能授予发送权。目录写失败不阻断正常聊天。IM 发起的目标选择不得向群内披露其他会话候选。账号、群权限、联系人变动后复核，不能自动替换失效选择。

## 运行时序

```mermaid
sequenceDiagram
    participant G as 全局调度器
    participant R as 原工作区 Run
    participant D as 原投递账本
    participant C as 原渠道实例
    G->>G: 提交触发及当次定义和目标版本
    G->>R: 按稳定触发身份查找或接纳一次
    R->>R: 提交实际终态和新通知义务
    R->>D: 按原消息 ID 登记或读取
    D->>D: 领取原尝试并核对身份
    D->>C: 复核账号及发送资格
    C-->>D: 原始尝试结果或未确认
    D->>D: 条件结算，不改变 Run
```

全局库与执行库之间没有跨库事务。重复触发按已保存的 occurrence_id 关联原 Run。物理 attempt 更新不改变 Run ID。平台网络动作不占用数据库事务。M 对接专用发送器时先复用 `echo-integration/src/channels/types.rs` 的 `OutboundSendOutcome` 和 `OutboundSendObserver`，仅补主动通知缺失的信息。不要再引入五份状态机。

## 并发和提交边界

1. 各渠道独立控制连接与停止顺序。获取原实例、账号代次及有效发送租约后释放短控制锁。等待网络期间保持该实例的有效期，退役时关闭新准入并等待原调用收尾，禁止从新连接重选实例。
2. 原框架已有 `ChannelHandle` 与停机监督。优先在该合同内持有原代和发送责任。取得许可前后复核身份，不能简单移除锁后读取可替换插件。
3. 明确本地未接纳时才允许等待原队列或安全延期。若已持久化 effect_started 又缺少原始未发证明，按未知处理。记录当前系统可能把锁竞争结成 Failed 的反例，改造后不得丢失这类可证明未发的义务。
4. 一次消息的当前状态由 delivery 表持有，attempt 记录实际尝试。平台明确拒绝保留平台码，通用传输错误不能随意归类为拒绝。长结果按平台规则处理；摘要或超长提示必须能定位原运行。

## 断点试验

| 断点 | 重开或重试行为 |
|---|---|
| 定义或收件人尚未确认 | 无新发送，旧定义不混新内容 |
| 触发已记录，原工作区失效 | 标记不可用，禁止转到全局库 |
| Run 已启动，执行者消失 | 旧调用中断，不重放未知写入 |
| 新运行的终态已提交，尚无投递行 | 只补原义务的接纳，失败和成功均覆盖。旧历史失败无新资格不能补发 |
| 投递已接纳，尚未发送 | 按既有领取语义推进，保留原始路由 |
| 网络已开始，回执丢失 | 保留未知，重开后不主动重发 |
| 已接受，旧回执迟到 | 条件更新拒绝旧尝试，不能覆盖当前结果 |

旧消息 ID 用原版本与字节计算。新类型不能直接重新序列化旧记录来计算 ID。金样须覆盖微信、企微后台、三种 source_im 和重启。
