#!/usr/bin/env python3
"""从 R04 冻结的 Git 对象重建 Rust 调用清单，不读取工作树或执行构建。"""
from __future__ import annotations

import argparse
import bisect
from collections import Counter, defaultdict
import io
import json
from pathlib import Path
import re
import subprocess
import tarfile


HERE = Path(__file__).resolve().parent
CORE = "echo-agent-app-core/src/"
OWNERS = ("AppState", "TaskRuntimeStore", "ChatEventLog", "ChatEventStore",
          "ScheduleService", "FileTaskStore")
RUNNERS = ("build_occurrence_fire_fn", "build_occurrence_fire_fn_with_weixin",
           "build_occurrence_fire_fn_with_cancel", "build_occurrence_fire_fn_with_source",
           "build_occurrence_fire_fn_with_runtime", "build_occurrence_fire_fn_with_workspace_runtime",
           "new_scheduler_runner_for_runtime", "new_scheduler_runner",
           "new_scheduler_runner_with_schedule_store", "new_scheduler_runner_with_weixin",
           "new_scheduler_runner_with_weixin_and_schedule_store")
TOKENS = ("TaskRuntimeShadow", "SqliteTaskShadow", "ShadowFileStore", "FileReadError",
          "file_store", "file_shadow", "history_projection", "run_authority", "current_records",
          "BusinessRuntimeAuthority", "RootTransactionAuthority", "CommandCellRuntimeService",
          "ToolExecutionRepository", "SchedulerToolService", *OWNERS)
# 整文件由父模块的 cfg、#[path] 或 include! 限制。project/test_runner.rs 是产品代码。
TEST_FILES = {"f6_contracts.rs", "reliability_contracts.rs", "ordinary_tool_test_support.rs",
              "stream_write_metrics.rs", "native_timeline_actual_backend_capture.rs",
              "native_timeline_tool_backend_capture.rs", "tool_render.rs"}
SOURCE_TOKEN = re.compile(
    r"""//[^\n]*|/\*.*?\*/|\b(?:br|r|cr)(?P<hashes>\#*)"(?s:.*?)"(?P=hashes)"""
    r"""|(?:b|c)?"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\\n])'""", re.S)
CFG = re.compile(r"#\[cfg\(([^\]]+)\)\]")
IMPL = re.compile(r"\bimpl\s+(?:\w+::)*(" + "|".join(OWNERS) + r")\s*\{")
FN = re.compile(r"(?m)^(?P<indent>[ \t]*)(?P<vis>pub(?:\([^)]*\))?\s+)?"
                r"(?:async\s+)?(?:const\s+)?(?:unsafe\s+)?fn\s+(?P<name>\w+)\b")
CALL = re.compile(r"(?:(?P<owner>\b(?:" + "|".join(OWNERS) + r"|Self))\s*::|\.)\s*(?P<name>\w+)\b"
                  r"(?P<call>\s*(?:::\s*<[^;{}()]*>)?\s*\()?")
FREE = re.compile(r"\b(" + "|".join(RUNNERS) + r")\b\s*\(")
SYMBOL = re.compile(r"\b(" + "|".join(TOKENS) + r")\b")
DDL = re.compile(r"(?m)^CREATE (?:VIRTUAL )?TABLE (?:IF NOT EXISTS )?(echo_agent_\w+)\b")
CORE_DDL = "echo-state/src/sqlite/schema.rs"
FRAMEWORK_DDL = (CORE_DDL, "echo-state/src/delivery.rs", "echo-state/src/memory/sqlite_store.rs",
                 "echo-orchestration/src/scheduler/schedule_sqlite.rs",
                 "src/trace/sqlite_store.rs", "src/evolution/sqlite_audit.rs")


def snapshot(root, repo, commit, paths):
    data = subprocess.check_output(["git", "-C", str(root / repo), "archive",
                                    "--format=tar", commit, "--", *paths])
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:") as archive:
        return {m.name: archive.extractfile(m).read().decode("utf-8")
                for m in archive if m.isfile()}


def blank(match):
    return re.sub(r"[^\n]", " ", match[0])


def whole_file_class(path):
    name = Path(path).name
    if "examples/" in path:
        return "example"
    if ("tests/" in path or name == "tests.rs" or name.endswith("_tests.rs")
            or name in TEST_FILES):
        return "test"
    return "product"


def end_of_item(code, start):
    """定位当前 cfg 控制的项目或表达式的右界。"""
    pos = start
    while True:
        found = re.compile(r"\s*#\[[^\]]*\]").match(code, pos)
        if not found:
            break
        pos = found.end()
    is_fn = re.compile(r"\s*(?:pub(?:\([^)]*\))?\s+)?(?:async\s+)?(?:const\s+)?(?:unsafe\s+)?fn\s+").match(code, pos)
    depth = 0
    block = False
    for match in re.compile(r"[{};,()\[\]]").finditer(code, pos):
        token = match[0]
        if token in "({[":
            if token == "{" and not depth:
                block = True
            depth += 1
        elif token in ")}]":
            depth -= 1
            if depth < 0 or (not depth and block):
                return match.end()
        elif not depth and not (is_fn and token == ","):
            return match.end()
    return len(code)


def test_ranges(original, code):
    intervals = []
    for cfg in CFG.finditer(original):
        if code[cfg.start()] != "#":
            continue
        form = re.sub(r"\s+", "", cfg[1])
        is_test = (form in {"test", 'feature="test-utils"', 'any(test,feature="test-utils")'}
                   or (form.startswith("all(") and re.search(r"[(,]test[,)]", form)))
        if is_test:
            intervals.append((cfg.start(), end_of_item(code, cfg.end())))
    for attr in re.finditer(r"#\[(?:tokio::)?test(?:\([^\]]+\))?\]", code):
        intervals.append((attr.start(), end_of_item(code, attr.end())))
    merged = []
    for start, end in sorted(intervals):
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(end, merged[-1][1]))
        else:
            merged.append((start, end))
    return merged


def impl_ranges(code):
    out = []
    for item in IMPL.finditer(code):
        end = end_of_item(code, item.end() - 1)
        out.append((item.start(), end, item[1]))
    return out


class Source:
    def __init__(self, path, original):
        self.path = path
        self.code = SOURCE_TOKEN.sub(blank, original)
        self.lines = [i for i, ch in enumerate(self.code) if ch == "\n"]
        self.category = whole_file_class(path)
        self.tests = test_ranges(original, self.code) if self.category == "product" else []
        self.test_starts = [start for start, _ in self.tests]
        self.impls = impl_ranges(self.code)
        if self.code.count("{") != self.code.count("}"):
            raise ValueError(f"unbalanced masked blocks: {path}")

    def line(self, pos):
        return bisect.bisect_left(self.lines, pos) + 1

    def kind(self, pos):
        previous = bisect.bisect_right(self.test_starts, pos) - 1
        if previous >= 0 and pos < self.tests[previous][1]:
            return "test"
        return self.category

    def owner(self, pos):
        return next((owner for begin, end, owner in self.impls if begin <= pos < end), None)


def pack(sites):
    return {k: sorted(lines) for k, lines in sorted(sites.items())}


def describe(whose):
    return {name: {"count": sum(map(len, places.values())), "sites": pack(places)}
            for name, places in sorted(whose.items()) if places}


# 冻结提交中同名方法的接收者核对。每一行号必须能在原始候选清单中找到。
# 路径以 app-core/src 为基准。Tauri 单独保留 src/ 前缀。
def locations(spec):
    return {(file if file.startswith("src/") else CORE + file, int(line))
            for file, numbers in spec.items() for line in numbers}


def audit_receivers(methods):
    app = "state/app_state.rs"
    tr = "tasks/task_runtime/"
    runtime = tr + "store/runtime.rs"
    chat = "chat_event_log/"
    journal = chat + "journal.rs"
    workspaces = "state/workspace_service.rs"
    sql_log = locations({"channel_runtime/commands.rs": [131], app: [546, 2035],
                         tr + "command_cells.rs": [367, 375], tr + "executor/dispatch.rs": [65],
                         "tool_execution_projection.rs": [109]})
    sql_scope = locations({"application_backup.rs": [1515], "chat_preview.rs": [32],
                           app: [1382, 6902, 6907], "state/workspace.rs": [611, 632],
                           "src/tauri/commands/panels.rs": [1140],
                           "src/tauri/commands/task_runtime.rs": [602]})
    file_methods = {
        "get_run": [4322, 4342], "get_run_state": [4374, 4977],
        "latest_run_for_conversation": [4353], "find_in_progress_run_by_conversation": [4398],
        "list_runs_in": [4404], "list_run_summaries_in": [4504], "list_events": [4923],
        "list_artifacts": [6216],
    }
    # 直接归给指定接收者。其余调用均属于其他类型。
    keep = {
        "AppState": {"conversation_store": set(), "conversation_inputs": set()},
        "TaskRuntimeStore": {
            "bind_lifecycle_retention": locations({"runtime.rs": [603],
                                                  "workspace/runtime.rs": [679, 706, 1086]}),
            "bind_command_cell_runtime": locations({tr + "command_cells.rs": [775]}),
            "objective_artifact_path": set(), "project_file_system": set(),
            "remove_conversation": locations({"conversation_deletion.rs": [1283]}),
        },
        "ChatEventLog": {
            "sqlite_database": sql_log,
            "default_root": locations({journal: [89]}),
            "open": locations({journal: [89]}),
            "retaining": locations({"channel_runtime/recovery.rs": [220], app: [2317],
                                    "state/workspace.rs": [521], workspaces: [340]}),
            "append": locations({journal: [17, 42], "manual_compression.rs": [409],
                                 "subagent_event_projection.rs": [264, 596],
                                 tr + "command_cells.rs": [894, 1359, 1497],
                                 tr + "executor/events.rs": [114]}),
            "remove_conversation": locations({"conversation_deletion.rs": [1332]}),
            "remove_workspace": locations({app: [3144]}),
        },
        "ScheduleService": {key: set() for key in
                            ("create", "update", "pause", "delete", "run", "list", "set_enabled")},
        "FileTaskStore": {name: locations({runtime: lines}) for name, lines in file_methods.items()},
    }
    keep["FileTaskStore"]["list_runs_in"].add((CORE + tr + "file_store.rs", 408))
    # 排除原始候选中同名的其他接收者，保留其余调用。
    skip = {
        "AppState": {
            "with_review_integration": locations({app: [2485]}),
        },
        "TaskRuntimeStore": {
            **keep["FileTaskStore"],
            "result_notice_obligation": locations({tr + "business_tables/result_notice.rs": [658]}),
            "sqlite_database": sql_log | sql_scope | locations({runtime: [446]}),
            "sqlite_database_id": locations({runtime: [441]}),
            "owner_process_epoch": locations({runtime: [450, 4019, 4656, 4810]}),
            "with_subagent_depth_defaults": locations({"state/composition.rs": [312]}),
            "new_execution_subagent_depth": locations({"chat_driver/preparation.rs": [740]}),
            "request_cancel": locations({"foreground_turn.rs": [1508]}),
            "get_run": keep["FileTaskStore"]["get_run"] | locations({
                "agent_control.rs": [1456], "ordinary_invocation_control.rs": [130]}),
            "project_environment": locations({tr + "executor/events.rs": [200]}),
            "project_working_dir": locations({tr + "executor/events.rs": [192]}),
        },
    }
    # 这些方法的另一个实现是 WorkspaceAccess，AppState 的一行调用为委托本身。
    for method, line in {
        "tool_control_runtime_for_scope": 2546, "current_workspace": 3002,
        "project_resources_for_workspace": 3013, "current_execution_scope": 3020,
        "chat_runtime_for_agent": 3419, "chat_runtime_for_scope": 3432,
        "conversation_control_for_scope": 3441, "current_conversation_control": 3448,
        "channel_chat_events_for_generation": 3461, "channel_control_for_generation": 3477,
        "workspace_control_for_scope": 3486, "workspace_control_for_generation": 3499,
        "product_data_for_scope": 3511, "current_product_data": 3521,
        "product_data_for_runtime": 3529, "global_chat_runtime": 3534,
        "current_chat_runtime": 5129, "current_control_runtime": 5138,
        "current_chat_runtime_inner": 5454,
    }.items():
        skip["AppState"][method] = locations({app: [line]})
    for owner, group in methods.items():
        for name, record in group.items():
            candidate = record["calls"]["product"]
            all_sites = {(path, line) for path, lines in candidate.items() for line in lines}
            retained = keep.get(owner, {}).get(name)
            removed = skip.get(owner, {}).get(name, set())
            if retained is None:
                retained = all_sites - removed
            if not (removed | retained) <= all_sites:
                raise ValueError(f"stale review: {owner}::{name} {(removed|retained)-all_sites}")
            if owner == "AppState":
                retained = {(f, n) for f, n in retained
                            if f != CORE + workspaces or name == "workspace_access"}
            if owner == "ChatEventStore":
                retained = {(f, n) for f, n in retained if f.startswith(CORE + chat)}
            if owner == "ScheduleService" and name == "current":
                retained = {(f, n) for f, n in retained if f.endswith("/scheduler/service.rs")}
            for path in list(candidate):
                for line in list(candidate[path]):
                    if (path, line) not in retained:
                        record["calls"]["other_receiver"][path].append(line)
                        candidate[path].remove(line)
                if not candidate[path]:
                    del candidate[path]


def run(root):
    frozen = json.loads((HERE / "R04-inputs.json").read_text())["repos"]
    revisions = {repo: frozen[repo]["head"] for repo in ("echo-agent-cli", "echo-agent")}
    app = snapshot(root, "echo-agent-cli", revisions["echo-agent-cli"], ["*.rs"])
    fw = snapshot(root, "echo-agent", revisions["echo-agent"], FRAMEWORK_DDL)
    sources = [Source(path, app[path]) for path in sorted(app)]
    methods = {name: {} for name in OWNERS}
    counts = Counter()
    helpers = {}
    symbols = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))
    tables = {}
    core_tables = {}
    # 统一记录 DDL 的源仓，不将框架调度、投递等 re-export 误认成 CLI 自建表。
    for repo, files in (("echo-agent-cli", app), ("echo-agent", fw)):
        for path, full_text in sorted(files.items()):
            if repo == "echo-agent-cli" and (not path.startswith(CORE) or
                                              whole_file_class(path) != "product"):
                continue
            for row in DDL.finditer(full_text):
                position = full_text.count("\n", 0, row.start()) + 1
                if path == CORE_DDL:
                    if row[1] in {"echo_agent_database_metadata", "echo_agent_content_blob",
                                  "echo_agent_content_hash_window", "echo_agent_memory_kv_head"}:
                        core_tables[row[1]] = f"{repo}/{path}:{position}"
                    continue
                if row[1] in tables:
                    raise ValueError(f"repeated DDL: {row[1]}")
                tables[row[1]] = f"{repo}/{path}:{position}"
    for source in sources:
        for function in FN.finditer(source.code):
            name, idx = function["name"], function.start("name")
            if source.kind(idx) != "product":
                continue
            counts[name] += 1
            owner = source.owner(idx)
            if owner and function["indent"] == "    ":
                collection = methods[owner]
            elif name in RUNNERS and source.path.endswith("/scheduler/runner.rs"):
                collection = helpers
            else:
                continue
            if name in collection:
                raise ValueError(f"duplicate definition {owner}::{name}")
            collection[name] = {"source": source.path, "line": source.line(idx),
                                "visibility": (function["vis"] or "private").strip(),
                                "calls": defaultdict(lambda: defaultdict(list))}
    if set(helpers) != set(RUNNERS):
        raise ValueError(f"missed runner functions: {set(RUNNERS) - set(helpers)}")
    for source in sources:
        for term in SYMBOL.finditer(source.code):
            kind = source.kind(term.start())
            symbols[term[1]][kind][source.path].append(source.line(term.start()))
        for match in CALL.finditer(source.code):
            name = match["name"]
            qualifier = match["owner"]
            if qualifier == "Self":
                qualifier = source.owner(match.start())
                if not qualifier:
                    continue
            if not match["call"] and not qualifier:
                continue
            for owner, items in methods.items():
                item = items.get(name)
                if not item or (qualifier and qualifier != owner):
                    continue
                pos = match.start("name")
                key = source.kind(pos)
                if not match["call"]:
                    key += "_reference"
                item["calls"][key][source.path].append(source.line(pos))
        for match in FREE.finditer(source.code):
            name, pos = match[1], match.start()
            item = helpers[name]
            if source.path == item["source"] and source.line(pos) == item["line"]:
                continue
            item["calls"][source.kind(pos)][source.path].append(source.line(pos))
    audit_receivers(methods)
    for collection in [*methods.values(), helpers]:
        for name, record in collection.items():
            record["same_named_product_fn_declarations"] = counts[name]
            record["calls"] = describe(record["calls"])
    if len(core_tables) != 4 or len(tables) != 36:
        raise ValueError("frozen application schema differs from format 11")
    return {"schema": 1, "revisions": revisions,
            "method": "frozen Rust source and receiver review, no compiler name resolution",
            "rust_files": dict(sorted(Counter(s.category for s in sources).items())),
            "impl_methods": methods, "scheduler_runner_helpers": helpers,
            "symbol_occurrences": {name: describe(symbols[name]) for name in TOKENS},
            "application_ddl_tables": dict(sorted(tables.items())),
            "shared_ddl_tables": dict(sorted(core_tables.items()))}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=HERE.parents[4], help="lp-agent 根路径")
    parser.add_argument("--show", metavar="OWNER[::METHOD]", help="只查现有清单，按方法显示生产调用方")
    parser.add_argument("--write", action="store_true", help="写入同目录 callers.json，默认只核对")
    args = parser.parse_args()
    target = HERE / "callers.json"
    if args.show:
        if args.write:
            parser.error("--show 和 --write 不能同时使用")
        owner, _, method = args.show.partition("::")
        data = json.loads(target.read_text())
        group = data["impl_methods"].get(owner)
        if not group or (method and method not in group):
            parser.error("未找到该类型或方法")
        for name, item in group.items():
            if method and name != method:
                continue
            print(f"{owner}::{name}  {item['source']}:{item['line']}")
            for kind in ("product", "product_reference"):
                for path, lines in item["calls"].get(kind, {}).get("sites", {}).items():
                    print(f"  {kind} {path}:" + ",".join(map(str, lines)))
        raise SystemExit(0)
    result = run(args.root)
    content = json.dumps(result, indent=2, ensure_ascii=False) + "\n"
    if args.write:
        target.write_text(content)
    elif not target.is_file() or target.read_text() != content:
        raise SystemExit("调用清单与基线重建结果不同")
    print("Rust files", result["rust_files"])
    print("Impl methods", {name: len(items) for name, items in result["impl_methods"].items()})
    print("Application tables", len(result["application_ddl_tables"]))
