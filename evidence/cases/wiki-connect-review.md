# WIKI 연결 작업의 한계 재검토

2026-12-06. 연결 기능의 공개 실험 기록 50개에서 한계/남은 범위 52개 절을 현재 구현과 대조했다. 절 수는 결함 수가 아니다. 같은 미완료 항목이 여러 단계에서 반복될 수 있다. 과거 실패 기록은 그대로 보존하고 아래에 현재 판정을 연결한다.

[첫 배포 준비 점검](../../development/release-readiness.md)이 현재 PR 보완과 v1 필수 작업의 완료 조건을, [후속 개선](../../development/backlog.md)이 선택 확장을 소유한다. 이 표의 V1 번호는 그 점검표를 참조한다. “현재 연결됨”은 해당 기능의 구현/검증을 뜻하며 전체 설치/배포 완료를 뜻하지 않는다.

## 기록별 대조

| 원래 기록 | 현재 판정 | 남은 조건과 순서 |
| --- | --- | --- |
| [2026-11-28_17-57-33-state-connection](../experiments/recovery/2026-11-28_17-57-33-state-connection.md), 남은 범위 | DB 생성/승인/소유와 CLI 연결은 후속 구현으로 확인. 실제 두 Codex 설치의 외부 WIKI 사용도 확인했다. | 전체 설치는 V1-01/03, 일반 파일 보존은 V1-02. 장치 전원 장애 전체는 보장 밖. |
| [2026-11-28_20-15-24-file-protection](../experiments/recovery/2026-11-28_20-15-24-file-protection.md), Windows 파일 보호 읽기와 하드 링크의 한계 | 빈 부모 보호의 약점은 이름 변경 검사에서 수정했다. | 후속 결과를 읽기 구현 당시의 보장으로 소급하지 않음. |
| [2026-11-28_20-15-24-file-protection](../experiments/recovery/2026-11-28_20-15-24-file-protection.md), 실제로 확인한 한계 | 새 하드 링크 생성 자체를 배타 핸들로 막는다는 전제는 폐기했다. 내부 상태와 사용자 파일의 저장을 분리했다. | E-032는 일반 파일 보존 V1-02에서 계속 검증. |
| [2026-11-28_20-15-24-file-protection](../experiments/recovery/2026-11-28_20-15-24-file-protection.md), 남은 범위 | DB 연결과 내부 인계/사용자 명령은 구현됐다. 일반 사용자 파일 교체의 완료를 뜻하지 않는다. | V1-02의 메타데이터/경합/편집기 사용성, V1-03의 지원 조합. 추가 파일시스템은 후속 후보. |
| [2026-11-29_00-12-43-file-replacement](../experiments/recovery/2026-11-29_00-12-43-file-replacement.md), 다음 검증 후보와 남은 조건 | 연결 운영 값은 DB에만 저장해 JSON 교체 후보를 사용하지 않는다. 내부 인계는 별도 실행/재개로 확인했다. | 원본 이동/후보 배치의 일반 파일 계약은 V1-02. 짧은 경로 부재와 외부 소비자 영향도 유지. |
| [2026-11-29_03-30-29-file-rename](../experiments/recovery/2026-11-29_03-30-29-file-rename.md), 남은 검증과 완료 경계 | 원본 보존을 전제로 한 rename 관측을 유지한다. 계획/인계/CLI는 연결됐다. | 늦은 하드 링크를 무조건 오류로 탐지한다고 보장하지 않음. V1-02/03. |
| [2026-11-29_06-46-10-file-candidate](../experiments/recovery/2026-11-29_06-46-10-file-candidate.md), 남은 한계와 다음 연결 | 새 후보 쓰기와 기존 사용자 파일 수정을 구별한다. 내부 상태는 새 위치의 전용 접근 정책과 기록된 복사로 통합했다. | 일반 파일의 보안 정보/특수 속성 보존은 V1-02. 새 하드 링크의 완전 차단은 보장 밖. |
| [2026-11-30_05-02-19-file-security](../experiments/recovery/2026-11-30_05-02-19-file-security.md), 남은 조건 | SACL 전체 조회 실패를 보존 성공으로 바꾸지 않았다. 내부 상태는 새 위치 정책을 사용하고 미지원 입력은 거부한다. | 일반 사용자 파일의 두 보존 실패와 감사 정보 문제는 V1-02. |
| [2026-11-30_06-30-44-connection-values](../experiments/recovery/2026-11-30_06-30-44-connection-values.md), 남은 검증 | 연결 값과 적용 기록의 원자 저장, 소유/최초 준비/CLI는 확인했다. 미배포 JSON 이전은 요구에서 제외했다. | 위치 변경/복원은 V1-04/05, 일반 파일 보존은 V1-02. |
| [2026-11-30_07-20-44-plan-decisions](../experiments/recovery/2026-11-30_07-20-44-plan-decisions.md), 남은 연결과 한계 | 계획/확인/적용/인계가 같은 현재 결정과 범위를 재대조한다. 저장 문자열을 OS 권한이나 사용자 인증으로 해석하지 않는다. | 전체 이력 진단은 V1-05. 미배포 형식 이전 제외, 장치 장애 전체 보장 없음. |
| [2026-11-30_08-32-19-database-creation](../experiments/recovery/2026-11-30_08-32-19-database-creation.md), 한계와 다음 연결 | 최초 DB 생성과 불명 파일 보존, 인계 재개는 구현됐다. SQLite 공유 핸들을 보안 경계로 사용하지 않는다. | 정전/장치 장애 전체 보장 밖. 사용자 파일 보존 V1-02, 최종 설치 V1-01/03. |
| [2026-11-30_09-51-02-database-initialization](../experiments/recovery/2026-11-30_09-51-02-database-initialization.md), 남은 범위 | 상태 소유/제외, 최초 인계, 사용자 확인과 실행이 연결됐다. | 모든 설치/복원 의미는 V1-01/05. 미배포 이전은 제외. |
| [2026-11-30_12-16-13-plan-preparation](../experiments/recovery/2026-11-30_12-16-13-plan-preparation.md), 근거와 남은 범위 | 계획 구조 검사와 실제 범위/파일/확인 대조를 함께 소비한다. 범위 해시/외부 참조/CLI가 연결됐다. | 위치표 의미와 검사 선택은 V1-06/07, 일반 파일 보존 V1-02. |
| [2026-12-01_06-30-18-windows-boundary](../experiments/recovery/2026-12-01_06-30-18-windows-boundary.md), 근거와 한계 | 패키지와 계획/저장 책임 분리를 완료하고 실제 연결/호스트 실행까지 연결했다. | 배포 패키지 V1-01/03, 일반 파일 보존 V1-02. 토큰/성능 향상은 주장하지 않음. |
| [2026-12-01_07-38-09-plan-boundary](../experiments/recovery/2026-12-01_07-38-09-plan-boundary.md), 근거와 남은 범위 | 공통 DB/프로젝트 패키지, 계획 확인과 실행이 연결됐다. 과거 실패는 재검증 기록과 함께 남겼다. | 테스트 개수는 성능/품질 합격선이 아님. V1-02/03. |
| [2026-12-01_08-16-18-state-boundary](../experiments/recovery/2026-12-01_08-16-18-state-boundary.md), 남은 범위 | 프로젝트 패키지 전환, 사용자 확인과 연결 명령을 완료했다. | 소스의 SQL 조회가 배포물 포함 검증을 대신하지 않음. V1-01/03. |
| [2026-12-01_08-42-53-internal-interfaces](../experiments/recovery/2026-12-01_08-42-53-internal-interfaces.md), 한계와 다음 | 내부 함수와 호출부 명명 정리를 이후 실제 연결 코드에서도 유지했다. | 일반 파일 보존 V1-02. 미배포 JSON 이전은 제외. |
| [2026-12-01_09-31-39-plan-review](../experiments/recovery/2026-12-01_09-31-39-plan-review.md), 남은 연결 | 외부 plan_ref의 허용 위치/소유/범위와 현재 확인을 CLI에서 재대조한다. | 해시 자체는 신원/권한 증명이 아님. 이동/기록 복구 V1-04/05. |
| [2026-12-01_11-14-07-connection-plan](../experiments/recovery/2026-12-01_11-14-07-connection-plan.md), 남은 연결 | 최초 행, 연결/적용 기록 동시 저장, 실제 호스트 실행과 질문은 연결됐다. | 내부/외부 관리 지원 경계 V1-04, 위치표 의미 V1-06, 복원/기록 진단 V1-05. |
| [2026-12-01_12-12-08-connection-apply](../experiments/recovery/2026-12-01_12-12-08-connection-apply.md), 보장 범위와 남은 검증 | 실제 CLI와 최초 인계가 연결됐다. 첫 배포 형식은1이며 미배포 후보 변환은 만들지 않는다. | 합성 복원 참조는 실제 복원 완료가 아님: V1-05. 위치표 의미 V1-06, 손상/용량/지원 조합 V1-03. |
| [2026-12-01_16-00-30-connection-setup](../experiments/recovery/2026-12-01_16-00-30-connection-setup.md), 한계와 다음 연결 | 최초 준비 소유/제외, 외부 참조/사용자 확인, 저장 후 재조회와 실제 Codex 사용을 연결했다. | 외부 WIKI 파일은 DB 트랜잭션 밖. 장치 장애 전체 보장 없음. V1-01/02/03. |
| [2026-12-01_19-02-40-connection-entry](../experiments/recovery/2026-12-01_19-02-40-connection-entry.md), 남은 범위 | runtime_not_implemented는 현재 start/resume 구현으로 대체됐다. 원본 보존과 오류/재개 경계를 확인했다. | 임의 DB 전체 무결성을 머리말만으로 인증하지 않음. 일시 공유 거부/진단 V1-05. |
| [2026-12-02_06-10-45-state-prerequisites](../experiments/recovery/2026-12-02_06-10-45-state-prerequisites.md), 한계와 다음 연결 | 내부 Git 제외 준비와 연결/인계를 통합했다. 기존 추적 파일과 사용자의 규칙은 보존한다. | Git 제외는 암호화/강제 add 방지가 아님. 일반 파일 보존 V1-02, 팀원 설치 V1-01. |
| [2026-12-02_11-33-47-state-ownership](../experiments/recovery/2026-12-02_11-33-47-state-ownership.md), 한계와 후속 연결 | 현재 연결/인계의 쓰기 경로가 같은 실행 소유를 소비한다. 외부 편집기 전체를 잠그지 않는다. | 다른 사용자/로그인/저장장치 지원은 V1-03의 지원 경계. 선점/접근 거부는 중단, 보안 우회 없음. |
| [2026-12-02_14-40-11-setup-records](../experiments/recovery/2026-12-02_14-40-11-setup-records.md), 남은 범위 | 후보를 소비할 때 실제 프로젝트/DB/파일을 재대조하고 인계/CLI에 연결했다. | 열거 오류 주입을 모든 실제 ACL 오류 재현으로 확대하지 않음. 최종 지원 조합 V1-03. |
| [2026-12-02_19-08-14-project-binding](../experiments/recovery/2026-12-02_19-08-14-project-binding.md), 확인한 동작과 한계 | 사본/다른 프로젝트 거부와 실제 CLI 재개는 구현됐다. 이동 후 자동 재등록은 제공하지 않는다. | 이동 재연결 V1-04. 파일 ID는 영구 인증값이 아님. 미배포 형식 이전 제외. |
| [2026-12-03_21-00-03-setup-inspection](../experiments/recovery/2026-12-03_21-00-03-setup-inspection.md), 근거와 남은 작업 | 조회 결과를 승인으로 쓰지 않고 Git 제외, 인계/활성화와 CLI 확인을 연결했다. | 임의 DB 전체 감사는 아님. 진단/복구 V1-05, 미배포 이전 제외. |
| [2026-12-03_22-21-31-database-backup](../experiments/recovery/2026-12-03_22-21-31-database-backup.md), 근거와 남은 범위 | DB 사본을 일반 파일 인계/상태 전이/활성화에 연결했다. 내부 상태는 새 위치 접근 정책을 따른다. | 큰 DB 대표 규모는 V1-10, 추가 최적화는 후속. 전체 설치 V1-01/03, 사용자 파일 보존 V1-02. |
| [2026-12-04_02-10-53-local-directory](../experiments/recovery/2026-12-04_02-10-53-local-directory.md), 남은 범위 | 옛 로컬 디렉터리 이전은 첫 배포 기능에서 제외했다. 내부 Git 제외 자동 준비는 이후 채택/구현됐다. | 일반 사용자 파일 보존 V1-02, 최종 설치 V1-01/03. |
| [2026-12-04_02-42-09-first-release-layout](../experiments/recovery/2026-12-04_02-42-09-first-release-layout.md), 한계와 다음 순서 | DB 형식1, 자동 제외, 최초 인계와 실제 연결/실행까지 후속 구현으로 확인했다. | 미배포 폴더/형식 이전은 제공하지 않음. 정식 배포 검증 V1-03. |
| [2026-12-04_04-52-16-database-baseline](../experiments/recovery/2026-12-04_04-52-16-database-baseline.md), 책임과 남은 한계 | 제품 metadata 형식1과 SQLite 자체 구조 번호를 구별한다. 최초 인계/CLI가 연결됐다. | 내용 지문은 모든 업무 의미 인증이 아님. 패키지/전체 지원 검증 V1-01/03. |
| [2026-12-04_20-08-53-state-exclusion](../experiments/recovery/2026-12-04_20-08-53-state-exclusion.md), 한계와 후속 | 첫 connect/start의 로컬 준비에 제외 검사와 인계를 연결했다. | 새 팀원 명령 준비/전체 설치는 V1-01. 강제 Git 등록 차단과 일반 파일 보존 해결은 아님. |
| [2026-12-04_21-41-52-database-content](../experiments/recovery/2026-12-04_21-41-52-database-content.md), 근거와 남은 범위 | DB 지문에 전체 파일 목록/관측/인계 상태와 쓰기 동결, 수신/활성화를 결합했다. | 대표 규모 V1-10, 추가 최적화 후속. 장치 장애 전체 보장 없음. |
| [2026-12-04_23-31-44-database-reservation](../experiments/recovery/2026-12-04_23-31-44-database-reservation.md), 확인한 범위와 남은 작업 | 확보된 새 DB의 사본을 전체 파일/인계 기록/CLI와 연결했다. | 임의 외부 원시 쓰기 차단이나 영구 소유는 아님. 일반 파일 보안 V1-02, 대규모 측정 V1-10. |
| [2026-12-05_01-35-39-handoff-references](../experiments/recovery/2026-12-05_01-35-39-handoff-references.md), 남은 범위 | 실제 파일/백업 목록/미등록 자료/현재 지문을 인계 입력에 연결했다. | 정리된 부재/현재 의존의 소비는 V1-05. 대규모 목록 최적화는 대표 측정 뒤 후속. |
| [2026-12-05_18-56-25-handoff-file-observation](../experiments/recovery/2026-12-05_18-56-25-handoff-file-observation.md), 남은 범위와 근거 | 단일 관측을 전체 목록/사본/인계와 실제 사용자 명령으로 확장했다. | 일반 파일 ACL/SACL 복제 V1-02, 정리된 부재/의존 V1-05, 규모 측정 V1-10. |
| [2026-12-05_20-22-27-handoff-registered-files](../experiments/recovery/2026-12-05_20-22-27-handoff-registered-files.md), 남은 범위 | 백업 내부 사본과 목록/경로/원문을 실제 인계 전에 재대조하며 손실 복구를 연결했다. | 백업 생성/정리/현 의존 소비 V1-05. 메모리/시간 최적화는 대표 측정 후. |
| [2026-12-05_20-55-52-backup-manifest](../experiments/recovery/2026-12-05_20-55-52-backup-manifest.md), 한계 | 목록 내부 사본/유실 복구와 인계 소비를 연결했다. | 완성된 백업 생성과 일반 복원/정리 명령은 V1-05. 전체 목록 메모리 비용은 V1-10 측정. |
| [2026-12-05_21-16-42-handoff-inventory](../experiments/recovery/2026-12-05_21-16-42-handoff-inventory.md), 남은 확인 | 대상 경로 충돌, 인계 복사/활성화와 실제 Codex 실행을 연결했다. | 정리된 부재/active/현재 의존의 업무 판단 V1-05/07. 모든 파일의 동시 snapshot을 보장하지 않음. |
| [2026-12-05_23-39-55-verified-file-copy](../experiments/recovery/2026-12-05_23-39-55-verified-file-copy.md), 근거와 적용 한계 | 검증된 출처 선택/복구 기록/배치/재개와 인계 CLI를 연결했다. | 버퍼 복사와 추가 대조의 실사용 비용 V1-10. 일반 보안 복제 V1-02, 장치 무손실 보장 없음. |
| [2026-12-06-windows-ci](../experiments/recovery/2026-12-06-windows-ci.md), 적용 범위와 한계 | Windows CI의 소유자/rename 관측 차이를 수정했다. 기록된 단계와 내용/파일ID를 함께 대조한다. | 일반 파일 E-032는 V1-02. 미배포 형식1 유지. Codex 권한을 변경하지 않음. |
| [2026-12-06_02-50-24-handoff-file-progress](../experiments/recovery/2026-12-06_02-50-24-handoff-file-progress.md), 근거와 한계 | DB와 파일이 하나의 원자 저장이라는 전제 없이 기록된 단계별 재개를 사용한다. | 외부 파일/장치까지 원자성 보장 없음. 미배포 마이그레이션은 추가하지 않음. |
| [2026-12-06_04-17-03-handoff-access-policy](../experiments/recovery/2026-12-06_04-17-03-handoff-access-policy.md), 근거와 남은 범위 | 최종 인계와 실제 두 설치의 TUI WIKI 수정/재개를 후속 검증했다. 권한은 현재 Codex 설정을 상속한다. | 다른 계정의 최초 준비/조직 정책은 V1-03의 지원 경계와 후속 확장. 자동 원본 정리 V1-05. |
| [2026-12-06_05-39-07-handoff-execution](../experiments/recovery/2026-12-06_05-39-07-handoff-execution.md), 공식 근거와 한계 | 최종 인계 뒤 CLI/TUI까지 연결했다. 내부 상태는 원본 감사 전체 복제가 아닌 새 위치 정책을 따른다. | 같은 사용자/관리자의 의도적 조작 전체 방어는 보장 밖. 일반 사용자 파일 보존 V1-02. |
| [2026-11-28_16-53-13-wiki-connect](../experiments/runtime/2026-11-28_16-53-13-wiki-connect.md), 남은 검증과 다음 단계 | 연결 저장/소유/중단 재개와 두 공식 설치의 실제 시작/수정/재개, Windows CI가 연결됐다. | 위치표 의미 V1-06, 전체 설치/갱신/복구 V1-01/02/05. |
| [2026-12-01_09-03-42-project-boundary](../experiments/runtime/2026-12-01_09-03-42-project-boundary.md), 검증의 한계 | 운영 값의 DB 소비와 실제 연결/사용자 확인/재개/호스트 실행을 완료했다. | 미배포 JSON 이전 제외. 전체 설치 V1-01, 일반 파일 보존 V1-02. |
| [2026-12-06_03-16-30-codex-discovery](../experiments/runtime/2026-12-06_03-16-30-codex-discovery.md), 남은 확인 | 공식 독립 설치 실행과 CLI 시작/재개/종료를 후속 실제 사용에서 확인했다. | 모든 미래 설치 형식은 보장하지 않음. 최종 지원 조합 V1-03. |
| [2026-12-06_05-56-52-connection-command](../experiments/runtime/2026-12-06_05-56-52-connection-command.md), 남은 경계 | 내부 WIKI 첫 준비와 실제 Codex 시작/재개는 후속 구현됐다. 미확인 계획 취소 진입은 이번 재검토에서 보완했다. | 내부/외부 관리 경계 V1-04, 위치표 의미 V1-06, 기기 명령/설치 V1-01. |
| [2026-12-06_06-19-12-codex-launch](../experiments/runtime/2026-12-06_06-19-12-codex-launch.md), 유지한 한계 | 권한 저장/자동 재사용 후보는 폐기하고 현재 Codex 설정/명시 옵션을 상속한다. 실제 수정/재개와 내부 준비는 확인했다. | 이전 권한 캐시는 후속 목표가 아님. 인증/권한 정책은 Codex 소유. |
| [2026-12-06_07-13-00-internal-wiki-setup](../experiments/runtime/2026-12-06_07-13-00-internal-wiki-setup.md), 한계 | 내부 첫 준비를 별도 Windows 검사로 확인했고 외부 WIKI 실제 대화는 후속 네 요청에서 확인했다. | 최종 내부 WIKI 실제 사용/지원 조합 V1-03, 관리 경계 V1-04. PC 자동 탐색은 목표 아님. |
| [2026-12-06_07-19-12-permission-query](../experiments/runtime/2026-12-06_07-19-12-permission-query.md), Windows 독립 Codex 실행과 권한 조회의 한계 | 공식 독립 설치를 구분해 실제 실행했다. 조회 지원과 설정 상속은 후속 결과와 함께 판단한다. | 프로필 조회 호환/진단 편의는 후속 후보. 임의 프로필/세션 대체 금지. |
| [2026-12-06_09-03-24-wiki-user-flow](../experiments/runtime/2026-12-06_09-03-24-wiki-user-flow.md), 적용 범위와 한계 | 두 공식 설치에서 외부 WIKI 읽기/수정/재개를 확인한 범위를 유지한다. | 모든 버전/정책 보장 아님. 내부 WIKI/최종 산출물 V1-03, 전체 필수 기능 V1-01/06/07/08/09. |

## 현재 근거의 연결

저장/인계/실제 사용의 대표 근거는 [WIKI 연결부터 확인한 결함과 후속 검증](../../development/release-readiness.md#wiki-연결부터-확인한-결함과-후속-검증)에 연결했다. 새 취소 진입은 [Windows 전체 재검증](../experiments/runtime/2026-12-06-pending-connection.md)을 따른다. 과거 이력에서 언급한 JSON/DB 개발 후보 이전은 첫 배포 의무가 아니며, 원본을 보존한 채 미지원으로 처리하는 현행 기준을 유지한다.
