# 数据库变更草案与格式演进

[返回入口](../README.md) · [原表清册](inventory.md) · [表级取舍](decisions.md) · [调度设计](../design/03-scheduler.md) · [验收命令](../validation/runbook.md)

**以下是候选设计。** 唯一当前 DDL 是[格式 11 快照](format-11.sql)。下列片段供隔离库验证，不是用户库升级文件。暂不分配新正式版本号。任务记录组件会比对实际对象集合，整个应用按注册对象核对定义。直接改列、约束或加索引也可能让原库打不开。

## A　无需物理改表即可交付

| 现状 | 动作 | 证明 |
|---|---|---|
| 会话查 Run 走 list_runs 再筛选 | 把原 workspace 条件和会话条件同时下推，保持删除排除和同一排序。通知定位最多两行 | V05。用 EXPLAIN 看 idx_task_run_conversation 和返回行数 |
| FTS5 清旧行使用两个 UNINDEXED 字段 | 对主键取原 rowid，带原 scope/key 防误删，异常走既有重建 | V13。真实主行和 FTS 同事务验证 |
| 任务列表对每项重复克隆全表 | 一次取定义快照，一次读配置快照，在内存按键查找；按工作区批量定位运行 | V06。记录 list_tasks、配置读次数和结果一致性 |
| 旧绑定跨配置文件与数据库 | 暂时拒绝不能保障安全的复合写入。明确暂停后先清除原绑定，再改正文、验证收件人并显式恢复 | V07。任何中断均不允许新正文使用旧绑定 |
| 现有 TEXT 主键可能接收 NULL | 输入非空校验、只读扫描、坏包拒绝。禁止在原文件做自动修复 | V02。区分 SQL 直写和正常 API |
| 恢复终态查询扫描大量历史 | 用现有 record_kind/status 索引找真实 pending，保留缺失或损坏检测。只有证明同样可恢复后才能替换 | V05。空义务、缺残余、损坏、迟到完成各有反例 |

## B　任务通知绑定的同库提交

建议新根增加产品表。所属位置为全局调度库，与定义同一连接和事务。`scope_id` 是调度库业务 scope，`workspace_id` 是任务将来执行的工作区，两个字段不可混用。账号密码、临时 webhook URL、二维码和原始 bearer 不进入表。

```sql
CREATE TABLE echo_agent_schedule_notification (
    scope_id TEXT NOT NULL CHECK(length(scope_id)>0),
    schedule_id TEXT NOT NULL CHECK(length(schedule_id)>0),
    definition_generation TEXT NOT NULL CHECK(length(definition_generation)>0),
    workspace_id TEXT NOT NULL CHECK(length(workspace_id)>0),
    target_database_id TEXT NOT NULL CHECK(length(target_database_id)>0),
    workspace_generation TEXT NOT NULL CHECK(length(workspace_generation)>0),
    binding_revision BLOB NOT NULL
        CHECK(typeof(binding_revision)='blob' AND length(binding_revision)=8),
    state TEXT NOT NULL CHECK(state IN ('bound','cleared','retired')),
    channel TEXT,
    destination_content_id TEXT REFERENCES echo_agent_content_blob(content_id),
    updated_at TEXT NOT NULL,
    PRIMARY KEY(scope_id,schedule_id),
    FOREIGN KEY(scope_id,schedule_id) REFERENCES echo_agent_schedule(scope_id,schedule_id),
    CHECK((state='bound' AND channel IS NOT NULL AND length(channel)>0
           AND destination_content_id IS NOT NULL)
       OR (state IN ('cleared','retired') AND channel IS NULL AND destination_content_id IS NULL))
);
```

1. 首次选择后，当前任务最多一条有效记录。解除绑定更新为 cleared 并增加版本，不能删后重新从旧版本开始。退休不可恢复为原 incarnation。用户任务无有效绑定不得启用。插件监控按原策略独立管理。
2. destination_content_id 指向同库规范化冻结值。包含版本、渠道、账号稳定 ID、不可逆代次标识、原会话、单群类型及必要的非凭据引用。channel 用于筛选，读取时和载荷核对。scope 与目标库在事务内和定义元数据核对。不得跨库引用 content_id。
3. 同一控制锁内重读原定义代次、control_revision 和绑定版本，预期不符返回 conflict。新定义代次按现有语义生成。仅更换目标也要推进控制修订，避免早先 tick 按旧选择执行。任务行、内容行和绑定行短事务提交，缓存提交后同步。未确认时重新查询，不以缓存推断成功。
4. 触发接纳时将当次绑定版本和实际目标内容写入原 occurrence 快照的宿主 metadata。若使用同库内容引用，历史快照在引用清册中登记。工作区 Run 用原字节在本库保存冻结副本和身份，避免从工作区指向全局库的内容 ID。旧运行只读本次冻结值。删除定义保留历史关联。
5. 无须为单个绑定额外建索引。只有验证账号注销列举确为热点后再考虑按 scope 和 channel 的局部索引。框架不解释联系人或凭据字段。

## C　Run、调用与事件候选

优先试验 C1，按量测与约束结果决定是否做 C2。两条路线互斥，禁止把两套当前状态并存为长期写入路径。

**C1　保留记录表，补身份约束**。仅在“一物理库一个工作区，execution/session ID 在该范围唯一且删除后不能复用”已被实际语义和数据验证时采用以下候选。先按种类查重复、空值和已删除所有者。合法的跨代复用必须纳入唯一键。原应用校验继续保留。

```sql
CREATE UNIQUE INDEX uq_echo_call_owner
    ON echo_agent_task_record(record_id)
    WHERE record_kind='agent_invocation';
CREATE UNIQUE INDEX uq_echo_session_owner
    ON echo_agent_task_record(record_id)
    WHERE record_kind='agent_session';
```

**C2　按实体拆分**。当会话复用、父子关系、恢复扫描或长任务写入成本无法由 C1 满足，在新根试验以下形状。字段列出业务最低含义，最终 DDL 由 02a 根据跨代语义确认。

| 候选关系 | 主键和外键 | 其他关键列、索引与处理 |
|---|---|---|
| agent_session | 同库 scope、session_id；首个 owner_run_id 指向保留 Run | agent_id、role、conversation_id、epoch、revision、state。当前调用槽由会话与调用同事务更新。允许跨父 Run 继续 |
| agent_invocation | scope、execution_id；scope/session 指向稳定会话，parent_run_id 指向原 Run | producer_epoch、parent_execution_id、turn_id、status、outcome、result_content_id、revision，索引按父 Run 和状态。父调用跨边界时用逻辑校验。结果存在才校验来源与长度摘要 |
| task_event | run_id、position；Run 外键，内容引用 | 原事件 ID、kind 和 payload_content_id，按 position 续读。有界修剪不能损坏独立执行事实。若原表分页已足够则不拆 |
| task_run 当前行 | 原 run_id 非空，保持原 scope、conversation、时间和状态定位 | goal_content_id 只存一次，保留 goal_revision、摘要、原根消息和执行元数据。详情不再复制 goal 正文。新行与旧载荷通过版本化读取器还原同一 TaskRun |

**控制写放大**。按 Run 更新次数和真实内容增量比较“当前完整载荷”“摘要加详情”“仅差量事实”三组。已开始轮次、用量去重、压缩去重的集合优先复用现有唯一键。没有等价保证时保留。对照 10、100、1000 次更新的字节数、事务数和重开结果，按最小可行方案落地。禁止把执行身份退化为仅保留最近 N 条。

## D　失败通知的可恢复资格

推荐在原工作区 Run 终态事务内写入显式新资格，优先使用既有 DeliveryStore 同连接接纳能力。若不能同事务接纳，则试验复用 task_record 的独立种类 `result_notice_v1`，用原 run_id 和冻结通知 ID 做唯一定位，记录原始结果类型、原目标引用和 pending/reconciled。它只表示待登记义务，发送阶段与回执仍唯一归投递表。义务状态无法在既有版本被安全解释时归入新根合同。

启动仅处理明确新资格。先按投递 ID 查同一账本，已有记录则关联并结束登记，没有才按原身份接纳。重复接纳比较原载荷，不重发已开始效果。旧版已接纳的失败通知仍按原路径处理；绝不对全部历史 Failed 补发。空白或缺失账户只能报告待重新认证。不能把退役的执行恢复成 Running。

## E　格式决策与退出

| 组合 | 行为 |
|---|---|
| 当前程序 + 格式 11 | 正常读写和原样备份，保留应用 schema 与框架独立格式的区别 |
| 当前程序 + 候选新格式 | 识别后拒绝，旧程序不尝试修复或降格 |
| 候选程序 + 格式 11 | 经隔离夹具验证的旧读取路径或明确拒绝，禁止隐式升级。既有生产能力不能被候选默认覆盖 |
| 候选程序 + 新空根 | 校验新表身份、FK、索引、触发器及检查点，再做完整业务验收 |
| 任意程序 + 未知或损坏 | 先只读识别并拒绝，不写入或覆盖旧文件 |

02d 提交选项和证据，X1 记录选用 A、B、C1/C2、D 的哪些组合。新根试验可以独立进行。更改既有用户数据、破坏公开兼容性或放宽安全要求的操作另核授权。I 在同一变更中同步 schema 注册、格式号、空库创建、重开检查、备份读取、独立恢复和数据字典。保持原始格式 11 的原件和读者可用。候选失败只退出候选，若新根已有真实写入，禁止直接切回旧库丢弃新事实。
