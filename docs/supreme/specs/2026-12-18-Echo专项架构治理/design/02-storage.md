# 02　运行存储和主要查询

[领域](01-domain.md) · [逐表判定](../database/decisions.md) · [候选表](../database/proposals.md) · [计划 04](../plans/plan_04.md)

## 1. 读取边界

`scheduler/management.rs::occurrence_run_view` 使用由 task_id、occurrence_id 构造的原会话键，调用 `TaskRuntimeStore::list_runs_for_conversation`。现有路径经 `file_store.rs::list_runs` 读取整个作用域，再内存筛选。SQL 已有 `idx_task_run_conversation` 和 `RunHeaderQuery.conversation_id`。

D 在 03a 将通用会话筛选下推，保留原有删除入口的完整枚举。通知定位单独使用如下形状，绑定类型沿用现有实现。

```sql
SELECT r.run_id, r.workspace_id, r.conversation_id, r.status, r.revision,
       r.goal_revision, r.payload_content_id, r.created_at, r.updated_at
FROM echo_agent_task_run AS r
WHERE r.workspace_id=?1 AND r.conversation_id=?2
  AND NOT EXISTS (
    SELECT 1 FROM echo_agent_task_record AS d
    WHERE d.run_id=r.run_id AND d.record_kind='deletion')
ORDER BY r.created_at DESC, r.run_id DESC LIMIT 2;
```

返回 0、1、2 条分别表示无记录、唯一、歧义。读失败不能降级成空。查询前识别原数据库，不能去全局库“再试一次”。轻量摘要仍要核验身份、修订和原记录，不能绕过完整内容核验转成成功。列表用原上界与复合游标。删除、备份和完整导出有独立的遍历合同，不共享定位的两行限制。

批量展示在原工作区事务快照内按会话集合取行，按定义与触发核对，不使用“最后一条成功”替代未知。对同一页记录 statement 数、实际解码行数和类型校验耗时。不能以增加缓存掩盖 O(n²) 查询。

## 2. 写入边界

在 `business_tables/store.rs::persist_state` 中，goal 通过 put_text 写入，同时在完整 TaskRun 的规范 JSON 中重复保存。更新状态或时间可能生成另一个包含完整目标的块。FoldResidual 整体载荷还携带跨回合增长的集合。

| 数据 | 建议状态来源 | 切换检查 |
|---|---|---|
| 原 Run 头、status、revision | 现有 task_run 行 | 旧完整 JSON 与列一致再解码，损坏不能默认 |
| 目标长正文 | 独立 goal_content_id，读取时按摘要还原 | 目标修订、无目标替换、附件来源、精确字节 |
| 领域绑定和运行选项 | 变更不频繁的版本化详情 | 保留 TaskMode、原生数值和不可识别字段的边界 |
| 活跃工具、阻塞和物理意图 | 必要当前记录 | 接纳、释放、异常进程退出与迟到回执 |
| 已处理输入、用量和压缩去重 | 现有唯一事实可证明等价时直接按键查 | 同一事实两次处理不重复扣费或修改，缺少事实明确拒绝 |
| 可修剪事件与展示 | 有界事件页 | 删事件后仍能读取原 Run、原调用结果和通知 |

当前记录种类基线包含 authority、fold_residual、artifact、review、raw_input、event、admission、native_fact、native_body、direct_body、direct_result、deletion，以及 agent_session、agent_invocation、agent_invocation_result、agent_invocation_link、session_active_invocation、agent_invocation_command。需同时查枚举和值字符串。不得只扫描 TaskRecordKind 后宣布其余种类无人使用。

## 3. 调用准入和结算

D 维护存储，R 持有真实执行，M 只消费最终结果。会话第一次建立时绑定 role 和 stable owner；同一会话下一轮在原作用域验证仍然可用。写入时按原数据库事务执行以下顺序：

1. 校验原作用域、当前父 Run、角色、活动槽和执行者身份。拒绝同一 execution 由另一个 owner 接纳。
2. 同事务保存调用、父子关系、会话活动槽和原始位置。提交不明先按 execution_id 读取，不能再创建一次。
3. 物理执行在事务外。结果必须指向原始 execution、原 event 与内容 ID。迟到或重复结算只返回可证明的旧事实。
4. 最终释放只涉及本次调用。进程消失时原活跃记录标为中断，接续使用新 Run。父会话删除前排空持有者，不能级联删掉仍有用途的稳定子会话。

## 4. 恢复与量测

现有 `terminal_runs_with_unsettled_owners` 的 LEFT JOIN 会把残余缺失也纳入诊断。若只查 status=pending 会漏损坏。应先区分待处理集合和完整性检查，证明能识别缺行、状态不明和错作用域，再考虑由待处理记录驱动恢复。原恢复检查未被等价覆盖前保留。

衡量同一任务 10、100、1000 次状态推进时新增 blob、有效正文净增、持久化总字节、写事务数、重开延迟与内存。分别用相同长目标、不同目标、持续增长的输入和多轮工具结果。以相同内容不同切片验证合并，不能把正常新增业务内容误判为重复。
