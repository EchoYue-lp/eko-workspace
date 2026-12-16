---
schema_version: 4
slug: 2026-11-12T1749-SQLite会话存储与输出去重/plan_03
outcome:
  summary: 旧 .echo 数据可以经可核验的离线采用进入新库，原件保留，最终同源验收与交付边界闭合。
  acceptance:
    - 离线采用工具能从明确的原 .echo 根创建并核验候选数据库，用户级 streams 与工作区状态配对；原件摘要不变，合法
      pending/UNKNOWN、native 来源和全部保留事实一致。
    - 采用中断、跨库部分发布、旧版本并发写及新写入后的回退限制实际验证；新库从未把部分采用当作可准入状态，备份包含已提交 WAL 内容。
    - 同源 File/SQLite 对照与应用完整功能回归覆盖代表样本和增长矩阵，报告空间、查询/恢复/保存分项及整体耗时，不虚构性能或
      GUI/Provider/精确 main CI 资格。
    - 最终去除范围内旧应用生产路径，正式文档/示例/官网适用性与跨仓提交依赖形成可复核交付清单；真实数据采用和清理保持独立具体授权。
    - 最终应用同时满足 Agent 数据库开发闭环与历史存储验收；采用/性能测试在自有副本中执行，sandbox
      与用户数据库操作不会向导入的内部状态表写测试数据。
out_of_scope:
  - 开始实现前须已有 Echo SQLite 全链路接入 outcome 的实际验证；计划文件和 ready 字段不代表依赖已经交付。
  - 开发阶段先使用自有隔离副本；本计划文件不授权操作当前用户数据、启停 App、自动 GUI、推送合并或发布。
  - 不自动读取或迁移 .eko，不删除原 .echo 文件，不将已有新事实回退到静态旧文件，不维护永久双写兼容层。
design_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/design.md
design_sections:
  - ref: design.md § 现状与已核实证据
    digest: sha256:5f9e80310b2947a23fa4ca91ac6046999853bbd057ac1709efb5ba8ec0ecac35
  - ref: design.md § 旧数据采用与回退
    digest: sha256:91e13810458c240f6eda1fe6aa96e66d6e39dbf1a3e6f173f8f29bc34cc82f72
  - ref: design.md § 异常与恢复场景
    digest: sha256:557883137274bfaf2814f035caf25ecee41b78ecbb9dd7c6b8f81b5e7b208afb
  - ref: design.md § 验收标准与证据口径
    digest: sha256:2d2ffd1044a1264defe62e0859d5da7e63d0c8dea2cf7e0db6a02fa0b9bb3384
  - ref: design.md § 公开契约、依赖与正式文档
    digest: sha256:a2fdc47892e542b78216b9f30a1c0f9039768e55dded1a7752fc8ef6e117568f
  - ref: chapters/01-数据库表设计.md § 采用回执表
    digest: sha256:c7179669466a4565c31c55996ef7b494ee1b369bd4216d5e59588c37b8927875
  - ref: chapters/01-数据库表设计.md § 索引查询与事务约束
    digest: sha256:c2bd2c07b6ef8de94f6fd1dd949461386b303455952ef78172d20fa7d03d738b
  - ref: design.md § 驱动统一与依赖验收
    digest: sha256:8bb0e0b34ef424e435513a79ea32c40488e06cb136f5feb4467f40e081cefdbf
  - ref: design.md § Agent 数据库开发与操作
    digest: sha256:83f2cd8126f6844faaf9189b91c320be5c56a3c167e9ef11a0e523e52198e6ab
  - ref: chapters/02-Agent数据库开发与操作.md § 验收场景
    digest: sha256:9043d2df78f615e205cffb2a8bfe93f25fceb667c319f548c69ddd9138601b67
delivery_ref: docs/supreme/specs/2026-11-12T1749-SQLite会话存储与输出去重/plans/delivery-map.md#data-adoption
todos:
  - id: read-only-inventory-and-import
    summary: 在原独占租约下只读库存并导入精确源快照，形成完整验证回执。
    files:
      - echo-agent-cli/echo-agent-app-core/src/workspace/
      - echo-agent-cli/echo-agent-app-core/src/managed_conversation.rs
      - echo-agent-cli/echo-agent-app-core/src/conversation_deletion.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/
      - echo-agent/src/state/
      - echo-agent/echo-state/src/memory/
    acceptance:
      - 通过原 ProductDataIo/数据根 owner 明确源根、代际及停止写入条件；只读导入不调用会修复原件的 File
        constructor，不因存在旧文件就自动执行。
      - 用户根库存全部 streams，工作区导入 conversation、窗口、事件、原
        batch/sequence/identity、pin、pending/ACK 与归档选择；原事实损坏或未知归属明确失败。
      - 生成逐文件源摘要与语义对照，原件未改；native envelope、无符号序号、原 digest-only 映射、缺失来源的既有缺口如实保留。
  - id: paired-publication-and-backup
    summary: 以配对回执发布候选库，并提供可证明一致的备份与受控恢复。
    files:
      - echo-agent-cli/echo-agent-app-core/src/workspace/
      - echo-agent-cli/echo-agent-app-core/src/product_data_io.rs
      - echo-agent-cli/echo-agent-app-core/src/state/app_state.rs
      - echo-agent/echo-state/src/
    acceptance:
      - 两个候选通过语义/外键/完整性检查、连接与 WAL 安全收口后才发布；配对库和回执未齐时不准入相关
        workspace，崩溃后不静默创建空库或回读旧文件续写。
      - 继续持有旧二进制识别的根租约；后续工作区采用不覆盖已经有新事实的用户库。首次新写入前的撤回与其后的快照恢复界限可验证。
      - 备份使用 SQLite 一致快照或已证明无写入/无 WAL 遗漏的封闭副本；恢复后 generation/引用完整，不以只复制主文件当作完整备份。
  - id: failure-and-consumer-rehearsal
    summary: 在隔离副本演练全部采用/恢复切点及保留消费者。
    files:
      - echo-agent-cli/src/tauri/commands/conversations_native_history_tests.rs
      - echo-agent-cli/echo-agent-app-core/src/managed_conversation.rs
      - echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/store/tests.rs
      - echo-agent-cli/echo-agent-app-core/src/chat_event_log/tests.rs
      - echo-agent-cli/web-frontend/src/stores/conversationStore.test.ts
      - echo-agent-cli/web-frontend/src/components/chat/NativeMessageTimeline.test.tsx
      - echo-agent/echo-tools/src/database.rs
    acceptance:
      - 部分采用、配对发布中断、提交回应丢失、取消、空间不足、损坏派生与损坏事实有真实失败及恢复记录，不通过重置或弱化校验抹掉原错误。
      - 采用后普通历史、pending 恢复、跨库 Fork/Side、源关闭、delete/clear
        后迟到回执、GUI/IM/cron/Task/Subagent/HITL 与投递合同保持。
      - 新版本与旧二进制/旧 File owner 互斥被实际证明；仍无法限制的外部写者如实阻断真实采用，不把新版本自身检查冒充旧二进制已受控。
      - 最终应用的测试库创建、跨调用造数/查询/修改/回滚和自有资源清理仍可用；MySQL/PostgreSQL 在各自隔离测试连接核对，不以
        SQLite 夹具或内部 DDL 校验代替。
  - id: controlled-performance-and-space
    summary: 测量最终同源方案的查询、恢复、保存和实际空间成本。
    files:
      - echo-agent-cli/docs/zh/architecture/performance-baseline.md
      - echo-agent-cli/tests/support/native_history_gui_baseline.rs
      - echo-agent-cli/echo-agent-app-core/tests/
      - echo-agent-cli/web-frontend/src/components/chat/
    acceptance:
      - 使用固定源码/工具链/优化级别及隔离副本，覆盖约 5.29MB 同形数据、1k/10k/100k
        历史、固定当前窗口增加无关会话以及并发读写；保存原始样本和失败，数据准备与测量分开记录。
      - 核对首屏与深页实际索引路径、读取/解析次数和 IPC 字节；报告列表、恢复、保存确认、冷开、写等待和 WAL checkpoint
        的分项及整体，不把辅助工作移出总观测制造收益。
      - 空间统计包含 DB、索引、WAL/SHM 及必要产物，旧原件单列；不承诺固定缩小比例。GUI
        ≤1秒保留为用户人工验收目标，无人工结果时保持未验证。
  - id: final-contract-and-delivery
    summary: 闭合正式文档与最终来源资格，形成跨仓交付及真实采用清单。
    files:
      - echo-agent/docs/
      - echo-agent/echo-agent-learning/examples/
      - echo-agent-cli/docs/zh/
      - AGENTS.md
      - echo-agent-cli/AGENTS.md
      - docs/MASTER-PLAN.md
    acceptance:
      - 对最终已集成源码完成适用仓库全量门禁与独立严格风险核验；审查所有旧文件权威/修复残留，明确 memory/config/Trace
        等非本主题范围。
      - 同步框架与应用所属 ADR/架构说明、适用示例和规则；核对官网及 SDK/Host/三语言是否需要独立切片，不静默更换 pin
        或宣称未运行平台通过。
      - 产出可审阅的数据库采用结果、原件保留/恢复说明和提交依赖；Framework 先于应用、子仓先于主工程指针，推送/合并/发布及精确 main
        CI 在实际授权执行后另记真实结果。
artifact_id: plan:d9c2a952-c847-404e-ae51-e16b76330ed2
lifecycle: abandoned
---
## Notes

本计划作为完整后继规划提供，实施依赖 echo-integration 的实际结果。所有采用及故障演练先在隔离数据完成；真实用户源根、目标数据库、停机窗口和原件清理需对应具体操作授权。计划不把这些外部副作用的权限隐含在文档里。
