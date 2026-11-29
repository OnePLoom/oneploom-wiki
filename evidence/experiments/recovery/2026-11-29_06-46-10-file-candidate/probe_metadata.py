"""합성 파일만 사용해 Windows 복사의 실제 보존 범위를 관측한다."""
import ctypes
from ctypes import wintypes
import hashlib
import json
import msvcrt
from pathlib import Path
import platform
import shutil
import stat
import struct
import subprocess
import sys
import tempfile

sys.path.insert(0, sys.argv[1])
from oneploom.files import file_api, protected_file, close_handle

api = file_api()
api.CopyFileW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.BOOL]
api.CopyFileW.restype = wintypes.BOOL
api.SetFileAttributesW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD]
api.SetFileAttributesW.restype = wintypes.BOOL
for name in ("BackupRead", "BackupWrite"):
    f = getattr(api, name)
    f.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD,
                  ctypes.POINTER(wintypes.DWORD), wintypes.BOOL, wintypes.BOOL,
                  ctypes.POINTER(ctypes.c_void_p)]
    f.restype = wintypes.BOOL

security_api = ctypes.WinDLL("advapi32", use_last_error=True)
security_api.GetFileSecurityW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, ctypes.c_void_p,
                                        wintypes.DWORD, ctypes.POINTER(wintypes.DWORD)]
security_api.GetFileSecurityW.restype = wintypes.BOOL


def security(path, flags):
    size = wintypes.DWORD()
    security_api.GetFileSecurityW(str(path), flags, None, 0, ctypes.byref(size))
    error = ctypes.get_last_error()
    if error != 122:
        raise ctypes.WinError(error)
    buffer = ctypes.create_string_buffer(size.value)
    if not security_api.GetFileSecurityW(str(path), flags, buffer, len(buffer), ctypes.byref(size)):
        raise ctypes.WinError(ctypes.get_last_error())
    return buffer.raw[:size.value]


def snapshot(path):
    s = path.stat()
    try:
        extra = Path(str(path) + ":oneploom-probe").read_bytes()
    except FileNotFoundError:
        extra = None
    return {"body": path.read_bytes(), "ads": extra,
            "security": security(path, 7), "attributes": s.st_file_attributes,
            "creation_ns": s.st_birthtime_ns, "mtime_ns": s.st_mtime_ns}


def backup_bytes(handle):
    context = ctypes.c_void_p()
    buffer = ctypes.create_string_buffer(65536)
    size = wintypes.DWORD()
    chunks = []
    try:
        while True:
            if not api.BackupRead(handle, buffer, len(buffer), ctypes.byref(size), False, True,
                                  ctypes.byref(context)):
                raise ctypes.WinError(ctypes.get_last_error())
            if size.value == 0:
                return b"".join(chunks)
            chunks.append(buffer.raw[:size.value])
    finally:
        if not api.BackupRead(handle, None, 0, ctypes.byref(size), True, True, ctypes.byref(context)):
            raise ctypes.WinError(ctypes.get_last_error())


def write_backup(handle, payload):
    context = ctypes.c_void_p()
    size = wintypes.DWORD()
    buffer = ctypes.create_string_buffer(payload)
    try:
        if not api.BackupWrite(handle, buffer, len(payload), ctypes.byref(size), False, True,
                               ctypes.byref(context)):
            raise ctypes.WinError(ctypes.get_last_error())
        if size.value != len(payload):
            raise RuntimeError(f"short backup write: {size.value}/{len(payload)}")
    finally:
        if not api.BackupWrite(handle, None, 0, ctypes.byref(size), True, True, ctypes.byref(context)):
            raise ctypes.WinError(ctypes.get_last_error())


def stream_headers(payload):
    offset = 0
    result = []
    while offset < len(payload):
        kind, flags, length, name_length = struct.unpack_from("<IIqI", payload, offset)
        offset += 20
        name = payload[offset:offset + name_length].decode("utf-16-le")
        offset += name_length
        result.append({"kind": kind, "flags": flags, "length": length, "name": name})
        offset += length
    assert offset == len(payload)
    return result


def main():
    results = {"platform": platform.platform(), "python": platform.python_version(), "observations": []}
    with tempfile.TemporaryDirectory(prefix="oneploom-metadata-") as temp:
        root = Path(temp).resolve()
        source = root / "원본 ' % 😀.json"
        source.write_bytes(b'\xef\xbb\xbf{"wiki":"before"}\r\n')
        Path(str(source) + ":oneploom-probe").write_bytes(b"keep additional stream")
        p = subprocess.run(["icacls.exe", str(source), "/inheritance:d"], capture_output=True)
        assert p.returncode == 0, p.stderr
        assert api.SetFileAttributesW(str(source), stat.FILE_ATTRIBUTE_HIDDEN | stat.FILE_ATTRIBUTE_ARCHIVE)
        before = snapshot(source)
        for mode in ("copy2", "CopyFileW", "BackupRead_BackupWrite"):
            target = root / (mode + ".json")
            record = {"mode": mode}
            try:
                if mode == "copy2":
                    shutil.copy2(source, target)
                elif mode == "CopyFileW":
                    if not api.CopyFileW(str(source), str(target), True):
                        raise ctypes.WinError(ctypes.get_last_error())
                else:
                    with protected_file(source) as stream:
                        payload = backup_bytes(msvcrt.get_osfhandle(stream.fileno()))
                        record["streams"] = stream_headers(payload)
                        handle = api.CreateFileW(str(target), 0xC00C0000, 0, None, 1,
                                                 0x02000000, None)
                        if handle == ctypes.c_void_p(-1).value:
                            raise ctypes.WinError(ctypes.get_last_error())
                        try:
                            write_backup(handle, payload)
                        finally:
                            close_handle(api, handle)
                actual = snapshot(target)
                record["same"] = {key: actual[key] == value for key, value in before.items()}
                record["success"] = True
            except OSError as error:
                record.update(success=False, winerror=error.winerror, error_type=type(error).__name__)
            results["observations"].append(record)
        with protected_file(source):
            ok = api.CopyFileW(str(source), str(root / "locked-copy.json"), True)
            results["observations"].append({"mode": "CopyFileW_protected_source", "success": bool(ok),
                                             "winerror": None if ok else ctypes.get_last_error()})
        try:
            sacl = security(source, 8)
            results["sacl_query"] = {"success": True, "length": len(sacl)}
        except OSError as error:
            results["sacl_query"] = {"success": False, "winerror": error.winerror}
        after = snapshot(source)
        results["source_preserved"] = {key: after[key] == value for key, value in before.items()}
    print(json.dumps(results, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
