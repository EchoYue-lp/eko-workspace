---
schema_version: 4
slug: 2026-11-10T1134-会话持久化简化/plan_01
outcome:
  summary: 在原10秒预算和managed
    transcript合同下，收敛会话保存主路径：ACK成功及时可确认，暖态不扫描无关会话，真实未知仍可恢复且不重复执行工具。
  acceptance:
    - Design列出的正常、迟到ACK、各提交崩溃切点、并发、损坏、退休与目录失效场景均沿原Framework生产路径验证；不能仅凭pending消失或日志阶段结束宣称保存成功。
    - 暖态load/CAS/ACK全库owner扫描为0，单次Store操作内相同请求和目标payload各至多完整解析一次，提交后scope-index扫描/持久化为0；完整checkpoint与原生消息保真。
    - 约2MB同形脱敏样本、既有9.5MB样本及固定目标的1/10/100
      owner矩阵有同配置A/B与分段计数，正常受控样本在原预算内真实Settled；冷初始化耗时纳入原调用预算单独报告，未达标保留失败。
    - Echo普通Chat/TaskRun及GUI、IM、cron的共享接线不复制保存权威；同操作后继保存确认不逆改已发布的业务终态。框架/应用适用门禁、公开说明与消费者证据各自闭合，App和精确main
      CI不由源码或focused结果代签。
out_of_scope:
  - 本轮只形成设计和计划，不执行生产改动、Cargo构建、用户数据写入/重放、GUI操作、stage/commit/push/merge或发布。
  - 不接管旧数据/journal_identity、workspace
    manifest、SSH、browser告警及默认目录改名；不修改正在由其它会话冻结验证的应用源码。
  - 不引入SQLite、第二数据库、Outbox、应用保存队列、新执行器、公开wire状态或持久化schema；不把TaskRuntime
    journal、ChatEventLog和模型checkpoint合并。
  - 不提高保存预算、不删除原始消息/工具结果、不从timeout推断no-commit、不重发用户输入或工具，不使用scope-index作为权威。
  - 不自动升级SDK pin或修改精确依赖风险policy；各仓新的源码/锁资格仍按当前独立规则取得。
design_ref: docs/supreme/specs/2026-11-10T1134-会话持久化简化/design.md
design_sections:
  - ref: design.md § 目标与范围
    digest: sha256:2e6e4cd877d92a592477a0433a6e330fa72f3e4fe1b3e506e9606dcb57bdd715
  - ref: design.md § 现状实现
    digest: sha256:e7e5a9165849da72f77e97acdd722fde5fb4c6ca6a72562e9bc909d0247e9d91
  - ref: design.md § 本次故障证据
    digest: sha256:d7c7fde069c39234507bbbb625f9057748611707f1cecf66f23146b7d951cca3
  - ref: design.md § 分层与复用
    digest: sha256:6afd0b0bb11f6fa619bbbae673d541440205bf6558de26239e93d56554ab1faa
  - ref: design.md § 目标数据流与提交边界
    digest: sha256:037c2b84ecb08cf33165dce9d331f890d7afe2aacb82e895109544ea10776571
  - ref: design.md § 失败与产品呈现
    digest: sha256:04e7bc8bc72e8755c377ba7ea82d21f2b05c327ea004236e79639bed1f8729d9
  - ref: design.md § 异常场景与验收标准
    digest: sha256:987e4843bec3e9cf286c02f5dfa5bebaeffa269cd7044f854ef3657dab5e8ad5
  - ref: design.md § 实施约束与交付
    digest: sha256:5474b9c534d2156111868d1a33fb0bd68494bea4c5d00fb07295a2097250df66
delivery_ref: null
todos:
  - id: bind-failure-and-operation-costs
    summary: 取得精确同源失败与保存成本基线，区分权威提交、回执等待和失败核对。
    files:
      - echo-agent/src/state/file.rs
      - echo-agent/src/state/mod.rs
      - echo-agent/src/agent/snapshot.rs
    acceptance:
      - 重新核对Design源HEAD和七文件摘要；先等相关源码writer释放冻结窗口，再选择单写者和隔离target，不从本Plan推断已取得冻结源码写权。
      - 在现有File
        Store与coordinator测试入口注入ACK提交后、receipt返回前的索引慢路径，实际观察原预算下deferred而磁盘原ACK
        proof存在的RED；保留自然终局和源身份，不重跑用户工具。
      - 新增或复用脱敏计数记录owner scan/read/payload
        restore、请求校验、原子提交及确认时间；async阶段包含failure reserve时分别列出，不把span耗时当磁盘写耗时。
      - 使用合成同形payload；如需原用户样本，必须复制到明确隔离位置并保持原文件只读，执行前按实际授权和样本隐私边界处理。
  - id: converge-original-ack-path
    summary: 在原ACK入口完成校验复用、提交后索引解耦和一次原请求幂等核对。
    files:
      - echo-agent/src/state/file.rs
      - echo-agent/src/state/mod.rs
      - echo-agent/src/agent/snapshot.rs
      - echo-agent/src/state/sqlite.rs
    acceptance:
      - 复用live_owner_from_records_sync、reconcile_scope_owner_from_records_sync及with-payload
        writer等已有能力；同次不可变payload不重复恢复校验，删除原ACK中的重复调用。大payload计算沿原keyed
        blocking执行器处理。
      - ACK仅在原必要权威记录真实提交后返回原receipt；prepare/ACK不再同步补全_scope_index。缺失/坏索引的枚举和冷恢复仍从原owner重建，不另起后台修复队列。
      - effect
        deadline后剩余原预算内至多用同一ACK请求再取一次Applied/AlreadyCurrent；原blocking操作仍受原串行边界约束，不能新建batch、重放业务工具或重置deadline。
      - 无精确receipt时仍保持原unknown/conflict/blocked和恢复限制；File/SQLite及真实trait转发控制验证相同合同，保持原公开字段、operation身份和checkpoint格式。
      - 同一RED取得GREEN；增加错误operation/digest/epoch/revision/retired负控，证明减少解析没有放宽合法性检查。
  - id: share-invalidatable-authority-directory
    summary: 在同一个FileRuntimeStateAuthority内完成暖态目录与全变更路径失效，使正常保存不扫描无关会话。
    files:
      - echo-agent/src/state/file.rs
    acceptance:
      - 复用规范化root、共享lease和分片锁；冷扫描完整成功后才发布精简元数据目录，不缓存所有checkpoint正文，不从磁盘_scope_index直接授予目录可信性。
      - 逐项盘点并覆盖raw
        save、save-for-scope、CAS、ACK、retire、clear/delete和owner-first恢复的统一writer/remove调用；每次成功在原锁内更新目录，未确认变更或部分提交使相应scope/root失效。
      - 调用方drop后原blocking
        owner仍完成目录更新/失效；同root多个Store克隆/实例不出现各自缓存，未知结果不沿旧目录继续mutation。
      - 暖态目标owner仍真实读取和校验；固定目标保存加入无关scope后不读取其正文。目录冷开、失效重建、目标损坏及并发generation均由行为测试验证。
      - 真实主路径load/CAS/ACK统一改用目录定位；正常路径删除全库扫描，不长期保留另一套可选暖态保存入口。退休/枚举等多目标操作仍核对其必要权威记录。
  - id: preserve-original-consumer-observations
    summary: 验证Echo沿原保存事件呈现确认与未知，并同步正式行为说明。
    files:
      - echo-agent-cli/web-frontend/src/stores/chatStore.ts
      - echo-agent-cli/web-frontend/src/hooks/chatEventHandler.ts
      - echo-agent-cli/web-frontend/src/hooks/chatEventHandler.contract.test.ts
      - echo-agent-cli/web-frontend/src/hooks/useTauriChat.test.tsx
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log
      - echo-agent-cli/docs/zh/architecture/persistence.md
      - echo-agent/docs/adr/0056-durable-transcript-projection-settlement.md
      - echo-agent/docs/adr/0006-runtime-state-scope-lineage.md
      - echo-agent/docs/zh/41-persistence-concepts.md
    acceptance:
      - 先复用当前TranscriptSaveObservation和journal
        publication；仅在真实consumer测试暴露缺口时修改应用代码，不创建新保存controller或直接读私有owner文件。
      - 同operation先deferred后settled、回合/会话切换、journal重放去重、后继保存晚于旧确认均保持正确提示；保存确认不把已failed业务执行改成completed，不触发模型/工具重跑。
      - 普通Chat/TaskRun、GUI/IM/cron沿原framework接线；原native
        publication、内部上下文、附件、HITL与Subagent边界无损，不扩张已退役入口能力。
      - 所属子仓ADR和中文持久化说明同步目标行为；实际核对examples与官网，需更新则由其owner协调写入，不适用则给出具体原因。
  - id: qualify-same-source-behavior-and-cost
    summary: 在最终冻结组合上完成行为、性能和消费者资格，保留证据分层。
    files:
      - echo-agent/src/state/file.rs
      - echo-agent/src/state/mod.rs
      - echo-agent/src/state/sqlite.rs
      - echo-agent/src/agent/snapshot.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log
      - echo-agent-cli/web-frontend/src/hooks/chatEventHandler.contract.test.ts
      - echo-agent-cli/web-frontend/src/hooks/useTauriChat.test.tsx
      - docs/supreme/specs/2026-11-10T1134-会话持久化简化/design.md
    acceptance:
      - 复用现有owner-first crash cut、proof-carrying ACK、deadline、scope
        retirement、concurrent writers、corrupt
        projection以及isolated_real_checkpoint_cold_warm_profile入口；新增场景先确认真实可达，不使用零测试匹配冒成功。
      - 最终同源下执行Design成本矩阵并报告计数与p50/p95；原样保留旧RED、timeout和未达到场景，不能加预算、删payload或借旧程序资格变绿。
      - Framework先交付，再由应用owner在释放验证冻结后集成；按各仓当前AGENTS完成适用合并门禁、精确风险复核和文档/examples/官网一致性检查，失败不得跳过。
      - SDK/Host既有deadline与幂等转发按实际pin记录验证；未运行的语言/Host不宣称通过，不为本次内部优化自动改公开合同。
      - App验收由用户操作，使用绑定最终源码的程序；分别记录普通聊天、大工具结果、重开恢复与原保存确认的真实结果。精确main
        CI仅在相应提交实际合入后核验；设计、focused和本地全量不代替该证据。
artifact_id: plan:e16a91d3-c8f2-4198-aa8a-38659a625475
lifecycle: ready
---
## Notes

历史归档。保留 2026-11-10 计划的原始状态和验收口径。当前执行入口见 [SQLite Goal 续接说明](../../2026-11-12T1749-SQLite会话存储与输出去重/continuation-prompt.md)。

Todo 按文件顺序执行，后一步复用前一步的同源证据；五项共同形成一个保存链路交付结果。本轮只完成设计与计划文档，实施从用户后续明确要求执行此精确 Plan 时开始。应用源码现由其它会话冻结验证，写前必须重新协调文件单写者。
