#!/usr/bin/env python3
"""离线复核 R04 交付包。只读已解压的源码与计划，不打开任何用户库。"""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sqlite3

from extract_schema import objects

HERE = Path(__file__).resolve().parent


def read(name):
    return json.loads((HERE / name).read_bytes())


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def verify_archive(folder):
    manifest = json.loads((folder / 'R04-MANIFEST.json').read_bytes())
    files = manifest['files']
    actual = {str(p.relative_to(folder)) for p in folder.rglob('*') if p.is_file()}
    assert actual == set(files) | {'SHA256SUMS', 'R04-MANIFEST.json'}
    for name, record in files.items():
        file = folder / name
        assert not file.is_symlink() and file.resolve().is_relative_to(folder.resolve()), name
        assert file.stat().st_size == record['bytes'] and sha(file) == record['sha256'], name
    return manifest


def verify_source(source):
    inventory = read('source-inventory.json')
    for name, expected in inventory['worktree'].items():
        file = source / name
        assert sha(file) == expected, name
    for name in inventory['removed']:
        assert not (source / name).exists(), name
    routes = read('app-state-routes.json')
    assert len(routes) == 176
    for name, route in routes.items():
        target = source / 'echo-agent-cli' / route['target']
        code = target.read_text().splitlines()[route['target_line'] - 1]
        assert re.search(r'\bfn\s+' + route['method'] + r'\b', code), (name, code)
    assert sum(row['owner'] == 'AppState' for row in routes.values()) == 21
    assert (source / 'echo-agent/echo-state/src/sqlite/execution.sql').read_bytes() == (HERE / 'execution.sql').read_bytes()
    print('原始源码、删除清单和方法去向一致', len(inventory['worktree']), len(inventory['removed']), len(routes))


def verify_schema():
    inventory = read('schema-inventory.json')
    with sqlite3.connect(':memory:') as db:
        for name in ('product.sql', 'execution.sql'):
            db.executescript((HERE / name).read_text())
        actual = [(kind, name, table, hashlib.sha256(sql.encode()).hexdigest())
                  for kind, name, table, sql in objects(db)]
        expected = [(x['kind'], x['name'], x['table'], x['sql_sha256']) for x in inventory['objects']]
        assert sorted(expected) == sorted(actual)
        assert Counter(k for k, *_ in actual) == {'table': 45, 'index': 45, 'trigger': 2}
        assert db.execute('PRAGMA foreign_key_check').fetchall() == []
        assert db.execute('PRAGMA integrity_check').fetchall() == [('ok',)]
        refs = sorted(db.execute("""SELECT p.name, f.[from] FROM pragma_table_list p,
              pragma_foreign_key_list(p.name) f WHERE f.[table]='echo_agent_content_blob'
              AND p.name != 'echo_agent_content_hash_window'"""))
        assert refs == [tuple(row) for row in inventory['content_foreign_keys']]
    print('空库 DDL 对象和内容外键一致', len(actual), len(refs))


def verify_records():
    entries = read('validation-20261222.json')
    commands = {entry['name']: entry for entry in entries}
    assert len(entries) == len(commands)
    for stage in ('before', 'after'):
        records = read(f'qualification-{stage}.json')
        retirement = read(f'retirement-{stage}.json')
        assert records['eligible'] and records['stage'] == stage and records['measures'] == 6
        assert records['rg_sha256'] == sha(HERE / f'retirement-{stage}.json')
        assert retirement['unclassified_production_references'] == []
        assert retirement['retiring_public_AppState_methods'] == (96 if stage == 'before' else 0)
        assert len(retirement['old_scheduler_methods']) == (8 if stage == 'before' else 0)
        assert retirement['unsupported_write_fallbacks'] == (7 if stage == 'before' else 0)
        for name in records['passed']:
            row = commands[name]
            assert row['exit'] == '0' and not row['failed'] and not row.get('changed_inputs'), name
            if row.get('end_manifest_sha256'):
                assert row['input_manifest_sha256'] == row['end_manifest_sha256'], name
        observations = read(f'measurements-{stage}.json')
        assert records['rust_sha256'] == observations['source_snapshot_sha256']
        assert len(records['proof']) == len(observations['programs']) == 6
        for sample in records['proof']:
            item = commands[sample['label']]
            assert item['log_sha256'] == sample['log_sha256'] and item['passed'] == 1
            assert item['max_rss_bytes'] == sample['max_rss_bytes'] > 0
        scale = observations['scale']
        assert scale['sample_count'] == 153 and scale['repeats'] == 5
        assert Counter(p['size'] for p in scale['probe_witnesses']) == {1000: 5, 10000: 5, 100000: 5}
        assert observations['command']['elapsed_ms'] >= 30000 and observations['command']['shells_at_end'] == 0
        assert observations['correct']['cold_processes'] == 2
        assert observations['mixed']['original_reasoning_events'] >= 5000
        assert observations['mixed']['stream_writes']['writes']['failed_transactions'] == 0
        assert [x['single_commits'] for x in observations['longrun']] == [10, 100, 1000]
        assert all(x['single_commits'] == x['receipt_inserts'] and x['full_run_updates'] == 0 for x in observations['longrun'])
        assert len(observations['tools']) == 3
        for workspace in observations['tools']:
            assert [row['body_bytes'] for row in workspace] == [1024, 65536, 1048576, 10485760]
            assert all(len(x['sha256']) == 64 and x['pages'] and x['write_transactions'] >= 2 for x in workspace)
        panel = observations['TaskRuntimePanel']
        assert records['gui_component_study'] == panel
        assert [x['objects'] for x in panel['rows']] == [1, 10, 50, 100]
        assert all(len(row['durations']) == 4 and all(t['n'] == 30 for t in row['durations'].values())
                   for row in panel['rows'])
        print(stage, '原始记录与指标对应', len(records['passed']), scale['sample_count'])
    assert read('test-migration-result.json')['missing'] == []
    assert read('test-migration-result.json')['rust_inputs_sha256'] == read('retirement-after.json')['rust_inputs_sha256']
    assert read('R04-inputs.json')['source_plan_sha256'] == sha(HERE / 'plan.md')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('核查须启用 Python 断言')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source-root', type=Path, default=HERE.parents[4])
    parser.add_argument('--archives', action='store_true', help='另核对两个已解压目录的内层清单')
    args = parser.parse_args()
    if args.archives:
        plan = verify_archive(HERE.parents[4])
        code = verify_archive(args.source_root)
        assert plan['base_commits'] == code['base_commits']
        print('两个归档清单有效', len(plan['files']), len(code['files']))
    verify_source(args.source_root)
    verify_schema()
    verify_records()
