# DB의 현용 연결 조회와 WIKI 검사 전달

사용자 작업일 2026-11-29, 실제 Windows 실행일 2026-11-30. [저장 책임 보완안](../../../discussions/runtime/connection-storage.md)을 채택한 뒤 첫 조회 단위를 구현했다. DB 최초 생성/이전/변경 저장이나 제품 시작 완료의 결과는 아니다.

## 구현과 입력

코드 connection.sql은 기존 DB 안에 둘 current_connection 관계를 정의한다. connection_store.py의 read_settings는 호출자가 확인한 DB 트랜잭션 안에서 현용 행, 프로젝트/실제 작업 사본, revision과 운영 선택을 읽는다. 같은 프로젝트 ID의 다른 작업 사본, 행/테이블 부재, 형식 차이와 잘못된 값은 거부한다.

connection.py는 운영 값을 명시적으로 받아 기존 WIKI/위치표 검사를 수행한다. 저장 값이 정상이어도 현재 파일이 없거나 내부/외부 WIKI 설정이 충돌하면 시작 준비를 성공으로 처리하지 않는다. CLI는 최초 준비/이전 연결 전까지 기존 JSON을 소비하며 DB 오류 때 JSON으로 우회하는 기능을 추가하지 않았다.

검사 DB와 WIKI는 실제 Windows의 합성 로컬 자료다. metadata는 시험 fixture이고 현용 연결은 제품 SQL 정의를 사용한다. 잘못된 저장 값은 제약 없는 합성 테이블에도 주입해 읽기 검사가 과거 제약 적용을 맹신하지 않는지 확인했다. 읽기 전후 파일 해시로 원본 보존을 대조했으며 실제 사용자 프로젝트나 WIKI를 변경하지 않았다.

## 결과와 발견한 부작용

최초 206개 통과 뒤 UTF-8 경계를 보강한 전체 207개에서 기존 파일 생성 검사 하나가 실패했다. 공통 windows_path의 새 UTF-8 검사가 기존 파일 API보다 먼저 실패해 오류 이름이 invalid_file_request에서 unsupported_file_location으로 바뀌었다.

기존 테스트의 기대값을 바꾸지 않았다. UTF-8 설정의 검사를 connection.py의 입력 경계로 옮기고 공통 Windows 파일 경로 계약을 보존했다. 같은 전체 범위의 최종 207개가 실패/오류/건너뜀 없이 통과했다. unittest 12.199초는 이 환경의 전체 검사 실행 시간이며 사용자 시작 시간이나 성능 개선율이 아니다.

## 남은 검증

최초 생성과 기존 JSON의 이전/충돌, DB 소유 확인과 journal 복구, 변경 계획/승인/원자적 저장, 실제 CLI의 시작/재개, 이전 구성 사용 때 이후 사용자 변경 보존은 남아 있다. 이번 조회 단계의 작업 사본 거부를 경로 이동 복구의 완성으로 해석하지 않는다. 기존 E-032와 파일 보안 보존 실패는 계속 열려 있다. 이번 기능 PR 전에 [수용 조건](../../../verification/acceptance.md)의 미완료 항목을 검증한다.

## 근거

- [최종 전체 출력](2026-11-30_06-30-44-connection-values.log)
- [원래 범위의 실패 출력](2026-11-30_06-30-44-connection-values-failed.log): traceback의 로컬 루트만 표시용 기호로 바꿨으며 오류와 검사 이름/결과는 보존했다.
- [입력 해시와 결과](2026-11-30_06-30-44-connection-values.json)

SQL 관계와 조회의 적용 근거는 [SQLite CREATE TABLE](https://www.sqlite.org/lang_createtable.html), [Python sqlite3](https://docs.python.org/3.13/library/sqlite3.html)다. 공식 계약을 참고했으며 외부 코드를 복제하거나 새 의존성을 추가하지 않았다.
