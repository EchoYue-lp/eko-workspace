#!/usr/bin/env python3
"""核对冻结用例与工作树声明，统计迁移去向。实际命中另见 Cargo 记录。"""
from collections import defaultdict
from pathlib import Path
import json
import re

from inventory_tests import HERE, CLI, inventory

RENAME = {'registry_matches_format_11_content_foreign_keys': 'registry_matches_format_12_content_foreign_keys'}
TARGETS = [
    'command_cell_contracts', 'resource_admission', 'tool_execution_contracts',
    'task_runtime_contracts', 'recovery_contracts', 'event_replay_contracts',
    'app_state_composition', 'architecture_boundaries', 'execution_performance',
]


def locations(data):
    locations = defaultdict(list)
    for path, detail in data['files_with_test_attributes'].items():
        for function in detail.get('functions', []):
            line, name = function.split(':', 1)
            locations[name].append((path, int(line)))
    return locations


def report():
    frozen = json.loads((HERE / 'test-inventory.json').read_text())
    actual = inventory(CLI, None)
    old = locations(frozen)
    new = locations(actual)
    moves = []
    for source, original in old.items():
        name = RENAME.get(source, source)
        destinations = new[name].copy()
        # 先消除同一文件内未迁移的同名声明，再逐个对照移出的声明。
        missing = []
        for previous, line in original:
            same = next((to for to in destinations if to[0] == previous), None)
            if same is not None and source == name:
                destinations.remove(same)
            else:
                missing.append((previous, line))
        if len(destinations) < len(missing):
            raise ValueError(f'原测试声明缺失 {source} {original} -> {new[name]}')
        if missing:
            moves.append(dict(name=source, current=name, previous=missing, destinations=destinations))
    private = json.loads((HERE / 'private-test-layout.json').read_text())
    for item in private:
        target = item['target'].removeprefix('echo-agent-cli/')
        for name in item['cases']:
            assert any(path == target for path, _ in new[name]), (name, target)
    groups = {}
    for group in TARGETS:
        path = f'echo-agent-app-core/tests/{group}.rs'
        cases = actual['files_with_test_attributes'][path]
        groups[group] = cases['functions']
        assert len(groups[group]) == cases['declarations'] > 0
    totals = actual['totals']['all_cli']
    assert totals['ignore'] == frozen['totals']['all_cli']['ignore'] + 2
    return dict(
        classification='源码声明及文件位置核查，不含平台选择、宏展开或运行时通过数',
        baseline=frozen['commit'], baseline_declarations=frozen['totals']['all_cli']['declarations'],
        rust_inputs_sha256=actual['rust_inputs_sha256'], totals=totals,
        missing=[], rename=RENAME, private_modules=len(private),
        private_cases=sum(len(p['cases']) for p in private),
        contract_targets=groups, moved_or_renamed=sorted(moves, key=lambda item: item['name']),
        additional_names=sorted(set(new) - set(old) - set(RENAME.values())),
    )


if __name__ == '__main__':
    print(json.dumps(report(), ensure_ascii=False, indent=2))
