"""현재 계획에서 빠진 확인 계획의 단위 고정. 실제 생성기 구현 검사는 아니다."""
from contextlib import closing
from pathlib import Path
import json,sqlite3,sys,tempfile,unittest
CODE=Path(sys.argv[1]);WIKI=Path(sys.argv[2]);sys.path.insert(0,str(CODE))
from oneploom.plan_store import DecisionRequest,save_decisions
from oneploom.storage import transaction
SCHEMA=(WIKI/'design/workflow/schema.sql').read_text(encoding='utf8')
DECISIONS=(CODE/'oneploom/plan_decisions.sql').read_text(encoding='utf8')
CONNECTION=(CODE/'oneploom/connection.sql').read_text(encoding='utf8')
START=SCHEMA.index('CREATE VIEW published_plans')
VIEW=SCHEMA[START:SCHEMA.index(';',START)]
FIXED=VIEW+'\nUNION SELECT plan_id FROM plan_decisions;'
OBSERVED={}

class FreezeTests(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory(prefix='oneploom-freeze-');self.addCleanup(tmp.cleanup)
        self.path=Path(tmp.name).resolve()/'state.db'
        with closing(sqlite3.connect(self.path,autocommit=True)) as db:
            db.execute('PRAGMA foreign_keys=ON')
            for source in (SCHEMA,DECISIONS,CONNECTION):db.executescript(source)
            db.execute("INSERT INTO metadata VALUES(1,1,'freeze-test')")
            db.execute("INSERT INTO tasks(id,target_json,request_json,created_at) VALUES('task','{}','{}','2026-11-30T00:00:00Z')")
            db.execute("INSERT INTO plans(id,task_id,kind,reason,context_json,details_json,created_at) VALUES('plan','task','change','freeze probe','{}','{}','2026-11-30T00:00:00Z')")
    def tx(self):return transaction(self.path,db_id='freeze-test',schema_version=1,write=True)
    def current(self,db,value):db.execute('UPDATE tasks SET current_change_plan_id=?,revision=revision+1 WHERE id=?',(value,'task'))
    def confirm(self,db,decision='approved'):
        save_decisions(db,[DecisionRequest('decision','task','plan')],operation='wiki.connect',decision=decision,scope_hash='a'*64,evidence={'channel':'terminal','response':'y' if decision=='approved' else 'n'})
    def add_unit(self,db,name='late'):
        db.execute("INSERT INTO units VALUES('plan',?,'required','required','required','{}')",(name,))
    def patch_view(self,db):db.execute('DROP VIEW published_plans');db.execute(FIXED)
    def test_current_plan_is_already_frozen(self):
        with self.tx() as db:
            self.current(db,'plan')
            with self.assertRaises(sqlite3.IntegrityError):self.add_unit(db)
        OBSERVED['current_plan']='rejected'
    def test_existing_schema_allows_late_unit_after_reference_removed(self):
        with self.tx() as db:
            self.current(db,'plan');self.confirm(db);self.current(db,None)
            self.add_unit(db)
            self.assertEqual(db.execute("SELECT count(*) FROM units").fetchone(),(1,))
        OBSERVED['baseline_approved_after_reference_removed']='accepted; contract gap reproduced'
    def test_candidate_keeps_approved_plan_frozen(self):
        with self.tx() as db:
            self.patch_view(db);self.current(db,'plan');self.confirm(db);self.current(db,None)
            with self.assertRaises(sqlite3.IntegrityError):self.add_unit(db)
            self.assertEqual(db.execute('PRAGMA foreign_key_check').fetchall(),[])
        OBSERVED['candidate_approved_after_reference_removed']='rejected'
    def test_candidate_keeps_cancelled_plan_frozen(self):
        with self.tx() as db:
            self.patch_view(db);self.current(db,'plan');self.confirm(db,'cancelled');self.current(db,None)
            with self.assertRaises(sqlite3.IntegrityError):self.add_unit(db)
        OBSERVED['candidate_cancelled_after_reference_removed']='rejected'
    def test_candidate_does_not_freeze_unused_draft(self):
        with self.tx() as db:
            self.patch_view(db);self.add_unit(db)
            self.assertEqual(db.execute('SELECT count(*) FROM units').fetchone(),(1,))
        OBSERVED['candidate_unused_draft']='accepted'
    def test_candidate_preserves_previous_plan_rule(self):
        with self.tx() as db:
            self.patch_view(db)
            db.execute("INSERT INTO plans(id,task_id,kind,previous_id,reason,context_json,details_json,created_at) VALUES('next','task','change','plan','next','{}','{}','2026-11-30T00:00:00Z')")
            with self.assertRaises(sqlite3.IntegrityError):self.add_unit(db)
        OBSERVED['candidate_previous_plan']='rejected'
    def test_candidate_changes_rejected_for_existing_unit(self):
        with self.tx() as db:
            self.add_unit(db,'original');self.patch_view(db);self.current(db,'plan');self.confirm(db);self.current(db,None)
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("INSERT INTO changes(plan_id,change_id,unit_id,position,action,details_json) VALUES('plan','late','original',1,'modify','{}')")
            self.assertEqual(db.execute('SELECT count(*) FROM changes').fetchone(),(0,))
        OBSERVED['candidate_late_change']='rejected'

if __name__=='__main__':
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(FreezeTests))
    print(json.dumps({'tests':result.testsRun,'failures':len(result.failures),'errors':len(result.errors),'skipped':len(result.skipped),'sqlite':sqlite3.sqlite_version,'observed':OBSERVED},ensure_ascii=False))
    raise SystemExit(not result.wasSuccessful())
