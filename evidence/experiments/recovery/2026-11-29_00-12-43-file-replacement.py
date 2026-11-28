"""Windows 파일 반영 수단 비교. 합성 파일만 사용하며 제품 저장 구현이 아니다."""

from contextlib import contextmanager, ExitStack
import ctypes
from ctypes import wintypes
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SOURCE = Path(sys.argv.pop(1))
sys.path.insert(0, str(SOURCE))
from oneploom.files import file_api, open_existing, check_handle, close_handle

API = file_api()
API.SetFileInformationByHandle.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
API.SetFileInformationByHandle.restype = wintypes.BOOL
API.ReplaceFileW.argtypes = [wintypes.LPCWSTR, wintypes.LPCWSTR, wintypes.LPCWSTR,
                            wintypes.DWORD, ctypes.c_void_p, ctypes.c_void_p]
API.ReplaceFileW.restype = wintypes.BOOL
API.ReadFile.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD,
                        ctypes.POINTER(wintypes.DWORD), ctypes.c_void_p]
API.ReadFile.restype = wintypes.BOOL
API.WriteFile.argtypes = API.ReadFile.argtypes
API.WriteFile.restype = wintypes.BOOL
API.SetFilePointerEx.argtypes = [wintypes.HANDLE, ctypes.c_longlong,
                                ctypes.POINTER(ctypes.c_longlong), wintypes.DWORD]
API.SetFilePointerEx.restype = wintypes.BOOL
API.SetEndOfFile.argtypes = [wintypes.HANDLE]
API.SetEndOfFile.restype = wintypes.BOOL
API.FlushFileBuffers.argtypes = [wintypes.HANDLE]
API.FlushFileBuffers.restype = wintypes.BOOL
OLD = '원래 설정\r\n'.encode('utf-8')
NEW = '새 설정\r\n'.encode('utf-8')
EDIT = '다른 프로그램의 수정\r\n'.encode('utf-8')
OBSERVATIONS = {}


def success(result):
    if not result:
        raise ctypes.WinError(ctypes.get_last_error())


@contextmanager
def handle(path, access=0x80010000):  # GENERIC_READ | DELETE
    value = API.CreateFileW(str(path), access, 0, None, 3, 0x02200000, None)
    if value == ctypes.c_void_p(-1).value:
        raise ctypes.WinError(ctypes.get_last_error())
    try:
        yield value
    finally:
        close_handle(API, value)


@contextmanager
def parents(path):
    with ExitStack() as stack:
        for parent in reversed(path.parents):
            value = open_existing(API, parent, directory=True)
            stack.callback(close_handle, API, value)
            check_handle(API, value, parent, directory=True)
        yield


def read(value):
    success(API.SetFilePointerEx(value, 0, None, 0))
    buffer = ctypes.create_string_buffer(4096)
    count = wintypes.DWORD()
    success(API.ReadFile(value, buffer, len(buffer), ctypes.byref(count), None))
    return buffer.raw[:count.value]


def write(value, data):
    success(API.SetFilePointerEx(value, 0, None, 0))
    count = wintypes.DWORD()
    success(API.WriteFile(value, data, len(data), ctypes.byref(count), None))
    assert count.value == len(data)
    success(API.SetEndOfFile(value))
    success(API.FlushFileBuffers(value))


def rename(value, target, *, flags=0, extended=False):
    name = str(target).encode('utf-16-le')

    class RenameInfo(ctypes.Structure):
        _fields_ = [('flags', wintypes.DWORD), ('root', wintypes.HANDLE),
                    ('length', wintypes.DWORD), ('name', wintypes.WCHAR * (len(name) // 2 + 1))]

    info = RenameInfo(flags=flags, length=len(name))
    ctypes.memmove(ctypes.addressof(info) + RenameInfo.name.offset, name, len(name))
    success(API.SetFileInformationByHandle(value, 22 if extended else 3,
                                          ctypes.byref(info), ctypes.sizeof(info)))


def child(source, *arguments):
    result = subprocess.run([sys.executable, '-B', '-X', 'utf8', '-c', source, *map(str, arguments)],
                            capture_output=True, text=True, timeout=15)
    if result.returncode:
        raise RuntimeError(result.stderr)
    return result.stdout


def security(path):
    api = ctypes.WinDLL('advapi32', use_last_error=True)
    api.GetFileSecurityW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, ctypes.c_void_p,
                                     wintypes.DWORD, ctypes.POINTER(wintypes.DWORD)]
    api.GetFileSecurityW.restype = wintypes.BOOL
    api.ConvertSecurityDescriptorToStringSecurityDescriptorW.argtypes = [ctypes.c_void_p, wintypes.DWORD,
        wintypes.DWORD, ctypes.POINTER(wintypes.LPWSTR), ctypes.POINTER(wintypes.DWORD)]
    api.ConvertSecurityDescriptorToStringSecurityDescriptorW.restype = wintypes.BOOL
    API.LocalFree.argtypes = [ctypes.c_void_p]
    API.LocalFree.restype = ctypes.c_void_p
    size = wintypes.DWORD()
    api.GetFileSecurityW(str(path), 4, None, 0, ctypes.byref(size))  # DACL_SECURITY_INFORMATION
    if ctypes.get_last_error() != 122 or not size.value:
        raise ctypes.WinError(ctypes.get_last_error())
    buffer = ctypes.create_string_buffer(size.value)
    success(api.GetFileSecurityW(str(path), 4, buffer, len(buffer), ctypes.byref(size)))
    text = wintypes.LPWSTR()
    success(api.ConvertSecurityDescriptorToStringSecurityDescriptorW(buffer, 1, 4, ctypes.byref(text), None))
    try:
        return text.value
    finally:
        if API.LocalFree(ctypes.cast(text, ctypes.c_void_p)):
            raise ctypes.WinError(ctypes.get_last_error())


class ReplacementTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix='oneploom-file-')
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / '한글 폴더 # %'
        self.root.mkdir()
        self.target = self.root / '설정.json'
        self.candidate = self.root / '완성본.tmp'
        self.saved = self.root / '보존본.tmp'
        self.alias = self.root / '다른 이름.json'
        self.target.write_bytes(OLD)
        self.candidate.write_bytes(NEW)

    def test_in_place_write_changes_new_hard_link(self):
        with handle(self.target, 0xC0000000) as original:
            self.assertEqual(read(original), OLD)
            child('import os,sys; os.link(sys.argv[1],sys.argv[2])', self.target, self.alias)
            write(original, NEW)
        self.assertEqual(self.alias.read_bytes(), NEW)
        OBSERVATIONS['in_place'] = {'late_hard_link_created': True, 'alias_received_new_bytes': True}

    def test_replace_file_cannot_keep_exclusive_original_open(self):
        with parents(self.target), handle(self.target) as original:
            result = API.ReplaceFileW(str(self.target), str(self.candidate), str(self.saved), 0, None, None)
            error = ctypes.get_last_error()
            self.assertFalse(result)
            self.assertEqual(error, 32)
            self.assertEqual(read(original), OLD)
        self.assertEqual(self.target.read_bytes(), OLD)
        self.assertEqual(self.candidate.read_bytes(), NEW)
        OBSERVATIONS['replace_while_protected'] = {'windows_error': error, 'original_preserved': True}

    def test_replace_after_unlock_overwrites_later_edit(self):
        with handle(self.target) as original:
            self.assertEqual(read(original), OLD)
        child('import sys; from pathlib import Path; Path(sys.argv[1]).write_bytes(bytes.fromhex(sys.argv[2]))',
              self.target, EDIT.hex())
        success(API.ReplaceFileW(str(self.target), str(self.candidate), str(self.saved), 0, None, None))
        self.assertEqual(self.target.read_bytes(), NEW)
        self.assertEqual(self.saved.read_bytes(), EDIT)
        OBSERVATIONS['replace_after_unlock'] = {'later_edit_overwritten_at_target': True,
                                                'later_edit_retained_in_backup': True}

    def test_extended_replace_with_open_target_observation(self):
        with parents(self.target), handle(self.target) as original, handle(self.candidate) as candidate:
            try:
                rename(candidate, self.target, flags=3, extended=True)
            except OSError as error:
                OBSERVATIONS['posix_replace'] = {'succeeded': False, 'windows_error': error.winerror}
                self.assertEqual(read(original), OLD)
                self.assertEqual(read(candidate), NEW)
            else:
                OBSERVATIONS['posix_replace'] = {'succeeded': True,
                                                 'open_original_preserved': read(original) == OLD}
        # This observation does not assert a portable CAS or select POSIX overwrite as the product strategy.

    def test_move_aside_then_publish_preserves_hard_link_bytes(self):
        original_id = self.target.stat().st_ino
        candidate_id = self.candidate.stat().st_ino
        with parents(self.target), handle(self.target) as original, handle(self.candidate) as candidate:
            self.assertEqual(read(original), OLD)
            child('import os,sys; os.link(sys.argv[1],sys.argv[2])', self.target, self.alias)
            rename(original, self.saved)
            self.assertFalse(self.target.exists())
            rename(candidate, self.target)
            self.assertEqual(read(original), OLD)
        self.assertEqual(self.target.read_bytes(), NEW)
        self.assertEqual(self.saved.read_bytes(), OLD)
        self.assertEqual(self.alias.read_bytes(), OLD)
        self.assertEqual(self.saved.stat().st_ino, original_id)
        self.assertEqual(self.target.stat().st_ino, candidate_id)
        OBSERVATIONS['move_aside'] = {'original_and_alias_preserved': True, 'target_has_candidate_id': True,
                                      'target_absent_between_renames': True}

    def test_existing_preservation_name_is_not_overwritten(self):
        self.saved.write_bytes(EDIT)
        with parents(self.target), handle(self.target) as original:
            with self.assertRaises(OSError) as error:
                rename(original, self.saved)
            self.assertEqual(read(original), OLD)
        self.assertEqual(self.target.read_bytes(), OLD)
        self.assertEqual(self.saved.read_bytes(), EDIT)
        OBSERVATIONS['backup_collision'] = {'windows_error': error.exception.winerror, 'files_preserved': True}

    def test_new_target_during_gap_is_preserved(self):
        with parents(self.target), handle(self.target) as original, handle(self.candidate) as candidate:
            rename(original, self.saved)
            child('import sys; from pathlib import Path; p=Path(sys.argv[1]); '
                  'f=p.open("xb"); f.write(bytes.fromhex(sys.argv[2])); f.close()', self.target, EDIT.hex())
            with self.assertRaises(OSError) as publish:
                rename(candidate, self.target)
            with self.assertRaises(OSError) as restore:
                rename(original, self.target)
        self.assertEqual(self.target.read_bytes(), EDIT)
        self.assertEqual(self.saved.read_bytes(), OLD)
        self.assertEqual(self.candidate.read_bytes(), NEW)
        OBSERVATIONS['gap_collision'] = {'publish_error': publish.exception.winerror,
                                         'restore_error': restore.exception.winerror,
                                         'external_file_and_original_and_candidate_preserved': True}

    def test_restore_same_handle_when_target_absent(self):
        with parents(self.target), handle(self.target) as original:
            rename(original, self.saved)
            # No candidate is published, simulating an abort between the two separate rename operations.
            rename(original, self.target)
            self.assertEqual(read(original), OLD)
        self.assertEqual(self.target.read_bytes(), OLD)
        self.assertFalse(self.saved.exists())
        OBSERVATIONS['restore_before_close'] = {'original_bytes_restored': True}

    def test_child_exit_at_each_boundary_and_gap_restore(self):
        cases = {}
        for phase in ['prepared', 'moved', 'published']:
            with self.subTest(phase=phase):
                folder = self.root / phase
                folder.mkdir()
                target, candidate, saved = [folder / name for name in ['target', 'candidate', 'saved']]
                target.write_bytes(OLD)
                candidate.write_bytes(NEW)
                before_id = target.stat().st_ino
                result = subprocess.run([sys.executable, '-B', '-X', 'utf8', __file__, str(SOURCE),
                                         '--crash', phase, str(target), str(candidate), str(saved)],
                                        capture_output=True, text=True, timeout=15)
                self.assertEqual(result.returncode, 17, result.stderr)
                if phase == 'prepared':
                    self.assertEqual(target.read_bytes(), OLD)
                    self.assertEqual(candidate.read_bytes(), NEW)
                    self.assertFalse(saved.exists())
                elif phase == 'moved':
                    self.assertFalse(target.exists())
                    self.assertEqual(saved.read_bytes(), OLD)
                    self.assertEqual(saved.stat().st_ino, before_id)
                    self.assertEqual(candidate.read_bytes(), NEW)
                    with parents(target), handle(saved) as original:
                        self.assertEqual(read(original), OLD)
                        rename(original, target)
                    self.assertEqual(target.read_bytes(), OLD)
                else:
                    self.assertEqual(target.read_bytes(), NEW)
                    self.assertEqual(saved.read_bytes(), OLD)
                    self.assertFalse(candidate.exists())
                cases[phase] = 'observed'
        OBSERVATIONS['process_exit'] = {'exit_code': 17, 'boundaries': cases,
                                        'empty_target_restored_after_moved_exit': True,
                                        'power_loss_tested': False}

    def test_plain_candidate_does_not_inherit_named_stream(self):
        stream = Path(str(self.target) + ':original-metadata')
        stream.write_bytes(b'keep this stream')
        with parents(self.target), handle(self.target) as original, handle(self.candidate) as candidate:
            rename(original, self.saved)
            rename(candidate, self.target)
        self.assertEqual(Path(str(self.saved) + ':original-metadata').read_bytes(), b'keep this stream')
        self.assertFalse(Path(str(self.target) + ':original-metadata').exists())
        OBSERVATIONS['metadata'] = {'original_stream_retained_in_saved_file': True,
                                    'plain_candidate_lacks_original_stream': True}

    def test_plain_candidate_retains_its_own_acl(self):
        result = subprocess.run(['icacls.exe', str(self.target), '/inheritance:d'], capture_output=True, timeout=15)
        self.assertEqual(result.returncode, 0)
        original_acl, candidate_acl = security(self.target), security(self.candidate)
        self.assertNotEqual(original_acl, candidate_acl)
        with parents(self.target), handle(self.target) as original, handle(self.candidate) as candidate:
            rename(original, self.saved)
            rename(candidate, self.target)
        self.assertEqual(security(self.saved), original_acl)
        self.assertEqual(security(self.target), candidate_acl)
        OBSERVATIONS['acl'] = {'original_acl_retained_in_saved_file': True,
                                'plain_candidate_does_not_preserve_original_acl': True}


if __name__ == '__main__':
    if sys.argv[1:2] == ['--crash']:
        phase, target, candidate, saved = sys.argv[2:]
        with parents(Path(target)), handle(Path(target)) as original, handle(Path(candidate)) as new:
            if phase != 'prepared':
                rename(original, Path(saved))
            if phase == 'published':
                rename(new, Path(target))
            os._exit(17)
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(ReplacementTests))
    report = {'environment': {'platform': sys.platform, 'windows': str(sys.getwindowsversion()),
                              'python': sys.version},
              'tests_run': result.testsRun, 'failures': len(result.failures), 'errors': len(result.errors),
              'skipped': len(result.skipped), 'observations': OBSERVATIONS}
    print(json.dumps(report, ensure_ascii=False, indent=2))
    sys.exit(0 if result.wasSuccessful() and not result.skipped else 1)
