#!/usr/bin/env python3
"""从已关闭的 R04 合成快照核对格式 12。只读 sqlite_schema，不在源库执行 DDL。"""
import argparse
import hashlib
import json
import sqlite3
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]


def objects(connection):
    omitted = {row[1] for row in connection.execute('PRAGMA main.table_list')
               if row[0] != 'main' or row[2] == 'shadow' or row[1].startswith('sqlite_')}
    return [(kind, name, table, sql) for kind, name, table, sql in connection.execute(
        'SELECT type, name, tbl_name, sql FROM sqlite_schema WHERE sql IS NOT NULL ORDER BY rowid')
        if table not in omitted]


def inspect(path):
    if not path.is_file() or Path(str(path) + '-wal').exists() and Path(str(path) + '-wal').stat().st_size:
        raise ValueError('需要已关闭且不依赖 WAL 的合成备份')
    with sqlite3.connect(path.as_uri()+'?mode=ro&immutable=1', uri=True) as db:
        assert db.execute('SELECT format_version FROM echo_agent_database_metadata').fetchall() == [(12,)]
        assert db.execute('PRAGMA foreign_key_check').fetchall() == []
        assert db.execute('PRAGMA integrity_check').fetchall() == [('ok',)]
        counts = dict(db.execute("""SELECT type, count(*) FROM pragma_table_list
              WHERE schema='main' AND name NOT GLOB 'sqlite_*' GROUP BY type"""))
        assert counts == {'table': 44, 'virtual': 1, 'shadow': 5}, counts
        rows = objects(db)
        roots = sorted(db.execute("""SELECT p.name, f.[from] FROM pragma_table_list p,
            pragma_foreign_key_list(p.name) f WHERE f.[table]='echo_agent_content_blob'
            AND p.name != 'echo_agent_content_hash_window'"""))
        assert len(roots) == 33
    execution = (ROOT/'echo-agent/echo-state/src/sqlite/execution.sql').read_text()
    assert execution == (HERE/'execution.sql').read_text()
    product = '-- 格式 12 的产品表和共享基础表。仅供空库核对，执行表见 execution.sql。\nPRAGMA foreign_keys=ON;\n\n'
    product += '\n\n'.join(sql+';' for _, _, table, sql in rows if not table.startswith('echo_exec_'))+'\n'
    with sqlite3.connect(':memory:') as fresh:
        fresh.executescript(product)
        fresh.executescript(execution)
        assert sorted(objects(fresh)) == sorted(rows), '提取的对象与实际结构不同'
        assert fresh.execute('PRAGMA foreign_key_check').fetchall() == []
        assert fresh.execute('PRAGMA integrity_check').fetchall() == [('ok',)]
    return rows, product, {'format': 12, 'counts': counts,
        'objects': [{'kind': k, 'name': n, 'table': t, 'sql_sha256':hashlib.sha256(sql.encode()).hexdigest()}
                    for k,n,t,sql in rows], 'content_foreign_keys': roots}


def controlled(path):
    source = path.resolve()
    if not any(source.is_relative_to(folder) for folder in
               [ROOT/'.echo-semantic/local/r04-20261222', ROOT/'.worktrees/r04-20261222']):
        raise ValueError('仅接受本轮证据目录中的合成数据库')
    return source


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('snapshot', type=Path)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--peer', action='append', default=[], type=Path,
                        help='附加核验备份或恢复库。逐个比较对象类型、名字、所属表、原始 SQL 及内容外键')
    args = parser.parse_args()
    source = controlled(args.snapshot)
    rows, ddl, report = inspect(source)
    for name,text in [('product.sql',ddl),('schema-inventory.json',json.dumps(report,indent=2,ensure_ascii=False)+'\n')]:
        if args.write:
            (HERE/name).write_text(text)
        else:
            assert (HERE/name).read_text() == text, name
    print('format=12',report['counts'],'declared_objects=',len(rows),'content_roots=',len(report['content_foreign_keys']))
    # VACUUM INTO 可改变 sqlite_schema.rowid。原库仍比对完整 DDL 字节和清单顺序。
    # 备份单独检查完整性、外键、对象总数和每个对象的未改写 SQL。
    for candidate in args.peer:
        other = controlled(candidate)
        assert not source.samefile(other), '对照必须来自另一个物理文件'
        objects_found, _, data = inspect(other)
        assert sorted(objects_found) == sorted(rows), other
        assert data['content_foreign_keys'] == report['content_foreign_keys'], other
        assert data['counts'] == report['counts'] and data['format'] == report['format'], other
        print('peer', other.relative_to(ROOT), 'objects=', len(objects_found),
              'changed_positions=', sum(x != y for x, y in zip(rows, objects_found)))
