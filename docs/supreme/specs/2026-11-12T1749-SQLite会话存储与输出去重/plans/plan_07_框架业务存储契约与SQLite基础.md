---
schema_version: 4
slug: 2026-11-12T1749-SQLite会话存储与输出去重/plan_07
outcome:
  summary: Framework 以业务存储 trait 支持可注入后端，复用 SQLite 内容、会话与恢复基础，业务消费者不依赖通用 journal。
  acceptance:
    - 原Store/ConversationStore/RuntimeStateStore及Delivery/Schedule/ChangeLog/Mutation/Curator/RunStore可注入；合理File/InMemory/SQL选项保留，自定义后端不要求继承journal/replay或Echo表。
    - SQLite内容、会话/窗口和有界读取继续保raw/approved、opaque/native、显式空、参数/大整数、必要FK/唯一键及本地短事务；不把框架现存CAS/格式机制扩成Echo所有业务的通用证明要求。
    - 原AgentTurnDriver/调用scope/独立session与execution、消息/HITL/取消/物理EOF支持无图宿主，原绑定进入真正模型producer；Framework只消费中立行为，guard不是可读服务容器。
    - Echo宿主能在原执行回调直接保存实际结果，UI/Trace/事件consumer只作观察；独立Framework消费者仍按自身明确合同使用必要事务/重试/DAG，不因Echo简化而删公共能力或改SDK
      pin。
    - 独立可选DAG及其依赖/claim/证据/恢复合同与默认关闭typed
      preview继续原标准验证；应用不经默认内存图工具形成旁路，preview不提前批准受限正文。
    - 原ToolExecutionScope最小permission_scope_id默认Ok(None)保持独立standalone/File/InMemory消费者；SQL宿主消费原成功producer固定的Live
      authority pin，以opaque namespace和原agent_name统一批准/denial身份，无额外IO或guard服务读取。
    - 新增兼容ReactAgent.resume_from_state_store_for_runtime(&str)与force_compress_context_with_invocation(focus,&AgentInvocationContext)，复用原恢复/压缩核心；旧合法default/File/InMemory保，显式压缩在原execution_mutex内核真实scope/HydratedID并持至全部await结束，错窗写明确拒绝。
out_of_scope:
  - 本次为已确认的个人桌面轻量设计修订；文档不等于实现。后继按实际安全写窗复用既有WIP和失败，不自动操作旧用户数据、GUI、SDK pin或Git交付。
  - Echo不建设应用DAG、通用Goal证明/全效果exactly-once、跨库/文件/网络事务或完整外部执行环境恢复。Framework
    独立公共合同继续验证。
  - 本计划不替Echo增加Goal completion gate、逐操作digest/replay
    receipt、消费者ready-proof、跨效果提交协议或原调用精确复活；应用产品策略由plan_09收敛。
  - 不以单用户为由删除Framework其它消费者仍需的CAS/lease/格式校验或合理后端；不操作旧用户数据、自动GUI或SDK协议/pin。
design_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/design.md
design_sections:
  - ref: design.md § 设计结论与授权边界
    digest: sha256:5816550f9061fcb4c8e9784e31632b4a467b544933bf36b692246eef22c93f7e
  - ref: design.md § 公开契约、依赖与正式文档
    digest: sha256:8a9a08707905aecb69651610ac041720b73a45d753611f05e4a1cdf8a830a831
  - ref: design.md § 分层与已有能力复用
    digest: sha256:0574fac6e3b7ae411a082379b31118dfac3ec80800cdf4ad2b2491622049b786
  - ref: design.md § 数据库作用域与并发
    digest: sha256:fe51ac938d43684654f1514f98bb82d0853ef04109e17abc253b08f9ae0b9f33
  - ref: design.md § 输出去重与协议保真
    digest: sha256:ed505c9568230a36e9d5dec1cba6a9fae10e5113c360ce66a54900a83ae6aaed
  - ref: design.md § checkpoint 保存与恢复
    digest: sha256:5211ea29a79a66383001fc52db13240e828aa7c733aadadcf668f2dde0551fb6
  - ref: design.md § 业务表权威与状态恢复
    digest: sha256:ec82184a7e63eb1d0560b75e13c83f78f7d3617928c48cb51954e8beed54787b
  - ref: design.md § 统一任务入口与轻量持久化
    digest: sha256:682b92830a979f20094a83dc4740508b8db52ca686ce2063c03cb4d392bce6fc
  - ref: chapters/01-数据库表设计.md § 编码、身份与建库约定
    digest: sha256:f5d1dedba8bd718c96cc132137b07b09bd73ec13f61aaebda736bcb7b10d5df5
  - ref: chapters/01-数据库表设计.md § 统一任务身份与存储归属
    digest: sha256:b0fc0f91931a5178b951d2fdaedf2a7d8a1bccc7c6af9ab3be23a27fececf2c6
  - ref: chapters/03-主Agent执行与应用DAG退役.md § 上下文、消息与人工介入
    digest: sha256:68f33dbafd71252eb5e982e530c35e89ab86da7190fba8a0c9b42a34a08b5a05
  - ref: design.md § 会话批准与拒绝的完整身份
    digest: sha256:55e691ebc580fa0c2f8c230649dd12941f43dbb3a45a3ac2066a1a72f23d3c4c
  - ref: chapters/03-主Agent执行与应用DAG退役.md § 原会话批准、拒绝与默认 child 消费
    digest: sha256:025c5b6abc268db177cc4d435efc3ab0b8e89e848dc0e5bc9ab5fdaae2f52767
  - ref: chapters/01-数据库表设计.md § 会话权限身份的现有字段映射
    digest: sha256:0ecd724f0da1410a3ab4bd0d7b0f86cceafc66dcc0e2e0f0d50656e20bd649a9
  - ref: design.md § 重建后的 runtime generation 与兼容入口
    digest: sha256:d1346fdc58f2084e5832869fb0c4775545e9ff0caf6623f6bb48e82362f51ae7
  - ref: chapters/01-数据库表设计.md § 重建会话的 checkpoint generation 映射
    digest: sha256:c920afa0743aa4cb8f36b80bf8a3695081e9221f40952e4d43b811482ecf0d86
  - ref: chapters/03-主Agent执行与应用DAG退役.md § 普通 Root 重建、恢复与压缩的同 generation 消费
    digest: sha256:3b3a65e9dd54942e880a91824dbafec185abf1365f5c5a05944a42a0c93f26c3
  - ref: design.md § 按模型调用保存会话
    digest: sha256:96f2e32354dcfd3022ce96933044662d19b929229e017286a2a85dcaaf54b405
  - ref: chapters/01-数据库表设计.md § 按调用保存的读写范围
    digest: sha256:4c3fdf4be554aec055d7f011da9bb0ab129cdeeba118ea48d63847ae36debf92
delivery_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/plans/delivery-map.md#storage-contracts
todos:
  - id: business-contracts-and-injection
    summary: 以原业务存储和调用合同支持无图宿主，保留独立框架图消费者。
    files:
      - echo-agent/echo-core/src/memory/
      - echo-agent/echo-state/src/delivery.rs
      - echo-agent/echo-orchestration/src/scheduler/
      - echo-agent/src/evolution/
      - echo-agent/src/trace/mod.rs
      - echo-agent/echo-core/src/agent/mod.rs
      - echo-agent/echo-core/src/tools/mod.rs
      - echo-agent/echo-orchestration/src/runtime/turn_driver.rs
      - echo-agent/src/agent/react/mod.rs
      - echo-agent/src/agent/react/run/types.rs
      - echo-agent/src/agent/react/run/stream_channel.rs
      - echo-agent/src/agent/react/run/phases/think.rs
      - echo-agent/src/agent/react/run/phases/verify.rs
      - echo-agent/src/agent/snapshot.rs
      - echo-agent/src/agent/handle.rs
      - echo-agent/echo-orchestration/src/tasks/
      - echo-agent/src/agent/subagent/
      - echo-agent/echo-core/src/agent/
      - echo-agent/src/agent/react/run/phases/compact.rs
      - echo-agent/src/agent/react/capabilities.rs
      - echo-agent/src/agent/react/subsystems/memory.rs
    acceptance:
      - 按真实消费者复用现有trait/builder/宿主scope，不新增平行调度器或App专属通用框架状态机；非SQLite自定义后端仍可注入，Echo显式SQL注入不间接触发JSONL。
      - 实际Root/child模型请求收到原绑定；同session继续/独立窗口/角色/工具/委派深度/HITL与取消沿原调用身份，Root不伪造child或重复批准/结算。
      - 中立执行回调允许宿主直接保存真实Run/ToolCall结果，原物理owner结算不因显示/Trace
        consumer缺席而丢失；无宿主scope的独立embedding按原合同透传。
      - 独立Framework
        DAG保唯一原内核，原依赖/claim/CAS/节点重试/严格证据和冷恢复独立验证；Echo不消费它，也不借应用简化删其API。
      - 已有typed
        preview继续默认关闭、明确类别/native或legacy单路、有界UTF-8/队列、观察代次/reset/canonical替换与迟到隔离；guard/JSON/opaque等受限类别零提前正文，不使observer失败取消原执行。
      - 中立宿主合同保留同一workspace多独立conversation的并发调用及原执行身份，不把共享服务或global
        primary当作会话owner；同session互斥及各调用模型窗口、取消/HITL隔离保持，Echo实际Host装配由应用验收。
      - 只在现有ToolExecutionScope增加permission_scope_id(&ToolContext,
        Option<&ConversationProjectionAuthority>)->Result<Option<String>>，默认Ok(None)；非空Some只选命名空间不授Allow，Err/空值在缓存/HITL/效果前失败，不依赖Echo表或要求所有后端持久化。
      - 原成功ensure/save
        producer返回真实authority并固定于本次snapshot/执行；缺SQL绑定所需pin、非Live、conversation/epoch冲突拒绝，不新增IO或换成后继epoch。正常revision推进不失效，批准Session/SessionTool与私有denial使用同一opaque身份加原agent_name的无歧义编码；旧standalone合同独立验证。
      - resume新入口返回原Result<Option<AgentCheckpoint>>，原无override方法共用private核心并保合法None；新runtime/transcript同ID在reconcile前进入snapshot，后续用snapshot有效scope/runtime调用现成内部恢复，不再raw覆盖。保原close
        admission/cancel/execution_mutex/preparation
        owner/pending/hydration/trace与真实收尾，load-only模型/工具/投递数0。
      - force_compress新入口返回原stats/checkpoint；旧options把原cancel放default
        invocation委托，选原runtime.cancel否则invocation.cancel，不新增union。显式身份分支hook/trace/save/provider前取原execution_mutex，真实typed来源核当前窗口scope和HydratedID，错/未hydrate要求先独立load-only，锁内不递归；持锁跨hooks/save/compressor/cancel
        await/Prepared CAS/trace，Prepared原锁序不反取execution锁。
      - common检查拒绝已Hydrated
        B被rawA同revision保存，保合法Uninitialized/Absent/default。原legacy压缩/force_checkpoint不全持execution_mutex，其实际freeze/Prepared/CAS错窗与交错须真实验证，不以precheck冒签全API并发。原manual无Framework
        close/EOF owner，本轮不增控制器或复制核心到App，原Appflow和真实provider/CAS await保留。
  - id: reuse-sqlite-content-and-runtime
    summary: 复用SQLite会话/内容和正常重开能力，只保宿主实际需要的本地持久化合同。
    files:
      - echo-agent/echo-state/src/sqlite/
      - echo-agent/echo-state/src/memory/
      - echo-agent/src/state/
      - echo-agent/src/agent/snapshot.rs
    acceptance:
      - 格式 11 复用 SQLite owner、公开存储 trait 和事务参与者。新库在同一事务创建身份及必需
        schema，写入前拒绝旧格式和部分初始化库。Framework 独立 SQLite 保留原格式、合同和回归。
      - Echo 的新建、重开、只读检查与快照检查共同核对已注册 DDL。故障样本分别缺业务表、会话索引、窗口索引和 IM
        退役触发器，拒绝后的数据库字节须与原件一致。
      - 复用既有内容池、typed消息/窗口、基础FK/唯一键和短事务；仍有实际并发风险或公共合同需求的CAS/格式校验保留，不在Echo普通状态更新上强制多层head/audit/op/receipt。
      - raw/approved不双份正文，None/空/变换、native/opaque/签名/工具参数/大整数逐值保真；完整hydrate与有界页面分开，preview不进入持久化/恢复/备份权威。
      - Echo仅初始化需要的业务组件，不以通用journal或其可选目录作为业务接入前提；读写错owner明确失败，不换目录/回读旧文件兜底。
      - 正常会话/子会话重开可恢复已保存上下文；崩溃后由应用标旧活动中断并发起新Run，框架不因此承诺恢复已丢失future或未知外部效果。
      - 复用原存储的完整退休记录，提供按原 scope 和删除 epoch 的读取。保存独立 checkpoint 后仍可读取，缺失、过期与损坏分别保真。
      - Echo
        的消息和窗口保留每次模型调用的有序完整块。以不同流式切分验证恢复后原文、批准范围、签名、加密内容、参数及下一次模型请求的协议语义一致。独立
        Framework 的原增量接口和后端行为保持。
  - id: framework-consumers-and-docs
    summary: 取得公共消费者、示例与正式说明的最终资格。
    files:
      - echo-agent/docs/
      - echo-agent/echo-agent-learning/
      - echo-agent/echo-core/src/
      - echo-agent/echo-state/src/
      - echo-agent/src/
    acceptance:
      - 在最终锁定输入上验证公共消费者、feature 和公开示例，并完成自有代码审查。独立 File/InMemory/SQL/DAG 合同分别验证。
      - 真实受控provider流验证preview在EOF/critic
        barrier前允许文本、canonical未提前批准；原Box/共享wrapper和独立Agent兼容、受限类别、取消与latecase分别取证。
      - 中文正式说明/ADR/示例区分框架能力和Echo简化产品承诺；不把Echo取消机器证明/精确续跑继承到独立框架消费者或SDK资格。
artifact_id: plan:369ef922-a17b-4f22-b452-7a17b40cd9aa
lifecycle: ready
---
## Notes

2026-11-22用户A已批准两兼容runtime入口及必要接线验收：旧合法default/初代/import保持，错hydrated窗口写明确拒绝；普通Root原base slot或canonical checkpoint family复用原CAS/index，其它合法Task/Frame generation保留，不加anchor证明链/表。原Outcome/身份/依赖/ready及旧源码失败不变；显式create真实Tombstoned101后继not_reached，r180局部25P/84P/14P不签新增源码。

2026-11-21会话权限身份修订：用户已明确批准DB内唯一/跨DB同原始ID独立、跨新Run稳定/删除重建新epoch、批准与denial同完整身份、原producer实际pin及最小ToolExecutionScope默认回调、物理copy/独立恢复copy隔离和默认child真实policy/service/HITL验收。原Outcome/ID/交付引用/依赖/ready保持；本次文档及官方绑定校验不签业务实现或运行通过。

2026-11-17当前修订：原高层Outcome、artifact_id、交付引用、依赖和ready保持；“目标验收”按主Agent基于真实结果判断，“故障恢复”按中断后新Run接续，“一致备份”按包内应用数据解释。本轮只改文档/机读验收与设计绑定，不签实现或任何运行资格。严格证明/精确续跑/外部项目完整恢复已由用户确认退出；旧失败仍保。

### 历史Notes（仅原切点，非本次新增保证）

2026-11-14 由本侧会话已确认的架构修订创建，取代原 plan_01 的执行位置。原内容引用、owner、typed hydrate 与联合保存可按实际来源复用；SQLite journal 的原交付和缺陷属于独立可选能力，不自动继承验收，也不在应用关键路径。实现写权仍按原协作边界核对，本次不派发或接管任务。

### 2026-11-14 实施进展（原阶段切点）

- `SchemaScope::{Core,Full}`、`ensure_core_schema`/`ensure_journal_schema`、
  `SqliteDatabase::{open_workspace_core,open_user_core,open_in_memory_core}` 已实现；
  `echo-agent-app-core` 以 Core 打开，数据库不含 `echo_agent_journal_*`。
- 业务契约与实现：`DeliveryStore`+`SqliteDeliveryStore`、`ScheduleStore`+`InMemoryScheduleStore`、
  `ChangeLog`+`SqliteChangeLog`、`RunStore`+`SqliteRunStore`、`Store`+`SqliteMemoryKv`；
  `SqliteRunAuthority`（TaskRuntime 6 表）、`ChatEventStore`（聊天 5 表）、`SqliteScheduleStore`、
  `SqliteMutationOperations`/evidence 表。
- 已有验证：`echo_state --features sqlite` delivery 15 passed；orchestration schedule_store 6 passed；
  `echo_agent --features sqlite` trace sqlite_store 5 passed；memory_kv 8 passed；
  app-core `business_schema_tests` 3 passed（25 张业务表存在/前缀/外键/journal 缺席/重开幂等）。
- 未完成：TaskRuntimeStore/ChatEventLog/scheduler runner 的生产换轨（见 plan_08），
  完整 workspace/all-feature 门禁与精确依赖 final gate 未取得。

### 2026-11-14 最终收尾续接

本计划 Outcome 和生命周期保持不变。当前统一收尾授权见主根 AGENTS；原阶段“只修订文档”和旧独占分工保留其历史含义。最终冻结源码、自动化验收、精确依赖与交付资格仍分别取得，不由本次载体修复或章节重新绑定代签。

当前正在补齐后端无关的 `MutationOperationStore`、`CuratorStateStore` 与 builder 注入接缝，保留 Framework 文件/内存选项；历史不得重建 SQL 当前值。新增实现尚待最后一次相关改动后的公共消费者/feature/示例和完整门禁，不复用早先局部数字签最终资格。

### 调度定义与同 owner 合同的后继收尾

当前 definition 接线逐行使用 schedule 表及 retired/current 索引，删除保留 occurrence 外键历史；不把整个 Vec 放入 KV、不迁旧文件。mutation kind/target 索引和物理事务归属校验属于原当前状态/同 owner 目标内补齐。Main 的 echo_state 527通过与 scheduler76通过仅保留原测量切点，后继接线、应用新根、性能与最终 Review 仍待实际取得；lifecycle 不变。

### 聊天 scope 代际与渠道当前请求映射

复用现有 control 行保存随机 scope generation，append expected_generation 同事务校验，delete/recreate 轮换 token；原 JournalIdentity 仅 wireDTO 承载。Reader/Origin 共享读点按物理路径/database_id/stream/generation 隔离并沿 drop 生命周期释放，渠道 original_fact 保存首次原请求并使四处消费者不再回读 change 历史。本次无新 DDL，r07 行为尚未实测；appcore-full-r03 正在编译不算通过。原 framework-lib-r01 自然101、1102P/3F/2ignored（两项NotFound与候选lineage项诊断中）保留，不改最终资格或ready生命周期。

### 格式7与有界完整性后继（当前源码，未新增行为资格）

本Outcome不变：格式7先拒旧6/payload与迁移，body单份+64KiB窗口hash，range返回≤64KiB/校验读取≤128KiB；typedargs ref/hash、Parts manifest/真实envelope metadata与原Text/ResourceLink searchconcat保持。FTS缓存只从currentKV修复，producerlease早于Review/tool/chat恢复，基础reader/backup保留。工具≤16KiB分类chunks/display manifest/显式canonical full；Trace header/roster/event keyset/verifiedrefs/普通event_page诊断与显式full分离。native approved witness、activity唯一body与typed标准JSONPointer source、scopeS/restoreABA/大整数wire/UserParts附件按需仍按当前owner收尾。准确DDL按最新chapter，表数按组件重算；旧55表/raw/失败与r11前2298P1376P和TSscoped482P切点不续签新来源。没有新增Cargo/真实IPC/新根性能或最终Review通过，lifecycle仍ready。

### r15当前源契约续接（Outcome不变）

opaque Memory纯prepare与稳定actionID在同owner事务核candidate/current/generation后提交KV/FTS/audit/op/candidate/receipt；no-op不降Active，Undo原batch/tip/ABA，Hot文件仍外部边界。Task先logicalscope/小header再payload绑定；Chat活动索引+512keyset/terminal stableid点查、原generation与HITL/FIFO position；固定Workspace ToolRepo/capturedruntime、Tool/Trace显式gen/DB/conversation及Import无canonicalowner证据Unavailable/raw均属原目标闭合。本次仅增加chat_control索引、typedpayload，无新表/旧数据迁移。Framework r15源无漂移的State544/Root1388P2ignored/FTS实际RED→GREEN只签其切点；新App/Tauri/ToolScope、TSr06新wire、新根性能/正式依赖门禁/最终Review仍待取得。官方绑定校验不使ready变completed，旧raw/abandoned/失败原义保持。

### 格式8 required key-head 当前权威（同一Outcome）

shared Core required echo_agent_memory_kv_head保存每键checked BLOB8语义revision/presence/tip，与KV/FTS同TX；raw samevalue/delete/TTL/dedup/recreate推进清tip，只有真实recall CAS严格两字段例外。head不含body/historyFK，只随DBgeneration退休，open不扫key/history、不回填；cold/liveowner/backup缺head先拒旧7/6及payload。准确Full30/Core24/UserFull10/UserCore4，App普通57+FTS1/aux5。Root后继key witness/pending/pointUndo/mixed step仍在修，具体未稳方法不固化；Hot不伪file+SQLatomic。State8本轮554P自然0仅窄源切点；旧7的544/1388等与Root实际RED3+1失败原件保留，不续签Root8/App/GUI。Tauri v2新wire、TS组合、新root/perf/formalrisk/fullgates/最终review仍pending，lifecycle仍ready、不改Outcome/ID/abandoned。

### 2026-11-15 统一入口与轻量持久化修订

同一 Outcome 内细化 GUI/IM/cron 共用运行与上下文、执行前最小登记/流式批写/关键节点保存及结果与投递分离；普通回合不强制复杂计划。当前产品名按用户最后一条确认是 Echo，Ccho 提议已被取代，历史名称与证据不追改。具体执行要求以本文件机读 Todo 和当前绑定章节为准。原 artifact_id、Outcome 与 ready 状态保持；本次仅设计/计划修订，未取得新增实现、A2、性能、GUI 或正式门禁资格。

### 2026-11-16 GUI即时临时预览的同Outcome补齐

按唯一Design原“统一任务入口与轻量持久化”章新增约束执行。当前批准后批写或EOF后的Reasoning/Commentary突发不单独证明即时preview；typed preview、真实EOF/critic barrier前GUI可见且SQL未提前批准、受限类别零提前正文及scope/reset/canonical替换仍须新增实现和实际验收。临时通道不成为SQLite/Task/恢复/Trace正文/备份或投递权威，不改变既有参数、预算、guard、critic、HITL或完成判定，也不扩大SDK pin/用户数据/GUI/Git授权。

r63真实新根父命令自然0，独立restore与损坏控制按各自0/预期101原件保留；r64同源新根再次自然0。这些切点未包含新增preview。r63代表性能首次在1.04s因orphan call-0自然101，后继fixture补真实52 call元数据且保5292436B同形样本；r64 quiet性能在1k message首屏/深页已有局部测量后，因Task分页原generation/limit1..20合同被fixture误用而自然101，未到P95/10k/100k，不签性能通过。原失败/Notes保留，生命周期仍ready；本次修订不是Root或性能执行前置。

### 2026-11-16 preview观察生命周期与真实包装链补齐

同一Outcome内按原Unified章补齐三项review约束：独立观察代次的request/block退役后，同execution迟到/逆序piece不能重建草稿；每模型request预览开始时锁定native或legacy单一来源，不跨chunk切换；真实GUI原foreground取消包装链必须透传观察并覆盖取消后的latecase。原Source/guard/JSON/opaque排除、SQL/canonical/Trace正文权威、参数/预算、原Notes及ID/ready保持。本次只有Design/Plan合同补齐，不签preview源码或行为通过。

quiet性能父矩阵随后已实际自然0、24m40.743，覆盖100k；原5repeat、5292436B、message50/task20保持，具体分项以coordinator最终原报告为准。此前r63/r64失败及局部测量保历史，不追改；性能通过不代新preview/人工GUI/liveProvider或其它独立门禁。


### 2026-11-16 按功能开发、功能验收、性能验收收尾

用户本轮仅调整执行顺序，原 Outcome、artifact_id、设计方向、功能范围、ready 生命周期和授权边界保持。当前构建与冻结验证先自然结束，保留原出口、日志、源/程序绑定，reader 归零后才释放依赖单 writer。

先依据当前生产源码逐项闭合功能清单，含三入口统一运行/上下文、当前表/无内部 JSONL、普通与复杂任务、工具/HITL/控制/UNKNOWN、历史/Fork/Side/删除/发送就绪、即时预览和真实 JSON 消费、三引擎与 Echo 身份。开发中允许必要 typing、lint 和定向正确性验证，不把 Source PASS/helper/Mock 接通冒作全部功能完成。已落摘要复用保留 WIP 与原失败，只核正确性；暂缓新增性能优化、缓存/预计算/批次/事务改造和反复压力运行。

所有必要代码与生产消费接线闭合后，固定明确源码、feature/profile 与程序来源，统一执行完整功能矩阵。一致 backup_to、外部资源清单、原源路径不可用的独立进程恢复和坏备份拒绝属于本阶段。数据/来源/外键/错误终态/生命周期失败返回功能修复，不只标性能未达。各原完整命令与选择器 scope 如实记录，局部不替完整。原混合 5000 用例中的完整性、仅一次、任务/投递及 UNKNOWN 仍是功能合同；原计时阈值与含混合用例的完整出口留第三阶段，不新增 ignore/skip、删改或放宽原用例。独立正确性通过不冒原混合通过。

功能验收通过的稳定源码才进入独立安静性能窗口，原 5.29MB、1k/10k/100k、合法分页、冷进程/窗口/保存/并发/空间、轻量接纳/首可见输出/批写/关键 checkpoint/终态/发送成本和 5000 条 HTTP 原 15/10/20 秒预算全部保持。准备、业务测量与完整成本分列。性能改源后先复验受影响功能，再重测；旧源码结果只保原切点。

中文文档和状态按实际阶段更新，未完成最终验收不标 completed。最终锁/consumer 精确风险采用仍独立；全部可独立推进的授权工作完成后才提交具体人类裁决。人工 GUI、live Provider、手机、SDK/Host、main CI 及 Git 交付分别列未取得资格，不扩大权限。当前逐源清单和单 writer 记录保存在主目录 .echo-semantic/local/sqlite-goal-20261113-r01/finalization-r01/function-closure-r83/。

### 2026-11-16 工作安排与Agent执行解耦

框架保持工作规格、执行状态、Agent 实体和一次调用的边界；复用原中立内核与可注入宿主合同，不将普通协作下沉为强制 DAG。 原 artifact_id、Outcome、交付引用及 ready 保持；本次仅文档与计划修订，不签新增业务代码、功能、性能或依赖资格。

### 2026-11-16 Framework 独立能力边界

存储契约 Outcome/身份保持。Echo 产品不再依赖通用 DAG，但 Framework 作为独立库继续保留合理公开图能力。原 Notes 中“显式图/CurrentAgent 为 Echo 必需”的要求已被最新设计取代；其它源码/失败和各受测切点不变。新应用收敛由 plan_09 承接。

### 2026-12-07 应用格式与联合事务

应用格式已接入共享 SQLite owner 的创建、只读验形、备份校验和退役删除。联合窗口与 transcript 提交以同一物理 owner 核对后调用存储参与者。Framework 独立后端继续使用原 schema。Framework `echo_state` 全库 573 项、联合提交运行态 12 项定向用例已通过，均保当前源码切点。
