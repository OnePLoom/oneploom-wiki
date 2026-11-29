"""기존 합성 시험의 보안 항목을 읽기 전용으로 비교한다."""

import ctypes
from ctypes import wintypes
import json
from pathlib import Path
import re
import sys

import probe_security as baseline
import security_flags as flags
from oneploom import win32_constants as win32

api = baseline.metadata.security_api
api.ConvertSecurityDescriptorToStringSecurityDescriptorW.argtypes = [
    ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD,
    ctypes.POINTER(ctypes.c_void_p), ctypes.POINTER(wintypes.DWORD),
]
api.ConvertSecurityDescriptorToStringSecurityDescriptorW.restype = wintypes.BOOL
kernel = baseline.metadata.api
kernel.LocalFree.argtypes = [ctypes.c_void_p]
kernel.LocalFree.restype = ctypes.c_void_p


def describe(path, field):
    buffer = ctypes.create_string_buffer(baseline.metadata.security(path, field))
    text, length = ctypes.c_void_p(), wintypes.DWORD()
    if not api.ConvertSecurityDescriptorToStringSecurityDescriptorW(
        buffer, flags.SDDL_REVISION_1, field, ctypes.byref(text), ctypes.byref(length)
    ):
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        return ctypes.wstring_at(text)
    finally:
        if kernel.LocalFree(text):
            raise RuntimeError("security text release failed")


result = []
for case in ("other-parent-acl", "other-parent-label"):
    root = max(Path(sys.argv[3]).glob(case + "-*"), key=lambda p: p.stat().st_birthtime_ns)
    record = {"case": case, "components": {}}
    for name, field in (("owner", flags.OWNER_SECURITY_INFORMATION),
                        ("group", flags.GROUP_SECURITY_INFORMATION),
                        ("dacl", win32.DACL_SECURITY_INFORMATION),
                        ("label", flags.LABEL_SECURITY_INFORMATION)):
        source = describe(root / "source.json", field)
        target = describe(root / "target" / "candidate.json", field)
        record["components"][name] = {
            "equal": source == target,
            "source": re.sub(r"S-1-(?:\d+-)+\d+", "<SID>", source),
            "candidate": re.sub(r"S-1-(?:\d+-)+\d+", "<SID>", target),
        }
    result.append(record)
print(json.dumps(result, ensure_ascii=False, indent=2))
