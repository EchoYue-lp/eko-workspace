"""仅用本目录的 SQL 及虚构数据验证结构和查询。不会打开工作区数据库。"""
import hashlib
import json
from pathlib import Path
import re
import sqlite3

HERE = Path(__file__).resolve().parent
DB = HERE.parent / "database"
SQL = json.loads((HERE / "queries.json").read_text(encoding="utf-8"))


def require(condition, label):
    if not condition:
        raise ValueError(label)


def setup():
    con = sqlite3.connect(":memory:")
    con.execute("PRAGMA temp_store=MEMORY")
    con.executescript((DB / "format-11.sql").read_text(encoding="utf-8"))
    require(con.execute("pragma foreign_keys").fetchone() == (1,), "需要外键")
    return con


def fixture(con):
    con.execute("INSERT INTO echo_agent_content_blob VALUES('id','json',?,2,?)",
                (b"{}", hashlib.sha256(b"{}").digest()))
    con.execute("INSERT INTO echo_agent_conversation(conversation_id,epoch,head) VALUES ('c',1,9999)")
    con.executemany("""INSERT INTO echo_agent_message(conversation_id,epoch,message_key,role,
        canonical_ordinal,inline_payload,dialogue_visible,internal_display,body_requires_confirmation)
        VALUES ('c',1,?,'user',?,x'7b7d',1,0,0)""", ((str(i), i) for i in range(10000)))
    con.executemany("""INSERT INTO echo_agent_task_run
        VALUES(?,'global',?,?,1,zeroblob(8),'id',zeroblob(8),'id',?,?)""",
        ((str(i), 'cron:'+str(i), 'completed' if i%30 else 'running',
          str(10000+i), str(10000+i)) for i in range(10000)))
    con.executescript("""
        INSERT INTO echo_agent_task_record
          SELECT run_id,'fold_residual','current','settled',zeroblob(8),'id' FROM echo_agent_task_run;
        INSERT INTO echo_agent_schedule
          SELECT 'global',run_id,'g',zeroblob(8),1,0,created_at,'id'
          FROM echo_agent_task_run WHERE rowid%100=0;
        INSERT INTO echo_agent_memory_kv_head
          SELECT 's',run_id,zeroblob(8),1,NULL FROM echo_agent_task_run;
        INSERT INTO echo_agent_memory_kv
          SELECT scope_id,key,semantic_revision,'id','2026-01-01' FROM echo_agent_memory_kv_head;
        INSERT INTO echo_agent_memory_kv_fts(rowid,scope_id,namespace,storage_key,value_content_id,content)
          SELECT rowid,scope_id,'m',key,value_content_id,'example data' FROM echo_agent_memory_kv;
    """)
    con.executemany("INSERT INTO echo_agent_content_blob VALUES(?,'text',?,?,?)",
        ((f'example{i}', str(i).encode(), len(str(i)), hashlib.sha256(str(i).encode()).digest())
         for i in range(10000)))
    con.execute("ANALYZE")
    con.commit()


def explain(con, name, query, args):
    print(name, " | ".join(r[-1] for r in con.execute("EXPLAIN QUERY PLAN "+query, args)))
    return con.execute(query, args).fetchall()


def queries(con):
    tail = " ORDER BY r.created_at DESC,r.run_id DESC LIMIT ?"
    full = explain(con, '当前查所有运行', SQL['task_base']+tail, ('global',-1))
    one = SQL['task_base']+" AND r.conversation_id=?"+tail
    hit = explain(con,'按会话查运行',one,('global','cron:905',2))
    require([r for r in full if r[2]=='cron:905']==hit and len(hit)==1, "定位不一致")
    print("SQL 返回行数",len(full),len(hit))
    require(not explain(con,'终态恢复',SQL['terminal_recovery'],('global',)), "预期无未结算者")
    require(len(explain(con,'历史页',SQL['dialogue'],('c',1,4000,50,0,None,1)))==50,"历史页")
    require(len(explain(con,'到期页',SQL['due'],('global','15000',30)))==30,"调度页")
    original = SQL["fts_delete"]
    candidate = original+" AND rowid=(SELECT rowid FROM echo_agent_memory_kv WHERE scope_id=?1 AND key=?2)"
    for label, query in [('原删除',original), ('定位行号',candidate)]:
        con.execute("SAVEPOINT fts")
        steps = [0]
        def tick():
            steps[0] += 1
            return 0
        con.set_progress_handler(tick,1)
        n = con.execute(query,('s','953')).rowcount
        con.set_progress_handler(None,0)
        require(n==1, "删除数量")
        print(label, 'FTS5 逻辑删除行',n,'SQLite VM 回调次数',steps[0])
        con.execute("ROLLBACK TO fts")
        con.execute("RELEASE fts")


def recovery(con):
    for key,status in [('ok','completed'),('miss','failed'),('admitted','failed'),('settled','failed')]:
        con.execute("""INSERT INTO echo_agent_task_run
           VALUES(?,'global','ct',?,1,zeroblob(8),'id',zeroblob(8),'id','2099','2099')""",(key,status))
        con.execute("INSERT INTO echo_agent_task_record VALUES(?,'admission',?,'notification',zeroblob(8),'id')",(key,key))
    for key,status in [('admitted','persisted'), ('settled','turn_settled')]:
        con.execute("INSERT INTO echo_agent_delivery VALUES('global',?,'t',?,zeroblob(8),NULL,NULL,'id','2099')",(key,status))
    found = sorted(row[0] for row in con.execute(SQL['pending_notice'],('global',)))
    require(found==['admitted','ok'], "格式 11 的筛选已变化")
    print("现有恢复 SQL 选中", found, "未选中 miss 和 settled")


def check_shapes(con):
    # 直写用例故意省略领域验证，只测 SQL 层。
    con.execute("SAVEPOINT shape")
    for rid in ('ok','miss'):
        con.execute("INSERT INTO echo_agent_task_record VALUES(?,'agent_invocation','dup','settled',zeroblob(8),'id')",(rid,))
        con.execute("INSERT INTO echo_agent_task_run VALUES(NULL,'global','c','completed',1,zeroblob(8),'id',zeroblob(8),'id','2099','2099')")
    nulls = con.execute('SELECT count(*) FROM echo_agent_task_run WHERE run_id IS NULL').fetchone()[0]
    print("直写 NULL 主键数", nulls, "同调用 ID 跨 Run 行数",
          con.execute("SELECT count(*) FROM echo_agent_task_record WHERE record_id='dup'").fetchone()[0])
    require(nulls==2 and not con.execute("pragma foreign_key_check").fetchall(), "约束复查")
    con.execute("ROLLBACK TO shape")
    con.execute("RELEASE shape")
    con.execute("""UPDATE echo_agent_message SET inline_payload=? WHERE canonical_ordinal=0""",
                (b'{"tool_argument_refs":["example1"]}',))
    con.execute("DELETE FROM echo_agent_content_blob WHERE content_id='example1'")
    require(not con.execute("pragma foreign_key_check").fetchall(),"逻辑引用对照")
    print("仅 JSON 引用的块删除后 FK 检查仍通过。合成载荷不验证 Rust 解码。")
    blocks = re.findall(r"(?s)" + chr(96)*3 + r"sql\n(.*?)" + chr(96)*3,
                        (DB/'proposals.md').read_text(encoding="utf-8"))
    require(len(blocks)==2, "候选 DDL 数量")
    for sql in blocks:
        con.executescript(sql)
    con.execute("""INSERT INTO echo_agent_schedule_notification
       VALUES('global','99','g','w','db','generation',zeroblob(8),'bound','feishu','id','2099')""")
    con.execute("INSERT INTO echo_agent_task_record VALUES('ok','agent_invocation','dup','settled',zeroblob(8),'id')")
    for sql in [
        "UPDATE echo_agent_schedule_notification SET state='cleared'",
        "UPDATE echo_agent_schedule_notification SET schedule_id='absent'",
        "INSERT INTO echo_agent_task_record VALUES('miss','agent_invocation','dup','settled',zeroblob(8),'id')",
    ]:
        try:
            con.execute(sql)
        except sqlite3.IntegrityError:
            continue
        raise ValueError("候选约束未拒绝反例")
    require(con.execute("pragma integrity_check").fetchall()==[("ok",)], "完整性")
    require(not con.execute("pragma foreign_key_check").fetchall(), "外键检查")
    print("候选 DDL 仅在内存验证，互斥、孤立绑定、重复调用三个反例已拒绝。")


def main():
    print('Python SQLite',sqlite3.sqlite_version,'合成结构测试，非产品验收')
    con=setup()
    try:
        tables=[r[0] for r in con.execute("select name from pragma_table_list where name like 'echo_agent_%' and type='table'")]
        print('普通表',len(tables),'字段',sum(len(con.execute('pragma table_info('+t+')').fetchall()) for t in tables))
        fixture(con)
        queries(con)
        recovery(con)
        check_shapes(con)
    finally:
        con.close()


if __name__ == "__main__":
    main()
