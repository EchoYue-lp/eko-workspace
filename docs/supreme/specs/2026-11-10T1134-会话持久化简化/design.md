---
title: Echo 会话持久化简化设计
artifact: design
carrier: markdown
---

# Echo 会话持久化简化设计

> 历史归档，记录 2026-11-10 文件式会话保存路径的故障证据和阶段设计。当前应用的持久化方案和验收见 [SQLite Goal](../2026-11-12T1749-SQLite会话存储与输出去重/goal.md)。

## 设计结论

保留现有 prepare → apply → ACK 的恢复合同，收缩其正常执行成本：同一次操作只解析一次相同 payload；正常保存不扫描无关会话；权威提交后的可重建索引维护退出成功回执的必经路径；ACK 超时后先用原请求核对同一次提交，再记录失败。

这是跨 Framework 与 Echo 的阶段设计提案，不代表生产代码已经修改或通过验证。用户本轮授权为“给出具体的设计，里面需要有现状实现，和优化计划”。实施计划见 [会话保存关键路径收敛](plans/plan_01_会话保存关键路径收敛.md)。本主题不接管告警清理、默认数据目录改名、提示词修改或既有整体交付任务。

## 源码与证据切点

日期为 2026-11-10，时区 Asia/Shanghai；源码核对切点为当日 11:34。工作根为 `/Users/ls/MyWork/code/ylp_agent_learn/lp-agent`，与本聊天宿主工作根一致。

| 仓库 | HEAD | 本次作用 |
| --- | --- | --- |
| 顶层 | `072a360ffe5fdc329aab1c3c2a44d3be6d74f154` | 承载本阶段跨仓设计和计划 |
| Framework | `3413d64dae23353c6d02c546ac374deded855827` | 通用持久化协调器、File/SQLite 后端与原子文件操作 |
| Echo 应用 | `3c21fbfd522abfa8a15d10c46198230a77070c7a` | 应用装配、产品事件与保存提示 |

上表的 HEAD 只用于定位阅读来源，约束本次实际审阅内容的是逐文件 SHA-256。

收尾复核（2026-11-10 14:20 前后，同一主机与时区）重新计算上述七项摘要，全部与表中一致，Framework 也仍在 `3413d64`、其四个引用文件工作树干净。复核时顶层与应用 HEAD 已分别前移，两处都来自其它会话：

| 仓库 | 复核时 HEAD / 分支 | 与阅读切点的关系 |
| --- | --- | --- |
| 顶层 | `54322810a53127597f2ec6f658c082e40bc1fa36` / `fix/Echoyue/echo-data-directory-20261110` | 在 `072a360` 之上新增“同步 Echo 提示词主线与精确风险绑定”，并把应用 gitlink 更新为 `f9ef7265`；本次复核未改动该 gitlink，也未切换或提交分支 |
| Echo 应用 | `f9ef7265bcc72c18d5af23daffe2a07785de0a1e` / `fix/Echoyue/startup-warnings-20261110` | 与阅读切点 `3c21fbf` 同父（`23351637`），是并列提交而非其直接后继；本设计引用的三个应用文件在两提交间逐字节相同 |

应用工作树当前带有其它会话未提交的文档与配置改动，不属于本设计；本文只描述读取切点的行为，不声称应用 HEAD 或工作树等同 `3c21fbf`。框架由另一会话冻结验证，本 writer 只维护本主题文档。文档曾写在顶层分支 `doc/Echoyue/conversation-persistence-simplification-20261110`（tip 仍为 `072a360`，无本任务提交），该分支已按协调回执释放；本次复核在同一工作根的另一分支上进行，未做 stage、commit、push 或 checkout。

关键文件内容摘要如下，避免仅凭 HEAD 把其它会话的后继源码当作本次已审内容：

| 文件（相对主根） | SHA-256 |
| --- | --- |
| `echo-agent/src/state/file.rs` | `dec3aab624e7ff045066b22cd1bb2944fa26c5097aefa15dce22edcfa4cd71d9` |
| `echo-agent/src/state/mod.rs` | `ea3be4862a568e8fd79a4f13dd451ac802749e39bc4b682beb6da0b6c1e0d03c` |
| `echo-agent/src/agent/snapshot.rs` | `7d4948c17dceaa7ed1eaed3f44feb288fcf8f31f5900c16f119b7271efdc8f73` |
| `echo-agent/echo-state/src/memory/file_conversation.rs` | `3ece8819c7c3dfffbc3fdd14e5b11773e9c2da543c1d2c514c45fefe868bdb45` |
| `echo-agent-cli/echo-agent-app-core/src/chat_event_log/journal.rs` | `8353b599c2e80cd620ba935cb8a11eb75e9477e6e6546bdd6668bd350750fece` |
| `echo-agent-cli/web-frontend/src/stores/chatStore.ts` | `0a4ec9a6e14ea2666f091d1954e440a1fc32ba97b763ccd893c9ac33ab1d8491` |
| `echo-agent-cli/web-frontend/src/hooks/chatEventHandler.ts` | `51d6b0eb8fc1ee797fb68bbc7546ba1a977a77384b4526bd98b84848d46de262` |

以下 `.eko` 路径只描述故障发生和本次读取时的布局，不规定未来默认目录名称。目录改名由专门会话处理；实现必须沿既有数据根和路径 API，不复制这些绝对路径。

## 目标与范围

用户可见目标是：正常聊天及时获得真实的保存确认；历史增长不再使一次小更新扫描所有会话；崩溃和超时后能恢复同一次保存，不重复执行工具；辅助索引损坏不会把已经完成的保存误报为失败。

范围包括 Framework File runtime-state 的读写与恢复路径、现有 transcript settlement 协调器、Echo 对原保存事件的呈现，以及相应的真实消费者验证。File 后端的性能优化由通用框架拥有，GUI、IM 和 cron 共用，不能建立 GUI 专用的旁路保存器。

本次不更换存储引擎，不给 Echo 启用 SQLite，不合并 TaskRuntime journal、ChatEventLog、transcript 和模型上下文，不新增 Outbox、数据库、后台调度器或公开状态枚举。不改依赖、锁、风险接受或原生消息格式；不放宽 10 秒保存预算，不删 raw/approved 内容来压缩样本。

本次优化并不承诺把完整 checkpoint 改成增量写。transcript 已采用追加日志；checkpoint 仍完整保存当时的模型工作窗口。正常路径的“增量处理”具体指追加 transcript、更新目录元数据和复用已有解析结果。

## 现状实现

### 数据职责

| 数据 | 当前 owner | 用途与保留原因 |
| --- | --- | --- |
| 模型工作窗口 | `ContextManager` | 保存当前模型看到的消息、摘要和内部上下文；可能已压缩 |
| ReAct 恢复状态 | `FileRuntimeStateStore` / `AgentCheckpoint` | 恢复模型上下文、技能、阻塞原因、cwd、投影 cursor 和 pending；不能假定由 Task journal 重建 |
| 用户历史 | `FileConversationStore` | 当前 manifest 与追加消息日志；保存已提交的 transcript |
| 任务执行事实 | TaskRuntime `events.jsonl` | Goal、TaskRun、PlanTask、steer 等运行事实；其 checkpoint 和读投影可重建 |
| 产品交付事件 | `ChatEventLog` | GUI/IM 等消费原事件和保存观察；不替代 runtime-state 或任务事实 |
| 诊断 | Trace / 应用日志 | 耗时和错误观测，不授予执行或保存成功 |

不同职责是必要的；相同 payload 在多次校验中反复解析、辅助投影阻塞确认，是可消除的成本。历史架构说明见 [应用持久化边界](../../../../echo-agent-cli/docs/zh/architecture/persistence.md)，Framework 合同见 [ADR 0056](../../../../echo-agent/docs/adr/0056-durable-transcript-projection-settlement.md)。

### 当前主路径

```mermaid
flowchart TD
    A[Agent 保存安全点] --> B[AgentPersistenceCoordinator 建立绝对 deadline]
    B --> C[读取 scope / runtime owner 并恢复校验 payload]
    C --> D[冻结当前窗口、计算 transcript batch 与 cursor]
    D --> E[CAS 写 checkpoint + pending]
    E --> F[ConversationStore 幂等 apply]
    F --> G[ACK：校验原 pending 与投影回执]
    G --> H[写 runtime owner：cursor-after、ACK proof、清 pending]
    H --> I[写 scope owner]
    I --> J[同步修复可重建 scope index，可能再次全扫描]
    J --> K[返回 ACK receipt，发布 Settled]
    G --> L[effect deadline 到期]
    L --> M[CAS 记录失败，再读取确认失败分类]
    M --> N[无法确认则 Deferred / OutcomeUnknown]
```

实际入口是 `AgentRunSnapshot::save_runtime_checkpoint`；配置了 ConversationStore 时调用 `save_transcript_projection`，并只把 `Settled` 当作该保存安全点成功。`Deferred` 会转成 `TranscriptProjectionDeferred`，由原运行时处理，不只是 UI 提示。

协调器默认总预算为 10 秒。`PersistenceOperationDeadline` 对正常预算预留 2 秒用于失败分类持久化；prepare/apply/ACK、后续核对共享同一个绝对 deadline。短预算沿原规则处理，不创造额外时间。

`FileRuntimeStateAuthority` 已拥有规范化 root、共享 lease 和 scope/runtime 分片锁。同 root 的多个 Store 实例共享该 authority。文件写入沿现有原子替换和耐久屏障；调用方 future 被撤回时，已准入的 blocking 操作仍可能继续，因此 timeout 不能表示没有提交。

### 已有优化与未收敛部分

| 已存在且应复用 | 当前缺口 |
| --- | --- |
| CAS 一次解析请求，向 pending-transition 和 owner writer 传递解析结果 | ACK 仍有独立 request/owner 校验和重新恢复 payload |
| CAS/load 在一次调用内共享 `runtime_records_sync` 结果 | 多次 Store 调用之间仍重复全扫描；ACK reconcile 后还会单独读取目标 owner |
| `live_owner_from_records_sync` 和 `reconcile_scope_owner_from_records_sync` | ACK 未完整复用这组 helper |
| `write_runtime_owner_with_payload_sync` | ACK 仍使用会再次校验的普通 writer |
| `repair_scope_index_with_records_best_effort` | ACK 提交后仍走无已有 records 的修复入口，触发扫描 |
| ACK 原请求幂等 replay 返回 `AlreadyCurrent` | ACK timeout 后主要尝试保存失败分类，没有优先通过原 ACK 请求确认已经提交的结果 |
| 前端按原 journal 保存 `TranscriptSaveObservation` | 能显示 deferred，但后端迟到确认未发布时，界面不能自行知道磁盘已经提交 |

这些不是待新增的并行机制，应在原调用链上收敛。此前 [执行与保存可靠性设计](../2026-11-07T1729-执行与保存可靠性/design.md) 已完成其声明切点的操作内优化与受控验收；本故障是新的运行样本，不改写旧通过或失败。

## 本次故障证据

故障 generation 为 `conv-1794280222345-tbayjc`，操作为 `transcript-projection-v1:5cb52883381cdbde93abc4a148e76c731db0c4e8fa556c640b9861d3879ed99e`。

只读证据来自当时的 `/Users/ls/.eko/logs/app.log`、该 workspace 的 conversation manifest、runtime owner 和对应 ChatEventLog。未启动、退出、点击或重放运行中的 Echo，未修改用户数据。

| 当地时间 | 实际观察 |
| --- | --- |
| 11:14:56.597 | 保存开始；绝对 deadline 为 11:15:06.597 |
| 11:14:59.410 | 开始该 operation 的 transcript apply |
| 11:15:01.308 | apply 阶段结束，耗时约 1.898 秒；随后流程进入 ACK，表明其返回了可接受的投影回执 |
| 11:15:04.195 | ACK 路径的 owner 原子写阶段结束；随后又进入 owner scan |
| 11:15:04.665 起 | 已出现失败分类 CAS 阶段；原 blocking ACK 可能仍在收尾 |
| 11:15:06.597 | 总预算耗尽；ACK 外围阶段结束 |
| 11:15:06.606 | 产品事件记录 Deferred / OutcomeUnknown |
| 11:15:13.626 | 日志记录从 checkpoint 恢复，68 条 runtime 消息、35 个 completed tool calls；不据此认定用户任务已经完成 |

后续只读交叉核对：conversation 的 applied-operation digest 与该操作一致；runtime `transcript_ack_proof` 匹配；pending 已清除；scope/runtime revision 都为 66；用户历史 56 条与投影 cursor 56 项一致。该 owner 为 2,078,171 字节，runtime payload 有 68 条消息。它描述活动恢复上下文，并非“整个历史日志必须每次重写”的证据。

日志中单次 owner payload validation 约 0.31–0.73 秒，而 owner 文件读取通常不足 1 毫秒，ACK 原子写阶段约 10 毫秒。这支持优先调查重复解析/校验和提交后扫描；不能把故障直接归因于磁盘容量或文件系统写入慢。

此前看到的 `transcript_ack` 约 5.17 秒包含该 span 存活期间的 timeout 分类与核对工作，不能全部算作 ACK 文件写入耗时。阶段离开日志也不单独证明提交成功；以上成功判断来自后续实际落盘 proof 的交叉核对。

本轮尚未把运行中的二进制 `.d`/fingerprint 绑定到上述源码 HEAD，未取得独立可重复 RED，也没有新的 A/B、release 性能或 App 验收结果。运行证据与源码路径相互支持，但不冒充精确同源程序验证。

## 参考实现与候选取舍

本对话实际读取了 [VS Code WorkingCopyBackupTracker 源码](https://github.com/microsoft/vscode/blob/main/src/vs/workbench/services/workingCopy/common/workingCopyBackupTracker.ts)：它按 working copy 的内容版本跟踪变化，合并和延迟备份，关闭前单独协调备份。可借鉴的是“变化跟踪、正常路径成本与关闭恢复分离”；编辑器备份可取消的行为不能直接套到已准入的 Agent 物理写入。

本轮还查询了 Anthropic 官方 SDK 仓库的 session-store、session-resume 和 transcript-mirror 文件目录；仅目录或文件名称不能证明它们如何提交。Claude 官方文档本轮访问失败，不以旧 ADR 中的引用替代本轮已读实现。

| 候选 | 选择与理由 |
| --- | --- |
| 继续提高 timeout | 不采用。无法解释已提交却未确认，且掩盖每次全扫描的增长成本 |
| 合并成一个新全局事件库或改用新数据库 | 本次不采用。尚未证明能无损替代模型上下文、可见历史、任务事实和产品交付的不同职责；实现代价也超过本故障所需 |
| 在 GUI 再做一层自动重试/后台保存队列 | 不采用。会复制框架恢复和保存权威，并可能重放已执行工具 |
| 保留原提交合同，消除重复工作，索引按需修复，原 ACK 幂等核对 | 采用。已有原语能够表达，公开 API 和磁盘格式可保持 |
| 共享 authority 内维护可失效的精简目录 | 纳入目标。解决暖态全库扫描；仅保存可重建元数据，不保存第二份正文或授予提交成功 |

## 分层与复用

| 层 | 责任 | 复用与约束 |
| --- | --- | --- |
| Framework 通用机制 | checkpoint CAS、operation 幂等、deadline、ACK 核对、File authority 目录与恢复 | 复用原 Store trait、原请求/receipt、原 lease/锁、原子写；不注入 Echo 产品字段 |
| Echo 产品策略 | 沿原 ChatEventLog 呈现保存状态，配置原超时，组织 GUI/IM/cron 生命周期 | 不读取私有文件来猜成功，不建立保存状态机；不因 GUI 提示更新而重启执行 |
| 适配边界 | SDK/Host 携带既有请求、receipt 和绝对 deadline | 本次不新增 wire operation/字段；generic coordinator 的改变仍需实际适配器验证 |

原 Rust 标准库集合与现有共享 authority、keyed blocking executor 足够支撑目录和锁。文件耐久语义继续复用项目封装，不能用裸写替换。无需新增第三方依赖或平台特有后台服务。

## 目标数据流与提交边界

```mermaid
flowchart TD
    A[原 Agent 保存安全点] --> B[同一 coordinator 与绝对 deadline]
    B --> C[读取目标 scope / runtime，复用一次解析结果]
    C --> D[原 CAS prepare：checkpoint + pending]
    D --> E[原 ConversationStore apply：本次 transcript batch]
    E --> F[原 ACK：核对 operation、epoch、revision、cursor]
    F --> G[耐久提交 runtime owner + scope owner]
    G --> H[更新共享目录元数据并返回原 ACK receipt]
    H --> I[原 journal 发布 Settled，运行时继续原流程]
    C -.冷启动或目录失效.-> R[原 blocking owner 内恢复并重建目录]
    J[既有目录枚举 / 恢复入口] -.按需.-> K[物化或修复可重建 scope index]
    F -.回执超时且仍有剩余预算.-> L[原 ACK 请求重取幂等回执]
    L --> M{取得 Applied / AlreadyCurrent?}
    M -- 是 --> H
    M -- 否 --> N[保留真实 Deferred / Conflict / Blocked]
```

ACK 成功仍要求原合同中必要的权威记录已经耐久提交；runtime owner 写入、scope owner 写入之间的 crash cut 沿原 owner-first 恢复，不伪装成跨文件原子事务。不得因为某个 `atomic_write` 返回、pending 不见、时间戳较新或 cursor 数量相等就直接发布 Settled。

`_scope_index` 是可重建目录投影。正常 prepare/ACK 不必先把它写到最新再返回 receipt。原有枚举/恢复入口需要物化该文件时从权威状态重建；缺失、过期或写失败只影响投影，不授予或撤销提交。索引补全使用原调用方和 blocking owner，不另起常驻修复队列。

### 同操作内的解析与校验

ACK 与 CAS 共用已有 helper 思路：一个请求 payload 只恢复解析一次；一个目标 owner 在该次锁内读取和校验一次；后续 transition、proof 和 writer 使用同一已解析值。保留全部版本、原生内容、pending lineage、operation digest、expected revision、epoch、cursor 和退休校验。

复用解析结果仅对当前不可变快照有效。内容被改变后必须重新校验相应新值；不得跨 revision 把旧 payload 的通过状态用于新 owner。保存过程中不持有 ContextManager 锁执行文件 I/O。

大 payload 的解析、摘要和完整校验放入现有 keyed blocking 操作，避免在构造 future 或 async executor 的单次 poll 中同步完成大块 CPU 工作。原队列与锁之后、耐久变更之前仍检查同一绝对 deadline；offload 不产生新的执行器，也不承诺能抢占已开始的同步代码。

### 同一 authority 内的暖态目录

扩展现有 `FileRuntimeStateAuthority`，维护 root 内 runtime identity、所属 scope、revision/epoch/lifecycle 及恢复所需的小型 owner 元数据。目录不保存完整 checkpoint 正文，不新增磁盘文件或公开 schema，不替代权威 owner。

约束如下：

1. 在同 root 的共享 lease 下初始化；目录完整建立前，仍走原权威扫描与恢复。deadline/cancel 中断不得发布半份目录。初始化和失效后的重建必须在同一 authority 内与实际变更互斥，不能一边扫描一边让其它 scope 提交后再发布过期目录；沿原 blocking 准入建立恢复屏障，不建立另一个写 owner。
2. 冷扫描逐项验证后丢弃正文，只保留必要元数据；避免让所有会话正文长期驻留内存。目录内存随 owner 数增长，不随正文总字节数增长。
3. 暖态 load/CAS/ACK 用目录定位目标；目标 owner 仍实际读取和校验一次。其它 scope 的正文不进入本次正常保存。scope retirement、枚举等确需涉及多个 generation 的路径仍读取其实际目标。
4. 所有写入、创建、原始 save、CAS、ACK、retire、clear 和删除必须经现有统一 writer/remove 点，在原锁内更新目录。多个 Store 实例不能各自维护副本。
5. 已准入 blocking 操作即使调用方超时，也由原物理 owner 在完成后更新或失效目录；future drop 不能提前把目录当作最新状态。
6. 结果无法确认、部分 owner-first 提交、目录与目标不一致时，先失效受影响 scope；无法确定影响范围时失效 root。下一次调用恢复真实记录，不能用缓存覆盖磁盘。
7. 目录只用于定位与避免重复恢复，成功仍来自真实 receipt。持久化 `_scope_index` 不能用于初始化一份未经权威记录验证的暖态目录。
8. 活动 Store 的一致性以持有 lease、通过 Store 访问为前提；不新增文件监听器。目标文件仍逐次读取校验。用户或其它程序绕过 lease 修改无关文件的即时全局发现不属于本次保证；重开/失效后完整扫描仍须识别损坏。

锁顺序固定为 authority 恢复准入 → 原 scope 锁 → 原 runtime 锁 → 目录元数据短临界区。全局目录锁不跨文件 I/O 或 await；触发重建时先退出原分片临界区，再在同一绝对预算内重新进入恢复准入，禁止持有分片锁升级恢复锁。暖态不同 scope 仍可沿原执行器并行。

### ACK 超时后的同操作核对

保存协调器保留本次原 ACK 请求，包括原 expected version、scope revision、epoch、projection receipt 和 checkpoint。effect deadline 到期后，在总 deadline 剩余部分内，至多再调用一次既有 `acknowledge_transcript_projection_with_context`，使用同一请求、同一 operation 和原绝对 deadline。

这次调用可能取得已经提交的 `AlreadyCurrent`，也可能在原 ACK 未提交时完成同一次 ACK。后端继续使用原 keyed executor、锁和 CAS；不重新 apply 业务工具，不构造新 batch，不另起 detached writer。原 blocking ACK 尚未结束时，新调用必须等待原串行边界，不绕过它。

只有取得合法 `Applied`/`AlreadyCurrent` 才收敛为 Settled。其它结果沿原分类，剩余时间内才记录并核对失败状态。预算耗尽仍是 OutcomeUnknown，后续 admission/recovery 使用新调用预算核对同一已持久化操作；不能从“可能已落盘”推断成功。

本次不更改 `RuntimeStateStore` 的公开 receipt 或 capability，也不从 `load_runtime_state` 的 cursor/pending 缺失自行拼装 ACK proof。generic coordinator 对 File、SQLite 和 SDK adapter 保持同一幂等合同。

## 失败与产品呈现

真实未确认的保存继续限制新的模型调用、压缩、重置及原终态发布，具体由原运行时权威决定。本设计不把“索引可延后”扩张为“所有保存失败都可忽略”，也不把执行结果和持久化结果合并成一个 UI 猜测。

前端复用现有 `TranscriptSaveObservation`：

- 收到原操作的 Settled，展示已确认；此前 deferred 的同一 operation 得到后继确认时，更新保存提示，不把原 failed execution 自动改成 completed。
- 仍为未知时，主提示说明“本次保存尚未确认”；此前成功只说明此前切点，不覆盖新内容。
- 技术 detail 供现有错误详情查看；不新增让用户手动管理 ACK、scope 或恢复收据的控制台。
- 同一文本的用户新输入仍是新操作。自动恢复只能核对原保存，不能自动重发用户问题或已执行工具。

现有 UI 已具备其中大部分行为；优先验证真实接线，只有发现缺口才修改原组件。未收到后继原 journal 事件时，UI 不直接查询私有 owner 文件来“消除”警告。

## 异常场景与验收标准

| 场景 | 必须观察到的目标行为 |
| --- | --- |
| 正常保存 | 原 prepare/apply/ACK 路径真实 Settled，native messages 与原始工具结果保持 |
| ACK 已提交、索引写慢/缺失/只读 | 保存确认不等待索引补全；重开与枚举仍能从权威 owner 得到同一状态 |
| ACK 已提交但 receipt 迟到 | 在剩余预算内用原请求得到 AlreadyCurrent 并确认；只推进一次 revision，无重复 transcript 或工具执行 |
| 到总 deadline 仍无可核验 receipt | 保留 OutcomeUnknown，不延长预算、不发成功；原 blocking 操作保有其资源与后继恢复责任 |
| prepare/apply/ACK 各阶段真实失败 | 保留原 pending/分类或明确阻塞；不能把 auxiliary-index 规则用于吞掉权威写失败 |
| owner 已提交、scope owner 未提交时崩溃 | 冷开/失效恢复原 owner-first 切点，修复 scope 后才使用；不信任旧目录 |
| apply 成功、ACK 未提交时崩溃 | 重试同一 batch 得到 AlreadyApplied，随后完成原 ACK，不重跑工具 |
| 同 scope 两个 generation、同 generation 两个调用方 | 原 CAS/锁裁决，旧 revision 不覆盖；同 root 多 Store 共享目录，不能产生两个写权威 |
| clear/retire/delete 后晚到 apply/ACK | 原 epoch/revision/退休 fence 继续拒绝旧操作，不复活会话 |
| 暖态目标 owner 被损坏 | 目标实际校验拒绝；不因目录已热而跳过验证 |
| `_scope_index` 损坏或缺失 | 不读取其内容授予成功；按需重建，权威数据不被覆盖 |
| 原 raw save、删除、caller drop 或写入结果未知 | 每个实际变更都更新/失效同一目录；重开和下一次读取不见过期正文 |
| 长会话与大量无关会话 | 暖态保存不读取无关 scope 的 checkpoint 正文；没有每次全库 owner scan |
| GUI/IM/cron 与 TaskRun | 复用同一框架修复；原产品 journal、恢复、HITL、附件与 Subagent 能力保留 |
| 后继保存确认 | 更新原保存提示，不逆改业务终态或其它回合 |

### 性能与成本口径

设 N 为 root 内 owner 数、S 为目标 scope 的 generation 数、M 为当前 checkpoint 字节数、Δ 为本次新增 transcript。现状多次全扫描带来与所有 owner payload 总大小相关的成本。

目标是：暖态普通 load/CAS/ACK 的全库扫描次数为 0；单次 Store 操作内同一请求和目标 payload 各至多完整解析一次；提交后 scope-index 全扫描/持久化次数为 0。正文成本仍包含当前 checkpoint 的完整序列化/原子替换及 Δ 的 transcript append，不宣称 O(Δ) 的完整保存。

验证负载分开：本次约 2 MB 的同形脱敏样本；已有 9.5 MB checkpoint profile；固定目标上下文下 1/10/100 个 owner 的扩展矩阵。原 10 秒是失败判定边界，不增加新生产阈值。A/B 在同源工具链、优化级别、同盘和声明负载下报告分阶段 p50/p95、解析/扫描次数和实际终局；不得把旧 debug profile 与新 release 数据比较为收益。

冷初始化仍可能需要 O(N) 的完整恢复，初始化必须使用调用方已有 deadline 并报告独立耗时；未完成不准入。本设计不承诺任意 N、任意坏盘下都能在 10 秒内冷开，也不通过把初始化移出计时来宣称达标。大规模冷恢复是否需要另一个存储设计，由本次测量揭示，不提前扩张实现。

## 实施约束与交付

计划按“锁定真实失败与计数 → 原 ACK 路径收敛及幂等核对 → 暖态目录与完整失效 → 消费者及同源验收”的依赖顺序推进。每步都切换原生产入口并删除被替代重复调用，不保留新旧保存器双轨。全部步骤共同交付本主题一个结果，具体 Todo 与主要文件只在关联 Plan 中维护。

必须补充/更新所属 Framework ADR 0056/0006、通用持久化说明和应用持久化说明；正式行为文档仍归各子仓，本顶层设计是阶段协作材料。examples 和官网按最终实际 API/文档变化同步核对，未变化也须说明原因。SDK pin、Host/三语言、GUI/手机、精确 main CI 与生产行为各自保留验证边界。

源码审查、文档校验、focused tests、同源完整门禁、实际 App 与精确 main CI 分开报告。此文档没有执行上述业务验证，不修改任何风险基线，不授权 GUI 操作或自动重放。本主题的唯一写文件清单和停点保存在主根 `.echo-semantic/local/conversation-persistence-design-20261110-r01/coordination-20261110.json`；共享 MASTER-PLAN 与其它会话文档不由本 writer 更新。
