"""열린 부모 안의 새 후보 생성과 메타데이터 준비를 합성 파일에서 검증한다.

제품 API가 아니다. DB 기록, 원본 이동과 최종 배치는 수행하지 않는다.
"""
import ctypes
from ctypes import wintypes
import hashlib
import json
import msvcrt
import os
from pathlib import Path
import platform
import stat
import subprocess
import sys
import tempfile
import unittest

import probe_metadata as metadata
sys.path.insert(0, str(Path(sys.argv[1]) / "tests"))
from test_file_rename import set_junction
from oneploom.files import (IoStatus, FileInformation, protected_file,
                           protected_parents, file_api, check_handle, close_handle)


class UnicodeString(ctypes.Structure):
    _fields_ = [("length", wintypes.USHORT), ("maximum", wintypes.USHORT),
                ("buffer", ctypes.c_void_p)]


class ObjectAttributes(ctypes.Structure):
    _fields_ = [("length", wintypes.ULONG), ("root", wintypes.HANDLE),
                ("name", ctypes.POINTER(UnicodeString)), ("attributes", wintypes.ULONG),
                ("security", ctypes.c_void_p), ("quality", ctypes.c_void_p)]


class BasicInformation(ctypes.Structure):
    _fields_ = [("creation", ctypes.c_longlong), ("access", ctypes.c_longlong),
                ("write", ctypes.c_longlong), ("change", ctypes.c_longlong),
                ("attributes", wintypes.DWORD)]


def create_relative(parent, name):
    api = ctypes.WinDLL("ntdll", use_last_error=True)
    api.NtCreateFile.argtypes = [ctypes.POINTER(wintypes.HANDLE), wintypes.DWORD,
                                ctypes.POINTER(ObjectAttributes), ctypes.POINTER(IoStatus),
                                ctypes.c_void_p, wintypes.ULONG, wintypes.ULONG, wintypes.ULONG,
                                wintypes.ULONG, ctypes.c_void_p, wintypes.ULONG]
    api.NtCreateFile.restype = wintypes.LONG
    api.RtlNtStatusToDosError.argtypes = [wintypes.LONG]
    api.RtlNtStatusToDosError.restype = wintypes.ULONG
    encoded = name.encode("utf-16-le")
    text = ctypes.create_string_buffer(encoded + b"\0\0")
    string = UnicodeString(len(encoded), len(encoded) + 2, ctypes.addressof(text))
    attributes = ObjectAttributes(ctypes.sizeof(ObjectAttributes), parent,
                                  ctypes.pointer(string), 0x1040, None, None)
    handle = wintypes.HANDLE()
    status = IoStatus()
    result = api.NtCreateFile(ctypes.byref(handle), 0xC01D0000, ctypes.byref(attributes),
                              ctypes.byref(status), None, 0x80, 0, 2,
                              0x00200060, None, 0)
    if result:
        raise ctypes.WinError(api.RtlNtStatusToDosError(result))
    if status.status or status.information != 2:  # FILE_CREATED
        close_handle(file_api(), handle)
        raise RuntimeError("new file creation was not confirmed")
    return handle


def basic_info(handle):
    api = file_api()
    api.GetFileInformationByHandleEx.argtypes = [wintypes.HANDLE, ctypes.c_int,
                                                ctypes.c_void_p, wintypes.DWORD]
    api.GetFileInformationByHandleEx.restype = wintypes.BOOL
    info = BasicInformation()
    if not api.GetFileInformationByHandleEx(handle, 0, ctypes.byref(info), ctypes.sizeof(info)):
        raise ctypes.WinError(ctypes.get_last_error())
    return info


def set_basic_info(handle, info):
    api = file_api()
    api.SetFileInformationByHandle.argtypes = [wintypes.HANDLE, ctypes.c_int,
                                              ctypes.c_void_p, wintypes.DWORD]
    api.SetFileInformationByHandle.restype = wintypes.BOOL
    if not api.SetFileInformationByHandle(handle, 0, ctypes.byref(info), ctypes.sizeof(info)):
        raise ctypes.WinError(ctypes.get_last_error())


observations = []


class CandidateProbe(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="oneploom-candidate-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.folder = self.root / "준비 ' % 😀"
        self.folder.mkdir()
        self.path = self.folder / "새 설정 𠀋.json"
        self.api = file_api()

    def test_create_new_relative_with_non_bmp_name(self):
        with protected_parents(self.api, self.path) as parent:
            handle = create_relative(parent, self.path.name)
            try:
                check_handle(self.api, handle, self.path, directory=False)
            finally:
                close_handle(self.api, handle)
        self.assertEqual(self.path.read_bytes(), b"")

    def test_existing_file_preserved(self):
        self.path.write_bytes(b"user content")
        identity = self.path.stat().st_ino
        with protected_parents(self.api, self.path) as parent:
            with self.assertRaises(OSError) as caught:
                create_relative(parent, self.path.name)
        self.assertEqual(caught.exception.winerror, 183)
        self.assertEqual(self.path.read_bytes(), b"user content")
        self.assertEqual(self.path.stat().st_ino, identity)

    def test_existing_directory_preserved(self):
        self.path.mkdir()
        with protected_parents(self.api, self.path) as parent:
            with self.assertRaises(OSError):
                create_relative(parent, self.path.name)
        self.assertTrue(self.path.is_dir())

    def test_late_other_process_file_preserved(self):
        with protected_parents(self.api, self.path) as parent:
            child = subprocess.run([sys.executable, "-B", "-c",
                                    "from pathlib import Path; import sys; Path(sys.argv[1]).write_bytes(b'late')",
                                    str(self.path)], capture_output=True)
            self.assertEqual(child.returncode, 0, child.stderr)
            with self.assertRaises(OSError):
                create_relative(parent, self.path.name)
        self.assertEqual(self.path.read_bytes(), b"late")

    def test_late_parent_junction_does_not_create_outside(self):
        outside = self.root / "outside"
        outside.mkdir()
        with protected_parents(self.api, self.path) as parent:
            set_junction(self.folder, outside)
            try:
                with self.assertRaises(OSError) as caught:
                    create_relative(parent, self.path.name)
                observations.append({"case": "late_parent_junction", "winerror": caught.exception.winerror})
                self.assertEqual(list(outside.iterdir()), [])
            finally:
                set_junction(self.folder)
        self.assertEqual(list(self.folder.iterdir()), [])

    def test_backup_and_new_body_preserve_supported_metadata(self):
        source = self.root / "source.json"
        source.write_bytes(b'\xef\xbb\xbf{"wiki":"before"}\r\n')
        Path(str(source) + ":oneploom-probe").write_bytes(b"keep additional stream")
        p = subprocess.run(["icacls.exe", str(source), "/inheritance:d"], capture_output=True)
        self.assertEqual(p.returncode, 0)
        self.assertTrue(metadata.api.SetFileAttributesW(str(source), stat.FILE_ATTRIBUTE_HIDDEN | stat.FILE_ATTRIBUTE_ARCHIVE))
        os.utime(source, ns=(946684800000000000, 946684800000000000))
        before = metadata.snapshot(source)
        new_body = b'{"wiki":"after"}\n'
        with protected_file(source) as stream, protected_parents(self.api, self.path) as parent:
            original_handle = msvcrt.get_osfhandle(stream.fileno())
            info = basic_info(original_handle)
            payload = metadata.backup_bytes(original_handle)
            handle = create_relative(parent, self.path.name)
            try:
                check_handle(self.api, handle, self.path, directory=False)
                metadata.write_backup(handle, payload)
                descriptor = msvcrt.open_osfhandle(handle.value, os.O_BINARY | os.O_RDWR | os.O_NOINHERIT)
                handle = None
                with os.fdopen(descriptor, "r+b", buffering=0) as output:
                    output.seek(0)
                    self.assertEqual(output.write(new_body), len(new_body))
                    output.truncate()
                    os.fsync(output.fileno())
                    # 생성/접근 시각과 속성을 보존하고 본문 수정 시각은 실제 쓰기를 반영한다.
                    info.write = 0
                    info.change = 0
                    set_basic_info(msvcrt.get_osfhandle(output.fileno()), info)
                    output.seek(0)
                    self.assertEqual(output.read(), new_body)
            finally:
                if handle is not None:
                    close_handle(self.api, handle)
        after = metadata.snapshot(self.path)
        self.assertEqual(after["body"], new_body)
        for key in ("ads", "security", "attributes", "creation_ns"):
            self.assertEqual(after[key], before[key], key)
        self.assertNotEqual(after["mtime_ns"], before["mtime_ns"])
        self.assertEqual(metadata.snapshot(source), before)
        observations.append({"case": "prepared_candidate", "body_changed": True,
                             "ads_security_attributes_creation_preserved": True,
                             "mtime_updated": True, "original_preserved": True})


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(CandidateProbe)
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    print(json.dumps({"platform": platform.platform(), "python": platform.python_version(),
                      "tests": result.testsRun, "failures": len(result.failures),
                      "errors": len(result.errors), "skipped": len(result.skipped),
                      "observations": observations}, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result.wasSuccessful() and not result.skipped else 1)
