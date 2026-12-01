# Historical probe executed before inspect_database gained its header/read-sharing guard.
# Running with the final implementation rejects WAL before the first observation.
from contextlib import closing
import ctypes,json,sqlite3
from oneploom.platforms.windows.files import file_api,close_handle
from oneploom.platforms.windows import constants as win32
from oneploom.projects.loading import load_connection
from tests.projects.test_loading import ConnectionLoadingTests
case=ConnectionLoadingTests('test_current_database_values_are_read_without_local_json_or_changes')
case.setUp()
try:
 with closing(sqlite3.connect(case.path,autocommit=True)) as db:db.execute('PRAGMA journal_mode=WAL')
 before=case.files();load_connection(case.root);after=case.files()
 print(json.dumps({'wal_added_files':sorted(set(after)-set(before)), 'changed_files':[k for k in before if before[k]!=after.get(k)]}))
 with closing(sqlite3.connect(case.path,autocommit=True)) as db:db.execute('PRAGMA journal_mode=DELETE')
 api=file_api();handle=api.CreateFileW(str(case.path),win32.GENERIC_READ,win32.FILE_SHARE_READ,None,win32.OPEN_EXISTING,win32.FILE_FLAG_OPEN_REPARSE_POINT,None)
 if handle==win32.INVALID_HANDLE_VALUE:raise ctypes.WinError(ctypes.get_last_error())
 try:
  with closing(sqlite3.connect(case.path.as_uri()+'?mode=ro',uri=True,autocommit=True)) as db:print(json.dumps({'shared_read_guard_sqlite_metadata':db.execute('SELECT schema_version FROM metadata').fetchone()}))
  denied=api.CreateFileW(str(case.path),win32.GENERIC_WRITE,win32.FILE_SHARE_READ|win32.FILE_SHARE_WRITE,None,win32.OPEN_EXISTING,win32.FILE_FLAG_OPEN_REPARSE_POINT,None)
  if denied!=win32.INVALID_HANDLE_VALUE:close_handle(api,denied)
  print(json.dumps({'writer_rejected':denied==win32.INVALID_HANDLE_VALUE,'windows_error':ctypes.get_last_error()}))
 finally:close_handle(api,handle)
finally:
 case.doCleanups()
