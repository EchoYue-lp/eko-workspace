"""R01 规划检查。只读，输出可供统筹选择的卡，不申请写权或启动任务。"""
import argparse
from collections import Counter, defaultdict
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import sqlite3
import subprocess
import sys
import unicodedata

BASE = Path(__file__).resolve().parents[1]


def require(ok, message):
    if not ok:
        raise ValueError(message)


def safe(base, path):
    pure = PurePosixPath(path)
    require(path and not pure.is_absolute() and '..' not in pure.parts and '\\' not in path,
            '路径越界 '+str(path))
    target = (base / pure).resolve()
    require(target != base and base in target.parents, '路径越界 '+str(path))
    return target


def text(path):
    return safe(BASE, path).read_text(encoding='utf-8')


def read(path):
    return json.loads(text(path))


def key(path):
    return unicodedata.normalize('NFC', str(path)).casefold()


def check_links():
    links = 0
    for page in BASE.rglob('*.md'):
        body = page.read_text(encoding='utf-8')
        require(body.count(chr(96)*3) % 2 == 0, '代码块未闭合 '+str(page))
        anchors = re.findall(r'<a id="([^"]+)">', body)
        require(len(set(anchors)) == len(anchors), '重复锚点 '+str(page))
        for ref in re.findall(r'\]\(([^)\n]*)\)', body):
            name, _, anchor = ref.partition('#')
            target = (page.parent/name).resolve() if name else page
            require(BASE in target.parents and target.is_file(), f'失效链接 {page.name} {ref}')
            if anchor:
                require(f'<a id="{anchor}">' in target.read_text(encoding='utf-8'),
                        f'失效锚点 {page.name} {ref}')
            links += 1
    print('Markdown 内部链接', links)


def check_db():
    con = sqlite3.connect(':memory:')
    try:
        con.executescript(text('database/format-11.sql'))
        objects = con.execute("SELECT name,type FROM pragma_table_list WHERE name like 'echo_agent_%'").fetchall()
        tally = Counter(t for _, t in objects)
        require(tally == {'table':39, 'virtual':1, 'shadow':5}, str(tally))
        ordinary = [n for n, kind in objects if kind=='table']
        inv = text('database/inventory.md')
        rel = text('database/relations.md')
        decisions = text('database/decisions.md')
        cols = 0
        links = 0
        refs = 0
        for name in ordinary:
            require(f'<a id="{name}">' in inv, '缺少表 '+name)
            short = name[len('echo_agent_'):]
            require(f'| {short} |' in decisions, '缺少取舍 '+name)
            require(f'n_{short}["{short}"]' in rel, '图中缺表 '+name)
            info = con.execute('select name from pragma_table_info(?)',(name,)).fetchall()
            section = inv.split(f'<a id="{name}">',1)[1].split('<a id="',1)[0]
            for col, in info:
                require('| '+chr(96)+col+chr(96)+' |' in section, f'{name} 缺列 {col}')
            cols += len(info)
            fks=defaultdict(list)
            for i, seq, parent, col, dst, upd, action, _ in con.execute('select * from pragma_foreign_key_list(?) order by id,seq',(name,)):
                fks[(i,parent)].append(col)
            for (_,parent),fields in fks.items():
                links += 1
                refs += int(parent=='echo_agent_content_blob')
                edge = f'n_{short} -->|"{",".join(fields)}"| n_{parent[11:]}'
                require(edge in rel, '缺 FK '+edge)
        require((cols,links,refs)==(303,52,33), 'DDL 细项变化')
        counts = dict(con.execute("select sql is null,count(*) from sqlite_schema where type='index' group by sql is null"))
        require(counts == {0:43,1:48}, '检查环境自动索引 '+str(counts))
        require(con.execute("select count(*) from sqlite_schema where type='trigger'").fetchone()==(2,), '触发器')
        require(con.execute("pragma integrity_check").fetchall()==[('ok',)] and
                not con.execute('pragma foreign_key_check').fetchall(), 'DDL 自检失败')
        print('Echo 格式 11 普通表 39，字段',cols,'外键组',links,'直达内容池',refs)
    finally:
        con.close()


def check_sources(root, source):
    for repo, head in source['heads'].items():
        path=root if repo=='.' else safe(root,repo)
        observed = subprocess.check_output(['git','-C',str(path),'rev-parse','HEAD'], text=True).strip()
        if observed != head:
            print('版本变化', repo, head, observed)
        require(head in text('validation/baseline.md'), '来源未登记 '+head)
    drift=[]
    for rel, digest in source['sha256'].items():
        f=safe(root,rel)
        if not f.is_file() or hashlib.sha256(f.read_bytes()).hexdigest()!=digest:
            drift.append(rel)
    require(not drift, '来源文件已变化 '+str(drift))
    print('设计锚点',len(source['sha256']),'份文件哈希一致（Git HEAD 变化另列）')


def check_graph(plan, source, root):
    data=re.search(r'<script id="model" type="application/json">(.*?)</script>',text('parallel/board.html'),re.S)
    require(data and json.loads(data.group(1))==plan, '排期图与 work.json 不一致')
    cards=plan['tasks']
    idx={t['id']:t for t in cards}
    require(len(idx)==len(cards)==43,'卡号重复或缺失')
    require(len(plan["roles"])==9 and len(plan['contracts'])==12 and len(plan['tests'])==16,'清单缺失')
    require(set(plan['roles'])=={t['owner'] for t in cards},'无任职组或未知组')
    require(set(plan['groups'])=={g for t in cards for g in t['files']},'空组或无定义组')
    examples=read('contracts/examples.json')['cases']
    require(len(examples)==24 and len({e['id'] for e in examples})==24,'样例数量或编号')
    for k,c in plan['contracts'].items():
        require(c['owner'] in plan['roles'] and set(c['consumers'])<=plan['roles'].keys(),k)
        require(k in idx[c['prove']]['contracts'], '核对卡缺合同 '+k)
        require(any(k in idx[a]['contracts'] for a in c['inputs']), '无人提出 '+k)
        require(f'<a id="{k.lower()}">' in text('contracts/interfaces.md'),k)
        require({e['id'] for e in examples if e['contract']==k}=={k+'-ok',k+'-guard'},k)
    for e in examples:
        require(e['input'] and e['expected'] and e['test'] in plan['tests'],e['id'])
    for case in plan['tests']:
        require(f'<a id="{case.lower()}">' in text('validation/matrix.md') and
                any(case in t['tests'] for t in cards),case)
    owners={}
    groups={}
    for g,spec in plan['groups'].items():
        groups[g]=set()
        for item in spec['files']:
            p=item['path']
            require(item['new'] or p in source['sha256'], '缺源哈希 '+p)
            require(p in text('parallel/ownership.md'), '缺路径 '+p)
            absolute=key(safe(root or BASE,p))
            require(absolute not in owners,'路径重叠 '+p)
            owners[absolute]=g
            groups[g].add(absolute)
    phase_budget={'00':[1,2],'01':[3,4],'02':[3,5],'03':[3,5],'04':[5,8],'05':[5,8],
                  '06':[4,6],'07':[4,6],'08':[4,6],'09':[3,5],'X':[1,1]}
    for phase,expected in phase_budget.items():
        require([sum(t['days'][i] for t in cards if t['phase']==phase) for i in range(2)]==expected,phase)
    require(plan['days']==[sum(t['days'][i] for t in cards) for i in range(2)]==[36,56],'预算不符')
    by_wave=defaultdict(set)
    cp={}
    reachable=set()
    for t in sorted(cards,key=lambda c:c['wave']):
        k=t['id']
        require(t['status']=='planned' and t['steps'] and t['accept'] and t['rollback'],k)
        require(0<t['days'][0]<=t['days'][1] and t['phase'] in phase_budget,k)
        require(all(idx[dep]['wave']<t['wave'] for dep in t['needs']),'同批依赖或有环 '+k)
        require(set(t['next'])=={c['id'] for c in cards if k in c['needs']},'后继不一致 '+k)
        require(set(t['contracts'])<=plan['contracts'].keys() and set(t['tests'])<=plan['tests'].keys(),k)
        require(all(plan['groups'][g]['owner']==t['owner'] for g in t['files']),'跨组写入 '+k)
        require(t['owner'] not in by_wave[t['wave']],'同批组冲突 '+k)
        by_wave[t['wave']].add(t['owner'])
        cp[k]=[max((cp[n][i] for n in t['needs']),default=0)+t['days'][i] for i in range(2)]
        page=text('plans/plan_'+t['phase']+'.md')
        require(f'<a id="{k.lower()}">' in page and t['title'] in page and
                all(a in page for a in t['steps']+[t['accept'],t['rollback']]),'工作卡不一致 '+k)
    queue=['09c']
    while queue:
        k=queue.pop()
        if k not in reachable:
            reachable.add(k)
            queue.extend(idx[k]['needs'])
    require(reachable==set(idx),'未接入最终验证的任务 '+str(set(idx)-reachable))
    print('43 卡，36～56 人日，9 组，',len(owners),'个唯一路径，批次',len(by_wave),
          '最大并行',max(map(len,by_wave.values())),'依赖下界',cp['09c'])
    print('合同 12，离线样例 24，验收场景 16。离线检查不签署运行结果。')
    return idx, groups


def candidates(idx,groups,root,board):
    require(board.get('baseline','R01')=='R01','非 R01 登记表')
    done=set(board.get('completed',[]))
    require(len(done)==len(board.get('completed',[])), '完成卡重复')
    require(done<=idx.keys(),'未知完成卡')
    for k in done:
        require(set(idx[k]['needs'])<=done,'前置未交付 '+k)
    active={}
    blocked={x['id'] for x in board.get('blocked',[])}
    require(blocked<=idx.keys() and not (blocked & done),'阻塞列表错误')
    busy=set()
    for row in board.get('readers',[]):
        if row.get('exit') is None:
            require(row['inputPaths'],'缺少读取范围')
            busy.update(key(safe(root or BASE,p)) for p in row['inputPaths'])
    def intersects(p):
        return any(p==a or p.startswith(a+'/') or a.startswith(p+'/') for a in busy)
    for a in board.get('active',[]):
        t=idx[a['id']]
        require(t['owner'] not in active and a['id'] not in done|blocked and set(t['needs'])<=done,'不能并派 '+a['id'])
        require(a['instance'] and a['instance'] not in active.values(),'同一执行者冲突')
        require(set(a['contracts'])==set(t['contracts']), '接口未对齐 '+a['id'])
        require(t['wave']>=3 or not a['writePaths'] or t['owner']=='I' and set(a['writePaths'])<=set([
            'docs/supreme/specs/2026-12-18-Echo专项架构治理/progress.md',
            'docs/supreme/specs/2026-12-18-Echo专项架构治理/parallel/active.json']), '规划期禁止写生产路径')
        allowed=set().union(*(groups[g] for g in t['files']))
        for rel in a['writePaths']:
            p=key(safe(root or BASE,rel))
            require(p in allowed and not intersects(p),'路径越界或读写冲突 '+rel)
        active[t['owner']]=a['instance']
    chosen=set(active)
    ready=[]
    for t in sorted(idx.values(),key=lambda c:(c['wave'],c['id'])):
        if t['id'] in done|blocked or t['owner'] in chosen or not set(t['needs'])<=done:
            continue
        if t['wave']>=3 and any(intersects(p) for g in t['files'] for p in groups[g]):
            continue
        ready.append(t['id']+'·'+t['owner'])
        chosen.add(t['owner'])
    print('可选任务（仍须核对在途进程、实际路径与资源）',', '.join(ready) or '无')


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path,help='可选的 lp-agent 根目录，额外检查源文件')
    group=ap.add_mutually_exclusive_group()
    group.add_argument('--done',default='',help='模拟完成卡，逗号分隔')
    group.add_argument('--board',type=Path,help='只读协调清单')
    opt=ap.parse_args()
    try:
        base=opt.root.resolve() if opt.root else None
        check_links()
        check_db()
        src=read("validation/source.json")
        if base:
            check_sources(base,src)
        index, paths=check_graph(read("parallel/work.json"),src,base)
        board=(json.loads(opt.board.read_text(encoding='utf-8')) if opt.board
               else {'completed':[v.strip() for v in opt.done.split(',') if v.strip()]})
        candidates(index, paths, base, board)
        if opt.board and len(board.get('completed', [])) == len(index):
            require(not board.get('active') and not board.get('blocked'), '完成清单仍有在途或阻塞卡')
            cards = board.get('recovery', {}).get('cards')
            if cards is not None:
                require(set(cards)==set(index) and all(c['status']=='completed' for c in cards.values()), '恢复台账与完成清单不一致')
            print('已登记本地完成卡', len(index), '。外部资格另查交付记录。')
    except (OSError,KeyError,ValueError,TypeError,sqlite3.Error,subprocess.SubprocessError) as exc:
        print('检查未通过',str(exc),file=sys.stderr)
        sys.exit(1)
