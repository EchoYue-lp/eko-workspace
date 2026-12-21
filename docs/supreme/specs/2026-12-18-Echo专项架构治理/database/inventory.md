# 格式 11 字段与索引清册

[逐表判定](decisions.md) · [关系图](relations.md) · [只读 DDL 快照](format-11.sql)

从 R01 两仓 DDL 的 4 张共享表和 18 组应用注册常量在内存建库后提取。明细保留当前 SQLite 类型、显式 NOT NULL、主键序位、默认值、外键组和索引。CHECK、局部条件、排序方向及完整触发器以 DDL 为准。列未声明 NOT NULL 时列为“未声明”，仍可能有其他约束。SQLite 自动索引名仅供核对。

普通表 39 张，字段 303 个。业务 DDL 显式索引 43 个。自动索引 48 个，另有两个触发器。

<a id="echo_agent_agent_group"></a>
## echo_agent_agent_group

来源 `echo-agent-cli/echo-agent-app-core/src/agent_router/routing_state.rs:9`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `group_id` | TEXT | 是 | 2 | — |
| `name` | TEXT | 是 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 索引 `idx_agent_group_name` · `scope_id,name,group_id`
- 唯一索引 `sqlite_autoindex_echo_agent_agent_group_1` · `scope_id,group_id`

<a id="echo_agent_agent_inbox_target"></a>
## echo_agent_agent_inbox_target

来源 `echo-agent-cli/echo-agent-app-core/src/agent_router/routing_state.rs:9`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `workspace_id` | TEXT | 是 | 2 | — |
| `conversation_id` | TEXT | 是 | 3 | — |
| `target_key` | TEXT | 是 | — | — |

- 唯一索引 `sqlite_autoindex_echo_agent_agent_inbox_target_2` · `scope_id,target_key`
- 唯一索引 `sqlite_autoindex_echo_agent_agent_inbox_target_1` · `scope_id,workspace_id,conversation_id`

<a id="echo_agent_change_entry"></a>
## echo_agent_change_entry

来源 `echo-agent/src/evolution/sqlite_audit.rs:87`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `change_id` | TEXT | 是 | 2 | — |
| `operation_id` | TEXT | 未声明 | — | — |
| `target_key` | TEXT | 是 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |
| `created_at` | TEXT | 是 | — | — |

- 外键 `(scope_id,operation_id)` → [echo_agent_mutation_operation](#echo_agent_mutation_operation) `(scope_id,operation_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 索引 `idx_change_target` · `scope_id,target_key,created_at,change_id`
- 唯一索引 `sqlite_autoindex_echo_agent_change_entry_1` · `scope_id,change_id`

<a id="echo_agent_chat_change"></a>
## echo_agent_chat_change

来源 `echo-agent-cli/echo-agent-app-core/src/chat_event_log/chat_event_store.rs:32`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `workspace_id` | TEXT | 是 | 1 | — |
| `conversation_id` | TEXT | 是 | 2 | — |
| `change_id` | TEXT | 是 | 3 | — |
| `position` | BLOB | 是 | — | — |
| `change_kind` | TEXT | 是 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |
| `created_at` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 唯一索引 `sqlite_autoindex_echo_agent_chat_change_2` · `workspace_id,conversation_id,position`
- 唯一索引 `sqlite_autoindex_echo_agent_chat_change_1` · `workspace_id,conversation_id,change_id`

<a id="echo_agent_chat_control"></a>
## echo_agent_chat_control

来源 `echo-agent-cli/echo-agent-app-core/src/chat_event_log/chat_event_store.rs:32`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `workspace_id` | TEXT | 是 | 1 | — |
| `conversation_id` | TEXT | 是 | 2 | — |
| `control_id` | TEXT | 是 | 3 | — |
| `turn_id` | TEXT | 未声明 | — | — |
| `control_kind` | TEXT | 是 | — | — |
| `status` | TEXT | 是 | — | — |
| `revision` | BLOB | 是 | — | — |
| `position` | BLOB | 未声明 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |
| `activity_body_content_id` | TEXT | 未声明 | — | — |

- 外键 `(activity_body_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(turn_id)` → [echo_agent_chat_turn](#echo_agent_chat_turn) `(turn_id)`，更新 NO ACTION，删除 NO ACTION。
- 索引 `idx_chat_control_active_scope` · `control_kind,status,workspace_id,conversation_id,control_id`
- 索引 `idx_chat_control_pending` · `workspace_id,conversation_id,control_kind,status,position,control_id`
- 唯一索引 `sqlite_autoindex_echo_agent_chat_control_1` · `workspace_id,conversation_id,control_id`

<a id="echo_agent_chat_publication"></a>
## echo_agent_chat_publication

来源 `echo-agent-cli/echo-agent-app-core/src/chat_event_log/chat_event_store.rs:32`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `workspace_id` | TEXT | 是 | 1 | — |
| `conversation_id` | TEXT | 是 | 2 | — |
| `publication_key` | TEXT | 是 | 3 | — |
| `turn_id` | TEXT | 未声明 | — | — |
| `source_content_id` | TEXT | 是 | — | — |
| `selection_present` | INTEGER | 是 | — | — |
| `selection_content_id` | TEXT | 未声明 | — | — |
| `revision` | BLOB | 是 | — | — |

- 外键 `(selection_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(source_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(turn_id)` → [echo_agent_chat_turn](#echo_agent_chat_turn) `(turn_id)`，更新 NO ACTION，删除 NO ACTION。
- 唯一索引 `sqlite_autoindex_echo_agent_chat_publication_1` · `workspace_id,conversation_id,publication_key`

<a id="echo_agent_chat_turn"></a>
## echo_agent_chat_turn

来源 `echo-agent-cli/echo-agent-app-core/src/chat_event_log/chat_event_store.rs:32`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `turn_id` | TEXT | 未声明 | 1 | — |
| `workspace_id` | TEXT | 是 | — | — |
| `conversation_id` | TEXT | 是 | — | — |
| `conversation_epoch` | BLOB | 是 | — | — |
| `root_turn_id` | TEXT | 是 | — | — |
| `status` | TEXT | 是 | — | — |
| `revision` | BLOB | 是 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |
| `created_at` | TEXT | 是 | — | — |
| `updated_at` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 索引 `idx_chat_turn_conversation` · `workspace_id,conversation_id,created_at,turn_id`
- 唯一索引 `sqlite_autoindex_echo_agent_chat_turn_1` · `turn_id`

<a id="echo_agent_chat_usage"></a>
## echo_agent_chat_usage

来源 `echo-agent-cli/echo-agent-app-core/src/chat_event_log/chat_event_store.rs:32`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `turn_id` | TEXT | 是 | 1 | — |
| `usage_id` | TEXT | 是 | 2 | — |
| `payload_content_id` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(turn_id)` → [echo_agent_chat_turn](#echo_agent_chat_turn) `(turn_id)`，更新 NO ACTION，删除 NO ACTION。
- 唯一索引 `sqlite_autoindex_echo_agent_chat_usage_1` · `turn_id,usage_id`

<a id="echo_agent_content_blob"></a>
## echo_agent_content_blob

来源 `echo-agent/echo-state/src/sqlite/schema.rs:216`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `content_id` | TEXT | 未声明 | 1 | — |
| `codec` | TEXT | 是 | — | — |
| `payload` | BLOB | 是 | — | — |
| `byte_length` | INTEGER | 是 | — | — |
| `sha256` | BLOB | 是 | — | — |

- 索引 `idx_content_dedup` · `codec,sha256,byte_length`
- 唯一索引 `sqlite_autoindex_echo_agent_content_blob_1` · `content_id`

<a id="echo_agent_content_hash_window"></a>
## echo_agent_content_hash_window

来源 `echo-agent/echo-state/src/sqlite/schema.rs:231`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `content_id` | TEXT | 是 | 1 | — |
| `window_index` | INTEGER | 是 | 2 | — |
| `byte_length` | INTEGER | 是 | — | — |
| `sha256` | BLOB | 是 | — | — |

- 外键 `(content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 CASCADE。
- 唯一索引 `sqlite_autoindex_echo_agent_content_hash_window_1` · `content_id,window_index`

<a id="echo_agent_conversation"></a>
## echo_agent_conversation

来源 `echo-agent-cli/echo-agent-app-core/src/state/transcript/mod.rs:32`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `id` | INTEGER | 未声明 | 1 | — |
| `conversation_id` | TEXT | 是 | — | — |
| `user_id` | TEXT | 是 | — | `'default'` |
| `agent_type` | TEXT | 未声明 | — | — |
| `title` | TEXT | 未声明 | — | — |
| `summary` | TEXT | 未声明 | — | — |
| `compressed_before_id` | INTEGER | 未声明 | — | — |
| `created_at` | TEXT | 是 | — | `datetime('now', 'localtime')` |
| `updated_at` | TEXT | 是 | — | `datetime('now', 'localtime')` |
| `epoch` | INTEGER | 是 | — | — |
| `projection_revision` | INTEGER | 是 | — | `0` |
| `current_operation` | TEXT | 未声明 | — | — |
| `import_locator` | TEXT | 未声明 | — | — |
| `last_deleted_epoch` | INTEGER | 未声明 | — | — |
| `head` | INTEGER | 是 | — | `-1` |
| `history_generation` | TEXT | 是 | — | `lower(hex(randomblob(16)))` |
| `deleted` | INTEGER | 是 | — | `0` |

- 局部索引 `idx_compact_conversation_updated` · `updated_at DESC,conversation_id DESC`
- 唯一索引 `sqlite_autoindex_echo_agent_conversation_2` · `conversation_id,epoch`
- 唯一索引 `sqlite_autoindex_echo_agent_conversation_1` · `conversation_id`
- 触发器 `echo_agent_im_output_retire`
- 触发器 `echo_agent_im_output_remove`

<a id="echo_agent_conversation_delete_operation"></a>
## echo_agent_conversation_delete_operation

来源 `echo-agent-cli/echo-agent-app-core/src/conversation_deletion.rs:33`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `conversation_id` | TEXT | 是 | 2 | — |
| `record_key` | TEXT | 是 | — | — |
| `schema_version` | INTEGER | 是 | — | — |
| `created_at` | BLOB | 是 | — | — |
| `completed_steps_json` | TEXT | 是 | — | — |
| `managed_delete_json` | TEXT | 未声明 | — | — |

- 唯一索引 `sqlite_autoindex_echo_agent_conversation_delete_operation_2` · `scope_id,record_key`
- 唯一索引 `sqlite_autoindex_echo_agent_conversation_delete_operation_1` · `scope_id,conversation_id`

<a id="echo_agent_conversation_handoff"></a>
## echo_agent_conversation_handoff

来源 `echo-agent-cli/echo-agent-app-core/src/state/sqlite.rs:127`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `operation_id` | TEXT | 未声明 | 1 | — |
| `source_workspace_id` | TEXT | 是 | — | — |
| `destination_workspace_id` | TEXT | 是 | — | — |
| `conversation_id` | TEXT | 是 | — | — |
| `source_database_id` | TEXT | 是 | — | — |
| `destination_database_id` | TEXT | 是 | — | — |
| `source_epoch` | BLOB | 是 | — | — |
| `phase` | TEXT | 是 | — | — |
| `completed` | INTEGER | 是 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 索引 `idx_handoff_destination` · `destination_workspace_id,conversation_id,completed`
- 索引 `idx_handoff_source` · `source_workspace_id,conversation_id,completed`
- 索引 `idx_handoff_pending` · `completed,operation_id`
- 唯一索引 `sqlite_autoindex_echo_agent_conversation_handoff_1` · `operation_id`

<a id="echo_agent_conversation_visibility"></a>
## echo_agent_conversation_visibility

来源 `echo-agent-cli/echo-agent-app-core/src/state/sqlite.rs:127`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `conversation_id` | TEXT | 未声明 | 1 | — |
| `archived` | INTEGER | 是 | — | — |
| `epoch` | BLOB | 未声明 | — | — |
| `transfer_content_id` | TEXT | 未声明 | — | — |

- 外键 `(transfer_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(conversation_id)` → [echo_agent_conversation](#echo_agent_conversation) `(conversation_id)`，更新 NO ACTION，删除 CASCADE。
- 索引 `idx_visibility_archived` · `archived,conversation_id`
- 唯一索引 `sqlite_autoindex_echo_agent_conversation_visibility_1` · `conversation_id`

<a id="echo_agent_database_metadata"></a>
## echo_agent_database_metadata

来源 `echo-agent/echo-state/src/sqlite/schema.rs:185`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `singleton` | INTEGER | 未声明 | 1 | — |
| `database_id` | TEXT | 是 | — | — |
| `database_kind` | TEXT | 是 | — | — |
| `format_version` | INTEGER | 是 | — | — |
| `product_data_generation` | TEXT | 是 | — | — |
| `workspace_id` | TEXT | 未声明 | — | — |
| `created_at` | TEXT | 是 | — | — |

- 唯一索引 `sqlite_autoindex_echo_agent_database_metadata_1` · `database_id`

<a id="echo_agent_delivery"></a>
## echo_agent_delivery

来源 `echo-agent/echo-state/src/delivery.rs:2089`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `delivery_id` | TEXT | 是 | 2 | — |
| `target_key` | TEXT | 是 | — | — |
| `status` | TEXT | 是 | — | — |
| `revision` | BLOB | 是 | — | — |
| `current_attempt_id` | TEXT | 未声明 | — | — |
| `next_attempt_at` | TEXT | 未声明 | — | — |
| `envelope_content_id` | TEXT | 是 | — | — |
| `updated_at` | TEXT | 是 | — | — |

- 外键 `(envelope_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 索引 `idx_delivery_target` · `scope_id,target_key,status,delivery_id`
- 索引 `idx_delivery_pending` · `scope_id,status,next_attempt_at,delivery_id`
- 唯一索引 `sqlite_autoindex_echo_agent_delivery_1` · `scope_id,delivery_id`

<a id="echo_agent_delivery_attempt"></a>
## echo_agent_delivery_attempt

来源 `echo-agent/echo-state/src/delivery.rs:2089`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `delivery_id` | TEXT | 是 | 2 | — |
| `attempt_id` | TEXT | 是 | 3 | — |
| `attempt` | INTEGER | 是 | — | — |
| `status` | TEXT | 是 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |

- 外键 `(scope_id,delivery_id)` → [echo_agent_delivery](#echo_agent_delivery) `(scope_id,delivery_id)`，更新 NO ACTION，删除 CASCADE。
- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 唯一索引 `sqlite_autoindex_echo_agent_delivery_attempt_2` · `scope_id,delivery_id,attempt`
- 唯一索引 `sqlite_autoindex_echo_agent_delivery_attempt_1` · `scope_id,delivery_id,attempt_id`

<a id="echo_agent_evidence_candidate"></a>
## echo_agent_evidence_candidate

来源 `echo-agent-cli/echo-agent-app-core/src/evolution/sqlite_ops.rs:54`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `candidate_id` | TEXT | 是 | 2 | — |
| `status` | TEXT | 是 | — | — |
| `revision` | BLOB | 是 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |
| `updated_at` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 索引 `idx_evidence_inbox` · `scope_id,status,updated_at,candidate_id`
- 唯一索引 `sqlite_autoindex_echo_agent_evidence_candidate_1` · `scope_id,candidate_id`

<a id="echo_agent_im_output"></a>
## echo_agent_im_output

来源 `echo-agent-cli/echo-agent-app-core/src/state/transcript/mod.rs:140`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `workspace_id` | TEXT | 是 | 1 | — |
| `conversation_id` | TEXT | 是 | 2 | — |
| `epoch` | INTEGER | 是 | 3 | — |
| `root_turn_id` | TEXT | 是 | 4 | — |
| `generation` | TEXT | 是 | 5 | — |
| `body_key` | TEXT | 是 | 6 | — |
| `qualification` | BLOB | 未声明 | — | — |
| `sealed_position` | BLOB | 未声明 | — | — |
| `seal_order` | BLOB | 未声明 | — | — |
| `confirmed` | INTEGER | 是 | — | — |
| `pending` | TEXT | 未声明 | — | — |
| `body` | TEXT | 未声明 | — | — |

- 局部索引 `idx_compact_im_output_pending` · `workspace_id,conversation_id,epoch,root_turn_id,generation,qualification,body_key`
- 唯一局部索引 `idx_compact_im_output_ready` · `workspace_id,conversation_id,epoch,root_turn_id,generation,sealed_position,seal_order`
- 唯一索引 `sqlite_autoindex_echo_agent_im_output_1` · `workspace_id,conversation_id,epoch,root_turn_id,generation,body_key`

<a id="echo_agent_internal_turn_message"></a>
## echo_agent_internal_turn_message

来源 `echo-agent-cli/echo-agent-app-core/src/state/sqlite.rs:127`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `conversation_id` | TEXT | 是 | 1 | — |
| `epoch` | BLOB | 是 | 2 | — |
| `delivery_id` | TEXT | 是 | 3 | — |
| `message_id` | INTEGER | 是 | 4 | — |

- 外键 `(message_id,conversation_id)` → [echo_agent_message](#echo_agent_message) `(id,conversation_id)`，更新 NO ACTION，删除 CASCADE。
- 外键 `(conversation_id,epoch,delivery_id)` → [echo_agent_internal_turn_receipt](#echo_agent_internal_turn_receipt) `(conversation_id,epoch,delivery_id)`，更新 NO ACTION，删除 CASCADE。
- 索引 `idx_internal_turn_page` · `conversation_id,epoch,message_id`
- 唯一索引 `sqlite_autoindex_echo_agent_internal_turn_message_1` · `conversation_id,epoch,delivery_id,message_id`

<a id="echo_agent_internal_turn_receipt"></a>
## echo_agent_internal_turn_receipt

来源 `echo-agent-cli/echo-agent-app-core/src/state/sqlite.rs:127`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `conversation_id` | TEXT | 是 | 1 | — |
| `epoch` | BLOB | 是 | 2 | — |
| `delivery_id` | TEXT | 是 | 3 | — |
| `start_index` | BLOB | 未声明 | — | — |
| `instruction_digest` | TEXT | 未声明 | — | — |
| `settled` | INTEGER | 是 | — | — |

- 外键 `(conversation_id)` → [echo_agent_conversation_visibility](#echo_agent_conversation_visibility) `(conversation_id)`，更新 NO ACTION，删除 CASCADE。
- 索引 `idx_internal_turn_pending` · `conversation_id,epoch,settled,delivery_id`
- 唯一索引 `sqlite_autoindex_echo_agent_internal_turn_receipt_1` · `conversation_id,epoch,delivery_id`

<a id="echo_agent_memory_kv"></a>
## echo_agent_memory_kv

来源 `echo-agent/echo-state/src/memory/sqlite_store.rs:1770`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `key` | TEXT | 是 | 2 | — |
| `revision` | BLOB | 是 | — | — |
| `value_content_id` | TEXT | 是 | — | — |
| `updated_at` | TEXT | 是 | — | — |

- 外键 `(scope_id,key)` → [echo_agent_memory_kv_head](#echo_agent_memory_kv_head) `(scope_id,key)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(value_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 唯一索引 `sqlite_autoindex_echo_agent_memory_kv_1` · `scope_id,key`

<a id="echo_agent_memory_kv_head"></a>
## echo_agent_memory_kv_head

来源 `echo-agent/echo-state/src/sqlite/schema.rs:202`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `key` | TEXT | 是 | 2 | — |
| `semantic_revision` | BLOB | 是 | — | — |
| `present` | INTEGER | 是 | — | — |
| `tip_operation_id` | TEXT | 未声明 | — | — |

- 唯一索引 `sqlite_autoindex_echo_agent_memory_kv_head_1` · `scope_id,key`

<a id="echo_agent_message"></a>
## echo_agent_message

来源 `echo-agent-cli/echo-agent-app-core/src/state/transcript/mod.rs:32`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `id` | INTEGER | 未声明 | 1 | — |
| `conversation_id` | TEXT | 是 | — | — |
| `epoch` | INTEGER | 是 | — | — |
| `message_key` | TEXT | 是 | — | — |
| `role` | TEXT | 是 | — | — |
| `canonical_ordinal` | INTEGER | 是 | — | — |
| `inline_text` | TEXT | 未声明 | — | — |
| `text_content_id` | TEXT | 未声明 | — | — |
| `inline_payload` | BLOB | 未声明 | — | — |
| `content_id` | TEXT | 未声明 | — | — |
| `created_at` | TEXT | 是 | — | `datetime('now', 'localtime')` |
| `generation_id` | TEXT | 未声明 | — | — |
| `generation_ordinal` | INTEGER | 未声明 | — | — |
| `projection_digest` | TEXT | 未声明 | — | — |
| `stored_envelope` | INTEGER | 是 | — | `0` |
| `dialogue_visible` | INTEGER | 是 | — | — |
| `internal_display` | INTEGER | 是 | — | — |
| `body_requires_confirmation` | INTEGER | 是 | — | — |
| `final_body_confirmed` | INTEGER | 是 | — | `0` |
| `text_sha256` | TEXT | 未声明 | — | — |
| `candidate_execution_id` | TEXT | 未声明 | — | — |
| `candidate_status_sha256` | TEXT | 未声明 | — | — |
| `published_turn_id` | TEXT | 未声明 | — | — |
| `published_root_turn_id` | TEXT | 未声明 | — | — |
| `published_stream_id` | TEXT | 未声明 | — | — |
| `published_sequence` | BLOB | 未声明 | — | — |
| `native_settled` | INTEGER | 是 | — | `0` |
| `settled_request_id` | TEXT | 未声明 | — | — |
| `settled_sequence` | BLOB | 未声明 | — | — |
| `confirmed_turn_id` | TEXT | 未声明 | — | — |
| `native_payload_sha256` | TEXT | 未声明 | — | — |
| `native_message_sha256` | TEXT | 未声明 | — | — |
| `native_raw_count` | INTEGER | 未声明 | — | — |
| `native_approved_count` | INTEGER | 未声明 | — | — |
| `native_tool_call_count` | INTEGER | 未声明 | — | — |
| `large_tool_arguments` | INTEGER | 是 | — | `0` |
| `native_metadata_count` | INTEGER | 未声明 | — | — |
| `native_history_header` | TEXT | 未声明 | — | — |
| `activity_bundle_digest` | TEXT | 未声明 | — | — |

- 外键 `(conversation_id,epoch)` → [echo_agent_conversation](#echo_agent_conversation) `(conversation_id,epoch)`，更新 NO ACTION，删除 CASCADE。
- 外键 `(content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(text_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 局部索引 `idx_compact_activity_bundle` · `conversation_id,epoch,activity_bundle_digest,canonical_ordinal`
- 局部索引 `idx_compact_published_turn` · `conversation_id,epoch,published_turn_id`
- 局部索引 `idx_compact_candidate` · `conversation_id,epoch,candidate_execution_id`
- 局部索引 `idx_compact_dialogue` · `conversation_id,epoch,canonical_ordinal DESC`
- 唯一局部索引 `idx_compact_transcript_generation` · `conversation_id,epoch,generation_id,generation_ordinal`
- 唯一索引 `sqlite_autoindex_echo_agent_message_3` · `id,conversation_id`
- 唯一索引 `sqlite_autoindex_echo_agent_message_2` · `conversation_id,epoch,canonical_ordinal`
- 唯一索引 `sqlite_autoindex_echo_agent_message_1` · `conversation_id,epoch,message_key`

<a id="echo_agent_mutation_operation"></a>
## echo_agent_mutation_operation

来源 `echo-agent/src/evolution/sqlite_audit.rs:69`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `operation_id` | TEXT | 是 | 2 | — |
| `mutation_kind` | TEXT | 是 | — | — |
| `target_key` | TEXT | 是 | — | — |
| `phase` | TEXT | 是 | — | — |
| `request_digest` | BLOB | 是 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |
| `updated_at` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 索引 `idx_mutation_kind_target` · `scope_id,mutation_kind,target_key`
- 索引 `idx_mutation_pending` · `scope_id,phase,updated_at,operation_id`
- 唯一索引 `sqlite_autoindex_echo_agent_mutation_operation_1` · `scope_id,operation_id`

<a id="echo_agent_review_operation"></a>
## echo_agent_review_operation

来源 `echo-agent-cli/echo-agent-app-core/src/evolution/sqlite_ops.rs:69`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `review_id` | TEXT | 是 | 2 | — |
| `status` | TEXT | 是 | — | — |
| `revision` | BLOB | 是 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |
| `updated_at` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 索引 `idx_review_pending` · `scope_id,status,updated_at,review_id`
- 唯一索引 `sqlite_autoindex_echo_agent_review_operation_1` · `scope_id,review_id`

<a id="echo_agent_runtime_checkpoint"></a>
## echo_agent_runtime_checkpoint

来源 `echo-agent-cli/echo-agent-app-core/src/state/runtime/mod.rs:21`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `runtime_state_id` | TEXT | 未声明 | 1 | — |
| `conversation_id` | TEXT | 是 | — | — |
| `epoch` | INTEGER | 是 | — | — |
| `revision` | INTEGER | 是 | — | — |
| `operation_id` | TEXT | 是 | — | — |
| `append_digest` | BLOB | 未声明 | — | — |
| `envelope` | BLOB | 未声明 | — | — |
| `message_count` | INTEGER | 是 | — | — |
| `retired_by` | TEXT | 未声明 | — | — |
| `unmanaged_digest` | TEXT | 未声明 | — | — |

- 索引 `idx_echo_runtime_checkpoint_conversation` · `conversation_id,epoch`
- 唯一索引 `sqlite_autoindex_echo_agent_runtime_checkpoint_2` · `runtime_state_id,conversation_id,epoch`
- 唯一索引 `sqlite_autoindex_echo_agent_runtime_checkpoint_1` · `runtime_state_id`

<a id="echo_agent_runtime_checkpoint_message"></a>
## echo_agent_runtime_checkpoint_message

来源 `echo-agent-cli/echo-agent-app-core/src/state/runtime/mod.rs:21`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `runtime_state_id` | TEXT | 是 | 1 | — |
| `conversation_id` | TEXT | 是 | — | — |
| `epoch` | INTEGER | 是 | — | — |
| `position` | INTEGER | 是 | 2 | — |
| `message_key` | TEXT | 未声明 | — | — |
| `digest` | BLOB | 是 | — | — |
| `inline_message` | BLOB | 未声明 | — | — |

- 外键 `(conversation_id,epoch,message_key)` → [echo_agent_message](#echo_agent_message) `(conversation_id,epoch,message_key)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(runtime_state_id,conversation_id,epoch)` → [echo_agent_runtime_checkpoint](#echo_agent_runtime_checkpoint) `(runtime_state_id,conversation_id,epoch)`，更新 NO ACTION，删除 CASCADE。
- 局部索引 `idx_echo_checkpoint_message_target` · `conversation_id,epoch,message_key`
- 唯一索引 `sqlite_autoindex_echo_agent_runtime_checkpoint_message_1` · `runtime_state_id,position`

<a id="echo_agent_runtime_scope"></a>
## echo_agent_runtime_scope

来源 `echo-agent-cli/echo-agent-app-core/src/state/runtime/mod.rs:21`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `conversation_id` | TEXT | 未声明 | 1 | — |
| `state` | BLOB | 是 | — | — |

- 唯一索引 `sqlite_autoindex_echo_agent_runtime_scope_1` · `conversation_id`

<a id="echo_agent_schedule"></a>
## echo_agent_schedule

来源 `echo-agent/echo-orchestration/src/scheduler/schedule_sqlite.rs:73`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `schedule_id` | TEXT | 是 | 2 | — |
| `generation` | TEXT | 是 | — | — |
| `revision` | BLOB | 是 | — | — |
| `enabled` | INTEGER | 是 | — | — |
| `retired` | INTEGER | 是 | — | `0` |
| `next_due_at` | TEXT | 未声明 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 索引 `idx_schedule_current` · `scope_id,retired,schedule_id`
- 索引 `idx_schedule_due` · `scope_id,enabled,next_due_at,schedule_id`
- 唯一索引 `sqlite_autoindex_echo_agent_schedule_1` · `scope_id,schedule_id`

<a id="echo_agent_schedule_occurrence"></a>
## echo_agent_schedule_occurrence

来源 `echo-agent/echo-orchestration/src/scheduler/schedule_sqlite.rs:73`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `occurrence_id` | TEXT | 是 | 2 | — |
| `schedule_id` | TEXT | 是 | — | — |
| `schedule_generation` | TEXT | 是 | — | — |
| `scheduled_at` | TEXT | 是 | — | — |
| `status` | TEXT | 是 | — | — |
| `delivery_id` | TEXT | 未声明 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |

- 外键 `(scope_id,delivery_id)` → [echo_agent_delivery](#echo_agent_delivery) `(scope_id,delivery_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(scope_id,schedule_id)` → [echo_agent_schedule](#echo_agent_schedule) `(scope_id,schedule_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 索引 `idx_occurrence_pending` · `scope_id,status,scheduled_at,occurrence_id`
- 唯一索引 `sqlite_autoindex_echo_agent_schedule_occurrence_2` · `scope_id,schedule_id,schedule_generation,scheduled_at`
- 唯一索引 `sqlite_autoindex_echo_agent_schedule_occurrence_1` · `scope_id,occurrence_id`

<a id="echo_agent_task_operation_receipt"></a>
## echo_agent_task_operation_receipt

来源 `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/mod.rs:32`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `run_id` | TEXT | 是 | 1 | — |
| `operation_id` | TEXT | 是 | 2 | — |
| `request_digest` | BLOB | 是 | — | — |
| `resulting_revision` | BLOB | 是 | — | — |
| `result_content_id` | TEXT | 是 | — | — |

- 外键 `(result_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(run_id)` → [echo_agent_task_run](#echo_agent_task_run) `(run_id)`，更新 NO ACTION，删除 CASCADE。
- 唯一索引 `sqlite_autoindex_echo_agent_task_operation_receipt_1` · `run_id,operation_id`

<a id="echo_agent_task_record"></a>
## echo_agent_task_record

来源 `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/mod.rs:32`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `run_id` | TEXT | 是 | 1 | — |
| `record_kind` | TEXT | 是 | 2 | — |
| `record_id` | TEXT | 是 | 3 | — |
| `status` | TEXT | 未声明 | — | — |
| `position` | BLOB | 是 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(run_id)` → [echo_agent_task_run](#echo_agent_task_run) `(run_id)`，更新 NO ACTION，删除 CASCADE。
- 索引 `idx_task_record_pending` · `record_kind,status,run_id,record_id`
- 索引 `idx_task_record_identity` · `record_kind,record_id,run_id`
- 索引 `idx_task_record_page` · `run_id,record_kind,position,record_id`
- 唯一索引 `sqlite_autoindex_echo_agent_task_record_1` · `run_id,record_kind,record_id`

<a id="echo_agent_task_run"></a>
## echo_agent_task_run

来源 `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/mod.rs:32`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `run_id` | TEXT | 未声明 | 1 | — |
| `workspace_id` | TEXT | 是 | — | — |
| `conversation_id` | TEXT | 是 | — | — |
| `status` | TEXT | 是 | — | — |
| `visible_in_task_ui` | INTEGER | 是 | — | — |
| `revision` | BLOB | 是 | — | — |
| `goal_content_id` | TEXT | 是 | — | — |
| `goal_revision` | BLOB | 是 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |
| `created_at` | TEXT | 是 | — | — |
| `updated_at` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(goal_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 索引 `idx_task_run_conversation` · `conversation_id,created_at DESC,run_id DESC`
- 索引 `idx_task_run_status` · `visible_in_task_ui,status,created_at DESC,run_id DESC`
- 索引 `idx_task_run_list` · `visible_in_task_ui,created_at DESC,run_id DESC`
- 唯一索引 `sqlite_autoindex_echo_agent_task_run_1` · `run_id`

<a id="echo_agent_tool_execution"></a>
## echo_agent_tool_execution

来源 `echo-agent-cli/echo-agent-app-core/src/tool_execution.rs:90`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `detail_ref` | TEXT | 未声明 | 1 | — |
| `execution_id` | TEXT | 是 | — | — |
| `conversation_id` | TEXT | 未声明 | — | — |
| `run_id` | TEXT | 未声明 | — | — |
| `status` | TEXT | 是 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |
| `updated_at` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 索引 `idx_tool_execution_conversation` · `conversation_id,updated_at,detail_ref`
- 索引 `idx_tool_execution_running` · `status,detail_ref`
- 唯一索引 `idx_tool_execution_identity` · `execution_id`
- 唯一索引 `sqlite_autoindex_echo_agent_tool_execution_1` · `detail_ref`

<a id="echo_agent_tool_output_chunk"></a>
## echo_agent_tool_output_chunk

来源 `echo-agent-cli/echo-agent-app-core/src/tool_execution.rs:90`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `detail_ref` | TEXT | 是 | 1 | — |
| `stream_kind` | TEXT | 是 | 2 | `'stream'` |
| `text_bytes` | INTEGER | 是 | — | — |
| `position` | BLOB | 是 | 3 | — |
| `payload_content_id` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(detail_ref)` → [echo_agent_tool_execution](#echo_agent_tool_execution) `(detail_ref)`，更新 NO ACTION，删除 CASCADE。
- 唯一索引 `sqlite_autoindex_echo_agent_tool_output_chunk_1` · `detail_ref,stream_kind,position`

<a id="echo_agent_trace_event"></a>
## echo_agent_trace_event

来源 `echo-agent/src/trace/sqlite_store.rs:63`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `trace_run_id` | TEXT | 是 | 2 | — |
| `event_type` | TEXT | 是 | — | — |
| `descriptor_content_id` | TEXT | 是 | — | — |
| `position` | BLOB | 是 | 3 | — |
| `payload_content_id` | TEXT | 是 | — | — |

- 外键 `(scope_id,trace_run_id)` → [echo_agent_trace_run](#echo_agent_trace_run) `(scope_id,trace_run_id)`，更新 NO ACTION，删除 CASCADE。
- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(descriptor_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 唯一索引 `sqlite_autoindex_echo_agent_trace_event_1` · `scope_id,trace_run_id,position`

<a id="echo_agent_trace_run"></a>
## echo_agent_trace_run

来源 `echo-agent/src/trace/sqlite_store.rs:63`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | TEXT | 是 | 1 | — |
| `trace_run_id` | TEXT | 是 | 2 | — |
| `status` | TEXT | 是 | — | — |
| `session_id` | TEXT | 是 | — | — |
| `parent_run_id` | TEXT | 未声明 | — | — |
| `summary_content_id` | TEXT | 是 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |
| `created_at` | TEXT | 是 | — | — |
| `event_count` | BLOB | 是 | — | — |
| `history_epoch` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 外键 `(summary_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 索引 `idx_trace_run_parent` · `scope_id,parent_run_id,created_at,trace_run_id`
- 索引 `idx_trace_run_session` · `scope_id,session_id,created_at,trace_run_id`
- 索引 `idx_trace_run_page` · `scope_id,created_at,trace_run_id`
- 唯一索引 `sqlite_autoindex_echo_agent_trace_run_1` · `scope_id,trace_run_id`

<a id="echo_agent_work_todo"></a>
## echo_agent_work_todo

来源 `echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/mod.rs:32`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `conversation_id` | TEXT | 是 | 1 | — |
| `todo_id` | TEXT | 是 | 2 | — |
| `status` | TEXT | 是 | — | — |
| `revision` | BLOB | 是 | — | — |
| `payload_content_id` | TEXT | 是 | — | — |
| `updated_at` | TEXT | 是 | — | — |

- 外键 `(payload_content_id)` → [echo_agent_content_blob](#echo_agent_content_blob) `(content_id)`，更新 NO ACTION，删除 NO ACTION。
- 唯一索引 `sqlite_autoindex_echo_agent_work_todo_1` · `conversation_id,todo_id`

<a id="echo_agent_memory_kv_fts"></a>
## echo_agent_memory_kv_fts

来源 `echo-agent/echo-state/src/memory/sqlite_store.rs:1788`。

| 字段 | 类型 | 非空 | 主键序位 | 默认 |
|---|---|---|---|---|
| `scope_id` | 虚表字段 | 未声明 | — | — |
| `namespace` | 虚表字段 | 未声明 | — | — |
| `storage_key` | 虚表字段 | 未声明 | — | — |
| `value_content_id` | 虚表字段 | 未声明 | — | — |
| `content` | 虚表字段 | 未声明 | — | — |


## FTS5 辅助对象

由 SQLite 维护，禁止手写主记录。

- `echo_agent_memory_kv_fts_config`
- `echo_agent_memory_kv_fts_content`
- `echo_agent_memory_kv_fts_data`
- `echo_agent_memory_kv_fts_docsize`
- `echo_agent_memory_kv_fts_idx`
