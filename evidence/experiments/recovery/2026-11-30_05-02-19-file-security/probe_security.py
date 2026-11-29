"""현재 후보 생성과 이전 백업 관측기를 연결해 보안 정보 보존을 관측한다.

제품 명령의 완료 검사가 아니다. 지정한 시험 폴더의 새 파일만 변경하며
원본/후보 및 원시 결과는 남긴다. OS 권한이나 사용자 설정은 변경하지 않는다.
"""

import ctypes
from ctypes import wintypes
import hashlib
import json
import msvcrt
import os
from pathlib import Path
import platform
import subprocess
import sys
import tempfile
import unittest

import security_flags as security

sys.path.insert(0, sys.argv[2])
import probe_metadata as metadata
from oneploom.files import candidate_file, protected_file
from oneploom import win32_constants as win32


observations = []
work = Path(sys.argv[3])
work.mkdir(exist_ok=True)


def restore_backup(handle, payload, record):
    """복사와 context 반환의 오류를 각각 보존한다. 첫 오류를 반환 오류로 덮지 않는다."""
    context = ctypes.c_void_p()
    buffer = ctypes.create_string_buffer(payload)
    size = wintypes.DWORD()
    ok = metadata.api.BackupWrite(handle, buffer, len(payload), ctypes.byref(size),
                                  False, True, ctypes.byref(context))
    error = None if ok else ctypes.get_last_error()
    record["restore"] = {"success": bool(ok), "winerror": error,
                         "written": size.value, "requested": len(payload)}
    aborted = metadata.api.BackupWrite(handle, None, 0, ctypes.byref(size),
                                       True, True, ctypes.byref(context))
    abort_error = None if aborted else ctypes.get_last_error()
    record["restore_cleanup"] = {"success": bool(aborted), "winerror": abort_error}
    if error is not None:
        raise ctypes.WinError(error)
    if abort_error is not None:
        raise ctypes.WinError(abort_error)
    if record["restore"]["written"] != len(payload):
        raise RuntimeError("backup stream was not fully written")


class SecurityProbe(unittest.TestCase):
    def prepare(self, original, candidate, record):
        payload = metadata.backup_bytes(original)
        restore_backup(candidate, payload, record)

    def observe(self, level):
        root = Path(tempfile.mkdtemp(prefix=f"{level}-", dir=work)).resolve()
        source = root / "source.json"
        target = root / "candidate.json"
        source.write_bytes(b'{"wiki":"before"}\r\n')
        Path(str(source) + ":oneploom-probe").write_bytes(b"preserve extra stream")
        label_before = metadata.security(source, security.LABEL_SECURITY_INFORMATION)
        if level != "default":
            result = subprocess.run(
                ["icacls.exe", str(source), "/setintegritylevel", level],
                capture_output=True,
            )
            self.assertEqual(result.returncode, 0, "synthetic integrity label setup failed")
        before = metadata.snapshot(source)
        label = metadata.security(source, security.LABEL_SECURITY_INFORMATION)
        if level != "default":
            self.assertNotEqual(label_before, label, "explicit label was not observed")
        record = {"case": level, "source_label_bytes": len(label)}
        observations.append(record)
        try:
            sacl = metadata.security(source, security.SACL_SECURITY_INFORMATION)
            record["sacl_query"] = {"success": True, "bytes": len(sacl)}
        except OSError as error:
            record["sacl_query"] = {"success": False, "winerror": error.winerror}
        body = b'{"wiki":"after"}\n'
        restore_error = None
        try:
            with protected_file(source) as original, candidate_file(target) as candidate:
                self.prepare(msvcrt.get_osfhandle(original.fileno()),
                             msvcrt.get_osfhandle(candidate.fileno()), record)
                candidate.seek(0)
                self.assertEqual(candidate.write(body), len(body))
                candidate.truncate()
                os.fsync(candidate.fileno())
                candidate.seek(0)
                self.assertEqual(candidate.read(), body)
        except OSError as error:
            restore_error = error
        record["source_preserved"] = (
            metadata.snapshot(source) == before
            and metadata.security(source, security.LABEL_SECURITY_INFORMATION) == label
        )
        self.assertTrue(record["source_preserved"])
        try:
            after = metadata.snapshot(target)
        except OSError as error:
            record["candidate_read"] = {"success": False, "errno": error.errno,
                                        "winerror": getattr(error, "winerror", None)}
            if restore_error is not None:
                raise restore_error from error
            raise
        target_label = metadata.security(target, security.LABEL_SECURITY_INFORMATION)
        security_mask = (security.OWNER_SECURITY_INFORMATION | security.GROUP_SECURITY_INFORMATION
                         | win32.DACL_SECURITY_INFORMATION)
        record.update(
            body_updated=after["body"] == body,
            ads_preserved=after["ads"] == before["ads"],
            owner_group_dacl_preserved=metadata.security(source, security_mask)
            == metadata.security(target, security_mask),
            integrity_label_preserved=target_label == label,
            source_label_sha256=hashlib.sha256(label).hexdigest(),
            candidate_label_sha256=hashlib.sha256(target_label).hexdigest(),
            source_preserved=metadata.snapshot(source) == before
            and metadata.security(source, security.LABEL_SECURITY_INFORMATION) == label,
        )
        if restore_error is not None:
            raise restore_error
        self.assertTrue(record["body_updated"])
        # 보존 여부는 관측값이다. 감사 목록을 못 읽었다고 '없음'으로 해석하지 않는다.

    def test_default_label(self):
        self.observe("default")

    def test_explicit_low_label(self):
        self.observe("low")

    def test_explicit_medium_label(self):
        self.observe("medium")


if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(SecurityProbe)
    )
    print(json.dumps({"platform": platform.platform(), "python": platform.python_version(),
                      "tests": result.testsRun, "errors": len(result.errors),
                      "failures": len(result.failures), "skipped": len(result.skipped),
                      "observations": observations}, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result.wasSuccessful() and not result.skipped else 1)
