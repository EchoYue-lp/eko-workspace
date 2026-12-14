---
schema_version: 4
slug: 2026-11-12T1749-SQLite会话存储与输出去重/plan_06
outcome:
  summary: Echo 在全新数据根完成完整功能、故障恢复、一致备份及代表性性能验收，最终同源资格与交付边界闭合。
  acceptance:
    - 全新数据根实际覆盖GUI/IM/cron、主/子Agent、Todo、消息/HITL、工具/附件、preview批准历史与发送就绪、Trace/投递/cron/演进/ForkSide删除和三引擎；无应用DAG或内部JSONL。
    - 执行路径直接保存Run/ToolCall真实结果与状态，无UI/Trace/结果投影订阅时仍可结束；原owner/角色/权限/取消/HITL/内容保真和必要入口去重分别有结果。
    - 重启恢复记录、旧活动标中断、新Run继续和未知效果不盲重发成立；保短事务必要原子性，不以全链路幂等、通用Goal证明或原调用精确续跑作为验收门槛。
    - 一致备份包含SQLite及应用管理文件/简单清单，原路径不可用时独立位置/进程可读包内应用数据，无模型/工具/投递重跑；外部依赖缺失明确提示，坏包/坏库拒绝。
    - 功能开发完成后，固定源码、features、profile
      和程序，完成适用的前后端功能、静态检查、公开示例、构建和自有代码安全审查。随后在安静窗口完成原规模和预算的性能验收，保全空间与耗时。
    - 需求变更退出与仍成立断言逐项对账，所有原失败/source/raw/receipt保留；文档/局部测试/Mock与人工GUI/Provider/手机/SDKHost/mainCI/Git资格分列。
    - 真实默认Root/child工具批准与拒绝按同完整身份验证：跨DB同原始ID独立、同session新Run稳定、删除重建隔代、原库与独立copy/恢复copy隔离；原policy/service/HITL、mode/rules、取消和物理EOF均保，不以namespace/helper覆盖代产品消费。
    - 同raw显式create的真实Tombstoned失败保前像；新程序贯通完整删除/重建、更高Live、唯一ordinary
      family两新Run/continuation/restore/import/manual及旧Retired/错窗同revision/跨await交错负控。旧default/独立Frame和当前局部25P/84P/14P各按原切点，不续签新源。
out_of_scope:
  - 本次为已确认的个人桌面轻量设计修订；文档不等于实现。后继按实际安全写窗复用既有WIP和失败，不自动操作旧用户数据、GUI、SDK pin或Git交付。
  - Echo不建设应用DAG、通用Goal证明/全效果exactly-once、跨库/文件/网络事务或完整外部执行环境恢复。Framework
    独立公共合同继续验证。
  - 默认备份不承诺完整外部项目、用户数据库或远程环境恢复；不重证历史Goal/Review，退出按用户确认的需求变更记录，不能冒作旧测试通过。
  - 不降低原1k/10k/100k、5,292,436B、5000真实HTTP混压及15/10/20秒预算，不用独立5000正确性代计时；不新增skip/ignore掩盖仍成立失败。
  - workspace身份Runtime直接compose全局应用的旧正向要求已由用户A裁决取消；仅该组合方式独立拒绝，不豁免同workspace多会话并发、真实Host业务Review或任何原owner/数据/lifecycle验收。
  - 第三方库、依赖和 vendored 上游代码的漏洞治理、仅为告警的依赖升级及精确风险复签退出本地验收。
design_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/design.md
design_sections:
  - ref: design.md § 设计结论与授权边界
    digest: sha256:5816550f9061fcb4c8e9784e31632b4a467b544933bf36b692246eef22c93f7e
  - ref: design.md § 公开契约、依赖与正式文档
    digest: sha256:8a9a08707905aecb69651610ac041720b73a45d753611f05e4a1cdf8a830a831
  - ref: design.md § 目标行为与范围
    digest: sha256:de454ebb7706abbe8f891bbbc6397827147b55c24c593b16be45202da3e286b9
  - ref: design.md § 统一任务入口与轻量持久化
    digest: sha256:682b92830a979f20094a83dc4740508b8db52ca686ce2063c03cb4d392bce6fc
  - ref: design.md § 工作安排、Agent执行与目标验收
    digest: sha256:d0fb3f7f2e65346aee2c75119aa5d6cdc2755eb21c749dbabc7ec80e66f4cb49
  - ref: design.md § 数据库作用域与并发
    digest: sha256:fe51ac938d43684654f1514f98bb82d0853ef04109e17abc253b08f9ae0b9f33
  - ref: design.md § 业务表权威与状态恢复
    digest: sha256:ec82184a7e63eb1d0560b75e13c83f78f7d3617928c48cb51954e8beed54787b
  - ref: design.md § 新数据根、备份与恢复
    digest: sha256:77b54e0864186df27180a2c73ea2e1866661e8b5dd507a43149db76255f32134
  - ref: design.md § 异常与恢复场景
    digest: sha256:904b9919c13e22d68100d7746bc9bcbd6aad0f9fa1631477f0903a5561fe08a6
  - ref: design.md § 验收标准与证据口径
    digest: sha256:0bad3954afb8a004948fefb2e6d4fb818b36ad1f8d422ce9ab87e9dfeb3e7725
  - ref: design.md § Echo 产品命名与身份
    digest: sha256:3e3a1f62700de26a8d0bcba6c9a655a64fd75ef7a8365074532e11af39bb12d4
  - ref: chapters/01-数据库表设计.md § 统一任务身份与存储归属
    digest: sha256:b0fc0f91931a5178b951d2fdaedf2a7d8a1bccc7c6af9ab3be23a27fececf2c6
  - ref: chapters/01-数据库表设计.md § 业务当前状态、历史与保留
    digest: sha256:35ca5be8cb9580586e523708bf66778e310552e419ecffea08601c61d50ab4dc
  - ref: chapters/01-数据库表设计.md § 必要事务与入口去重
    digest: sha256:9d67e941c4a45da48022ca05f68517f167908897aaef503424b2c50079dddce7
  - ref: chapters/01-数据库表设计.md § 应用备份与外部依赖
    digest: sha256:acbdd6f940db2918acfb0418eade12aa0b0ed666ba4e9899ec5e7d884ddd4c69
  - ref: chapters/02-Agent数据库开发与操作.md § 验收场景
    digest: sha256:703209f991cc1dd568e5c6b75368524dd57478943d58afd7c745ba90adec619f
  - ref: chapters/03-主Agent执行与应用DAG退役.md § 目标验收与失败恢复
    digest: sha256:8e1f905de3fe43983a5684f4f3f14a9a963512d67de212af805d7f4b1fb2dc2e
  - ref: chapters/03-主Agent执行与应用DAG退役.md § 功能与性能验收的保留和替代
    digest: sha256:32d1df8e565909ae2a36c04cb3242b3957b5e4998050da5e699d344894b444a7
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
delivery_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/plans/delivery-map.md#fresh-validation
todos:
  - id: fresh-root-functional-rehearsal
    summary: 用当前真实装配在新根验证个人桌面轻量合同和全部保留能力。
    files:
      - echo-agent-cli/echo-agent-app-core/src/
      - echo-agent-cli/src/tauri/commands/
      - echo-agent-cli/web-frontend/
      - echo-agent/echo-agent-learning/examples/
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
      - echo-agent-cli/echo-agent-app-core/src/chat_driver.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/event.rs
      - echo-agent-cli/src/tauri/commands/chat.rs
      - echo-agent-cli/web-frontend/src/types/api.ts
      - echo-agent-cli/web-frontend/src/hooks/useTauriChat.ts
      - echo-agent-cli/web-frontend/src/hooks/chatEventHandler.ts
      - echo-agent-cli/web-frontend/src/stores/chatStore.ts
      - echo-agent-cli/web-frontend/src/components/chat/NativeMessageTimeline.tsx
      - echo-agent-cli/echo-agent-app-core/src/foreground_turn.rs
      - echo-agent/echo-orchestration/src/tasks/
      - echo-agent/src/agent/subagent/
      - echo-agent-cli/echo-agent-app-core/src/agent_pool/
      - echo-agent-cli/echo-agent-app-core/src/agent_control.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_resources.rs
    acceptance:
      - 在明确新source/features/profile/program下覆盖主Agent自己工作、一Todo多委派、同子会话继续、前后台消息/等待/取消/暂停与三入口原scope/DB/工作目录不漂移。
      - 真实工具/child结果直接落库，移除UI/Trace/通知消费者仍能保存终态；核心结果写失败、原输入登记失败和未知副作用按Design如实显示，不自动重跑。
      - 当前Rust
        JSON到前端完整消费，预览/批准/迟到/发送就绪、主子原HITL有效回复、分页/详情/raw-approved/opaque/参数/大整数、ForkSide删除和所有既有域正确，无内部JSONL/隐藏图入口。
      - Goal/Todo明确Agent判断，真实要求的测试/review仍执行并保存结果；退出严格证明/精确续跑用例有逐项需求变更处置，其余失败返回功能修复，不归性能待验。
      - 同conversation的新Run读取先前Run创建的普通Todo并更新同一revision序列；数据库/workspace
        scope不同的会话不可互见，会话删除不留工作清单残行。
      - 集中测试装配分别接通主执行、真实受控Critic与继承child；保原named-owner
        guard、阈值/cache/校验并观测实际候选，inherited
        client/model/已有config.model原子一致，固定模型角色/自定义Critic及生产严格匹配不降低。
      - 未剪裁与剪裁冷重开的当前进展/停滞精确一致：仅接纳/绑定为stalled:run:no-progress第1轮、RunRunning/directNone；真实业务文件产物清零，后续空轮从1重计，原3轮监督不改。
      - 恢复根新增消息及Attachment/UserInput/ToolOutput后再次备份；旧源/首包/中间根均不可用时二次独立恢复，旧新原引用分别读回原字节/SHA。同名不同引用分配独立包内路径，同引用内容冲突与旧声明坏/缺文件拒绝发布。
      - 二次恢复备份探针沿原真实AppState/command
        runtime/LifecycleOwner且按用户确认不启动scheduler/delivery，保原Pending/Sideprompt/计数不消费；该探针不代其它实际启动服务生命周期场景资格。
      - A边界验收包含global首次启动cwd与数据根/项目目标分别绑定、真实workspace
        Host自有primary/pool；同workspace至少两个独立conversation实际重叠执行，各自模型上下文、Todo/Run、取消和HITL隔离，共享服务按原捕获身份，不用顺序运行或global代理代签。
      - workspace业务Review通过真实注册Host验证原owner/数据库/数据及lifecycle；workspace
        Runtime直接compose整个应用明确拒绝，原正向要求单列需求取消，保旧源码/失败与真实拒绝出口，不称旧场景通过。
      - 同原始conversation
        ID在不同workspace/DB的真实批准Session/SessionTool与denial各自隔离；同session跨新Run保历史、删建新epoch不继承旧状态，无关B构造和deferred
        mode镜像保A。缺Live pin/变化epoch在缓存/HITL/效果前拒绝，普通revision推进仍可复用原有效状态。
      - 默认readonly/writer factory child真实运行原permission
        policy/service及自有HITL，实际批准/拒绝与同child新父Run继续；核Root/child、原role/工具/深度/mode/rules、单边取消和迟到回复隔离，保持同session互斥及物理收尾，不靠手工注入服务或key相等代签。
      - 真实完整create→首Run/checkpoint→聚合删除→ensure拒绝→显式create→更高Live→两次新Run/continuation→load-only恢复/合法import/manual压缩，原普通base或family
        generation稳定；scope内合法Task/Run/Frame多generation不误选，多ordinary/坏tuple/base/scope/checkpoint/pending/UNKNOWN
        failclosed。runtime key不是session或批准。
      - 显式resume模型/工具/投递数0，原owner/DB/cwd/会话/Run不变；显式压缩先hydrate正确scope/runtime并持原execution_mutex跨hooks/save/provider/CAS/trace。hydrate
        A/B同numeric
        revision错窗、排队/await换窗/取消及旧plain跨窗写负控核真实bytes/调用/hook；保合法default/Uninitialized/Absent，legacy交错以实际冻结/CAS验证，不冒全API新治理。
      - 必要新增runtime admission读仅原owner的authority/index/typed
        checkpoint，记录实际代次数和物理结算/耗时；permission
        callback/pin零新增IO。原r180Tombstoned101及后继not_reached、current25P/84P/14P均保原源，不由文档/NoRun或后继局部通过续签完整功能。
      - 同一组完整内容分别按整块和细碎增量输入。示例覆盖一问、两次模型调用、两个并发工具及其结果，记录一条输入、两条助手消息和两组工具调用及结果。验证思考块顺序、原始与批准视图、隐私边界和同一身份去重。
  - id: new-format-recovery-and-backup
    summary: 验证中断后新执行接续、本地短事务和应用数据一致备份包。
    files:
      - echo-agent/echo-state/src/
      - echo-agent/src/state/
      - echo-agent-cli/echo-agent-app-core/src/
    acceptance:
      - 正常关闭重开与崩溃分别验证：消息/Todo/结果与必要窗口恢复；没有活跃owner的旧Run标中断，新Run基于记录继续，已发生或未知外部写入不自动重发。
      - 输入/Run、工具结果/状态、最终消息/Run结束和HITL回复在合理短事务边界不半写；效果已发生后保存失败保持真实不确定提示，通知/Trace失败不篡改结果。
      - 通过原SQLite一致快照能力取包内DB/应用管理附件和工具输出，记录清单；原源路径不可用时独立位置/进程恢复可读包内数据，实际模型/工具/投递调用数0。
      - 包外项目/用户库/远端环境缺失报告外部依赖；坏格式、坏库、已纳包内文件缺失/损坏拒绝且源/目标原件保留，不恢复整个外部环境、不重新校验历史Goal证明链。
      - 原数据库与不同物理位置copy/独立恢复copy保同逻辑DBid/产品代际时，真实工具批准与denial仍因原canonical native
        DB路径分别隔离；恢复本身模型/工具/投递数0，后继显式执行另取证，不改变原包字节/SHA/FK与备份功能断言。
      - 旧runtime generation保Retired，删除重建新Live只首次mint真实ordinary checkpoint
        family且由原CAS/index持久；重开与managed恢复/import消费同ID并保原raw产品身份，无模型/工具/投递重跑。备份恢复同逻辑runtime
        ID仍属各自原DB，权限仍按物理原owner/epoch隔离，原schema/SHA/FK/包文件断言不变。
      - 用真实创建入口验证完整内部编号被拒且无新增行。删除后由独立 Framework checkpoint 先打开
        scope，再验证普通聊天继续、旧退休记录和独立 checkpoint 保真。缺失或不匹配的退休记录拒绝。
      - 分别在未完成回复、工具效果未知、工具结果已提交和最终回复已确认时中断。重开只恢复已保存结果，阶段接续不重复执行或投递，取消和失败不显示成功。
  - id: controlled-performance-and-space
    summary: 固定源码测量业务表路线的空间、历史与恢复性能。
    files:
      - echo-agent-cli/echo-agent-app-core/tests/
      - echo-agent-cli/docs/zh/architecture/
    acceptance:
      - 绑定格式 10
        源码、features、profile、程序和合成输入。以同一逻辑夹具记录两个格式的逐回合逐表增量及最终表数，区分常驻表、可选表、FTS
        虚表和影子表。
      - 记录打开、滚动、列表和续聊就绪的冷暖分布，以及 SQL／IPC 次数和传输字节。报告与 1k 场景 300／100／100 ms p95 及
        15 张常驻业务表评审目标的差距。
      - 仅用统一功能通过的同源稳定程序在安静窗口执行原1k/10k/100k、5,292,436B及5000真实HTTP混合压力，保15/10/20秒与原分页/字节/重复次数预算；独立5000正确性不替计时命令。
      - 含退出严格协议的旧载体保原件与出口，当前替代载体按同负载和仍成立数据/权限/HITL/必要去重断言执行，不宣称旧原命令0；不足或失败如实报告。
      - 记录准备、查询/翻页/完整恢复/保存/冷开/终态/发送和总成本，DB/索引/WAL/SHM/管理文件/外部空间及样本局限齐全；不把开销挪出总体计时或以降低阈值换通过。
      - 性能改源前测量定位，最小优化后先复验受影响功能再重测；旧source/profile候选和人工GUI目标不续签。
      - 固定输入、模型调用和完整块，改变流式切分。对比流中、结束及重开后的逐表行数、实际写入次数、索引和载体字节。禁止把逐片数据藏进
        JSON、Trace 或备份，禁止先逐片写再删除。原负载、预算和保真断言不变。
  - id: final-sources-and-delivery
    summary: 按最终来源闭合正式文档、门禁与交付。
    files:
      - echo-agent/docs/
      - echo-agent/echo-agent-learning/
      - echo-agent-cli/docs/zh/
      - AGENTS.md
      - echo-agent/AGENTS.md
      - echo-agent-cli/AGENTS.md
    acceptance:
      - 在最终锁定输入上完成适用功能、静态检查、feature、公开示例、构建和安全
        Review。验证自有权限与身份、文件和备份边界、外部输入及第三方调用接线，修复已确认的自有代码安全缺陷并执行回归。
      - Design/表映射/Goal/中文ADR/示例/官网及主根子仓规则按实际最终行为同步，5活动计划未完成Review和最终验证前ready；历史01/02/03/08与所有旧失败原字节保留。
      - 分别报告实现、当前源统一功能、当前源性能、需求取消/替代及剩余问题；人工GUI/Provider/手机/SDKHost/三语/mainCI/Git未取得资格分列，不自动交付。
artifact_id: plan:2310ff53-2f06-4110-ae42-e5eb67a1bbb7
lifecycle: ready
---
## Notes

2026-11-22用户A已批准两兼容runtime入口及必要接线验收：旧合法default/初代/import保持，错hydrated窗口写明确拒绝；普通Root原base slot或canonical checkpoint family复用原CAS/index，其它合法Task/Frame generation保留，不加anchor证明链/表。原Outcome/身份/依赖/ready及旧源码失败不变；显式create真实Tombstoned101后继not_reached，r180局部25P/84P/14P不签新增源码。

2026-11-21会话权限身份修订：用户已明确批准DB内唯一/跨DB同原始ID独立、跨新Run稳定/删除重建新epoch、批准与denial同完整身份、原producer实际pin及最小ToolExecutionScope默认回调、物理copy/独立恢复copy隔离和默认child真实policy/service/HITL验收。原Outcome/ID/交付引用/依赖/ready保持；本次文档及官方绑定校验不签业务实现或运行通过。

2026-11-17当前修订：原高层Outcome、artifact_id、交付引用、依赖和ready保持；“目标验收”按主Agent基于真实结果判断，“故障恢复”按中断后新Run接续，“一致备份”按包内应用数据解释。本轮只改文档/机读验收与设计绑定，不签实现或任何运行资格。严格证明/精确续跑/外部项目完整恢复已由用户确认退出；旧失败仍保。

### 历史Notes（仅原切点，非本次新增保证）

由用户最新 Goal 取消旧数据迁移后创建，取代原 plan_03 的当前执行位置；旧 plan_03 已 abandoned，未冒作交付。journal 和前端由各自 AI 独占，主 AI 最终集成验收。

2026-11-14：最终验收 Outcome 保持，验收来源改为 plan_07/08 的业务表路线。原 Notes 中 journal 分工仅是历史切点，不再表示依赖通用 journal；本次只修订文档，没有取得新增产品资格。

### 2026-11-14 最终收尾续接

本计划 Outcome 和生命周期保持不变。当前统一收尾授权见主根 AGENTS；原阶段“只修订文档”和旧独占分工保留其历史含义。最终冻结源码、自动化验收、精确依赖与交付资格仍分别取得，不由本次载体修复或章节重新绑定代签。

备份验收使用当前 `SqliteDatabase::backup_to` 与只读 `SqliteBackupReceipt::inspect` 的真实消费者：WAL 提交包含、目标 no-clobber、坏快照不改原件、库外资源清单分别记录。此前 perf-validation-r01 的候选冻结矩阵不代表当前业务表最终生产装配；本轮未测项明确保留，不把文档 DDL 的55表通过当作新根或性能通过。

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

严格执行功能开发→固定源码统一功能验收→性能验收；备份/独立恢复在功能阶段，原计时混合压力保留第三阶段完整执行。旧通过只保其切点。 原 artifact_id、Outcome、交付引用及 ready 保持；本次仅文档与计划修订，不签新增业务代码、功能、性能或依赖资格。

### 2026-11-16 应用图退役后的统一验收

本 Outcome/身份保持，改依赖 plan_09 的无图应用结果。原性能规模、15/10/20秒等预算和数据/来源/HTTP/HITL/only-once约束保持；图专用语义按本文件机读验收映射，旧计划/命令/失败不改写。备份/独立进程恢复/坏备份属于固定源功能阶段，功能失败返回修复，当前ready不代表源码已通过。

### 2026-12-07 格式 10 对照与格式 11 验收

格式 10 的固定源生产装配夹具从隔离新根实际通过，归档包括源码、程序、日志及备份表统计。格式 11 先完成全部正常入口，再按本计划运行同源功能和原规模性能。格式 10 夹具、Framework 定向通过与 AppCore 类型检查按各自切点记录。

2026-12-10 新根生产候选已取得受控驱动与两代恢复通过，原 Rust 历史接口定向组通过，实际 wire 导出另有原始失败。格式 10 的静态包复点只能得出快照和关联计数，按回合的逐表增量仍待重采。固定功能矩阵与原 1k／10k／100k、5,292,436 B、5,000 HTTP 和 15／10／20 秒预算留待全部生产链路切换后执行。状态保持 `ready`。[回执与实际表结构](../reports/schema-and-history-loading-review-20261204.md#2026-12-10-新根生产与历史载体回执)
