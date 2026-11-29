"""Windows에서 연결 값과 진행 기록의 동일 DB 저장을 관측한다. 제품 구현이 아니다."""

from contextlib import closing
import hashlib
import json
import os
from pathlib import Path
import platform
import sqlite3
import statistics
import subprocess
import sys
import time
import unittest

SOURCE = Path(sys.argv[1]).resolve()
WORK = Path(sys.argv[2]).resolve()
sys.path.insert(0, str(SOURCE))
from oneploom.project import Problem
from oneploom.storage import transaction

DB_ID = "connection-probe"
OLD = "C:/Wiki/old"
NEW = "D:/Wiki/new"
OBSERVATIONS = {}


def tx(path, *, write=False):
    return transaction(path, db_id=DB_ID, schema_version=1, write=write)


def prepare(path):
    # 별도 합성 DB다. 이 DDL은 제품 schema.sql 또는 안전한 최초 생성 구현을 대신하지 않는다.
    with path.open("xb"):
        pass
    with closing(sqlite3.connect(path, autocommit=True)) as db:
        db.execute("PRAGMA journal_mode=DELETE")
        db.execute("CREATE TABLE metadata(singleton, db_id, schema_version)")
        db.execute("INSERT INTO metadata VALUES(1, ?, 1)", (DB_ID,))
        db.execute("CREATE TABLE connection(singleton INTEGER PRIMARY KEY CHECK(singleton=1), revision INTEGER NOT NULL, wiki TEXT NOT NULL)")
        db.execute("INSERT INTO connection VALUES(1, 0, ?)", (OLD,))
        db.execute("CREATE TABLE changes(id TEXT PRIMARY KEY, expected_revision INTEGER NOT NULL, target TEXT NOT NULL, status TEXT NOT NULL CHECK(status IN ('approved','applied','cancelled')), applied_revision INTEGER)")
        # 프로세스 종료 때 실제 journal 복구가 필요한 입력을 만들기 위한 합성 데이터다.
        db.execute("CREATE TABLE payload(id INTEGER PRIMARY KEY, data BLOB)")
        db.executemany("INSERT INTO payload VALUES(?, ?)", [(i, b'a' * 65536) for i in range(8)])


def plan(path, identifier, target=NEW, expected=0):
    with tx(path, write=True) as db:
        db.execute("INSERT INTO changes VALUES(?, ?, ?, 'approved', NULL)", (identifier, expected, target))


def apply_sql(db, identifier):
    row = db.execute("SELECT expected_revision, target, status, applied_revision FROM changes WHERE id=?", (identifier,)).fetchone()
    if row[2] == "applied":
        return "already_applied"
    if row[2] != "approved":
        raise ValueError("not_approved")
    changed = db.execute("UPDATE connection SET wiki=?, revision=revision+1 WHERE singleton=1 AND revision=?", (row[1], row[0]))
    if changed.rowcount != 1:
        raise ValueError("changed_connection")
    db.execute("UPDATE changes SET status='applied', applied_revision=? WHERE id=?", (row[0]+1, identifier))
    return "applied"


def rows(path, *, write=False):
    with tx(path, write=write) as db:
        return {
            "connection": db.execute("SELECT revision, wiki FROM connection").fetchall(),
            "changes": db.execute("SELECT id, status, applied_revision FROM changes ORDER BY id").fetchall(),
        }


def child(phase):
    path = WORK / "state.db"
    with tx(path, write=True) as db:
        apply_sql(db, "change")
        if phase == "before_commit":
            db.execute("PRAGMA cache_size=1")
            db.execute("UPDATE payload SET data=zeroblob(65536)")
            (WORK / "ready.json").write_text(json.dumps({"phase": phase}), encoding="utf-8")
            sys.stdin.readline()
    if phase == "after_commit":
        (WORK / "ready.json").write_text(json.dumps({"phase": phase}), encoding="utf-8")
        sys.stdin.readline()


class ConnectionStorageTests(unittest.TestCase):
    def setUp(self):
        self.root = WORK / self._testMethodName
        self.root.mkdir()
        self.path = self.root / "state.db"
        prepare(self.path)

    def test_connection_and_result_commit_together(self):
        plan(self.path, "change")
        before = self.path.stat()
        with tx(self.path, write=True) as db:
            self.assertEqual(apply_sql(db, "change"), "applied")
        self.assertEqual(rows(self.path), {"connection": [(1, NEW)], "changes": [("change", "applied", 1)]})
        self.assertEqual((before.st_dev, before.st_ino), (self.path.stat().st_dev, self.path.stat().st_ino))

    def test_cancel_before_commit_preserves_old_value_and_plan(self):
        plan(self.path, "change")
        with self.assertRaises(KeyboardInterrupt):
            with tx(self.path, write=True) as db:
                apply_sql(db, "change")
                raise KeyboardInterrupt()
        self.assertEqual(rows(self.path), {"connection": [(0, OLD)], "changes": [("change", "approved", None)]})

    def test_record_constraint_failure_rolls_back_connection(self):
        plan(self.path, "change")
        with self.assertRaises(Problem) as caught:
            with tx(self.path, write=True) as db:
                db.execute("UPDATE connection SET wiki=?, revision=1", (NEW,))
                db.execute("UPDATE changes SET status='unknown'")
        self.assertEqual(caught.exception.reason, "state_constraint_failed")
        self.assertEqual(rows(self.path)["connection"], [(0, OLD)])
        self.assertEqual(rows(self.path)["changes"], [("change", "approved", None)])

    def test_stale_plan_cannot_overwrite_a_new_connection(self):
        plan(self.path, "first")
        plan(self.path, "stale", target="E:/Wiki/other")
        with tx(self.path, write=True) as db:
            apply_sql(db, "first")
        with self.assertRaisesRegex(ValueError, "changed_connection"):
            with tx(self.path, write=True) as db:
                apply_sql(db, "stale")
        self.assertEqual(rows(self.path), {"connection": [(1, NEW)], "changes": [("first", "applied", 1), ("stale", "approved", None)]})

    def test_replay_does_not_restore_an_old_target(self):
        plan(self.path, "first")
        with tx(self.path, write=True) as db:
            apply_sql(db, "first")
        plan(self.path, "second", target="E:/Wiki/current", expected=1)
        with tx(self.path, write=True) as db:
            apply_sql(db, "second")
        with tx(self.path, write=True) as db:
            self.assertEqual(apply_sql(db, "first"), "already_applied")
        self.assertEqual(rows(self.path)["connection"], [(2, "E:/Wiki/current")])

    def kill_at(self, phase):
        plan(self.path, "change")
        process = subprocess.Popen([sys.executable, "-B", "-X", "utf8", str(Path(__file__).resolve()), str(SOURCE), str(self.root), "--child", phase], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        deadline = time.monotonic() + 15  # 합성 자식 프로세스의 준비 대기이며 제품 실행 제한이 아니다.
        try:
            while not (self.root / "ready.json").exists():
                if process.poll() is not None:
                    _, error = process.communicate()
                    self.fail(error.decode("utf-8", errors="replace"))
                if time.monotonic() >= deadline:
                    self.fail("child did not reach the planned interruption point")
                time.sleep(0.02)
            journal = self.path.with_name("state.db-journal")
            journal_header = journal.read_bytes()[:8].hex() if journal.exists() else None
            process.kill()
            process.communicate(timeout=10)
            return journal_header
        finally:
            if process.poll() is None:
                process.kill()
                process.communicate(timeout=10)

    def test_process_death_before_commit_requires_hot_journal_recovery(self):
        header = self.kill_at("before_commit")
        self.assertIsNotNone(header)
        self.assertNotEqual(header, "0000000000000000")
        with self.assertRaises(Problem) as caught:
            rows(self.path)
        self.assertEqual(caught.exception.reason, "state_database_failed")
        cause = caught.exception.__cause__
        OBSERVATIONS["hot_journal_read"] = {"reason": caught.exception.reason, "sqlite_errorname": getattr(cause, "sqlite_errorname", None), "header": header}
        self.assertEqual(rows(self.path, write=True), {"connection": [(0, OLD)], "changes": [("change", "approved", None)]})
        self.assertEqual(rows(self.path)["connection"], [(0, OLD)])
        with tx(self.path) as db:
            self.assertEqual(db.execute("PRAGMA integrity_check").fetchall(), [("ok",)])

    def test_process_death_after_commit_keeps_both_values(self):
        self.assertIsNone(self.kill_at("after_commit"))
        self.assertEqual(rows(self.path), {"connection": [(1, NEW)], "changes": [("change", "applied", 1)]})

    def test_cancelled_plan_is_not_automatically_applied(self):
        plan(self.path, "change")
        with tx(self.path, write=True) as db:
            db.execute("UPDATE changes SET status='cancelled'")
        with self.assertRaisesRegex(ValueError, "not_approved"):
            with tx(self.path, write=True) as db:
                apply_sql(db, "change")
        self.assertEqual(rows(self.path)["connection"], [(0, OLD)])

    def test_read_timings_and_preserved_bytes(self):
        before = hashlib.sha256(self.path.read_bytes()).hexdigest()
        measurements = []
        for _ in range(100):
            started = time.perf_counter_ns()
            self.assertEqual(rows(self.path)["connection"], [(0, OLD)])
            measurements.append((time.perf_counter_ns() - started) / 1_000_000)
        self.assertEqual(hashlib.sha256(self.path.read_bytes()).hexdigest(), before)
        OBSERVATIONS["read_ms"] = {"count": len(measurements), "first": measurements[0], "median": statistics.median(measurements), "min": min(measurements), "max": max(measurements), "p95": sorted(measurements)[94]}


if __name__ == "__main__":
    if os.name != "nt":
        raise SystemExit("Run with native Windows Python.")
    if len(sys.argv) == 5 and sys.argv[3] == "--child":
        child(sys.argv[4])
    else:
        WORK.mkdir(exist_ok=False)
        result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ConnectionStorageTests))
        print(json.dumps({"python": platform.python_version(), "sqlite": sqlite3.sqlite_version, "os": platform.platform(), "tests": result.testsRun, "failures": len(result.failures), "errors": len(result.errors), "skipped": len(result.skipped), "observations": OBSERVATIONS, "probe_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(), "storage_sha256": hashlib.sha256((SOURCE / 'oneploom/storage.py').read_bytes()).hexdigest()}, ensure_ascii=False, indent=2))
        raise SystemExit(0 if result.wasSuccessful() else 1)
