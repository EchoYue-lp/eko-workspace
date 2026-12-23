"""列举 Rust 源码中的测试属性。默认只读冻结的 CLI Git 对象，结果输出到标准输出。"""

import argparse
import collections
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tarfile

HERE = Path(__file__).resolve().parent
CLI = HERE.parents[4] / 'echo-agent-cli'
CORE = 'echo-agent-app-core/'
RUNTIME = 'src/tasks/task_runtime/'
FOCUS = {
    'app_state': ['src/state/app_state.rs'],
    'state': ['src/state/'],
    'task_runtime': [RUNTIME],
    'command_cell': [RUNTIME + 'command_cells.rs', RUNTIME + 'ordinary_command_cell_tests.rs'],
    'resources': [RUNTIME + 'executor/limits.rs'],
    'tool_execution': ['src/tool_execution.rs', 'src/tool_execution_projection.rs'],
    'chat_event_log': ['src/chat_event_log/'],
    'scheduler': ['src/scheduler/'],
}
TEST = re.compile(r'^\s*#\[(?:tokio::)?test(?:\([^]]*\))?\]')
IGNORE = re.compile(r'^\s*#\[ignore\b')
CFG = re.compile(r'^\s*#\[cfg\(test\)\]')
MODULE = re.compile(r'^\s*(?:pub(?:\(crate\))?\s+)?mod\s+\w+\s*([;{])')
FUNCTION = re.compile(r'^\s*(?:pub(?:\(crate\))?\s+)?(?:async\s+)?fn\s+(\w+)\s*\(')


def rust_files(repo, commit):
    if commit is None:
        names = subprocess.check_output([
            'git', '-C', repo, 'ls-files', '--cached', '--others', '--exclude-standard',
            '-z', '--', '*.rs',
        ])
        for item in sorted(set(names.split(b'\x00')) - {b''}):
            name = item.decode('utf-8')
            path = repo / name
            if path.is_file() and not path.is_symlink():
                yield name, path.read_bytes()
        return
    with subprocess.Popen(
        ['git', '-C', repo, 'archive', '--format=tar', commit, '--', '*.rs'],
        stdout=subprocess.PIPE,
    ) as stream:
        with tarfile.open(fileobj=stream.stdout, mode='r|') as archive:
            for member in archive:
                if member.isfile():
                    with archive.extractfile(member) as source:
                        yield member.name, source.read()
        stream.stdout.read()
        if stream.wait():
            raise SystemExit('无法读取基线 Git 源码')


def area(name):
    if name.startswith(CORE + 'src/'):
        return 'app_core_src'
    if name.startswith(CORE + 'tests/'):
        return 'app_core_tests'
    return 'other_cli'


def analyze(name, raw):
    lines = raw.decode('utf-8').splitlines()
    counts = collections.Counter(files=1)
    declarations = []
    ignored = []
    for index, line in enumerate(lines):
        if IGNORE.match(line):
            counts['ignore'] += 1
            ignored.append(index + 1)
        if CFG.match(line):
            counts['cfg_test'] += 1
            for item in lines[index + 1:]:
                if not item.strip() or item.lstrip().startswith(('#[', '//')):
                    continue
                match = MODULE.match(item)
                if match:
                    counts['cfg_inline_mod' if match[1] == '{' else 'cfg_external_mod'] += 1
                break
        if TEST.match(line):
            counts['tokio_test' if 'tokio::test' in line else 'test'] += 1
            for row, item in enumerate(lines[index + 1:], index + 2):
                if not item.strip() or item.lstrip().startswith(('#[', '//')):
                    continue
                match = FUNCTION.match(item)
                if not match:
                    raise ValueError(f'无法解析 {name}:{row} {item!r}')
                declarations.append(f'{row}:{match[1]}')
                break
    counts['declarations'] = counts['test'] + counts['tokio_test']
    if counts['declarations'] != len(declarations):
        raise ValueError(f'缺少测试函数 {name}')
    result = {key: value for key, value in counts.items() if key != 'files' and value}
    if declarations:
        result['functions'] = declarations
    if ignored:
        result['ignore_lines'] = ignored
    return counts, result


def inventory(repo, commit):
    totals = collections.defaultdict(collections.Counter)
    focus = collections.defaultdict(collections.Counter)
    files = {}
    digest = hashlib.sha256()
    for name, raw in sorted(rust_files(repo, commit)):
        digest.update(name.encode() + b'\0' + hashlib.sha256(raw).digest())
        counts, data = analyze(name, raw)
        totals['all_cli'].update(counts)
        totals[area(name)].update(counts)
        for group, paths in FOCUS.items():
            if name.startswith(tuple(CORE + p for p in paths)):
                focus[group].update(counts)
        if data:
            files[name] = data
    return {
        'commit': commit,
        'rust_inputs_sha256': digest.hexdigest(),
        'classification': 'Rust source attributes only, no feature expansion or test execution',
        'totals': totals,
        'focus_groups_overlap': focus,
        'files_with_test_attributes': files,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--cli', type=Path, default=CLI)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true', help='与冻结清单逐项比较')
    mode.add_argument('--worktree', action='store_true', help='盘点当前源码和未忽略的新文件')
    args = parser.parse_args()
    inputs = json.loads((HERE / 'R04-inputs.json').read_text(encoding='utf-8'))
    data = inventory(args.cli, None if args.worktree else inputs['repos']['echo-agent-cli']['head'])
    if args.check:
        expected = json.loads((HERE / 'test-inventory.json').read_text(encoding='utf-8'))
        if data != expected:
            raise SystemExit('冻结测试清单与提交不一致')
        print('冻结测试清单一致', data['rust_inputs_sha256'])
    else:
        print(json.dumps(data, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
