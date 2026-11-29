# 연결 값과 진행 기록의 동일 SQLite 저장 관측

설계 작업일 2026-11-29, 관측일 2026-11-30. [저장 책임 비교](../../../discussions/runtime/connection-storage.md)의 B 후보를 좁게 실증했다. 제품 저장 계약의 채택이나 connect/start 구현 완료가 아니다.

## 환경과 입력

- Windows 11, Python 3.13.9, SQLite 3.50.4에서 native Windows Python으로 실행했다.
- 제품 코드 기준은 [8722be0](https://github.com/OnePLoom/oneploom/commit/8722be0063aa3cef266a02c1275488242bb7207a)이며 기존 `oneploom.storage.transaction`을 그대로 사용했다.
- 기존 연결과 승인된 변경을 같은 별도 합성 DB에 두었다. journal=DELETE, synchronous=EXTRA, 기존 읽기는 mode=ro, 쓰기는 mode=rw다.
- 원래 WIKI와 제품 설정은 읽거나 변경하지 않았다. 새 DB, 시험용 payload와 자식 프로세스만 사용했다. 이 DDL과 최초 생성 코드는 최종 제품 schema.sql/안전한 최초 생성 구현이 아니다.
- 중단 시험은 시험기가 만든 자식만 두 번 종료했다. 저장 전에는 작은 페이지 캐시와 합성 payload 변경으로 journal과 DB 페이지 쓰기를 유도하고, 저장 후에는 COMMIT 반환 뒤 응답을 기다리는 지점에서 종료했다.

## 결과

| 검사 | 판정 |
| --- | --- |
| 연결 값과 적용 완료 기록의 동시 확정 | 새 값과 완료가 함께 조회됨. DB 파일 식별도 같았음 |
| 저장 전 KeyboardInterrupt | 이전 연결과 승인 계획이 남음 |
| 완료 기록의 제약 실패 | 앞선 연결 값 변경도 취소됨 |
| 다른 변경 뒤 옛 revision의 계획 실행 | 새 연결을 덮지 않고 거부 |
| 이미 완료한 옛 작업 재전달 | 이후 새 연결을 되돌리지 않음 |
| 취소된 계획 실행 | 값 변경 없이 거부 |
| COMMIT 전 실제 프로세스 종료 | 읽기 전용 접근은 복구 필요로 실패. 쓰기 가능한 연결에서 journal 복구 후 이전 값과 승인 계획을 확인 |
| COMMIT 후 실제 프로세스 종료 | 새 연결과 적용 완료가 함께 유지됨 |
| 백 번의 새 조회 연결 | 본문 바이트를 보존하고 현재 값만 조회 |

**9개 통과, 실패/오류/건너뜀 0, 전체 2.406초**다. 로그의 오류 기대 검사는 해당 오류를 제대로 식별한 결과이며 실패를 성공으로 바꿔 적은 것이 아니다.

저장 전 중단의 읽기 오류는 제품 이유 `state_database_failed`, SQLite 상세 `SQLITE_READONLY_ROLLBACK`이었다. 원시 journal의 비어 있지 않은 헤더를 확인했고 쓰기 가능한 재연결 후 integrity_check는 ok였다. 실제 journal 파일을 지우거나 이름을 바꾸지 않았다. 이 결과를 자동 연결 재개 전체의 성공으로 계산하지 않는다.

조회 시간 100회는 최초 0.8396ms, 중앙값 0.5442ms, 최소 0.4710ms, 최대 0.9393ms, 정렬한 95번째 0.7979ms였다. 한 합성 DB에 대한 캐시 영향을 포함한 관측이다. JSON 비교, 전체 시작 시간, 대규모 이력의 비용 또는 토큰 절감률은 측정하지 않았다.

## 확인하지 않은 부분

최종 테이블/승인 관계, 프로젝트 발견과 최초 생성, 기존 JSON 이전, DB 자체 복구의 권한/소유 확인, 백업과 형식 변환, 외부 파일의 저장은 이번 검사가 아니다. 강제 프로세스 종료는 전원 차단 시험이 아니며 디스크 가득 참, 손상과 다른 Windows 조합 전체의 결과도 제공하지 않는다. 파일 식별 일치만으로 권한/감사 설정 전체 보존을 주장하지 않는다.

제품 Python 소스는 변경하지 않았고 기존 전체 188개 제품 검사와 합산하지 않는다. 부분 관측 코드를 제품 코드에 편입하지 않았다.

## 재현과 근거

[관측 코드](2026-11-30_05-52-19-connection-storage.py), [결과 JSON](2026-11-30_05-52-19-connection-storage.json), [검사 로그](2026-11-30_05-52-19-connection-storage.log)를 제공한다. 코드 저장소와 이 WIKI를 준비하고 관측 코드, 코드 루트와 **아직 없는 합성 시험 폴더**를 명시한다.

```powershell
py -3 -B -X utf8 -W error::DeprecationWarning .\wiki\evidence\experiments\recovery\2026-11-30_05-52-19-connection-storage.py .\oneploom .\connection-storage-observation
```

시험 폴더가 이미 있으면 시작하지 않는다. 시험 자료는 재확인할 수 있도록 남기고 자동 삭제하지 않는다. 관측기의 자식 준비 대기 15초와 종료 확인 10초는 시험 정지 감지이며 제품 작업 제한이 아니다. 백 번 조회, payload 크기와 페이지 캐시 축소도 관측 입력이며 제품 기본값으로 채택하지 않는다.

결과 JSON의 관측기/제품 storage.py SHA-256과 실행 소스를 대조했다. 공식 의미는 [SQLite 원자적 커밋](https://www.sqlite.org/atomiccommit.html)과 [hot journal 처리](https://www.sqlite.org/lockingv3.html#dealing_with_hot_journals)를 참고한다.
