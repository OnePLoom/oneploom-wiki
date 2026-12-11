# 시작 전 운영 연결 조회
2026-12-01. 시작/재개 명령이 프로젝트별 DB의 운영 연결을 읽고 기존 JSON의 이전 필요와 충돌을 구별하도록 연결했다. 실제 Codex 실행과 자동 이전/재개의 완료는 아니다.

## 이전과 이후

이전 CLI는 발견한 JSON의 운영 값을 직접 WIKI 검사에 전달했다. DB에 현용 연결을 저장하는 내부 코드가 있어도 시작 경로는 그 값을 소비하지 않았다. 이제 `projects.loading.load_connection`이 발견과 DB 조회를 조합한다. 같은 조회 안에서 프로젝트 ID/작업 사본을 확인한 뒤 저장된 값으로 기존 WIKI/위치표 검사를 수행한다.

JSON에 남은 운영 값은 같은 값이어도 이전 완료로 간주하지 않는다. DB와 다르면 충돌로 반환하며, 부재/빈 파일/손상/형식 차이를 JSON이나 기본값으로 가리지 않는다. DB 본문 없이 복구용 파일이 남은 상태도 새 초기화로 처리하지 않는다. 내부 WIKI를 쓰는 경우에도 기록의 유효성을 먼저 확인하며 조회 때문에 빈 DB를 만들지 않는다.

`state.database.inspect_database`는 예상 DB 식별자를 아직 모르는 첫 조회만 맡는다. 명시적인 식별자를 요구하는 기존 읽기/쓰기 `transaction`은 유지한다. 예상 식별자 없이 읽었다는 사실이 소유, 생성 허용이나 자동 복구 허가는 아니다.

## 발견한 문제와 대안

첫 전체421개 검사 중 WAL 거부 검사1개가 실패했다. 실제 Windows 사본에서 `mode=ro`로 열어 읽은 뒤 `state.db-wal`, `state.db-shm` 두 파일이 새로 생겼고 기존 DB 본문은 같았다. [당시 실행한 관측 코드](./2026-12-01_19-02-40-connection-entry-probe.py)와 [관측 결과](./2026-12-01_19-02-40-connection-entry.json)의 `probe_observations`에 보존한다. 관측 코드는 보완 전 구현을 호출했으며 현재 구현으로 실행하면 첫 WAL 조회에서 거부된다. 최종 동작은 제품 회귀 검사와 아래 결과로 확인한다.

| 대안 | 판단 |
| --- | --- |
| `mode=ro`만 사용 | SQL 쓰기는 거부하지만 WAL 보조 파일 생성을 막지 못함 |
| `immutable` 또는 잠금 생략 | 내용 불변을 전제로 변경 확인을 줄이므로 실제 프로젝트의 가변 DB에 적용하지 않음 |
| 파일 머리말 검사와 읽기 공유 보호를 함께 사용 | 채택. 기존 rollback journal 지원 범위를 유지하고 SQLite 연결 전에 WAL을 거부. 짧은 조회 중 다른 쓰기와 충돌할 수 있음 |

`state/header.py`에서 SQLite 서명과 쓰기/읽기 형식을 검사한다. 정의는 공식 파일 규격에 맞춘 내부 Enum과 `Struct`로 묶었다. 제품 스키마 버전2와 SQLite journal 형식1/2는 서로 다르다. Windows `protected_file(read_shared=True)`를 조회 끝까지 유지해 SQLite의 추가 읽기는 허용하고 쓰기/이름 교체는 거부한다. 기본 보호와 이름 변경의 기존 공유 설정은 바꾸지 않는다.

실제 보호 핸들 안에서 SQLite 조회가 성공하고 별도 쓰기 열기가 Windows 오류32로 거부되는 것도 관측했다. 최종 검사에는 다른 읽기의 성공, 쓰기/rename 거부와 기존 쓰기 가능한 메모리 매핑이 있을 때의 거부를 포함했다. 다른 프로그램을 종료하거나 권한을 완화해 통과시키지 않는다.

## 검증과 재사용 범위

Windows 전체 **428개**, 기존395개 보존과 새33개, 실패/오류/건너뜀0이다. 검사 자체 시간은 **54.755초**다. 코드/검사 입력62개의 해시와 발견 목록은 [JSON](./2026-12-01_19-02-40-connection-entry.json)에 둔다.

첫 실패 뒤 머리말/읽기 공유 보호를 보완해 같은 전체 범위427개가 통과했다. 이후 내부 함수 이름을 규칙에 맞추고 메모리 매핑 경계1개를 추가한 최종428개를 다시 실행했다. 실패한 검사를 제거하거나 범위를 줄이지 않았다.

- 프로젝트 조회21개: DB 운영 값 전달, 사용자 지정 설치 경로와 최소 JSON, 같은/다른 기존 값, 없는/빈/손상/이전 형식 DB, 다른 프로젝트/작업 사본, 내부 WIKI, 경로/접근 오류와 실제 hot journal을 확인했다.
- DB 조회5개: 식별 행/지원 형식, 실제 읽기 전용 SQL, 부재와 기존 transaction의 명시적 식별자 의무를 확인했다.
- 머리말4개: 정상 prefix, WAL/알 수 없는 형식, 짧거나 잘못된 서명, 읽기 오류를 확인했다. 파일 내용/읽기 오류는 합성 입력이다.
- Windows 파일3개: 실제 자식 프로세스의 읽기/쓰기/교체와 기존 메모리 매핑, 잘못된 공유 선택의 거부를 확인했다.
- 기존 CLI/프로세스 입력은 운영 선택을 DB에 두도록 바꿨다. 기존 명령/하위 폴더/PowerShell/프로젝트 분리 검사 이름과 기대 출력은 보존했다. 실제 권한 거부와 별도 프로세스 검사를 주입 검사와 구별하며, 경로 탐색의 일부 접근 오류는 명시적 주입이다.

## 남은 범위

이 결과는 개발 작업본의 조회 통합이다. 정상 조회 뒤에도 실제 실행 대신 `runtime_not_implemented`를 반환한다. 최초 생성의 소유/제외와 사용자 확인, 기존 JSON의 계획된 이전, 미완료 작업 확인/자동 재개, 연결 변경 명령, 권한과 실제 Codex 사용은 PR 전 미완료다. 부재만으로 새 clone과 기록 유실을 판별하지 않는다.

머리말 확인은 전체 DB 무결성 검사가 아니다. 읽기 공유 보호는 다른 쓰기 핸들이 있으면 정상 조회도 일시 거부할 수 있다. 전체 파일 메타데이터 보존이나 E-032의 해결을 뜻하지 않는다. 조회 뒤 WIKI가 영구히 바뀌지 않는다고 보장하지 않으며, 실제 실행 전에 필요한 검사를 다시 연결해야 한다. 새 AI 요청과 성능 비교는 수행하지 않았다.

## 공식 근거와 이용 범위

[SQLite URI의 mode/immutable](https://www.sqlite.org/uri.html), [읽기 전용 WAL](https://www.sqlite.org/wal.html#read_only_databases), [파일 머리말 규격](https://www.sqlite.org/fileformat2.html#the_database_header), [Windows CreateFileW 공유 규칙](https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfilew)과 [Path.lstat](https://docs.python.org/3.13/library/pathlib.html#pathlib.Path.lstat)을 확인했다. 문서의 지원 설명과 위 Windows 실측을 구분한다.

새 의존성이나 외부 코드 복제는 없다. [Python 고지](https://docs.python.org/3.13/license.html)와 [SQLite 공개 도메인](https://www.sqlite.org/copyright.html)을 확인하고 표준 라이브러리와 기존 Windows 기반을 사용했다.
