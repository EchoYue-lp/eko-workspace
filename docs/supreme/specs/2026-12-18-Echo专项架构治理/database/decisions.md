# 逐表去留、写入和读取判定

[现状字段](inventory.md) · [全部关系](relations.md) · [物理变更提案](proposals.md) · [存储设计](../design/02-storage.md)

省略 `echo_agent_` 前缀。负责组表示机制/表规则归属，业务入口通过原接口调用。文件写入仍按[写入清单](../parallel/ownership.md)。所有“候选”须经过 02 和 X1，继续读到第 11 版数据时不能直接执行新 DDL。

| 序 | 表 | 负责 | 读写事实与关键查询 | 判定、回收条件和验证 |
|---:|---|---|---|---|
| 1 | database_metadata | F/I | 单库唯一身份、格式、代次，打开及恢复先读 | 保留。缺失或错配原件拒绝，禁止自动修成当前身份。V02 |
| 2 | content_blob | F | 同库编码、摘要、长度定位并比较字节 | 保留。先查可达性，禁止 FK 单独判死。V12 V13 |
| 3 | content_hash_window | F | 内容分段范围读取校验 | 保留。仅随已证明可删的父内容级联。V13 |
| 4 | conversation | D | 会话 ID、epoch、顺序上界、历史代次 | 保留。列表走更新时间加 ID，同名重建不能复用旧 epoch。V12 |
| 5 | message | D/I | 会话、epoch、message_key、序号及审批状态 | 保留宽行。正文及协议扩展按冷热读取，只有量测证明再拆冷数据。V12 |
| 6 | conversation_visibility | D | 归档、交接引用和可见性代次 | 保留。归档可恢复，不能触发正文回收。V12 |
| 7 | conversation_handoff | D/I | 源与目的库、操作 ID、阶段 | 保留。按原库重开继续未完成阶段，未确认时保留两侧引用。V10 V14 |
| 8 | conversation_delete_operation | D | 分步骤清理进度，唯一 scope 与会话 | 保留独立生命周期。确认全部清理和迟到写入隔离后才可退休。V14 |
| 9 | internal_turn_receipt | D | 内部输入的开始位置和结算状态 | 保留必要入口去重；未结算保留。V10 V12 |
| 10 | internal_turn_message | D | 原输入和消息 ID 的可见性映射 | 保留现有复合外键与分页索引。V12 |
| 11 | runtime_scope | D | 稳定会话的模型窗口归属 | 保留，校验作用域版本和退休语义。V10 V12 |
| 12 | runtime_checkpoint | D | 运行窗口的修订、envelope、操作 ID | 保留。与正文同 owner 联合提交，禁止旧 revision 覆盖。V12 |
| 13 | runtime_checkpoint_message | D | 按位置引用消息，或保存窗口专有内容 | 保留二选一约束，序号连续，清理前解析内联引用。V12 V13 |
| 14 | chat_turn | D | 回合头和源身份 | 保留。与 Run 关联但不代运行结算，删除先处理依赖。V10 |
| 15 | chat_control | D | 队列输入、命令、HITL、展示定位 | 保留当前合同。列出活跃种类和身份，热点经量测再升为独立实体。V10 V12 |
| 16 | chat_publication | D | 发布来源与原始/批准选择 | 保留。与最终确认关联，Fork 和确认前不得修剪。V12 |
| 17 | chat_usage | D | 每轮、每次调用用量 | 保留，按真实 usage ID 去重，缺失用量不补零作确认。V04 |
| 18 | chat_change | D | 会话内按位置补读 | 保留有界历史。明确保留下界，过期游标重新取快照。V12 |
| 19 | task_run | D | 状态、原会话、修订和目标 | 先改列表查询，再评估拆出只含差量的详情。删除标志与真正清理分开。V05 |
| 20 | task_record | D | 运行事实、接纳、调用、恢复残余、删除标记 | 保留低频族。按调用身份和增长速度选择约束或拆表。V05 V07 |
| 21 | task_operation_receipt | D | 操作 ID、摘要、原结果 | 核对实际持久回执调用者。仅在重试窗口结束和原操作完整时考虑收缩。V05 |
| 22 | work_todo | D | 会话范围 Todo 和修订 | 保留。跨 Run 延续，原会话删除清理，无 DAG 和执行前置。V05 |
| 23 | tool_execution | R | detail_ref、唯一 execution_id、会话及详情 | 保留。列表避免加载完整 payload，独立执行允许无 run_id。V12 |
| 24 | tool_output_chunk | R | 按详情、输出流及位置续读 | 保留。字节边界、哈希与真实退出；父行删除不代表底层块可回收。V12 V13 |
| 25 | agent_inbox_target | I | 目标会话与路由键 | 保留。会话退休后旧地址不可重新获得写权。V10 |
| 26 | agent_group | I | 同 scope 成员关系 | 保留现有协作语义。不得扩大为人工组管理或调度引擎。V10 |
| 27 | delivery | F/M | 目标、原 envelope、当前尝试、状态 | 保留。区分内部投递与平台外发，未确认时保留原身份。V07 V08 |
| 28 | delivery_attempt | F/M | 具体尝试、阶段、实际结果 | 保留尝试唯一性。旧回执不得覆盖新尝试，未知不自动重发。V08 |
| 29 | schedule | F/S | 定义版本、启停、下次时间、退休 | 保留并收敛定义更新。仅绑定当前版本，历史保留时退休而不硬删。V06 V07 |
| 30 | schedule_occurrence | F/S | 每个版本和时隙的不可变快照 | 保留时隙唯一和内部投递外键。记录原绑定版本，历史游标验证重开稳定性。V06 V07 |
| 31 | im_output | D/M | 原会话、epoch、root_turn 与封存位置 | 保留待确认与已封存互斥，验证两个退休触发器。V08 V12 |
| 32 | memory_kv_head | F | 记忆版本、presence、变更 tip | 保留。键被删后仍防旧请求写回，不能随当前值清空。V11 |
| 33 | memory_kv | F/E | namespace 与 key、当前值、修订 | 保留通用合同。目录数据和记忆意义不同，分别核对检索与保留策略。V13 |
| 34 | evidence_candidate | E | 待审状态、修订、证据与用户决定 | 保留。核对版本和来源，按状态分页，不加载无关历史。V11 |
| 35 | review_operation | E | 后台分析和审核的 prepared/settled | 保留与变更操作的不同阶段，未结算继续核对。V11 |
| 36 | mutation_operation | F/E | 记忆、技能等变更身份与恢复进度 | 保留框架合同与幂等行为，不能把分析与写入视为同一件事。V11 |
| 37 | change_entry | F/E | 已应用变更与可撤销来源 | 保留。撤销指向当前 tip，跨代或已手改明确冲突。V11 |
| 38 | trace_run | F | 观察摘要、父 Run、会话索引 | 保留。先统计保留成本，按实际产品策略独立清理，禁止影响执行。V12 V13 |
| 39 | trace_event | F | 事件位置、描述和原始引用 | 保留。按 Trace 页读，诊断清理不得删除其他来源引用。V12 V13 |

**FTS5**　`memory_kv_fts` 仅为可重建索引。五张影子表由 SQLite 管理。更新先取 rowid，删除先捕获原 rowid。验证缓存缺失、损坏、错误绑定、重建和相关性排序。不得把失配数据当作业务记录删除。

**关键键完整性**　格式 11 的 TEXT PRIMARY KEY 部分未显式声明 NOT NULL。合成直写能插入 NULL，正常 Rust 使用强类型和非空校验。先审计入口和备份校验，在新格式中为业务标识补非空约束并检查作用域。在证据不足时保留原键、原删除标记与原序列化合同。
