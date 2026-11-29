from contextlib import closing
from pathlib import Path
import json, sqlite3, sys, tempfile
sys.path.insert(0, str(Path(sys.argv[1])))
from oneploom.plan_store import DecisionRequest, save_decisions
from oneploom.project import Problem
from oneploom.storage import transaction
code=Path(sys.argv[1]);wiki=Path(sys.argv[2]);checks=[]
with tempfile.TemporaryDirectory(prefix="oneploom-schema-") as tmp:
    path=Path(tmp)/"state.db"
    with closing(sqlite3.connect(path,autocommit=True)) as db:
        db.execute("PRAGMA foreign_keys=ON")
        db.executescript((wiki/"design/workflow/schema.sql").read_text(encoding="utf-8"))
        db.executescript((code/"oneploom/plan_decisions.sql").read_text(encoding="utf-8"))
        db.execute("INSERT INTO metadata VALUES(1,1,'schema-test')")
        for suffix in ("a","b"):
            db.execute("INSERT INTO tasks(id,target_json,request_json,created_at) VALUES(?, '{}', '{}', '2026-01-01T00:00:00Z')", ('task-'+suffix,))
            db.execute("INSERT INTO plans(id,task_id,kind,reason,context_json,details_json,created_at) VALUES(?,?,'change','schema compatibility','{}','{}','2026-01-01T00:00:00Z')",('plan-'+suffix,'task-'+suffix))
            db.execute("UPDATE tasks SET current_change_plan_id=?,revision=revision+1 WHERE id=?",('plan-'+suffix,'task-'+suffix))
    requests=[DecisionRequest('id-a','task-a','plan-a'),DecisionRequest('id-b','task-b','plan-b')]
    kwargs=dict(operation='wiki.connect',decision='approved',scope_hash='a'*64,evidence={'channel':'terminal','response':'y'})
    with transaction(path,db_id='schema-test',schema_version=1,write=True) as db:
        result=save_decisions(db,requests,**kwargs)
        assert db.execute('PRAGMA foreign_key_check').fetchall()==[]
    checks.append('candidate_schema_foreign_keys_and_two_plan_save')
    before=path.read_bytes()
    with transaction(path,db_id='schema-test',schema_version=1,write=True) as db: assert save_decisions(db,requests,**kwargs)==result
    assert before==path.read_bytes();checks.append('same_delivery_preserves_bytes')
    kwargs['decision']='cancelled';kwargs['evidence']={'channel':'terminal','response':'n'}
    with transaction(path,db_id='schema-test',schema_version=1,write=True) as db:
        save_decisions(db,[DecisionRequest('cancel-a','task-a','plan-a','id-a'),DecisionRequest('cancel-b','task-b','plan-b','id-b')],**kwargs)
    with transaction(path, db_id='schema-test', schema_version=1) as db:
        rows = db.execute('SELECT id, previous_id, decision FROM plan_decisions ORDER BY id').fetchall()
        assert rows == [('cancel-a', 'id-a', 'cancelled'), ('cancel-b', 'id-b', 'cancelled'),
                        ('id-a', None, 'approved'), ('id-b', None, 'approved')]
        assert db.execute('PRAGMA foreign_key_check').fetchall() == []
    checks.append('cancellation_preserves_original_decisions')
    kwargs['decision']='approved';kwargs['evidence']={'channel':'terminal','response':'y'}
    try:
        with transaction(path,db_id='schema-test',schema_version=1,write=True) as db: save_decisions(db,requests,**kwargs)
    except Problem as error: assert error.reason=='decision_changed'
    else: raise AssertionError('stale approval was reused')
    checks.append('stale_delivery_rejected')
print(json.dumps({'sqlite_version':sqlite3.sqlite_version,'checks':checks,'count':len(checks),'errors':[]},ensure_ascii=False))
