"""권한 비교 실패를 본문 복사 전에 차단하는 별도 검사.

상속 두 입력의 복사 성공을 주장하는 검사가 아니다. 앞선 보존 검사와 별도로
잘못된 후보를 배치하거나 본문을 복사하지 않는지 검사한다. 제품 구현은 아니다.
"""

import ctypes
from ctypes import wintypes
import json
from pathlib import Path
import platform
import sys
import unittest

import probe_inheritance as inheritance
import probe_separate_security as copying
import probe_security as baseline
import security_flags as flags
from oneploom import win32_constants as win32


class SecurityMismatch(OSError):
    pass


def components(handle):
    api, kernel = baseline.metadata.security_api, baseline.metadata.api
    descriptor = ctypes.c_void_p()
    fields = {"owner": flags.OWNER_SECURITY_INFORMATION,
              "group": flags.GROUP_SECURITY_INFORMATION,
              "dacl": win32.DACL_SECURITY_INFORMATION,
              "label": flags.LABEL_SECURITY_INFORMATION}
    mask = 0
    for field in fields.values():
        mask |= field
    result = api.GetSecurityInfo(handle, flags.SE_FILE_OBJECT, mask,
                                None, None, None, None, ctypes.byref(descriptor))
    if result != win32.ERROR_SUCCESS:
        raise ctypes.WinError(result)
    try:
        values = {}
        for name, field in fields.items():
            text, length = ctypes.c_void_p(), wintypes.DWORD()
            if not api.ConvertSecurityDescriptorToStringSecurityDescriptorW(
                descriptor, flags.SDDL_REVISION_1, field, ctypes.byref(text), ctypes.byref(length)
            ):
                raise ctypes.WinError(ctypes.get_last_error())
            try:
                values[name] = ctypes.wstring_at(text)
            finally:
                if kernel.LocalFree(text):
                    raise RuntimeError("security text release failed")
        return values
    finally:
        if kernel.LocalFree(descriptor):
            raise RuntimeError("security descriptor release failed")


def prepare(original, candidate):
    # 정보가 다른 후보에 사용자 본문/추가 스트림을 먼저 쓰지 않는다.
    copying.copy_security(original, candidate)
    source, target = components(original), components(candidate)
    changed = [name for name, value in source.items() if target[name] != value]
    if changed:
        raise SecurityMismatch("security differs: " + ", ".join(changed))
    copying.copy_data(original, candidate)


class GuardSecurityProbe(copying.SeparateSecurityProbe):
    def prepare(self, original, candidate, record):
        prepare(original, candidate)
        record["security_checked_before_data"] = True


class GuardInheritanceProbe(inheritance.InheritanceProbe):
    def prepare(self, original, candidate):
        prepare(original, candidate)

    def observe(self, name, commands):
        if name not in ("other-parent-acl", "other-parent-label"):
            return super().observe(name, commands)
        before_paths = set(baseline.work.iterdir())
        with self.assertRaises(SecurityMismatch):
            super().observe(name, commands)
        created = set(baseline.work.iterdir()) - before_paths
        self.assertEqual(len(created), 1)
        target = created.pop() / "target" / "candidate.json"
        record = baseline.observations[-1]
        record["rejected_before_data"] = target.read_bytes() == b""
        record["no_extra_stream"] = not Path(str(target) + ":oneploom-probe").exists()
        self.assertTrue(record["rejected_before_data"])
        self.assertTrue(record["no_extra_stream"])


if __name__ == "__main__":
    suite = unittest.TestSuite([
        unittest.defaultTestLoader.loadTestsFromTestCase(GuardSecurityProbe),
        unittest.defaultTestLoader.loadTestsFromTestCase(GuardInheritanceProbe),
    ])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print(json.dumps({"platform": platform.platform(), "python": platform.python_version(),
                      "tests": result.testsRun, "errors": len(result.errors),
                      "failures": len(result.failures), "skipped": len(result.skipped),
                      "observations": baseline.observations}, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result.wasSuccessful() and not result.skipped else 1)
