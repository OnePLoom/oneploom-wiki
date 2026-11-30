"""새 DB 파일 보호와 SQLite의 공존을 Windows 사본에서 확인한다. 제품 초기화기가 아니다."""

from contextlib import contextmanager, closing
from pathlib import Path
import json
import os
import sqlite3
import subprocess
import sys
import tempfile
import unittest

CODE = Path(sys.argv[1]).resolve()
WIKI = Path(sys.argv[2]).resolve()
sys.path.insert(0, str(CODE))

from oneploom.files import candidate_file, checked_stream, check_file_path, file_api, protected_parents
from oneploom.project import Problem
from oneploom.storage import transaction
from candidate import create_handle

OBSERVED = {}


@contextmanager
def reserved_file(path):
    check_file_path(path)
    api = file_api()
    with protected_parents(api, path) as parent:
        handle = create_handle(parent, path.name)
        with checked_stream(api, handle, path) as stream:
            identity = (os.fstat(stream.fileno()).st_dev, os.fstat(stream.fileno()).st_ino)
            yield stream
            assert (path.stat().st_dev, path.stat().st_ino) == identity


def open_new(path):
    db = sqlite3.connect(path.as_uri() + '?mode=rw', uri=True, autocommit=True, timeout=0)
    try:
        db.execute('PRAGMA foreign_keys=ON')
        assert db.execute('PRAGMA foreign_keys').fetchone() == (1,)
        assert db.execute('PRAGMA journal_mode=DELETE').fetchone() == ('delete',)
        db.execute('PRAGMA synchronous=EXTRA')
        assert db.execute('PRAGMA synchronous').fetchone() == (3,)
        db.execute('BEGIN IMMEDIATE')
        assert db.execute('SELECT name FROM sqlite_master').fetchall() == []
        return db
    except BaseException:
        db.close()
        raise


def initialize(db):
    # 설계 전체 DDL과 제품의 추가 관계를 같은 트랜잭션에서 확인한다.
    for source in (WIKI / 'design/workflow/schema.sql', CODE / 'oneploom/connection.sql',
                   CODE / 'oneploom/plan_decisions.sql'):
        statement = ''
        for line in source.read_text(encoding='utf-8').splitlines(keepends=True):
            statement += line
            if sqlite3.complete_statement(statement):
                db.execute(statement)
                statement = ''
        assert not statement.strip()
    db.execute("INSERT INTO metadata VALUES(1, 1, 'creation-probe')")
    db.execute("INSERT INTO tasks(id,target_json,request_json,created_at) VALUES"
               "('setup', '{}', '{}', '2026-01-01T00:00:00Z')")
    assert db.execute('PRAGMA foreign_key_check').fetchall() == []


def child(mode, path):
    with reserved_file(path):
        if mode == 'reserve':
            os._exit(21)
        with closing(open_new(path)) as db:
            initialize(db)
            if mode == 'before':
                os._exit(22)
            db.execute('COMMIT')
            os._exit(23)


class CreationProbe(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix='oneploom-db-create-')
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve()
        self.path = self.root / '새 기록 # 10%.db'

    def assert_not_ready(self):
        with self.assertRaises(Problem):
            with transaction(self.path, db_id='creation-probe', schema_version=1):
                self.fail('incomplete DB was accepted')

    def test_existing_exclusive_candidate_blocks_sqlite(self):
        with candidate_file(self.path):
            with self.assertRaises(sqlite3.OperationalError) as caught:
                with closing(sqlite3.connect(self.path.as_uri() + '?mode=rw', uri=True, timeout=0)):
                    pass
            OBSERVED['exclusive_candidate'] = caught.exception.sqlite_errorname
        self.assertEqual(self.path.stat().st_size, 0)

    def test_shared_guard_and_full_schema_commit(self):
        with reserved_file(self.path):
            with closing(open_new(self.path)) as db:
                initialize(db)
                db.execute('COMMIT')
        with transaction(self.path, db_id='creation-probe', schema_version=1) as db:
            self.assertEqual(db.execute('SELECT id FROM tasks').fetchall(), [('setup',)])
            self.assertEqual(db.execute('PRAGMA quick_check').fetchall(), [('ok',)])
            self.assertEqual(db.execute('PRAGMA foreign_key_check').fetchall(), [])
            OBSERVED['tables'] = len(db.execute("SELECT name FROM sqlite_master WHERE type='table'").fetchall())

    def test_existing_empty_text_database_and_directory_preserved(self):
        for kind in ('empty', 'text', 'database', 'directory'):
            with self.subTest(kind=kind):
                path = self.root / kind
                if kind == 'directory':
                    path.mkdir()
                elif kind == 'database':
                    with closing(sqlite3.connect(path, autocommit=True)) as db:
                        db.execute('CREATE TABLE original(value)')
                else:
                    path.write_bytes(b'' if kind == 'empty' else b'original text')
                before = path.read_bytes() if path.is_file() else None
                with self.assertRaises(Problem):
                    with reserved_file(path):
                        self.fail('existing target accepted')
                self.assertEqual(path.read_bytes() if path.is_file() else None, before)

    def test_second_creator_and_rename_are_rejected(self):
        source = """
import json, sys
from pathlib import Path
p=Path(sys.argv[1]); results={}
for action in ('rename','unlink'):
    try:
        p.rename(p.with_suffix('.moved')) if action=='rename' else p.unlink()
    except OSError as e: results[action]=e.winerror
    else: results[action]='unexpected success'
print(json.dumps(results))
"""
        with reserved_file(self.path):
            with self.assertRaises(Problem):
                with reserved_file(self.path):
                    self.fail('second creator accepted')
            r = subprocess.run([sys.executable, '-B', '-c', source, str(self.path)],
                               capture_output=True, text=True, check=True, timeout=30)
            result = json.loads(r.stdout)
            self.assertTrue(all(type(v) is int for v in result.values()), result)
            OBSERVED['rename_delete'] = result

    def test_sqlite_writer_lock_is_still_effective(self):
        source = """
import sqlite3,sys
try:
    with sqlite3.connect(sys.argv[1],autocommit=True,timeout=0) as db:
        db.execute('BEGIN IMMEDIATE')
except sqlite3.Error as e: print(e.sqlite_errorname)
else: raise AssertionError('second writer acquired transaction')
"""
        with reserved_file(self.path):
            with closing(open_new(self.path)) as db:
                initialize(db)
                r = subprocess.run([sys.executable, '-B', '-c', source, str(self.path)],
                                   capture_output=True, text=True, check=True, timeout=30)
                self.assertEqual(r.stdout.strip(), 'SQLITE_BUSY')
                db.execute('COMMIT')

    def test_failure_during_schema_setup_rolls_back_all_relations(self):
        with reserved_file(self.path):
            with closing(open_new(self.path)) as db:
                initialize(db)
                with self.assertRaises(sqlite3.IntegrityError):
                    db.execute("INSERT INTO metadata VALUES(1,1,'duplicate')")
                db.execute('ROLLBACK')
                self.assertEqual(db.execute('SELECT name FROM sqlite_master').fetchall(), [])
        self.assert_not_ready()

    def test_process_exit_at_three_initialization_boundaries(self):
        for mode, exit_code in (('reserve', 21), ('before', 22), ('after', 23)):
            with self.subTest(mode=mode):
                self.path = self.root / (mode + '.db')
                r = subprocess.run([sys.executable, '-B', '-X', 'utf8', str(Path(__file__)),
                                    str(CODE), str(WIKI), '--child', mode, str(self.path)],
                                   capture_output=True, text=True, timeout=30)
                self.assertEqual(r.returncode, exit_code, r.stderr)
                if mode != 'after':
                    self.assert_not_ready()
                    # 소유가 명확한 시험 DB만 rw로 열어 journal 복구 후 실제 관계를 대조한다.
                    with closing(sqlite3.connect(self.path.as_uri() + '?mode=rw', uri=True, autocommit=True)) as db:
                        self.assertEqual(db.execute('SELECT name FROM sqlite_master').fetchall(), [])
                else:
                    with transaction(self.path, db_id='creation-probe', schema_version=1) as db:
                        self.assertEqual(db.execute('SELECT id FROM tasks').fetchall(), [('setup',)])
                with self.assertRaises(Problem):
                    with reserved_file(self.path):
                        self.fail('leftover was overwritten')
                OBSERVED['exit_' + mode] = {'exit': r.returncode, 'ready': mode == 'after'}

    def test_raw_file_access_and_new_hardlink_remain_possible(self):
        with reserved_file(self.path):
            # SQLite 접근을 허용하므로 비협력적인 원시 파일 쓰기까지 차단하는 보호가 아니다.
            with self.path.open('r+b') as raw:
                raw.write(b'owned test bytes')
            alias = self.root / 'alias.db'
            os.link(self.path, alias)
            self.assertEqual(alias.read_bytes(), b'owned test bytes')
            OBSERVED['limits'] = ['raw_file_write_possible', 'new_hardlink_possible']


if __name__ == '__main__':
    if len(sys.argv) > 3 and sys.argv[3] == '--child':
        child(sys.argv[4], Path(sys.argv[5]))
    else:
        suite = unittest.defaultTestLoader.loadTestsFromTestCase(CreationProbe)
        result = unittest.TextTestRunner(verbosity=2).run(suite)
        print(json.dumps({'tests': result.testsRun, 'failures': len(result.failures),
                          'errors': len(result.errors), 'skipped': len(result.skipped),
                          'sqlite_version': sqlite3.sqlite_version, 'observed': OBSERVED}, ensure_ascii=False))
        sys.exit(not result.wasSuccessful())
