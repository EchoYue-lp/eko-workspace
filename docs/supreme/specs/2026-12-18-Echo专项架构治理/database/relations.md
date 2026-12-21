# 表关系与目标实体图

[字段与索引](inventory.md) · [逐表判定](decisions.md) · [候选结构](proposals.md)

## 格式 11 物理关系

按注册 DDL 分三张图，覆盖 39 张普通表。图中省略 echo_agent_ 前缀。箭头从引用表指向被引用表，边标注子表字段，重复出现的 content_blob 表示同库的同一张表。独立节点没有声明外键。FTS5 及辅助表位于图外。下方外键表格提供精确目标与删除动作。

### 会话、窗口与聊天

```mermaid
flowchart LR
  n_conversation["conversation"]
  n_conversation_visibility["conversation_visibility"]
  n_conversation_handoff["conversation_handoff"]
  n_conversation_delete_operation["conversation_delete_operation"]
  n_message["message"]
  n_chat_turn["chat_turn"]
  n_chat_change["chat_change"]
  n_chat_control["chat_control"]
  n_chat_publication["chat_publication"]
  n_chat_usage["chat_usage"]
  n_internal_turn_message["internal_turn_message"]
  n_internal_turn_receipt["internal_turn_receipt"]
  n_im_output["im_output"]
  n_runtime_scope["runtime_scope"]
  n_runtime_checkpoint["runtime_checkpoint"]
  n_runtime_checkpoint_message["runtime_checkpoint_message"]
  n_content_blob["content_blob"]
  n_chat_change -->|"payload_content_id"| n_content_blob
  n_chat_control -->|"activity_body_content_id"| n_content_blob
  n_chat_control -->|"payload_content_id"| n_content_blob
  n_chat_control -->|"turn_id"| n_chat_turn
  n_chat_publication -->|"selection_content_id"| n_content_blob
  n_chat_publication -->|"source_content_id"| n_content_blob
  n_chat_publication -->|"turn_id"| n_chat_turn
  n_chat_turn -->|"payload_content_id"| n_content_blob
  n_chat_usage -->|"payload_content_id"| n_content_blob
  n_chat_usage -->|"turn_id"| n_chat_turn
  n_conversation_handoff -->|"payload_content_id"| n_content_blob
  n_conversation_visibility -->|"transfer_content_id"| n_content_blob
  n_conversation_visibility -->|"conversation_id"| n_conversation
  n_internal_turn_message -->|"message_id,conversation_id"| n_message
  n_internal_turn_message -->|"conversation_id,epoch,delivery_id"| n_internal_turn_receipt
  n_internal_turn_receipt -->|"conversation_id"| n_conversation_visibility
  n_message -->|"conversation_id,epoch"| n_conversation
  n_message -->|"content_id"| n_content_blob
  n_message -->|"text_content_id"| n_content_blob
  n_runtime_checkpoint_message -->|"conversation_id,epoch,message_key"| n_message
  n_runtime_checkpoint_message -->|"runtime_state_id,conversation_id,epoch"| n_runtime_checkpoint
```

### 任务、工具与协作

```mermaid
flowchart LR
  n_task_run["task_run"]
  n_task_record["task_record"]
  n_task_operation_receipt["task_operation_receipt"]
  n_work_todo["work_todo"]
  n_tool_execution["tool_execution"]
  n_tool_output_chunk["tool_output_chunk"]
  n_agent_group["agent_group"]
  n_agent_inbox_target["agent_inbox_target"]
  n_delivery["delivery"]
  n_delivery_attempt["delivery_attempt"]
  n_schedule["schedule"]
  n_schedule_occurrence["schedule_occurrence"]
  n_content_blob["content_blob"]
  n_agent_group -->|"payload_content_id"| n_content_blob
  n_delivery -->|"envelope_content_id"| n_content_blob
  n_delivery_attempt -->|"scope_id,delivery_id"| n_delivery
  n_delivery_attempt -->|"payload_content_id"| n_content_blob
  n_schedule -->|"payload_content_id"| n_content_blob
  n_schedule_occurrence -->|"scope_id,delivery_id"| n_delivery
  n_schedule_occurrence -->|"scope_id,schedule_id"| n_schedule
  n_schedule_occurrence -->|"payload_content_id"| n_content_blob
  n_task_operation_receipt -->|"result_content_id"| n_content_blob
  n_task_operation_receipt -->|"run_id"| n_task_run
  n_task_record -->|"payload_content_id"| n_content_blob
  n_task_record -->|"run_id"| n_task_run
  n_task_run -->|"payload_content_id"| n_content_blob
  n_task_run -->|"goal_content_id"| n_content_blob
  n_tool_execution -->|"payload_content_id"| n_content_blob
  n_tool_output_chunk -->|"payload_content_id"| n_content_blob
  n_tool_output_chunk -->|"detail_ref"| n_tool_execution
  n_work_todo -->|"payload_content_id"| n_content_blob
```

### 数据库、内容、记忆与诊断

```mermaid
flowchart LR
  n_database_metadata["database_metadata"]
  n_content_blob["content_blob"]
  n_content_hash_window["content_hash_window"]
  n_memory_kv["memory_kv"]
  n_memory_kv_head["memory_kv_head"]
  n_evidence_candidate["evidence_candidate"]
  n_review_operation["review_operation"]
  n_change_entry["change_entry"]
  n_mutation_operation["mutation_operation"]
  n_trace_run["trace_run"]
  n_trace_event["trace_event"]
  n_change_entry -->|"scope_id,operation_id"| n_mutation_operation
  n_change_entry -->|"payload_content_id"| n_content_blob
  n_content_hash_window -->|"content_id"| n_content_blob
  n_evidence_candidate -->|"payload_content_id"| n_content_blob
  n_memory_kv -->|"scope_id,key"| n_memory_kv_head
  n_memory_kv -->|"value_content_id"| n_content_blob
  n_mutation_operation -->|"payload_content_id"| n_content_blob
  n_review_operation -->|"payload_content_id"| n_content_blob
  n_trace_event -->|"scope_id,trace_run_id"| n_trace_run
  n_trace_event -->|"payload_content_id"| n_content_blob
  n_trace_event -->|"descriptor_content_id"| n_content_blob
  n_trace_run -->|"payload_content_id"| n_content_blob
  n_trace_run -->|"summary_content_id"| n_content_blob
```

### 全部显式外键（复合键按组列出）

| 子表 | 子列 | 父表 | 父列 | ON DELETE |
|---|---|---|---|---|
| [agent_group](inventory.md#echo_agent_agent_group) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [change_entry](inventory.md#echo_agent_change_entry) | `scope_id,operation_id` | [mutation_operation](inventory.md#echo_agent_mutation_operation) | `scope_id,operation_id` | NO ACTION |
| [change_entry](inventory.md#echo_agent_change_entry) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [chat_change](inventory.md#echo_agent_chat_change) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [chat_control](inventory.md#echo_agent_chat_control) | `activity_body_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [chat_control](inventory.md#echo_agent_chat_control) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [chat_control](inventory.md#echo_agent_chat_control) | `turn_id` | [chat_turn](inventory.md#echo_agent_chat_turn) | `turn_id` | NO ACTION |
| [chat_publication](inventory.md#echo_agent_chat_publication) | `selection_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [chat_publication](inventory.md#echo_agent_chat_publication) | `source_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [chat_publication](inventory.md#echo_agent_chat_publication) | `turn_id` | [chat_turn](inventory.md#echo_agent_chat_turn) | `turn_id` | NO ACTION |
| [chat_turn](inventory.md#echo_agent_chat_turn) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [chat_usage](inventory.md#echo_agent_chat_usage) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [chat_usage](inventory.md#echo_agent_chat_usage) | `turn_id` | [chat_turn](inventory.md#echo_agent_chat_turn) | `turn_id` | NO ACTION |
| [content_hash_window](inventory.md#echo_agent_content_hash_window) | `content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | CASCADE |
| [conversation_handoff](inventory.md#echo_agent_conversation_handoff) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [conversation_visibility](inventory.md#echo_agent_conversation_visibility) | `transfer_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [conversation_visibility](inventory.md#echo_agent_conversation_visibility) | `conversation_id` | [conversation](inventory.md#echo_agent_conversation) | `conversation_id` | CASCADE |
| [delivery](inventory.md#echo_agent_delivery) | `envelope_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [delivery_attempt](inventory.md#echo_agent_delivery_attempt) | `scope_id,delivery_id` | [delivery](inventory.md#echo_agent_delivery) | `scope_id,delivery_id` | CASCADE |
| [delivery_attempt](inventory.md#echo_agent_delivery_attempt) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [evidence_candidate](inventory.md#echo_agent_evidence_candidate) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [internal_turn_message](inventory.md#echo_agent_internal_turn_message) | `message_id,conversation_id` | [message](inventory.md#echo_agent_message) | `id,conversation_id` | CASCADE |
| [internal_turn_message](inventory.md#echo_agent_internal_turn_message) | `conversation_id,epoch,delivery_id` | [internal_turn_receipt](inventory.md#echo_agent_internal_turn_receipt) | `conversation_id,epoch,delivery_id` | CASCADE |
| [internal_turn_receipt](inventory.md#echo_agent_internal_turn_receipt) | `conversation_id` | [conversation_visibility](inventory.md#echo_agent_conversation_visibility) | `conversation_id` | CASCADE |
| [memory_kv](inventory.md#echo_agent_memory_kv) | `scope_id,key` | [memory_kv_head](inventory.md#echo_agent_memory_kv_head) | `scope_id,key` | NO ACTION |
| [memory_kv](inventory.md#echo_agent_memory_kv) | `value_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [message](inventory.md#echo_agent_message) | `conversation_id,epoch` | [conversation](inventory.md#echo_agent_conversation) | `conversation_id,epoch` | CASCADE |
| [message](inventory.md#echo_agent_message) | `content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [message](inventory.md#echo_agent_message) | `text_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [mutation_operation](inventory.md#echo_agent_mutation_operation) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [review_operation](inventory.md#echo_agent_review_operation) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [runtime_checkpoint_message](inventory.md#echo_agent_runtime_checkpoint_message) | `conversation_id,epoch,message_key` | [message](inventory.md#echo_agent_message) | `conversation_id,epoch,message_key` | NO ACTION |
| [runtime_checkpoint_message](inventory.md#echo_agent_runtime_checkpoint_message) | `runtime_state_id,conversation_id,epoch` | [runtime_checkpoint](inventory.md#echo_agent_runtime_checkpoint) | `runtime_state_id,conversation_id,epoch` | CASCADE |
| [schedule](inventory.md#echo_agent_schedule) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [schedule_occurrence](inventory.md#echo_agent_schedule_occurrence) | `scope_id,delivery_id` | [delivery](inventory.md#echo_agent_delivery) | `scope_id,delivery_id` | NO ACTION |
| [schedule_occurrence](inventory.md#echo_agent_schedule_occurrence) | `scope_id,schedule_id` | [schedule](inventory.md#echo_agent_schedule) | `scope_id,schedule_id` | NO ACTION |
| [schedule_occurrence](inventory.md#echo_agent_schedule_occurrence) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [task_operation_receipt](inventory.md#echo_agent_task_operation_receipt) | `result_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [task_operation_receipt](inventory.md#echo_agent_task_operation_receipt) | `run_id` | [task_run](inventory.md#echo_agent_task_run) | `run_id` | CASCADE |
| [task_record](inventory.md#echo_agent_task_record) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [task_record](inventory.md#echo_agent_task_record) | `run_id` | [task_run](inventory.md#echo_agent_task_run) | `run_id` | CASCADE |
| [task_run](inventory.md#echo_agent_task_run) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [task_run](inventory.md#echo_agent_task_run) | `goal_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [tool_execution](inventory.md#echo_agent_tool_execution) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [tool_output_chunk](inventory.md#echo_agent_tool_output_chunk) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [tool_output_chunk](inventory.md#echo_agent_tool_output_chunk) | `detail_ref` | [tool_execution](inventory.md#echo_agent_tool_execution) | `detail_ref` | CASCADE |
| [trace_event](inventory.md#echo_agent_trace_event) | `scope_id,trace_run_id` | [trace_run](inventory.md#echo_agent_trace_run) | `scope_id,trace_run_id` | CASCADE |
| [trace_event](inventory.md#echo_agent_trace_event) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [trace_event](inventory.md#echo_agent_trace_event) | `descriptor_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [trace_run](inventory.md#echo_agent_trace_run) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [trace_run](inventory.md#echo_agent_trace_run) | `summary_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |
| [work_todo](inventory.md#echo_agent_work_todo) | `payload_content_id` | [content_blob](inventory.md#echo_agent_content_blob) | `content_id` | NO ACTION |

## 目标逻辑关系

实线表示归属或业务关联，虚线表示跨库稳定引用或派生读取。实体图包含计划中的逻辑类型，不能据此推断现有 FK。每个工作区都有自己的数据库和持久代次。全局任务定义记录目标工作区，执行时通过原坐标解析对应库。

```mermaid
flowchart TB
  subgraph Global["全局库与应用设置"]
    S["定时任务"] -->|"0 或 1 个生效目标"| B["通知绑定（候选）"]
    S -->|"按版本和时隙"| O["触发快照"]
    B -->|"接纳时冻结"| O
    A["渠道账号与凭据"] -.->|"仅验证授权代次"| B
    O --> SD["内部调度投递及尝试"]
  end
  subgraph Workspace["执行工作区库（也可为全局工作区）"]
    C["会话及 epoch"] --> MSG["有序消息与模型调用块"]
    C --> T["普通 Todo"]
    C --> CP["模型窗口"]
    CP -->|"引用同代消息或自有内容"| MSG
    C --> IN["接纳输入含模式快照"]
    IN --> RUN["Run 当前状态"]
    RUN --> DO["已验证的直出结果"]
    RUN --> CALL["一次 Agent 调用"]
    SS["稳定子会话"] -->|"可跨多个父 Run 顺序复用"| CALL
    CALL --> CR["子调用结果"]
    RUN --> TOOL["一次工具执行"]
    TOOL --> CH["输出块"]
    RUN --> N["本次通知资格"]
    N --> D["IM 投递"]
    D --> ATT["平台尝试"]
    RUN -.-> VIEW["聊天变化与诊断"]
    MEM["记忆当前值"] --> EV["待审候选"]
    EV --> MUT["受审操作及变更记录"]
    MUT --> MEM
    MSG -.-> CB["内容池"]
    CH -.-> CB
    DO -.-> CB
    CR -.-> CB
    MEM -.-> CB
  end
  O -.->|"原库、代次、任务和触发身份"| RUN
  O -.-> N
```

## 必须由服务或读取器保证的关系

| 关系 | 约束和原因 |
|---|---|
| 触发 → Run | 跨物理库，不做跨文件 FK。确定性 occurrence 身份关联，先查原 Run，重复触发不重跑。独立库缺失时拒绝转到全局 |
| 触发 → 调度投递，Run → IM 投递 | 分别是调度器内部处理与平台外发，两种 ID 和作用域独立。内部成功不证明送达 |
| 任务 → 目标 | 新定义只选择一个收件人，历史快照不受改绑和删除影响。平台凭据不复制到绑定表 |
| 消息 → 内容 | 除列外还存在 PackedMessage、工具参数、窗口及结果载荷中的逻辑引用。仅靠 FK 扫描会漏 |
| 记忆 KV → FTS | 现有 rowid 仅在同库当前快照内关联。恢复后校验或重建，不当跨库业务键 |
| 删除操作 → 旧会话 | 删除步骤需要比会话正文存活更久；禁止加级联外键删掉未完成清理的证据 |
| 会话 → 子调用 | 调用归原会话和执行身份，不能因父 Run 删除、表名相似或 GUI 改焦点转移所有权 |
