"""동일 3개 입력에서 데이터와 조회 가능한 보안 정보의 분리 복사를 비교한다.

관리자 권한/특권 활성화는 하지 않는다. 감사 SACL 전체의 보존 검사가 아니다.
파일에는 Microsoft가 권장하는 GetSecurityInfo/SetSecurityInfo를 사용한다.
"""

import ctypes
from ctypes import wintypes
import json
import platform
import sys
import unittest

import probe_security as baseline
from oneploom import win32_constants as win32
import security_flags as security


def copy_data(original, candidate):
    api = baseline.metadata.api
    read_context, write_context = ctypes.c_void_p(), ctypes.c_void_p()
    buffer = ctypes.create_string_buffer(65536)
    read, written = wintypes.DWORD(), wintypes.DWORD()
    try:
        while True:
            if not api.BackupRead(original, buffer, len(buffer), ctypes.byref(read),
                                  False, False, ctypes.byref(read_context)):
                raise ctypes.WinError(ctypes.get_last_error())
            if not read.value:
                break
            if not api.BackupWrite(candidate, buffer, read.value, ctypes.byref(written),
                                   False, False, ctypes.byref(write_context)):
                raise ctypes.WinError(ctypes.get_last_error())
            if written.value != read.value:
                raise RuntimeError("backup data was not fully written")
    finally:
        # 복사 오류가 먼저 발생했다면 반환 오류로 덮지 않는다.
        cleanup = []
        for function, handle, context in ((api.BackupRead, original, read_context),
                                          (api.BackupWrite, candidate, write_context)):
            if not function(handle, None, 0, ctypes.byref(written), True, False,
                            ctypes.byref(context)):
                cleanup.append(ctypes.get_last_error())
        if cleanup:
            detail = f"backup context cleanup errors: {cleanup}"
            if sys.exception() is not None:
                sys.exception().add_note(detail)
            else:
                raise RuntimeError(detail)


def copy_security(original, candidate):
    api = baseline.metadata.security_api
    pointer = ctypes.POINTER(ctypes.c_void_p)
    api.GetSecurityInfo.argtypes = [wintypes.HANDLE, ctypes.c_int, wintypes.DWORD,
                                   pointer, pointer, pointer, pointer, pointer]
    api.GetSecurityInfo.restype = wintypes.DWORD
    api.SetSecurityInfo.argtypes = [wintypes.HANDLE, ctypes.c_int, wintypes.DWORD,
                                   ctypes.c_void_p, ctypes.c_void_p, ctypes.c_void_p,
                                   ctypes.c_void_p]
    api.SetSecurityInfo.restype = wintypes.DWORD
    api.GetSecurityDescriptorControl.argtypes = [ctypes.c_void_p,
                                                ctypes.POINTER(wintypes.WORD),
                                                ctypes.POINTER(wintypes.DWORD)]
    api.GetSecurityDescriptorControl.restype = wintypes.BOOL
    kernel = baseline.metadata.api
    kernel.LocalFree.argtypes = [ctypes.c_void_p]
    kernel.LocalFree.restype = ctypes.c_void_p
    api.ConvertSecurityDescriptorToStringSecurityDescriptorW.argtypes = [
        ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD,
        ctypes.POINTER(ctypes.c_void_p), ctypes.POINTER(wintypes.DWORD),
    ]
    api.ConvertSecurityDescriptorToStringSecurityDescriptorW.restype = wintypes.BOOL

    def component(descriptor, flags):
        text, length = ctypes.c_void_p(), wintypes.DWORD()
        if not api.ConvertSecurityDescriptorToStringSecurityDescriptorW(
            descriptor, security.SDDL_REVISION_1, flags, ctypes.byref(text), ctypes.byref(length)
        ):
            raise ctypes.WinError(ctypes.get_last_error())
        try:
            return ctypes.wstring_at(text)
        finally:
            if kernel.LocalFree(text):
                raise RuntimeError("security text release failed")

    owner, group, dacl, label, descriptor = (ctypes.c_void_p() for _ in range(5))
    current = ctypes.c_void_p()
    fields = (security.OWNER_SECURITY_INFORMATION, security.GROUP_SECURITY_INFORMATION,
              win32.DACL_SECURITY_INFORMATION, security.LABEL_SECURITY_INFORMATION)
    flags = 0
    for field in fields:
        flags |= field
    try:
        result = api.GetSecurityInfo(original, security.SE_FILE_OBJECT, flags,
                                    ctypes.byref(owner), ctypes.byref(group), ctypes.byref(dacl),
                                    ctypes.byref(label), ctypes.byref(descriptor))
        if result != win32.ERROR_SUCCESS:
            raise ctypes.WinError(result)
        result = api.GetSecurityInfo(candidate, security.SE_FILE_OBJECT, flags,
                                    None, None, None, None, ctypes.byref(current))
        if result != win32.ERROR_SUCCESS:
            raise ctypes.WinError(result)
        changed = 0
        for field in fields:
            if component(descriptor, field) != component(current, field):
                changed |= field
        if not changed:
            return
        original_control, current_control, revision = wintypes.WORD(), wintypes.WORD(), wintypes.DWORD()
        for info, control in ((descriptor, original_control), (current, current_control)):
            if not api.GetSecurityDescriptorControl(info, ctypes.byref(control), ctypes.byref(revision)):
                raise ctypes.WinError(ctypes.get_last_error())
        if (original_control.value ^ current_control.value) & security.SE_DACL_PROTECTED:
            changed |= (security.PROTECTED_DACL_SECURITY_INFORMATION
                        if original_control.value & security.SE_DACL_PROTECTED
                        else security.UNPROTECTED_DACL_SECURITY_INFORMATION)
        result = api.SetSecurityInfo(candidate, security.SE_FILE_OBJECT, changed,
                                    owner, group, dacl, label)
        if result != win32.ERROR_SUCCESS:
            raise ctypes.WinError(result)
    finally:
        for value in (descriptor, current):
            if value.value is not None and kernel.LocalFree(value):
                if sys.exception() is not None:
                    sys.exception().add_note("security descriptor release failed")
                else:
                    raise RuntimeError("security descriptor release failed")


class SeparateSecurityProbe(baseline.SecurityProbe):
    def observe(self, level):
        super().observe(level)
        record = baseline.observations[-1]
        missing = [name for name in ("ads_preserved", "owner_group_dacl_preserved",
                                     "integrity_label_preserved", "source_preserved")
                   if not record[name]]
        self.assertFalse(missing, f"preservation failed: {missing}")

    def prepare(self, original, candidate, record):
        copy_data(original, candidate)
        record["data_copy"] = True
        copy_security(original, candidate)
        record["security_copy"] = True


if __name__ == "__main__":
    result = unittest.TextTestRunner(verbosity=2).run(
        unittest.defaultTestLoader.loadTestsFromTestCase(SeparateSecurityProbe)
    )
    print(json.dumps({"platform": platform.platform(), "python": platform.python_version(),
                      "tests": result.testsRun, "errors": len(result.errors),
                      "failures": len(result.failures), "skipped": len(result.skipped),
                      "observations": baseline.observations}, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result.wasSuccessful() and not result.skipped else 1)
