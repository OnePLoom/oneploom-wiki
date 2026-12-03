# 최초 연결 계획의 읽기 전용 재조회

작업일 2026-12-03. [프로젝트 위치별 발견](../../../discussions/runtime/setup-records.md)에 저장된 첫 계획의 내용 확인을 연결했다. 구현 대상은 실행/인계가 없는 첫 연결 계획이며, 전체 설치 복구나 DB 활성화 완료가 아니다.

## 변경과 확인 범위

`projects.recovery.load_setup_review`는 실제 프로젝트의 실행 소유를 얻고 유일한 후보를 읽는다. 내부 DB/이전 JSON과의 공존, DB 형식/구조/외래키, 현재 연결과 실제 폴더, 작업/계획과 현재 WIKI를 대조한다. 같은 계획과 확인 기록을 반환하며 파일, DB, Git index를 변경하지 않는다. 여러 후보, 기록 유실/손상이나 이미 실행한 자료는 첫 계획으로 돌리지 않는다.

연결 계획의 해석은 `changes.py`에서 `store.parse_connection_change`로 이동해 적용과 조회가 공유한다. 고정 DB 위치 확인은 `loading.find_state_database`를 재사용하며 정상 운영 조회가 외부 후보 탐색을 호출하지 않도록 유지했다. 내부 DB 형식은 3으로 유지한다.

## 환경과 실행

Windows 11 빌드 26300, Python 3.13.9, SQLite 3.50.4, Git 2.52.0.windows.1, Windows PowerShell 5.1.26100.10068에서 실행했다. 실제 Windows의 합성 Git 프로젝트, WIKI와 제품 DB를 사용하며 사용자 데이터 위치만 시험 폴더로 바꿨다. 별도 Python 패키지나 모델 호출은 없다.

```powershell
py -3 -B -X utf8 -W error::DeprecationWarning -m unittest tests.projects.test_recovery tests.projects.test_changes tests.projects.test_store tests.projects.test_planning tests.projects.test_loading tests.projects.test_initial_connection tests.projects.test_binding tests.state.test_setup tests.state.test_database -v
py -3 -B -X utf8 -W error::DeprecationWarning tools/run_tests.py
```

| 실행 | 검사 수 | 결과 | suite 시간 | 명령 전체 시간 |
| --- | ---: | --- | ---: | ---: |
| 첫 관련 검사 | 201 | 실패 1 | 44.843초 | 47.292초 |
| 경계 2개 추가 후 관련 검사 | 203 | 오류 1 | 45.618초 | 47.693초 |
| 수정 후 같은 관련 범위 | 203 | 통과 | 46.520초 | 48.676초 |
| 전체 검사 | 556 | 통과 | 73.694초 | 77.311초 |

검사 후 Git 공백 검사가 발견한 `store.py`의 파일 끝 빈 줄 하나를 제거했다. 기존 입력에 줄바꿈 하나를 더하면 검사 당시 해시와 같고 Python 구문 트리도 같음을 확인해 PASS를 재사용했다. 이 차이는 JSON의 `post_test_change`에 기록했다.

최종 전체는 기존 526개와 새 30개다. 실패/오류/skip은 0이며 각 실행의 입력 73파일은 실행 중 바뀌지 않았다. 시간은 각각 한 번의 관측이며 성능 개선율이나 사용자 체감 시간으로 일반화하지 않는다.

## 실패에서 확인한 내용

첫 검사는 잘못된 `revision=-1`이 무결성 검사에서 `invalid_setup_state`로 거부될 것으로 예상했다. 실제로는 읽기 전용 무결성 검사가 `ok`였고 기존 현용 값 검사가 `invalid_connection_state`로 거부했다. 파일은 보존됐다. 별도 합성 비교에서 제한 없는 검사와 `quick_check`도 같았고, 같은 DB를 읽기/쓰기 모드로 열었을 때는 CHECK 위반을 반환했다.

SQLite 3.50.4의 [스키마 구성](https://github.com/sqlite/sqlite/blob/version-3.50.4/src/build.c#L1799-L1828)은 읽기 전용 B-tree에서 CHECK 식을 보관하지 않는다. [검사 구현](https://github.com/sqlite/sqlite/blob/version-3.50.4/src/pragma.c)은 그 식이 있을 때 검사한다. 이 구현과 관측에 따라 읽기 전용 구조/참조 검사와 기존 업무 검사를 함께 유지했다. 원본을 쓰기 모드로 열지 않았다. 거부 검사는 어느 단계에서든 잘못된 값이 반환되지 않고 자료가 보존되어야 한다는 계약을 확인한다.

두 번째 오류는 새 검사 시도의 fixture(시험용 데이터)가 필수 `command_json`을 넣지 않아 SQL 제약이 거부한 것이다. 합성 명령 정보를 채워 데이터 준비를 수정했고 해당 명령을 실행하지 않았다. 실패한 범위를 제외하지 않고 203개 전체를 다시 실행했다.

외래키는 [SQLite PRAGMA 문서](https://www.sqlite.org/pragma.html#pragma_integrity_check)에 따라 구조 검사와 별도로 확인한다. `integrity_check(1)`의 1은 첫 오류까지 반환하는 개수이며 검사 범위 축소가 아니다. 상세 대안과 비용은 [설계 토의](../../../discussions/runtime/setup-records.md)의 「읽기 전용 무결성 검사의 한계」에 남겼다.

## 새 30개 검사의 묶음

| 목적 | 사례 |
| --- | --- |
| 저장된 계획 재사용 | 반복 조회와 별도 Python 프로세스, 승인/취소 이력, 원문/DB/index 보존 |
| 대상과 후보 판별 | 후보 둘 이상, 프로젝트 이동/같은 경로 교체/다른 ID, 작업 폴더 이름 불일치 |
| 내부/외부 상태 구분 | 내부 DB, 본문 없는 journal, 이전 JSON, 이미 적용된 연결, 검사 시도와 준비된 인계 |
| DB와 계획 검증 | DB 없음/빈 파일/손상/과거 형식, 잘못된 변경 번호/외래키, 여러 작업/불완전 계획/다른 대상/동작 |
| 현재 자료 대조 | 위치표나 모듈 WIKI 설정 변경, 선택한 WIKI 유실 |
| 소유와 중단 | 실제 다른 프로세스 소유, 주입한 비정상 소유 관측과 읽기 오류/중단, 조회 중 DB 쓰기/교체 거부 |

새 프로세스 조회는 메모리의 이전 반환 없이 같은 계획을 얻는지 확인한다. 비정상 소유와 일부 읽기 오류는 주입이며 모든 자연 발생 장애나 모든 Windows 계정/파일시스템을 검증한 것은 아니다.

## 근거와 남은 작업

- [수치, 최종 입력 해시와 SQLite 비교](2026-12-03_21-00-03-setup-inspection.json)
- [첫 실패](2026-12-03_21-00-03-setup-inspection-first.log), [fixture 오류](2026-12-03_21-00-03-setup-inspection-second.log)
- [관련 범위 재검사](2026-12-03_21-00-03-setup-inspection-retry.log), [전체 검사](2026-12-03_21-00-03-setup-inspection.log)

로그의 실행기 경로는 `<repository>`와 `<Python>`으로 표시했다. 검사명, 오류 원인, 결과와 시간은 보존했다. 공개 자료가 전체 사용자 환경을 복제하는 것은 아니다.

반환된 계획은 조회 순간의 관측이며 실제 반영의 허가가 아니다. Git 제외의 실제 반영, 전체 DB/자료의 인계와 활성화, 이미 실행된 작업의 복구, JSON 이전, CLI 확인/재개와 현재 설치된 Codex 실행은 기능 PR 전 후속 검증 대상이다. 이 조회는 DB 전체 이력의 모든 제약을 인증하는 도구가 아니다.
