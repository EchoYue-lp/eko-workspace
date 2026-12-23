#!/usr/bin/env python3
"""在主目录核实旧入口的接收者、相互调用及代码归属。只读，不等价于类型检查。"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import re
import subprocess

from inventory_callers import CALL, FN, RUNNERS, Source
from inventory_tests import rust_files

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
CLI = ROOT / 'echo-agent-cli'
SCHED = 'echo-agent-app-core/src/scheduler/'
TASK = 'echo-agent-app-core/src/tasks/task_runtime/'
PENDING = 'echo-agent-app-core/src/state/pending_removal.rs'
KEEP = {'build_occurrence_fire_fn_with_source', 'new_scheduler_runner_for_runtime'}
REMOVED_RUNNERS = set(RUNNERS) - KEEP
RETIRED = REMOVED_RUNNERS | {
    'SqliteCronDefinitionStore', 'BindingStore', 'SchedulerToolService',
    'configure_legacy_notification', 'ShadowFileStore', 'FileTaskStore',
    'FileReadError', 'file_shadow', 'history_projection', 'run_authority',
    'list_task_query_run_ids', 'file_store', 'SCHEDULE_DDL', 'CronTaskStore',
}
SCHEDULER_INPUTS = {'create', 'update', 'pause', 'delete', 'run', 'list','set_enabled','remove_definition'}
OPTIONAL = {'query_run_headers', 'query_run_summaries', 'unsettled_weixin_notification_runs'}
RECEIVERS = {
    'workspace_access()', 'conversations()', 'models()', 'agent_directory()',
    'agent_delivery()', 'task_runtime_service()', 'workspace_service()', 'tool_settings()',
    'extensions()', 'runtime', 'scoped_runtime', 'runtime()', 'global_runtime', 'source_runtime',
    'destination_runtime', 'original_runtime', 'captured_runtime', 'captured_runtime()',
    'retirement_runtime', 'target_runtime', 'agent', 'history', 'resources', 'resources()',
    'config', 'scheduler', 'builder', 'a', 'access',
}
SELF_OWNERS = {
    'conversation_service.rs', 'tool_settings.rs', 'workspace_transition.rs', 'workspace_service.rs'
}
TEST_MODULES = {TASK + 'file_store.rs', SCHED + 'definition_contracts.rs'}


def files_at_revision():
    return dict(rust_files(CLI, None))


def ripgrep(files, names):
    pattern = r'\b(' + '|'.join(sorted(names)) + r')\b'
    command = ['rg', '--no-config', '--no-heading', '--sort=path', '--color=never', '-n', '-e', pattern, '--']
    scan = subprocess.run([*command, *sorted(files)], cwd=CLI, stdout=subprocess.PIPE, check=False)
    if scan.returncode not in (0, 1):
        raise SystemExit('rg 无法核实全部实际文件')
    return {
        'command': [*command, '<git ls-files -co --exclude-standard，存在的 Rust 文件>'],
        'lines': len(scan.stdout.splitlines()),
        'raw_sha256': sha256(scan.stdout).hexdigest(),
    }


def analyze(before):
    routes = json.loads((HERE / 'app-state-routes.json').read_text())
    methods = {n for n, d in routes.items() if d['owner'] != 'AppState' and d['visibility'] == 'pub'}
    assert len(routes) == 176 and len(methods) == 96
    files = files_at_revision()
    fingerprint = sha256()
    receivers = Counter()
    legacy = Counter()
    indirect = Counter()
    app = set()
    adapters = set()
    bad = []
    token = re.compile(r'\b(' + '|'.join(sorted(RETIRED)) + r')\b')
    for path, raw in sorted(files.items()):
        fingerprint.update(path.encode() + b'\x00' + sha256(raw).digest())
        if path in TEST_MODULES:
            continue
        s = Source(path, raw.decode())
        if s.category == 'test':
            continue
        for f in FN.finditer(s.code):
            if s.kind(f.start()) == 'test':
                continue
            owner = s.owner(f.start())
            if owner == 'AppState' and f['name'] in methods:
                app.add(f['name'])
            if owner == 'ScheduleService' and f['name'] in SCHEDULER_INPUTS:
                adapters.add(f['name'])
        for m in CALL.finditer(s.code):
            if s.kind(m.start()) == 'test' or not (m['call'] or m['owner']):
                continue
            name = m['name']
            if name in OPTIONAL and path.startswith(TASK):
                bad.append([path, s.line(m.start()), name])
            if path.startswith(SCHED) and name in SCHEDULER_INPUTS:
                bad.append([path, s.line(m.start()), name])
            if name not in methods or (before and (path == PENDING or s.owner(m.start()) == 'AppState' and path.endswith('/manual_compression.rs'))):
                continue
            prefix = re.sub(r'\s+', '', s.code[max(0, m.start()-96):m.start()])
            found = re.search(r'(\w+(?:\(\))?)$', prefix)
            who = m['owner'] or (found.group(1) if found else '')
            if who.startswith('match'):
                who = who[5:]
            if who == 'self' and Path(path).name in SELF_OWNERS:
                who = 'self in ' + Path(path).name
            elif prefix.endswith('scoped_runtime(state,workspace_id).await?') and name == 'conversation_store':
                who = 'scoped_runtime(...).await?'
            elif who not in RECEIVERS:
                bad.append([path, s.line(m.start()), name, prefix[-50:]])
            receivers[who] += 1
        for m in token.finditer(s.code):
            if s.kind(m.start()) == 'test':
                continue
            name = m[1]
            if before:
                # 分类报告内部引用。移除后再次运行，连内部引用也禁止。
                if path == SCHED + 'mod.rs' and name in REMOVED_RUNNERS | {'SqliteCronDefinitionStore', 'CronTaskStore'}:
                    legacy['re-exports'] += 1
                    continue
                if path == SCHED + 'definition_sqlite.rs' and name in ('CronTaskStore', 'SqliteCronDefinitionStore'):
                    legacy['retiring SQL collection adapter'] += 1
                    continue
                if path == SCHED + 'runner.rs' and name == 'CronTaskStore':
                    legacy['generic runner import and old parameters'] += 1
                    continue
                if path == SCHED + 'runner.rs' and name in REMOVED_RUNNERS:
                    functions = [fn['name'] for fn in FN.finditer(s.code, 0, m.end()) if not fn['indent']]
                    if functions and functions[-1] in REMOVED_RUNNERS:
                        legacy['old runner definitions and internal calls'] += 1
                        continue
                if name == 'configure_legacy_notification' and path in (SCHED + 'service.rs', PENDING):
                    indirect[path] += 1
                    continue
                if path == SCHED + 'schedule_sqlite.rs' and name == 'SCHEDULE_DDL':
                    legacy['unused re-export of framework DDL'] += 1
                    continue
            bad.append([path, s.line(m.start()), name])
    fallbacks = files[SCHED+'service.rs'].count(b'Err(DefinitionError::Unsupported) =>')
    assert fallbacks == (7 if before else 0)
    assert files_at_revision() == files
    if app != (methods if before else set()) or adapters != (SCHEDULER_INPUTS if before else set()):
        raise ValueError(('接口盘点不匹配', sorted(app ^ methods), sorted(adapters)))
    if bad:
        raise ValueError(('发现未归属的调用或引用', bad))
    return {
        'stage': 'before' if before else 'after',
        'scope': 'CLI 生产及示例，排除私有测试。依同名接收者和原文件归属审查。配合真实构建与功能验证。',
        'rust_files': len(files), 'rust_inputs_sha256': fingerprint.hexdigest(),
        'rg': ripgrep(files, RETIRED | methods | OPTIONAL | SCHEDULER_INPUTS),
        'retiring_public_AppState_methods': len(app),
        'same_name_receivers_outside_retiring_group': dict(sorted(receivers.items())),
        'old_scheduler_methods': sorted(adapters), 'unsupported_write_fallbacks': fallbacks,
        'retiring_group_internal_references': dict(legacy),
        'legacy_notification_definition_and_only_internal_caller': dict(indirect),
        'unclassified_production_references': bad,
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('stage', choices=['before', 'after'])
    print(json.dumps(analyze(parser.parse_args().stage == 'before'), indent=2, ensure_ascii=False))
