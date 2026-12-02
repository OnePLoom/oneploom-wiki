# recovery 실험 기록

개별 관측의 범위와 공개 한계를 각 문서에서 확인한다.

- [예비 관측: active-routing (2026-11-08)](2026-11-08_13-41-39-active-routing.md)
- [예비 관측: active-storage (2026-11-08)](2026-11-08_14-35-31-active-storage.md)
- [예비 관측: state-pattern (2026-11-08)](2026-11-08_15-03-41-state-pattern.md)
- [예비 관측: local-state (2026-11-08)](2026-11-08_15-15-41-local-state.md)
- [SQLite DDL의 부분 검사](2026-11-16_19-13-46-storage-ddl.md)
- [최초 인계의 행 순서 검사](2026-11-17_07-41-47-handoff-order.md)
- [유지 관리 관계와 정리 후 소비 검사](2026-11-17_08-11-05-maintenance-ddl.md)
- [유지 관리 이력의 행 순서 검사](2026-11-17_10-01-07-maintenance-handoff.md)
- [최초 DB 위치 전환 B의 메모리 검사](2026-11-17_11-21-50-handoff-snapshot.md)
- [Windows 파일 DB의 연결과 트랜잭션](2026-11-28_17-57-33-state-connection.md)
- [Windows 파일 보호 읽기와 하드 링크의 한계](2026-11-28_20-15-24-file-protection.md)
- [Windows 파일 반영 수단과 중단/충돌 비교](2026-11-29_00-12-43-file-replacement.md)
- [보호한 파일의 이름 변경과 경합 검증](2026-11-29_03-30-29-file-rename.md)
- [새 후보 파일 생성과 메타데이터 보존의 검증](2026-11-29_06-46-10-file-candidate.md)
- [후보 파일의 보안 정보 보존과 실패 차단](2026-11-30_05-02-19-file-security.md)
- [연결 값과 진행 기록의 동일 SQLite 저장 관측](2026-11-30_05-52-19-connection-storage.md)

- [현용 DB 연결 조회와 WIKI 검사 전달](2026-11-30_06-30-44-connection-values.md): Windows 전체 207개, 새 19개. UTF-8 검사 위치의 회귀 수정과 기존 오류 계약 보존. 최초 생성/이전/변경 저장/CLI 전환은 미완료.
- [변경 계획의 승인/취소 이력 저장](2026-11-30_07-20-44-plan-decisions.md): Windows 전체 225개, 새 18개와 별도 설계 SQL 결합 4개. 중복, 취소 뒤 재전달, 동시 접근과 저장 전후 종료를 확인. 최초 준비/실제 확인/적용은 미완료.

- [새 DB 파일 확보와 SQLite 연결](2026-11-30_08-32-19-database-creation.md)
- [새 DB의 구조와 첫 작업 기록](2026-11-30_09-51-02-database-initialization.md)
- [변경 단위와 검사 의무의 원자적 준비](2026-11-30_12-16-13-plan-preparation.md)
- [공통 오류와 Windows 구현의 책임 분리](2026-12-01_06-30-18-windows-boundary.md)

- [계획 패키지와 고정 값의 보존 검증](2026-12-01_07-38-09-plan-boundary.md): Windows 전체 301개, 기존 291개 보존. 표준 Enum과 DB 제약, 문자열 재전달과 자료형/검증의 독립성을 확인했다.

- [DB 기반과 초기화 조합의 보존 검증](2026-12-01_08-16-18-state-boundary.md): Windows 전체 304개, 기존 301개 보존. SQL 오류 전 파일 미생성, 작업 폴더 독립성과 하위 기반의 import 경계를 확인했다.

- [DB 내부 함수의 호출 경계 검증](2026-12-01_08-42-53-internal-interfaces.md): 보조 함수 5개의 이름과 소비부를 정리하고 기존 Windows 304개를 다시 확인했다.

- [저장된 계획 범위와 확인 입력의 재대조](2026-12-01_09-31-39-plan-review.md): Windows 전체326개, 새22개. 해시/현재 결정 대조와 재전달/취소/부분 실패 보존. 실제 UI와 연결 적용은 후속.

- [실제 WIKI 입력의 변경 계획 준비](2026-12-01_11-14-07-connection-plan.md): Windows 전체349개, 새23개. 실제 대상/전후 값과 위치표 식별, 재전달/취소/원본 변경을 확인. 최초 준비/이전과 실제 적용은 후속.

- [승인한 WIKI 연결의 DB 적용](2026-12-01_12-12-08-connection-apply.md): 현용 값/적용 기록, 종류별 관측과 중단/재전달. Windows376개 통과.

- [새 DB의 최초 외부 WIKI 연결 준비](2026-12-01_16-00-30-connection-setup.md): 구조/첫 작업/기준/계획의 묶음 준비, 기존 자료 보존과 저장 전후 중단. Windows395개 통과.

- [시작 전 운영 연결 조회와 JSON 충돌 분기](2026-12-01_19-02-40-connection-entry.md): CLI의 DB 소비, 읽기 전용 WAL 문제 보완. Windows428개 통과.

- [프로젝트 상태 생성 전 Git 제외 확인](2026-12-02_06-10-45-state-prerequisites.md): 공유 제외, 실제 index, 보호 수명과 최초 준비 연결. Windows458개 통과.

- [새 연결 DB 준비의 실행 소유](2026-12-02_11-33-47-state-ownership.md): 물리 폴더 식별, 같은 작업의 경합/종료와 내부/외부 준비 연결.
- [프로젝트별 최초 보존 폴더 생성과 발견](2026-12-02_14-40-11-setup-records.md)
