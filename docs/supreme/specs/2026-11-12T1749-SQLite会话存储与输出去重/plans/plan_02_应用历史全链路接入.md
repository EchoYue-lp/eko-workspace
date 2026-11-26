---
schema_version: 4
slug: 2026-11-12T1749-SQLite会话存储与输出去重/plan_02
outcome:
  summary: Echo 的会话、恢复、ChatEventLog、TaskRuntime 与历史分页主路径使用各自作用域的 SQLite，原接纳与结算行为保持。
  acceptance:
    - 空数据作用域的 Echo 工作区库与用户库装配沿原路径/owner 进入 SQLite；会话/runtime/TaskRuntime 与用户级
      ChatEventLog 没有默认文件写权威或遇错回读旁路。
    - 历史首屏和深页使用索引 keyset 与响应预算，稳定身份、冻结读取点及页面完整性可观察；运行恢复完成前保持只读/禁发送，迟到请求不能跨代次投影。
    - GUI、IM、cron、Task/Subagent、HITL、后台操作与投递、Fork/Side、retention
      和删除的原生产合同完整保留；并行 IM 后继功能进入最终新格式回归。
    - 已替代的应用文件发布/读模型修复路径被删除，业务 CAS、epoch、来源及跨库回执保留；完整应用验证、正式文档与精确风险门禁按最终来源取得。
    - 切换历史存储后，Echo 数据库工具仍可创建/使用独立 sandbox 和用户测试连接；内部状态库不被自动选为工具目标，原只读 profile
      与真实写入能力声明保持。
out_of_scope:
  - 开始实现前须取得 driver-unification、agent-database-tools 与通用 SQLite 存储 outcome
    的实际验证；不能凭计划编号或文件存在启动。
  - 本结果只在空根和自有隔离副本接线；不迁移、不清理现有用户数据；后续只验收新格式数据根。
  - 不迁 memory KV、配置/凭据、Trace、普通日志或附件正文，不重做 IM 投递 owner，不恢复退役产品入口。
  - 不把工作区与用户库合成跨库全局事务，不改变公开 SDK wire 或替用户操作 GUI。
  - 不承担旧 API/字段/序列化字节或数据格式的后向兼容，不实现现有用户数据迁移；保留合理功能并同步当前消费者。
design_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/design.md
design_sections:
  - ref: design.md § 目标行为与范围
    digest: sha256:e4cfb716ceea13a62e0e4e9f20a38f0842932533b18d001936210863b9c0ba12
  - ref: design.md § 数据库作用域与并发
    digest: sha256:12c1337de5b32ecac35b5fda5ddb32fee8c480aa719f9249ac0fe62bd57f3dd4
  - ref: design.md § checkpoint 保存与恢复
    digest: sha256:ed5661f544682820406ed4174e8b8e11920c541e37a38a06fa0b54fe9199e41a
  - ref: design.md § journal 与派生投影
    digest: sha256:432671a8033a0fad57e1096b018214f84db24e258ff1f5f99876a7a635e56224
  - ref: design.md § 历史分页与界面接纳
    digest: sha256:ea141867e7273dce126e0b7b3e4eb12ed80b334db727ea084fc6eaaf57906a93
  - ref: design.md § Fork、删除与保留
    digest: sha256:09f78cfa301c71243153781ba7644391b316c5c9de6a575682048a8e28c9109b
  - ref: design.md § 异常与恢复场景
    digest: sha256:8f2745e01de49d5587e94760cb2afa74e52b10bbb7944d5e5b7caaee35424013
  - ref: design.md § 验收标准与证据口径
    digest: sha256:87471cedcf768adc319bd0b0f199ddd7c6fe81d489c84eee2c322ec392be2872
  - ref: design.md § 公开契约、依赖与正式文档
    digest: sha256:02db96a79834fbcbfb411e52a3044d11a3c5c1097fdd64d2e7c8d77e36f77323
  - ref: chapters/01-数据库表设计.md § 表目录与现有实现映射
    digest: sha256:1d55e61549875d6366892088136e485553e4b88d88beb6af9833a2d2b561baa3
  - ref: chapters/01-数据库表设计.md § 应用索引、可见性与外部资源
    digest: sha256:e6f7bd4e92a23a7039d91ca31f85047d1bb70e6a15bf474ea12e29cf908ded0b
  - ref: chapters/01-数据库表设计.md § 索引查询与事务约束
    digest: sha256:47dc55a01cbb83f6ce627a69ed5a3395616e0b215773f083815b52cf30eaeb00
  - ref: design.md § 驱动统一与依赖验收
    digest: sha256:8bb0e0b34ef424e435513a79ea32c40488e06cb136f5feb4467f40e081cefdbf
  - ref: design.md § Agent 数据库开发与操作
    digest: sha256:83f2cd8126f6844faaf9189b91c320be5c56a3c167e9ef11a0e523e52198e6ab
  - ref: chapters/02-Agent数据库开发与操作.md § 用户连接与实际应用接线
    digest: sha256:11b3362684363bae84fbe5541f629125c9b5cfe87a6ef2eee9bc3cb72fa18e6b
delivery_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/plans/delivery-map.md#echo-integration
todos:
  - id: application-root-and-admission
    summary: 按当前数据作用域装配 SQLite，并建立当前版本的数据根准入。
    files:
      - AGENTS.md
      - echo-agent-cli/AGENTS.md
      - echo-agent/AGENTS.md
      - echo-agent-cli/echo-agent-app-core/Cargo.toml
      - echo-agent-cli/Cargo.toml
      - echo-agent-cli/Cargo.lock
      - echo-agent-cli/echo-agent-app-core/src/workspace/runtime.rs
      - echo-agent-cli/echo-agent-app-core/src/workspace/layout.rs
      - echo-agent-cli/echo-agent-app-core/src/state/app_state.rs
      - echo-agent-cli/echo-agent-app-core/src/infra/factory.rs
      - echo-agent-cli/echo-agent-app-core/src/conversation_archive.rs
      - echo-agent-cli/echo-agent-app-core/src/state/sqlite.rs
      - echo-agent-cli/echo-agent-app-core/src/state/workspace.rs
    acceptance:
      - 按当前已确认产品方向同步主根、CLI 及 Framework 中相关旧文件存储描述，接入前置已验证依赖；原 consumer/锁风险 gate
        仍需按最终来源取得，不修改风险集合来放行。
      - 同根 store 共享共同事务 owner，保留当前版本的运行归属；不保留旧二进制兼容租约。本机产品数据根、绝对
        EKO_DATA_DIR、SSH 执行 cwd 和 workspace generation 的作用保持清楚。
      - 新格式在明确的新作用域初始化，已有不支持的目标数据库拒绝且不修改；不迁移、不回读旧数据，WAL 不适用根明确失败。
      - 延续已验收的数据库工具 feature、标准 ToolPack 与 Echo 可达性，业务查询目标和内部 SqliteDatabase
        不共用连接；不把数据库工具接入重复实现一遍。
      - 归档、内部投递intent/settlement及消息归属从文件切换到当前runtime的同一SQLite
        owner；全局Handoff回执沿原全局owner保存，源/目标数据库身份可复核，关闭后不保留工作区owner缓存。
  - id: chat-journal-and-presentation
    summary: 将用户级 ChatEventLog 及其 publication/presentation 切换到 SQLite 事实与投影。
    files:
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/
      - echo-agent-cli/echo-agent-app-core/src/conversation_projection.rs
      - echo-agent-cli/echo-agent-app-core/src/channel_delivery.rs
      - echo-agent-cli/echo-agent-app-core/src/channel_runtime/
    acceptance:
      - 原 stream、batch、JournalIdentity、source witness、coverage 和冻结 head
        完整映射；派生状态在同库事务中更新，source/prune/generation 冲突明确拒绝或按原规则重定。
      - 当前已确认的 IM input/HITL/command watch/投递事实全部进入表和回归；不按旧阅读切点删除并行会话新增合同。
      - 跨用户库/工作区库桥接沿精确回执，未知投递不重发；retention pin 与已保留 native 来源在重开后仍可恢复。
  - id: task-authority-and-read-models
    summary: 让 TaskRuntime 保持原 reducer 与运行 owner，使用 SQLite journal 和有界投影。
    files:
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/run_authority.rs
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/history_projection.rs
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/file_shadow.rs
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/file_store.rs
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/store/
    acceptance:
      - 解除具体 FileEventJournal/文件 checkpoint 的硬绑定，复用原状态迁移、DAG、约束与完成判定；Task
        journal 与 Chat journal 仍是不同事实域。
      - artifact/review/raw-input 按 owner+source sequence 索引读取，无界历史不进入每次重写的大
        checkpoint；派生损坏/落后按原事件重建或追平。
      - 任务列表/筛选使用 task_run_projection 索引，committed-degraded 与无提交/未知保持原分类；不从目录孤儿或
        SQL 状态文本补造 TaskRun。
  - id: bounded-history-and-ui
    summary: 从数据库索引分页读取历史，让前端独立接纳页面与真实运行恢复。
    files:
      - echo-agent/echo-core/src/memory/conversation.rs
      - echo-agent-cli/src/tauri/commands/conversations.rs
      - echo-agent-cli/src/tauri/commands/tool_executions.rs
      - echo-agent-cli/web-frontend/src/lib/
      - echo-agent-cli/web-frontend/src/types/api.ts
      - echo-agent-cli/web-frontend/src/stores/conversationStore.ts
      - echo-agent-cli/web-frontend/src/components/chat/ConversationTimeline.tsx
      - echo-agent-cli/web-frontend/src/components/chat/NativeMessageTimeline.tsx
      - echo-agent/echo-state/src/memory/sqlite_conversation.rs
      - echo-agent/echo-state/src/memory/sqlite_conversation_history.rs
      - echo-agent/echo-state/src/sqlite/content.rs
      - echo-agent/echo-state/src/sqlite/schema.rs
      - echo-agent/echo-state/src/sqlite/transcript.rs
      - echo-agent-cli/echo-agent-app-core/src/state/sqlite.rs
    acceptance:
      - 首屏和深页不调用全量 get_messages 后切片；按页条数及字节预算批取正文/来源/工具摘要，超大单条有明确引用与全文读取能力，无静默丢失。
      - cursor 绑定数据库/workspace/epoch/generation/冻结
        head，深页新尾部不混入旧快照；替换会话、A→B→A、迟到 B/后继 C 保持原选择归属。
      - 稳定后端 ID 合并页、向前加载保持滚动锚点，未装载工具/子代理详情不报告完整；模型未真实恢复时正文可读但不能发送。
      - 原native
        Message的tool-call来源按同snapshot/version/position有限读取；presence/显式空/重复/顺序保留，大参数不进入来源页，Framework不判断tool-only或批准；非法外层JSON、计数/位置缺口和过期引用明确失败。
      - 大reason/model/item等完整对象Deferred时，小execution/provider请求坐标仍可按预算读取；坐标/完整对象presence与引用成对保持，精确序号不丢失，过长身份显式Deferred，不推定接纳或默认缺省。
      - 原native
        metadata差异按通用路径批查和父节点keyset有限读取；缺失/未读/损坏明确区分，原import摘要与opaque原值保留，原始数组及元数据不再经load_message重建后分片。
  - id: retained-contracts-and-removal
    summary: 闭合 Fork/Side、删除与后台消费者，并删除被替代的应用文件机制。
    files:
      - echo-agent-cli/echo-agent-app-core/src/managed_conversation.rs
      - echo-agent-cli/src/tauri/commands/conversations_native_history_tests.rs
      - echo-agent-cli/echo-agent-app-core/src/workspace/
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/
      - echo-agent-cli/docs/zh/architecture/persistence.md
      - echo-agent-cli/docs/zh/adr/
      - echo-agent-cli/docs/zh/guides/
      - echo-agent-cli/echo-agent-app-core/src/conversation_archive.rs
      - echo-agent-cli/echo-agent-app-core/src/conversation_deletion.rs
      - echo-agent-cli/echo-agent-app-core/src/conversation_archive/sqlite.rs
    acceptance:
      - 同库 Fork
        引用与跨库复制保持原始/接纳/签名及来源；源关闭后目标可独立恢复，未完成目标不发布。删除/退休拒绝迟到写，引用未释放的内容与附件不回收。
      - GUI/IM/cron/Task/Subagent/HITL 通过各自真实消费者回归；产出逐机制删除清单，文件
        manifest/segment/cursor 的旧生产旁路真正退出。
      - 按 CLI 最终改动执行仓库要求的 frontend/Rust/GUI-history 与严格依赖门禁并更新所属中文 ADR/指南；实际 GUI
        人工验收、Provider、SDK 与 main CI 单独报告。
      - 内部投递空集合仍保留settled回执；同一消息可属于多个投递，幂等重试与冲突逐值保持。页内分类命中成员索引，pending/transfer明确未就绪；原Handoff三阶段、完成/follow-up与冷恢复回执不依赖已删除源会话行。
artifact_id: plan:c03b7d74-6895-4cfd-b350-02810889e244
lifecycle: abandoned
---
## Notes

2026-11-14 架构修订：本 Outcome 已 abandoned，不再作为执行来源。原 Outcome 仅围绕聊天/任务 journal；新目标覆盖投递、cron、记忆/技能、工具流和 Trace，直接以业务表为权威。后继见 [plan_08_Echo全业务表接入与移除JSONL.md](plan_08_Echo全业务表接入与移除JSONL.md)。本次状态表示取消旧交付定义，不表示已实现/测试失败；下方原记录、失败与验证资格完整保留，不继承为新设计验收。

本次只修订规划。应用历史接入以驱动统一、Agent 数据库开发工具和通用存储能力的实际结果为前置。数据库工具由其独立计划交付，本计划保持它在存储切换后的能力及作用域，不创建第二套工具或连接管理系统。并行 IM 合同变化仍须按差异核对。

最新写权：journal 目录由第二位 AI 独占，web-frontend/ 中本任务相关文件由第三位 AI 独占；主 AI 仅负责后端分页/存储/恢复、共享接口及最终验收，不并写两处。

后继分工已明确：分页 IPC、正文分片和历史操作锚点由会话 `01a1d3e6-9926-77b3-b1d6-030111b1014c` 独占 `conversations.rs`、`tool_executions.rs` 本任务逻辑及同目录辅助模块/专属测试；主 AI 负责底层分页存储能力、联合保存、类型化恢复、命令注册与最终集成，不并写这些文件。前端参数变化仍交前端责任方实施。

2026-11-13 主线关闭协议切片已取得真实证据：外部进程空闲持有时拒删、删除独占锁期间拒绝新连接的两项失败，在共享 lifetime lease 与独占清理锁接入后转绿。owner 回归12项、State完整488项、Core文件操作22项、App删除重建4项通过；相关Clippy/safety和只读格式检查自然0，独立审查 scoped pass。完整AppState删除后同根重建保留用户README/规则、清除旧会话并产生新数据库身份。该资格不代表Task/Chat、GUI或整个Outcome完成，当前Plan保持ready。

分页 IPC 的旧 r04 五项失败属于夹具 `store=None`，没有进入目标行为。显式注入真实同owner SQLite的 r05 命中原5项，4通过、1失败；r06单项诊断确认首屏在读取旧metadata后另开新snapshot，接受了重建后消息。managed tombstone复用原行ID、创建时间相同均合法，不能据此修改底层删除语义或弱化断言。所属会话正在以一次原始有界页/snapshot覆盖metadata、投影与返回前校验修复；原失败、程序及源码指纹全部保留。分页完整验收和正向native来源/深页分叉仍须后继实际取得。

2026-11-13 最新 Goal 修订：只处理新格式完整功能，不考虑后向兼容，不迁移既有用户数据。此前实施记录与失败保留历史切点；旧字节格式/迁移验收不再是本计划要求，当前最终资格须以更新后的设计和源码重新取得。

2026-11-14 原可见性/Handoff存储接缝补齐：目标为Framework26+应用6=32张工作区表、用户8表不变。增加内部投递回执、成员及全局Handoff三表，承接既有事实而不创建新状态机。当前生产仍为此前App3表与File Archive；本次先更新设计/计划，下一行为单元实现并实际验证。IPC r07已复核原失败1项与原5项组合均自然0，1807输入无漂移；仍未签正向native/deep owned Fork及整体资格。

2026-11-14 SQL归档当前切片：旧JSON authority已替换为同owner SQL adapter，调用点保留原conversation admission边界并异步检查。真实新格式打开回归先失败，后续归档8项、schema3项及Handoff调用链9项自然通过；资源retaining在caller取消后的实际commit/rollback两项自然通过且无warning，独立资源/准入边界scoped pass。SQL主体与完整Outcome仍待后继审查/验收，不能将当前局部结果标为Plan完成。