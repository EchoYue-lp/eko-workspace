-- 格式 11 建库快照，仅作空白内存实验和审查。严禁在用户库上执行。

-- 本文件不含真实身份记录、用户内容或迁移操作。

PRAGMA foreign_keys=ON;

-- echo-agent/echo-state/src/sqlite/schema.rs:185

CREATE TABLE IF NOT EXISTS echo_agent_database_metadata (
    singleton INTEGER PRIMARY KEY CHECK (singleton = 1),
    database_id TEXT NOT NULL UNIQUE,
    database_kind TEXT NOT NULL CHECK (database_kind IN ('workspace', 'user')),
    format_version INTEGER NOT NULL CHECK (format_version > 0),
    product_data_generation TEXT NOT NULL,
    workspace_id TEXT,
    created_at TEXT NOT NULL,
    CHECK ((database_kind = 'workspace' AND workspace_id IS NOT NULL)
        OR (database_kind = 'user' AND workspace_id IS NULL))
);

-- echo-agent/echo-state/src/sqlite/schema.rs:202

CREATE TABLE IF NOT EXISTS echo_agent_memory_kv_head (
    scope_id TEXT NOT NULL,
    key TEXT NOT NULL,
    semantic_revision BLOB NOT NULL CHECK (typeof(semantic_revision) = 'blob' AND length(semantic_revision) = 8),
    present INTEGER NOT NULL CHECK (present IN (0, 1)),
    tip_operation_id TEXT CHECK (tip_operation_id IS NULL OR length(tip_operation_id) > 0),
    PRIMARY KEY (scope_id, key)
);

-- echo-agent/echo-state/src/sqlite/schema.rs:216

CREATE TABLE IF NOT EXISTS echo_agent_content_blob (
    content_id TEXT PRIMARY KEY,
    codec TEXT NOT NULL,
    payload BLOB NOT NULL,
    byte_length INTEGER NOT NULL CHECK (byte_length >= 0),
    sha256 BLOB NOT NULL CHECK (length(sha256) = 32),
    CHECK (byte_length = length(payload))
);
CREATE INDEX IF NOT EXISTS idx_content_dedup ON echo_agent_content_blob(codec, sha256, byte_length);

-- echo-agent/echo-state/src/sqlite/schema.rs:231

CREATE TABLE IF NOT EXISTS echo_agent_content_hash_window (
    content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id) ON DELETE CASCADE,
    window_index INTEGER NOT NULL CHECK (window_index >= 0),
    byte_length INTEGER NOT NULL CHECK (byte_length BETWEEN 1 AND 65536),
    sha256 BLOB NOT NULL CHECK (length(sha256) = 32),
    PRIMARY KEY (content_id, window_index)
);

-- TRANSCRIPT_DDL · echo-agent-cli/echo-agent-app-core/src/state/transcript/mod.rs:32

CREATE TABLE echo_agent_conversation (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    conversation_id TEXT NOT NULL UNIQUE,
    user_id TEXT NOT NULL DEFAULT 'default',
    agent_type TEXT,
    title TEXT,
    summary TEXT,
    compressed_before_id INTEGER,
    created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
    updated_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
    epoch INTEGER NOT NULL CHECK (epoch > 0),
    projection_revision INTEGER NOT NULL DEFAULT 0 CHECK (projection_revision >= 0),
    current_operation TEXT,
    import_locator TEXT,
    last_deleted_epoch INTEGER CHECK (last_deleted_epoch > 0 AND last_deleted_epoch <= epoch),
    head INTEGER NOT NULL DEFAULT -1 CHECK (head >= -1),
    history_generation TEXT NOT NULL DEFAULT (lower(hex(randomblob(16)))),
    deleted INTEGER NOT NULL DEFAULT 0 CHECK (deleted IN (0, 1)),
    UNIQUE (conversation_id, epoch)
);
CREATE INDEX idx_compact_conversation_updated
    ON echo_agent_conversation(updated_at DESC, conversation_id DESC) WHERE deleted = 0;

CREATE TABLE echo_agent_message (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    conversation_id TEXT NOT NULL,
    epoch INTEGER NOT NULL,
    message_key TEXT NOT NULL,
    role TEXT NOT NULL,
    canonical_ordinal INTEGER NOT NULL CHECK (canonical_ordinal >= 0),
    inline_text TEXT CHECK (length(CAST(inline_text AS BLOB)) <= 65536),
    text_content_id TEXT REFERENCES echo_agent_content_blob(content_id),
    inline_payload BLOB CHECK (length(inline_payload) <= 65536),
    content_id TEXT REFERENCES echo_agent_content_blob(content_id),
    created_at TEXT NOT NULL DEFAULT (datetime('now', 'localtime')),
    generation_id TEXT,
    generation_ordinal INTEGER CHECK (generation_ordinal >= 0),
    projection_digest TEXT,
    stored_envelope INTEGER NOT NULL DEFAULT 0 CHECK (stored_envelope IN (0, 1)),
    dialogue_visible INTEGER NOT NULL CHECK (dialogue_visible IN (0, 1)),
    internal_display INTEGER NOT NULL CHECK (internal_display IN (0, 1)),
    body_requires_confirmation INTEGER NOT NULL CHECK (body_requires_confirmation IN (0, 1)),
    final_body_confirmed INTEGER NOT NULL DEFAULT 0 CHECK (final_body_confirmed IN (0, 1)),
    text_sha256 TEXT CHECK (length(text_sha256) = 64),
    candidate_execution_id TEXT,
    candidate_status_sha256 TEXT CHECK (length(candidate_status_sha256) = 64),
    published_turn_id TEXT,
    published_root_turn_id TEXT,
    published_stream_id TEXT,
    published_sequence BLOB CHECK (length(published_sequence) = 8),
    native_settled INTEGER NOT NULL DEFAULT 0 CHECK (native_settled IN (0, 1)),
    settled_request_id TEXT,
    settled_sequence BLOB CHECK (length(settled_sequence) = 8),
    confirmed_turn_id TEXT,
    native_payload_sha256 TEXT CHECK (length(native_payload_sha256) = 64),
    native_message_sha256 TEXT CHECK (length(native_message_sha256) = 64),
    native_raw_count INTEGER CHECK (native_raw_count >= 0),
    native_approved_count INTEGER CHECK (native_approved_count >= 0),
    native_tool_call_count INTEGER CHECK (native_tool_call_count >= 0),
    large_tool_arguments INTEGER NOT NULL DEFAULT 0 CHECK (large_tool_arguments IN (0, 1)),
    native_metadata_count INTEGER CHECK (native_metadata_count >= 0),
    native_history_header TEXT,
    activity_bundle_digest TEXT CHECK (length(activity_bundle_digest) = 64),
    CHECK ((native_payload_sha256 IS NULL) = (native_metadata_count IS NULL)),
    CHECK ((native_payload_sha256 IS NULL) = (native_message_sha256 IS NULL)),
    CHECK ((native_payload_sha256 IS NULL) = (native_history_header IS NULL)),
    CHECK (native_payload_sha256 IS NOT NULL OR
        (native_raw_count IS NULL AND native_approved_count IS NULL AND native_tool_call_count IS NULL)),
    CHECK ((candidate_execution_id IS NULL) = (candidate_status_sha256 IS NULL)),
    CHECK ((published_turn_id IS NULL) = (published_stream_id IS NULL)),
    CHECK ((published_turn_id IS NULL) = (published_root_turn_id IS NULL)),
    CHECK ((published_turn_id IS NULL) = (published_sequence IS NULL)),
    CHECK (native_settled = 0 OR published_turn_id IS NOT NULL),
    CHECK ((settled_sequence IS NOT NULL) = native_settled),
    CHECK ((text_sha256 IS NOT NULL) = (inline_text IS NOT NULL OR text_content_id IS NOT NULL)),
    CHECK ((confirmed_turn_id IS NOT NULL) = final_body_confirmed),
    CHECK (final_body_confirmed = 0 OR
        (role = 'assistant' AND body_requires_confirmation = 1
         AND native_settled = 1 AND confirmed_turn_id = published_turn_id
         AND candidate_execution_id IS NOT NULL AND text_sha256 IS NOT NULL)),
    CHECK ((generation_id IS NULL) = (generation_ordinal IS NULL)),
    CHECK ((generation_id IS NULL) = (projection_digest IS NULL)),
    CHECK (inline_text IS NULL OR text_content_id IS NULL),
    CHECK ((inline_payload IS NULL) <> (content_id IS NULL)),
    UNIQUE (conversation_id, epoch, message_key),
    UNIQUE (conversation_id, epoch, canonical_ordinal),
    UNIQUE (id, conversation_id),
    FOREIGN KEY (conversation_id, epoch)
        REFERENCES echo_agent_conversation(conversation_id, epoch) ON DELETE CASCADE
);
CREATE UNIQUE INDEX idx_compact_transcript_generation
    ON echo_agent_message(conversation_id, epoch, generation_id, generation_ordinal)
    WHERE generation_id IS NOT NULL;
CREATE INDEX idx_compact_dialogue
    ON echo_agent_message(conversation_id, epoch, canonical_ordinal DESC)
    WHERE dialogue_visible = 1;
CREATE INDEX idx_compact_candidate
    ON echo_agent_message(conversation_id, epoch, candidate_execution_id)
    WHERE candidate_execution_id IS NOT NULL;
CREATE INDEX idx_compact_published_turn
    ON echo_agent_message(conversation_id, epoch, published_turn_id)
    WHERE published_turn_id IS NOT NULL;
CREATE INDEX idx_compact_activity_bundle
    ON echo_agent_message(conversation_id, epoch, activity_bundle_digest, canonical_ordinal)
    WHERE activity_bundle_digest IS NOT NULL;

-- COMPACT_IM_OUTPUT_DDL · echo-agent-cli/echo-agent-app-core/src/state/transcript/mod.rs:140

CREATE TABLE echo_agent_im_output (
    workspace_id TEXT NOT NULL,
    conversation_id TEXT NOT NULL,
    epoch INTEGER NOT NULL CHECK (epoch > 0),
    root_turn_id TEXT NOT NULL,
    generation TEXT NOT NULL,
    body_key TEXT NOT NULL,
    qualification BLOB CHECK (length(qualification) = 8),
    sealed_position BLOB CHECK (length(sealed_position) = 8),
    seal_order BLOB CHECK (length(seal_order) = 8),
    confirmed INTEGER NOT NULL CHECK (confirmed IN (0, 1)),
    pending TEXT,
    body TEXT CHECK (length(CAST(body AS BLOB)) <= 524288),
    PRIMARY KEY (workspace_id, conversation_id, epoch, root_turn_id, generation, body_key),
    CHECK ((sealed_position IS NULL AND seal_order IS NULL AND pending IS NOT NULL AND body IS NULL AND confirmed = 0)
        OR (sealed_position IS NOT NULL AND seal_order IS NOT NULL AND pending IS NULL AND body IS NOT NULL))
);
CREATE UNIQUE INDEX idx_compact_im_output_ready
    ON echo_agent_im_output(workspace_id, conversation_id, epoch, root_turn_id,
        generation, sealed_position, seal_order) WHERE sealed_position IS NOT NULL;
CREATE INDEX idx_compact_im_output_pending
    ON echo_agent_im_output(workspace_id, conversation_id, epoch, root_turn_id,
        generation, qualification, body_key) WHERE sealed_position IS NULL;
CREATE TRIGGER echo_agent_im_output_retire AFTER UPDATE OF epoch, deleted ON echo_agent_conversation
WHEN NEW.epoch <> OLD.epoch OR NEW.deleted <> OLD.deleted
BEGIN
    DELETE FROM echo_agent_im_output WHERE conversation_id = OLD.conversation_id AND epoch = OLD.epoch;
END;
CREATE TRIGGER echo_agent_im_output_remove AFTER DELETE ON echo_agent_conversation
BEGIN
    DELETE FROM echo_agent_im_output WHERE conversation_id = OLD.conversation_id;
END;

-- CHECKPOINT_DDL · echo-agent-cli/echo-agent-app-core/src/state/runtime/mod.rs:21

CREATE TABLE echo_agent_runtime_scope (
    conversation_id TEXT PRIMARY KEY,
    state BLOB NOT NULL
);

CREATE TABLE echo_agent_runtime_checkpoint (
    runtime_state_id TEXT PRIMARY KEY,
    conversation_id TEXT NOT NULL,
    epoch INTEGER NOT NULL CHECK (epoch >= 0),
    revision INTEGER NOT NULL CHECK (revision > 0),
    operation_id TEXT NOT NULL,
    append_digest BLOB CHECK (length(append_digest) = 32),
    envelope BLOB,
    message_count INTEGER NOT NULL CHECK (message_count >= 0),
    retired_by TEXT,
    unmanaged_digest TEXT,
    CHECK (envelope IS NOT NULL OR message_count = 0),
    CHECK (retired_by IS NULL OR (envelope IS NULL AND unmanaged_digest IS NULL)),
    UNIQUE (runtime_state_id, conversation_id, epoch)
);
CREATE INDEX idx_echo_runtime_checkpoint_conversation
    ON echo_agent_runtime_checkpoint(conversation_id, epoch);

CREATE TABLE echo_agent_runtime_checkpoint_message (
    runtime_state_id TEXT NOT NULL,
    conversation_id TEXT NOT NULL,
    epoch INTEGER NOT NULL,
    position INTEGER NOT NULL CHECK (position >= 0),
    message_key TEXT,
    digest BLOB NOT NULL CHECK (length(digest) = 32),
    inline_message BLOB,
    CHECK ((message_key IS NULL) <> (inline_message IS NULL)),
    PRIMARY KEY (runtime_state_id, position),
    FOREIGN KEY (runtime_state_id, conversation_id, epoch)
        REFERENCES echo_agent_runtime_checkpoint(runtime_state_id, conversation_id, epoch)
        ON DELETE CASCADE,
    FOREIGN KEY (conversation_id, epoch, message_key)
        REFERENCES echo_agent_message(conversation_id, epoch, message_key)
);
CREATE INDEX idx_echo_checkpoint_message_target
    ON echo_agent_runtime_checkpoint_message(conversation_id, epoch, message_key)
    WHERE message_key IS NOT NULL;

-- WORKSPACE_PROJECTION_DDL · echo-agent-cli/echo-agent-app-core/src/state/sqlite.rs:127

CREATE TABLE IF NOT EXISTS echo_agent_conversation_visibility (
    conversation_id TEXT PRIMARY KEY REFERENCES echo_agent_conversation(conversation_id) ON DELETE CASCADE,
    archived INTEGER NOT NULL CHECK (archived IN (0, 1)),
    epoch BLOB CHECK (epoch IS NULL OR (typeof(epoch) = 'blob' AND length(epoch) = 8)),
    transfer_content_id TEXT REFERENCES echo_agent_content_blob(content_id)
);
CREATE INDEX IF NOT EXISTS idx_visibility_archived ON echo_agent_conversation_visibility(archived, conversation_id);

CREATE TABLE IF NOT EXISTS echo_agent_internal_turn_receipt (
    conversation_id TEXT NOT NULL REFERENCES echo_agent_conversation_visibility(conversation_id) ON DELETE CASCADE,
    epoch BLOB NOT NULL CHECK (typeof(epoch) = 'blob' AND length(epoch) = 8),
    delivery_id TEXT NOT NULL,
    start_index BLOB CHECK (start_index IS NULL OR (typeof(start_index) = 'blob' AND length(start_index) = 8)),
    instruction_digest TEXT,
    settled INTEGER NOT NULL CHECK (settled IN (0, 1)),
    PRIMARY KEY (conversation_id, epoch, delivery_id),
    CHECK (settled = 1 OR (start_index IS NOT NULL AND instruction_digest IS NOT NULL))
);
CREATE INDEX IF NOT EXISTS idx_internal_turn_pending ON echo_agent_internal_turn_receipt(conversation_id, epoch, settled, delivery_id);

CREATE TABLE IF NOT EXISTS echo_agent_internal_turn_message (
    conversation_id TEXT NOT NULL,
    epoch BLOB NOT NULL CHECK (typeof(epoch) = 'blob' AND length(epoch) = 8),
    delivery_id TEXT NOT NULL,
    message_id INTEGER NOT NULL CHECK (message_id > 0),
    PRIMARY KEY (conversation_id, epoch, delivery_id, message_id),
    FOREIGN KEY (conversation_id, epoch, delivery_id)
        REFERENCES echo_agent_internal_turn_receipt(conversation_id, epoch, delivery_id) ON DELETE CASCADE,
    FOREIGN KEY (message_id, conversation_id)
        REFERENCES echo_agent_message(id, conversation_id) ON DELETE CASCADE
);
CREATE INDEX IF NOT EXISTS idx_internal_turn_page ON echo_agent_internal_turn_message(conversation_id, epoch, message_id);

CREATE TABLE IF NOT EXISTS echo_agent_conversation_handoff (
    operation_id TEXT PRIMARY KEY,
    source_workspace_id TEXT NOT NULL,
    destination_workspace_id TEXT NOT NULL,
    conversation_id TEXT NOT NULL,
    source_database_id TEXT NOT NULL,
    destination_database_id TEXT NOT NULL,
    source_epoch BLOB NOT NULL CHECK (typeof(source_epoch) = 'blob' AND length(source_epoch) = 8),
    phase TEXT NOT NULL CHECK (phase IN ('prepared', 'target_imported', 'source_retired')),
    completed INTEGER NOT NULL CHECK (completed IN (0, 1)),
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    CHECK (completed = 0 OR phase = 'source_retired')
);
CREATE INDEX IF NOT EXISTS idx_handoff_pending ON echo_agent_conversation_handoff(completed, operation_id);
CREATE INDEX IF NOT EXISTS idx_handoff_source ON echo_agent_conversation_handoff(source_workspace_id, conversation_id, completed);
CREATE INDEX IF NOT EXISTS idx_handoff_destination ON echo_agent_conversation_handoff(destination_workspace_id, conversation_id, completed);

-- TASK_RUNTIME_DDL · echo-agent-cli/echo-agent-app-core/src/tasks/task_runtime/business_tables/mod.rs:32

CREATE TABLE IF NOT EXISTS echo_agent_task_run (
    run_id TEXT PRIMARY KEY,
    workspace_id TEXT NOT NULL,
    conversation_id TEXT NOT NULL,
    status TEXT NOT NULL,
    visible_in_task_ui INTEGER NOT NULL CHECK (visible_in_task_ui IN (0, 1)),
    revision BLOB NOT NULL CHECK (typeof(revision) = 'blob' AND length(revision) = 8),
    goal_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    goal_revision BLOB NOT NULL CHECK (typeof(goal_revision) = 'blob' AND length(goal_revision) = 8),
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_task_run_list ON echo_agent_task_run(visible_in_task_ui, created_at DESC, run_id DESC);
CREATE INDEX IF NOT EXISTS idx_task_run_status ON echo_agent_task_run(visible_in_task_ui, status, created_at DESC, run_id DESC);
CREATE INDEX IF NOT EXISTS idx_task_run_conversation ON echo_agent_task_run(conversation_id, created_at DESC, run_id DESC);

CREATE TABLE IF NOT EXISTS echo_agent_task_record (
    run_id TEXT NOT NULL REFERENCES echo_agent_task_run(run_id) ON DELETE CASCADE,
    record_kind TEXT NOT NULL,
    record_id TEXT NOT NULL,
    status TEXT,
    position BLOB NOT NULL CHECK (typeof(position) = 'blob' AND length(position) = 8),
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    PRIMARY KEY (run_id, record_kind, record_id)
);
CREATE INDEX IF NOT EXISTS idx_task_record_page ON echo_agent_task_record(run_id, record_kind, position, record_id);
CREATE INDEX IF NOT EXISTS idx_task_record_identity ON echo_agent_task_record(record_kind, record_id, run_id);
CREATE INDEX IF NOT EXISTS idx_task_record_pending ON echo_agent_task_record(record_kind, status, run_id, record_id);

CREATE TABLE IF NOT EXISTS echo_agent_work_todo (
    conversation_id TEXT NOT NULL,
    todo_id TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('pending','in_progress','completed')),
    revision BLOB NOT NULL CHECK (typeof(revision) = 'blob' AND length(revision) = 8),
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    updated_at TEXT NOT NULL,
    PRIMARY KEY (conversation_id, todo_id)
);
CREATE TABLE IF NOT EXISTS echo_agent_task_operation_receipt (
    run_id TEXT NOT NULL REFERENCES echo_agent_task_run(run_id) ON DELETE CASCADE,
    operation_id TEXT NOT NULL,
    request_digest BLOB NOT NULL CHECK (length(request_digest) = 32),
    resulting_revision BLOB NOT NULL CHECK (typeof(resulting_revision) = 'blob' AND length(resulting_revision) = 8),
    result_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    PRIMARY KEY (run_id, operation_id)
);

-- CONVERSATION_DELETE_OPERATION_DDL · echo-agent-cli/echo-agent-app-core/src/conversation_deletion.rs:33

CREATE TABLE IF NOT EXISTS echo_agent_conversation_delete_operation (
    scope_id TEXT NOT NULL,
    conversation_id TEXT NOT NULL,
    record_key TEXT NOT NULL,
    schema_version INTEGER NOT NULL,
    created_at BLOB NOT NULL CHECK (typeof(created_at) = 'blob' AND length(created_at) = 8),
    completed_steps_json TEXT NOT NULL,
    managed_delete_json TEXT,
    PRIMARY KEY (scope_id, conversation_id),
    UNIQUE (scope_id, record_key)
);

-- AGENT_ROUTER_DDL · echo-agent-cli/echo-agent-app-core/src/agent_router/routing_state.rs:9

CREATE TABLE IF NOT EXISTS echo_agent_agent_inbox_target (
    scope_id TEXT NOT NULL,
    workspace_id TEXT NOT NULL,
    conversation_id TEXT NOT NULL,
    target_key TEXT NOT NULL,
    PRIMARY KEY (scope_id, workspace_id, conversation_id),
    UNIQUE (scope_id, target_key)
);
CREATE TABLE IF NOT EXISTS echo_agent_agent_group (
    scope_id TEXT NOT NULL,
    group_id TEXT NOT NULL,
    name TEXT NOT NULL,
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    PRIMARY KEY (scope_id, group_id)
);
CREATE INDEX IF NOT EXISTS idx_agent_group_name ON echo_agent_agent_group(scope_id, name, group_id);

-- CHAT_EVENT_DDL · echo-agent-cli/echo-agent-app-core/src/chat_event_log/chat_event_store.rs:32

CREATE TABLE IF NOT EXISTS echo_agent_chat_turn (
    turn_id TEXT PRIMARY KEY,
    workspace_id TEXT NOT NULL,
    conversation_id TEXT NOT NULL,
    conversation_epoch BLOB NOT NULL CHECK (typeof(conversation_epoch) = 'blob' AND length(conversation_epoch) = 8),
    root_turn_id TEXT NOT NULL,
    status TEXT NOT NULL,
    revision BLOB NOT NULL CHECK (typeof(revision) = 'blob' AND length(revision) = 8),
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_chat_turn_conversation ON echo_agent_chat_turn(workspace_id, conversation_id, created_at, turn_id);

CREATE TABLE IF NOT EXISTS echo_agent_chat_control (
    workspace_id TEXT NOT NULL,
    conversation_id TEXT NOT NULL,
    control_id TEXT NOT NULL,
    turn_id TEXT REFERENCES echo_agent_chat_turn(turn_id),
    control_kind TEXT NOT NULL,
    status TEXT NOT NULL,
    revision BLOB NOT NULL CHECK (typeof(revision) = 'blob' AND length(revision) = 8),
    position BLOB CHECK (position IS NULL OR (typeof(position) = 'blob' AND length(position) = 8)),
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    activity_body_content_id TEXT REFERENCES echo_agent_content_blob(content_id),
    PRIMARY KEY (workspace_id, conversation_id, control_id)
);
CREATE INDEX IF NOT EXISTS idx_chat_control_pending ON echo_agent_chat_control(workspace_id, conversation_id, control_kind, status, position, control_id);
CREATE INDEX IF NOT EXISTS idx_chat_control_active_scope ON echo_agent_chat_control(control_kind, status, workspace_id, conversation_id, control_id);

CREATE TABLE IF NOT EXISTS echo_agent_chat_publication (
    workspace_id TEXT NOT NULL,
    conversation_id TEXT NOT NULL,
    publication_key TEXT NOT NULL,
    turn_id TEXT REFERENCES echo_agent_chat_turn(turn_id),
    source_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    selection_present INTEGER NOT NULL CHECK (selection_present IN (0, 1)),
    selection_content_id TEXT REFERENCES echo_agent_content_blob(content_id),
    revision BLOB NOT NULL CHECK (typeof(revision) = 'blob' AND length(revision) = 8),
    CHECK (selection_present = 1 OR selection_content_id IS NULL),
    PRIMARY KEY (workspace_id, conversation_id, publication_key)
);

CREATE TABLE IF NOT EXISTS echo_agent_chat_usage (
    turn_id TEXT NOT NULL REFERENCES echo_agent_chat_turn(turn_id),
    usage_id TEXT NOT NULL,
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    PRIMARY KEY (turn_id, usage_id)
);

CREATE TABLE IF NOT EXISTS echo_agent_chat_change (
    workspace_id TEXT NOT NULL,
    conversation_id TEXT NOT NULL,
    change_id TEXT NOT NULL,
    position BLOB NOT NULL CHECK (typeof(position) = 'blob' AND length(position) = 8),
    change_kind TEXT NOT NULL,
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    created_at TEXT NOT NULL,
    PRIMARY KEY (workspace_id, conversation_id, change_id),
    UNIQUE (workspace_id, conversation_id, position)
);

-- DELIVERY_DDL · echo-agent/echo-state/src/delivery.rs:2089

CREATE TABLE IF NOT EXISTS echo_agent_delivery (
    scope_id TEXT NOT NULL,
    delivery_id TEXT NOT NULL,
    target_key TEXT NOT NULL,
    status TEXT NOT NULL,
    revision BLOB NOT NULL CHECK (typeof(revision) = 'blob' AND length(revision) = 8),
    current_attempt_id TEXT,
    next_attempt_at TEXT,
    envelope_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    updated_at TEXT NOT NULL,
    PRIMARY KEY (scope_id, delivery_id)
);
CREATE INDEX IF NOT EXISTS idx_delivery_pending ON echo_agent_delivery(scope_id, status, next_attempt_at, delivery_id);
CREATE INDEX IF NOT EXISTS idx_delivery_target ON echo_agent_delivery(scope_id, target_key, status, delivery_id);

CREATE TABLE IF NOT EXISTS echo_agent_delivery_attempt (
    scope_id TEXT NOT NULL,
    delivery_id TEXT NOT NULL,
    attempt_id TEXT NOT NULL,
    attempt INTEGER NOT NULL CHECK (attempt > 0),
    status TEXT NOT NULL,
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    PRIMARY KEY (scope_id, delivery_id, attempt_id),
    UNIQUE (scope_id, delivery_id, attempt),
    FOREIGN KEY (scope_id, delivery_id) REFERENCES echo_agent_delivery(scope_id, delivery_id) ON DELETE CASCADE
);

-- SCHEDULE_DDL · echo-agent/echo-orchestration/src/scheduler/schedule_sqlite.rs:73

CREATE TABLE IF NOT EXISTS echo_agent_schedule (
    scope_id TEXT NOT NULL,
    schedule_id TEXT NOT NULL,
    generation TEXT NOT NULL,
    revision BLOB NOT NULL CHECK (typeof(revision) = 'blob' AND length(revision) = 8),
    enabled INTEGER NOT NULL CHECK (enabled IN (0, 1)),
    retired INTEGER NOT NULL DEFAULT 0 CHECK (retired IN (0, 1)),
    next_due_at TEXT,
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    PRIMARY KEY (scope_id, schedule_id)
);
CREATE INDEX IF NOT EXISTS idx_schedule_due ON echo_agent_schedule(scope_id, enabled, next_due_at, schedule_id);
CREATE INDEX IF NOT EXISTS idx_schedule_current ON echo_agent_schedule(scope_id, retired, schedule_id);

CREATE TABLE IF NOT EXISTS echo_agent_schedule_occurrence (
    scope_id TEXT NOT NULL,
    occurrence_id TEXT NOT NULL,
    schedule_id TEXT NOT NULL,
    schedule_generation TEXT NOT NULL,
    scheduled_at TEXT NOT NULL,
    status TEXT NOT NULL,
    delivery_id TEXT,
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    PRIMARY KEY (scope_id, occurrence_id),
    UNIQUE (scope_id, schedule_id, schedule_generation, scheduled_at),
    FOREIGN KEY (scope_id, schedule_id) REFERENCES echo_agent_schedule(scope_id, schedule_id),
    FOREIGN KEY (scope_id, delivery_id) REFERENCES echo_agent_delivery(scope_id, delivery_id)
);
CREATE INDEX IF NOT EXISTS idx_occurrence_pending ON echo_agent_schedule_occurrence(scope_id, status, scheduled_at, occurrence_id);

-- MUTATION_OPERATION_DDL · echo-agent/src/evolution/sqlite_audit.rs:69

CREATE TABLE IF NOT EXISTS echo_agent_mutation_operation (
    scope_id TEXT NOT NULL,
    operation_id TEXT NOT NULL,
    mutation_kind TEXT NOT NULL,
    target_key TEXT NOT NULL,
    phase TEXT NOT NULL,
    request_digest BLOB NOT NULL CHECK (length(request_digest) = 32),
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    updated_at TEXT NOT NULL,
    PRIMARY KEY (scope_id, operation_id)
);
CREATE INDEX IF NOT EXISTS idx_mutation_pending ON echo_agent_mutation_operation(scope_id, phase, updated_at, operation_id);
CREATE INDEX IF NOT EXISTS idx_mutation_kind_target ON echo_agent_mutation_operation(scope_id, mutation_kind, target_key);

-- CHANGE_ENTRY_DDL · echo-agent/src/evolution/sqlite_audit.rs:87

CREATE TABLE IF NOT EXISTS echo_agent_change_entry (
    scope_id TEXT NOT NULL,
    change_id TEXT NOT NULL,
    operation_id TEXT,
    target_key TEXT NOT NULL,
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    created_at TEXT NOT NULL,
    PRIMARY KEY (scope_id, change_id),
    FOREIGN KEY (scope_id, operation_id) REFERENCES echo_agent_mutation_operation(scope_id, operation_id)
);
CREATE INDEX IF NOT EXISTS idx_change_target ON echo_agent_change_entry(scope_id, target_key, created_at, change_id);

-- EVIDENCE_CANDIDATE_DDL · echo-agent-cli/echo-agent-app-core/src/evolution/sqlite_ops.rs:54

CREATE TABLE IF NOT EXISTS echo_agent_evidence_candidate (
    scope_id TEXT NOT NULL,
    candidate_id TEXT NOT NULL,
    status TEXT NOT NULL,
    revision BLOB NOT NULL CHECK (typeof(revision) = 'blob' AND length(revision) = 8),
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    updated_at TEXT NOT NULL,
    PRIMARY KEY (scope_id, candidate_id)
);
CREATE INDEX IF NOT EXISTS idx_evidence_inbox ON echo_agent_evidence_candidate(scope_id, status, updated_at, candidate_id);

-- REVIEW_OPERATION_DDL · echo-agent-cli/echo-agent-app-core/src/evolution/sqlite_ops.rs:69

CREATE TABLE IF NOT EXISTS echo_agent_review_operation (
    scope_id TEXT NOT NULL,
    review_id TEXT NOT NULL,
    status TEXT NOT NULL,
    revision BLOB NOT NULL CHECK (typeof(revision) = 'blob' AND length(revision) = 8),
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    updated_at TEXT NOT NULL,
    PRIMARY KEY (scope_id, review_id)
);
CREATE INDEX IF NOT EXISTS idx_review_pending ON echo_agent_review_operation(scope_id, status, updated_at, review_id);

-- MEMORY_KV_DDL · echo-agent/echo-state/src/memory/sqlite_store.rs:1770

CREATE TABLE IF NOT EXISTS echo_agent_memory_kv (
    scope_id TEXT NOT NULL,
    key TEXT NOT NULL,
    revision BLOB NOT NULL CHECK (typeof(revision) = 'blob' AND length(revision) = 8),
    value_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    updated_at TEXT NOT NULL,
    PRIMARY KEY (scope_id, key),
    FOREIGN KEY (scope_id, key) REFERENCES echo_agent_memory_kv_head(scope_id, key)
);

-- MEMORY_KV_FTS_DDL · echo-agent/echo-state/src/memory/sqlite_store.rs:1788

CREATE VIRTUAL TABLE IF NOT EXISTS echo_agent_memory_kv_fts USING fts5(
    scope_id UNINDEXED,
    namespace UNINDEXED,
    storage_key UNINDEXED,
    value_content_id UNINDEXED,
    content,
    tokenize='unicode61'
);

-- TOOL_EXECUTION_DDL · echo-agent-cli/echo-agent-app-core/src/tool_execution.rs:90

CREATE TABLE IF NOT EXISTS echo_agent_tool_execution (
    detail_ref TEXT PRIMARY KEY,
    execution_id TEXT NOT NULL,
    conversation_id TEXT,
    run_id TEXT,
    status TEXT NOT NULL,
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    updated_at TEXT NOT NULL
);
CREATE UNIQUE INDEX IF NOT EXISTS idx_tool_execution_identity ON echo_agent_tool_execution(execution_id);
CREATE INDEX IF NOT EXISTS idx_tool_execution_running ON echo_agent_tool_execution(status, detail_ref);
CREATE INDEX IF NOT EXISTS idx_tool_execution_conversation ON echo_agent_tool_execution(conversation_id, updated_at, detail_ref);

CREATE TABLE IF NOT EXISTS echo_agent_tool_output_chunk (
    detail_ref TEXT NOT NULL REFERENCES echo_agent_tool_execution(detail_ref) ON DELETE CASCADE,
    stream_kind TEXT NOT NULL DEFAULT 'stream' CHECK (stream_kind IN ('stream','output','error','data','invocation','envelope')),
    text_bytes INTEGER NOT NULL CHECK (text_bytes >= 0 AND text_bytes <= 16384),
    position BLOB NOT NULL CHECK (typeof(position) = 'blob' AND length(position) = 8),
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    PRIMARY KEY (detail_ref, stream_kind, position)
);

-- TRACE_RUN_DDL · echo-agent/src/trace/sqlite_store.rs:63

CREATE TABLE IF NOT EXISTS echo_agent_trace_run (
    scope_id TEXT NOT NULL,
    trace_run_id TEXT NOT NULL,
    status TEXT NOT NULL,
    session_id TEXT NOT NULL,
    parent_run_id TEXT,
    summary_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    created_at TEXT NOT NULL,
    event_count BLOB NOT NULL CHECK (typeof(event_count)='blob' AND length(event_count)=8),
    history_epoch TEXT NOT NULL,
    PRIMARY KEY (scope_id, trace_run_id)
);
CREATE INDEX IF NOT EXISTS idx_trace_run_page ON echo_agent_trace_run(scope_id, created_at, trace_run_id);
CREATE INDEX IF NOT EXISTS idx_trace_run_session ON echo_agent_trace_run(scope_id, session_id, created_at, trace_run_id);
CREATE INDEX IF NOT EXISTS idx_trace_run_parent ON echo_agent_trace_run(scope_id, parent_run_id, created_at, trace_run_id);

CREATE TABLE IF NOT EXISTS echo_agent_trace_event (
    scope_id TEXT NOT NULL,
    trace_run_id TEXT NOT NULL,
    event_type TEXT NOT NULL,
    descriptor_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    position BLOB NOT NULL CHECK (typeof(position) = 'blob' AND length(position) = 8),
    payload_content_id TEXT NOT NULL REFERENCES echo_agent_content_blob(content_id),
    PRIMARY KEY (scope_id, trace_run_id, position),
    FOREIGN KEY (scope_id, trace_run_id) REFERENCES echo_agent_trace_run(scope_id, trace_run_id) ON DELETE CASCADE
);
