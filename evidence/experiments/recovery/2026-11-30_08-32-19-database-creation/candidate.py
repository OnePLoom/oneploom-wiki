"""Windows 생성 호환 관측용. 제품 files.create_handle에서 접근/공유 두 조건만 바꾼 후보."""
import ctypes
from ctypes import wintypes
import stat
from oneploom import win32_constants as win32
from oneploom.files import ObjectAttributes, IoStatus, UnicodeString, file_api, close_handle
from oneploom.project import Problem

def create_handle(parent, name):
    """보호한 부모 안에 없는 이름만 새로 만든다. 기존 파일/폴더를 열거나 덮지 않는다."""
    api = ctypes.WinDLL("ntdll", use_last_error=True)
    api.NtCreateFile.argtypes = [ctypes.POINTER(wintypes.HANDLE), wintypes.DWORD,
                                ctypes.POINTER(ObjectAttributes), ctypes.POINTER(IoStatus),
                                ctypes.c_void_p, wintypes.ULONG, wintypes.ULONG, wintypes.ULONG,
                                wintypes.ULONG, ctypes.c_void_p, wintypes.ULONG]
    api.NtCreateFile.restype = wintypes.LONG
    api.RtlNtStatusToDosError.argtypes = [wintypes.LONG]
    api.RtlNtStatusToDosError.restype = wintypes.ULONG
    try:
        encoded = name.encode("utf-16-le")
    except UnicodeEncodeError as error:
        raise Problem("invalid_file_request", "후보 파일 이름에 올바르지 않은 Unicode 문자가 있습니다.", 2) from error
    if len(encoded) > win32.MAX_UNICODE_NAME_BYTES:
        raise Problem("invalid_file_request", "후보 파일 이름이 Windows 문자열 길이 범위를 넘습니다.", 2)
    text = ctypes.create_string_buffer(encoded + b"\0\0")
    name_info = UnicodeString(len(encoded), len(encoded) + 2, ctypes.addressof(text))
    # 뒤늦게 바뀐 폴더 연결을 따라가지 않는다.
    attributes = ObjectAttributes(ctypes.sizeof(ObjectAttributes), parent,
                                  ctypes.pointer(name_info), win32.OBJ_CASE_INSENSITIVE | win32.OBJ_DONT_REPARSE,
                                  None, None)
    handle = wintypes.HANDLE()
    status = IoStatus()
    # 시험 후보: SQLite 읽기/쓰기 공유를 허용하고 이름 변경/권한 변경 접근은 요청하지 않는다.
    # 동기 입출력에는 GENERIC_READ/WRITE 외 SYNCHRONIZE를 명시해야 한다.
    access = win32.GENERIC_READ | win32.GENERIC_WRITE | win32.SYNCHRONIZE
    options = win32.FILE_OPEN_REPARSE_POINT | win32.FILE_SYNCHRONOUS_IO_NONALERT | win32.FILE_NON_DIRECTORY_FILE
    result = api.NtCreateFile(ctypes.byref(handle), access, ctypes.byref(attributes),
                              ctypes.byref(status), None, stat.FILE_ATTRIBUTE_NORMAL, win32.FILE_SHARE_READ | win32.FILE_SHARE_WRITE, win32.FILE_CREATE,
                              options, None, 0)  # SQLite 읽기/쓰기 공유, 삭제 공유 없음
    if result != win32.STATUS_SUCCESS or status.status or status.information != win32.FILE_CREATED:
        if handle.value is not None:
            close_handle(file_api(), handle)
        native_error = result or ctypes.c_long(status.status or 0).value
        error = api.RtlNtStatusToDosError(native_error) if native_error else 0
        if error in (win32.ERROR_FILE_EXISTS, win32.ERROR_ALREADY_EXISTS):
            raise Problem("file_destination_exists", "후보 위치에 이미 파일이 있습니다. 기존 대상을 보존합니다.")
        if error in (win32.ERROR_SHARING_VIOLATION, win32.ERROR_LOCK_VIOLATION):
            raise Problem("file_busy", "다른 접근과 충돌해 새 후보를 만들지 못했습니다.")
        if error == win32.ERROR_ACCESS_DENIED:
            raise Problem("file_access_denied", "후보 생성이 거부됐습니다. 기존 권한과 속성을 임의로 바꾸지 않습니다.")
        raise Problem("file_create_failed", f"새 후보의 생성을 확인하지 못했습니다. 실제 위치를 확인해 주세요. Windows 오류: {error}.")
    return handle.value
