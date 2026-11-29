"""NtSetSecurityObject의 보존 범위를 같은 7개 합성 입력으로 비교한다.

제품 채택이 아닌 API 비교다. 전체 감사 SACL을 조회하거나 특권을 켜지 않는다.
https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/ntifs/nf-ntifs-ntsetsecurityobject
"""

import ctypes
from ctypes import wintypes
import json
import platform
import sys
import unittest

import probe_inheritance as inheritance
import probe_separate_security as copying
import probe_security as baseline
import security_flags as flags
from oneploom import win32_constants as win32


def copy_security(original, candidate):
    api = baseline.metadata.security_api
    api.GetSecurityInfo.argtypes = [wintypes.HANDLE, ctypes.c_int, wintypes.DWORD,
                                   *([ctypes.POINTER(ctypes.c_void_p)] * 5)]
    api.GetSecurityInfo.restype = wintypes.DWORD
    api.GetSecurityDescriptorControl.argtypes = [
        ctypes.c_void_p, ctypes.POINTER(wintypes.WORD), ctypes.POINTER(wintypes.DWORD),
    ]
    api.GetSecurityDescriptorControl.restype = wintypes.BOOL
    api.SetSecurityDescriptorControl.argtypes = [ctypes.c_void_p, wintypes.WORD, wintypes.WORD]
    api.SetSecurityDescriptorControl.restype = wintypes.BOOL
    kernel = baseline.metadata.api
    kernel.LocalFree.argtypes = [ctypes.c_void_p]
    kernel.LocalFree.restype = ctypes.c_void_p
    native = ctypes.WinDLL("ntdll")
    native.NtSetSecurityObject.argtypes = [wintypes.HANDLE, wintypes.DWORD, ctypes.c_void_p]
    native.NtSetSecurityObject.restype = wintypes.LONG
    native.RtlNtStatusToDosError.argtypes = [wintypes.LONG]
    native.RtlNtStatusToDosError.restype = wintypes.ULONG
    fields = (flags.OWNER_SECURITY_INFORMATION | flags.GROUP_SECURITY_INFORMATION
              | win32.DACL_SECURITY_INFORMATION | flags.LABEL_SECURITY_INFORMATION)
    descriptor = ctypes.c_void_p()
    try:
        result = api.GetSecurityInfo(original, flags.SE_FILE_OBJECT, fields,
                                     None, None, None, None, ctypes.byref(descriptor))
        if result != win32.ERROR_SUCCESS:
            raise ctypes.WinError(result)
        control, revision = wintypes.WORD(), wintypes.DWORD()
        if not api.GetSecurityDescriptorControl(descriptor, ctypes.byref(control), ctypes.byref(revision)):
            raise ctypes.WinError(ctypes.get_last_error())
        requested = 0
        for inherited, request in ((flags.SE_DACL_AUTO_INHERITED, flags.SE_DACL_AUTO_INHERIT_REQ),
                                   (flags.SE_SACL_AUTO_INHERITED, flags.SE_SACL_AUTO_INHERIT_REQ)):
            if control.value & inherited:
                requested |= request
        if requested and not api.SetSecurityDescriptorControl(descriptor, requested, requested):
            raise ctypes.WinError(ctypes.get_last_error())
        status = native.NtSetSecurityObject(candidate, fields, descriptor)
        if status < 0:
            raise ctypes.WinError(native.RtlNtStatusToDosError(status))
    finally:
        if descriptor.value is not None and kernel.LocalFree(descriptor):
            if sys.exception() is not None:
                sys.exception().add_note("security descriptor release failed")
            else:
                raise RuntimeError("security descriptor release failed")


if __name__ == "__main__":
    copying.copy_security = copy_security
    suite = unittest.TestSuite([
        unittest.defaultTestLoader.loadTestsFromTestCase(copying.SeparateSecurityProbe),
        unittest.defaultTestLoader.loadTestsFromTestCase(inheritance.InheritanceProbe),
    ])
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print(json.dumps({"platform": platform.platform(), "python": platform.python_version(),
                      "tests": result.testsRun, "errors": len(result.errors),
                      "failures": len(result.failures), "skipped": len(result.skipped),
                      "observations": baseline.observations}, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result.wasSuccessful() and not result.skipped else 1)
