# 개발 순서와 완료 상태

## 현재 위치

2026-12-14 현재 이슈13의 프로젝트 최초 준비와 하네스 이식, 이슈15의 개발 CI, WIKI PR11의 검증 자료 정리, 이슈17의 설치 화면과 내부 자료 정리는 병합을 마쳤다. [상세 WIKI 복원 이슈19](https://github.com/OnePLoom/oneploom/issues/19)와 [Windows 검사 분산 이슈21](https://github.com/OnePLoom/oneploom/issues/21)도 병합했다. [사용자 설치와 팀 공유의 경계](../design/runtime/install.md#사용자-설치와-팀-공유의-경계)를 유지한다.

[프로젝트별 WIKI 연결과 Codex 시작 이슈](https://github.com/OnePLoom/oneploom/issues/8)는 코드 PR9와 WIKI PR6의 병합을 확인해 완료했다. [사용자별 명령 설치와 관리 이슈11](https://github.com/OnePLoom/oneploom/issues/11)도 두 PR과 최종 main CI를 확인해 완료했다. [프로젝트 최초 준비와 조건부 하네스 이식 이슈13](https://github.com/OnePLoom/oneploom/issues/13)도 병합 후 마감했다. 앞선 단위의 완료 범위는 다음과 같다.

| 기능 | 현재 근거 | 남은 경계 |
| --- | --- | --- |
| 사용자별 프로젝트 등록과 선택 | [최초 등록, 목록 관리와 두 실행의 독립성](../evidence/experiments/runtime/2026-12-15-project-catalog.md), [이동 후 재연결](../evidence/experiments/runtime/2026-12-15_10-27-47-project-reconnect.md) | 최종 지원 환경별 확인 |
| 내부/외부 WIKI 연결 | [외부 연결](../evidence/experiments/runtime/2026-12-06_05-56-52-connection-command.md), [내부 첫 준비](../evidence/experiments/runtime/2026-12-06_07-13-00-internal-wiki-setup.md), [양방향 전환과 이전 기록 분리](../evidence/experiments/runtime/2026-12-15_11-25-42-wiki-switch.md) | 연결 변경은 개인 작업 사본에 적용. 기존 문서의 이동과 복사는 포함하지 않음 |
| 최초 기록 인계와 재개 | [전체 인계](../evidence/experiments/recovery/2026-12-06_05-39-07-handoff-execution.md) | 사용자 파일의 모든 보안 속성 보존이나 전체 설치 완료를 뜻하지 않음 |
| Codex 발견/시작/재개 인계 | [실행 검증](../evidence/experiments/runtime/2026-12-06_06-19-12-codex-launch.md) | [현재 설정 상속](../evidence/experiments/runtime/2026-12-06_08-03-10-codex-settings.md)과 [실제 읽기/수정/재개](../evidence/experiments/runtime/2026-12-06_09-03-24-wiki-user-flow.md) 확인. 전체 설치기/다른 환경은 별도 |

이슈8 최종 제출본은 Windows 전체 1,235개를 통과했고 양쪽 main의 병합 후 CI도 성공했다([코드](https://github.com/OnePLoom/oneploom/actions/runs/48029538953), [WIKI](https://github.com/OnePLoom/oneploom-wiki/actions/runs/48029559226)). 취소 보완과 CI 실패/수정 이력은 [연결 취소](../evidence/experiments/runtime/2026-12-06-pending-connection.md), [Windows CI 보완](../evidence/experiments/recovery/2026-12-06-windows-ci.md)에 보존한다. 내부 WIKI의 공유 위치를 개인 경로로 복제하지 않고 같은 DB의 최초 준비/인계를 재사용한다. 외부 WIKI는 두 공식 설치에서 실제 네 요청의 읽기/수정/재개까지 확인했다.

이슈11의 사용자별 명령 설치·재사용·복구·제거와 중단 대응을 구현했다. 12/09에는 공통 프로그램을 사용자 설치 영역으로 옮기고 프로젝트 실행본/공유 project.json 의존을 제거했다. 내부/외부 WIKI의 첫 연결과 반복 사용은 개인 DB 하나로 처리한다. [현재 Windows 관측](../evidence/experiments/runtime/2026-12-09-user-runtime.md)에서 전체 1,245개 검사와 실제 패키지 설치를 확인했다. [초기 구현](../evidence/experiments/runtime/2026-12-08-command-entry.md)과 [관리 구현](../evidence/experiments/runtime/2026-12-08-command-management.md)의 수치는 당시 배치의 이력이며 현재 구조의 검증과 구분한다.

이슈13에서 [역할별 문서 위치 조회](../evidence/experiments/knowledge/2026-12-09-document-routing.md)에 이어 [최초 하네스 준비와 중단 복구](../evidence/experiments/runtime/2026-12-09-harness-initialization.md)를 구현하고 이번 범위를 검증했다. 첫 WIKI 입력, 프로젝트 자산의 보존/재사용, 미적용 계획 취소와 실제 설치 exe의 두 WIKI 구성을 확인했다. 이후 실제 Codex의 네 요청에서 문서 기반 구현, 수동 압축 후 복구, 기존 팀 skill의 재사용과 단순 질문의 도구 미호출을 확인했다. 첫 접근의 추가 승인과 시험 runtime 불일치 실패도 관측에 보존했다. 전체 출시 조건과 자동 압축, 상세 WIKI 복원은 별도다.

12/10에는 기존 규칙의 [의미 통합과 실제 지침 로드](../evidence/experiments/runtime/2026-12-09-rule-integration.md)를 보완했다. 사용자 방식의 재사용과 필수 충돌의 제한 변경을 구분하고, 같은 후보의 적용·원문 보존·추가 AI 없는 재실행을 확인했다. 이후 최종 PR 검사와 사용자 병합을 마쳤다. [CI 개선 이슈15](https://github.com/OnePLoom/oneploom/issues/15)의 변경 분류·분할 실행도 main에 반영했고, 검사 범위와 시간의 비교는 [CI 기준](ci.md#변경별-선택과-독립-실행)에 둔다.

## 첫 배포와 후속 개선의 구분

[출시 준비 점검](release-readiness.md)에 이번 이슈의 해결/보완과 v1 필수 미완료 조건을 모았다. 최초 설치와 조건부 사용/수동 압축 복구의 현재 구현은 위 관측을 따른다. 전체 갱신·해제·관리와 정리, 상세 WIKI 복원 및 원격 연계의 최종 지원 조합 검증이 남아 있다. [후속 개선 목록](backlog.md)은 MCP, 로컬 AI, 추가 환경과 측정 후 최적화를 별도로 관리한다. 과거 근거의 ‘후속’을 무조건 다음 버전으로 해석하지 않는다.

이슈11에서는 사용자별 등록/PATH와 관리 중단 복구에 이어 [사용자 지정 위치의 첫 연결](../evidence/experiments/runtime/2026-12-08-first-connection.md)을 연결했다. [설치된 명령의 사용자 흐름](../evidence/experiments/runtime/2026-12-08-installed-command-flow.md)에서 npm 시작과 native 재개, 외부 WIKI 편집 2회와 정상 종료를 확인했다. 최종 소스의 Windows 전체 1,291개 검사도 통과했다. 전체 프로젝트 이식, 최종 지원 조합과 외부 업데이트 전후 검증은 남아 있다. 이슈8의 완료나 이번 명령 관리의 성공을 전체 제품의 출시 완료로 계산하지 않는다.

## 기반 구현 이력

아래는 기반 구현 당시의 범위와 관측 이력이다. 각 시점의 ‘후속’ 표시는 현재 미완료 목록을 덮지 않는다.


당시 내부 구현은 [백업 복구와 재개](../evidence/experiments/recovery/2026-12-06_00-31-51-backup-repair-execution.md)에 이어 [최초 인계의 기록 전환](../evidence/experiments/recovery/2026-12-06_00-50-42-handoff-records.md)을 연결한 것이다. 실제 원본/대상 DB의 준비, 수신, 원본 확인과 활성화를 구분한다. 후속으로 [공통 쓰기/운영 조회의 인계 차단](../evidence/experiments/recovery/2026-12-06_01-14-46-handoff-access.md)을 연결했다. [파일 목록의 참조와 부재](../evidence/experiments/recovery/2026-12-06_01-38-04-handoff-manifest.md)를 같은 기록의 생성/조회/수신에 연결했고 전체957개를 확인했다. 전체 파일 인계 실행과 CLI/Codex 사용 검증은 남아 있으며 내부 검사만으로 완료로 올리지 않는다.

앞선 [새 DB 확보와 준비 기록의 사본 연결](../evidence/experiments/recovery/2026-12-04_23-31-44-database-reservation.md)과 [DB 내용 순회와 인계 지문](../evidence/experiments/recovery/2026-12-04_21-41-52-database-content.md)의 전체 내용/보호 수명 기준은 유지한다.

앞선 [내부 Git 제외 준비](../evidence/experiments/recovery/2026-12-04_20-08-53-state-exclusion.md)는 기존 공유 규칙을 보존하고 없는 경우 허용된 최초 준비에서 내부 규칙을 생성한다. Windows 전체627개로 원본 보존, 중단/실패와 DB 생성 전 순서를 확인했다. [첫 배포 DB 형식 기준](../evidence/experiments/recovery/2026-12-04_04-52-16-database-baseline.md)은 현재 구조의 번호를1로 맞췄다.

앞선 [새 DB 사본의 생성과 전체 기록 대조](../evidence/experiments/recovery/2026-12-03_22-21-31-database-backup.md)는 원본을 읽기 보호하고 아직 없는 후보에만 같은 DB를 복사해 새 연결에서 구조/CHECK/외래키와 전체 행/자료형을 대조한다. 신규 26개를 포함한 Windows 전체 582개가 통과했다. 당시 DB 형식 3과 조회/쓰기 계약을 유지한 관측이며, 사본 성공을 인계 활성화로 처리하지 않는다.

앞선 [최초 계획 재조회](../evidence/experiments/recovery/2026-12-03_21-00-03-setup-inspection.md)는 유일한 미실행 후보와 현재 WIKI를 확인하는 읽기 기능이다. 전체 DB 사본을 이 조회나 평소 시작의 필수 작업으로 추가하지 않는다. 내부 제외 준비의 연결 이후 외부 기록과 필요한 일반 자료의 인계, 이미 실행한 기록의 복구, 발견 JSON의 최초 준비, CLI 확인/재개와 Codex 실행을 순서에 맞게 연결한다. 기존 파일 갱신의 감사 SACL 등 보안 속성 보존은 이 변경으로 해결된 것으로 처리하지 않는다.

당시에는 [프로젝트 연결 저장 책임](../discussions/runtime/connection-storage.md)의 보완안 E를 채택해 구현했다. 기존 DB의 현용 연결 조회와 기존 WIKI 검사 전달에 이어, 같은 DB의 변경 계획에 승인/취소를 저장하는 내부 단위를 구현했다. [확인 이력 검증](../evidence/experiments/recovery/2026-11-30_07-20-44-plan-decisions.md)에서 새 18개를 포함한 Windows 전체 225개와 별도 설계 SQL 결합 4개가 통과했다. 이후 [새 DB 파일 확보](../evidence/experiments/recovery/2026-11-30_08-32-19-database-creation.md)를 구현하고 새 14개를 포함한 Windows 전체 239개를 확인했다. 이후 [제품 초기화](../evidence/experiments/recovery/2026-11-30_09-51-02-database-initialization.md)에서 구조와 첫 작업/계획 초안의 동시 저장, 재조회와 확정 계획 고정을 구현했고 Windows 전체 263개가 통과했다. 이후 [변경 계획 준비](../evidence/experiments/recovery/2026-11-30_12-16-13-plan-preparation.md)에서 단위/선행 관계/검사 의무의 묶음 저장과 현재 참조 연결을 구현했고 Windows 전체291개가 통과했다. 내부 저장과 전체 사용자 흐름은 구분한다. [저장된 확인 범위와 재대조](../evidence/experiments/recovery/2026-12-01_09-31-39-plan-review.md)는 내부 기능으로 연결했고 Windows 전체326개가 통과했다. [실제 외부 WIKI 입력의 계획 준비](../evidence/experiments/recovery/2026-12-01_11-14-07-connection-plan.md)는 기존 정상 DB를 대상으로 구현해 Windows 전체349개가 통과했다. [승인한 연결의 내부 적용](../evidence/experiments/recovery/2026-12-01_12-12-08-connection-apply.md)에서 현용 값과 적용 관측의 동일 저장, 종류별 완료 조건을 연결했고 Windows 전체376개가 통과했다. [새 DB의 최초 연결 계획 준비](../evidence/experiments/recovery/2026-12-01_16-00-30-connection-setup.md)는 구조/첫 작업과 같은 저장으로 구현해 Windows395개를 확인했다. [시작 전 운영 연결 조회](../evidence/experiments/recovery/2026-12-01_19-02-40-connection-entry.md)는 CLI의 DB 소비와 기존 JSON 분기를 연결했고 Windows428개를 확인했다. [프로젝트 상태 생성 전 Git 제외 검사](../evidence/experiments/recovery/2026-12-02_06-10-45-state-prerequisites.md)를 연결해 Windows458개를 확인했다. [같은 루트의 실행 소유](../evidence/experiments/recovery/2026-12-02_11-33-47-state-ownership.md)를 최초 연결 준비에 붙였다. 최초 준비의 호출 조건과 외부 plan_ref/사용자 확인, 나머지 반영 경계의 소유/제외 규칙 준비와 중단 재개 및 실제 실행은 후속이며, 발견 JSON의 기존 파일 충돌, 새 clone/경로 이동/기록 유실, DB 오류/형식 차이와 이전 구성 복원은 이번 기능 PR 전 필수 확인이다. 기존 파일 보존 실패를 성공으로 바꾸지 않는다.

당시 진행 단위는 [프로젝트별 WIKI 연결과 Codex 시작](https://github.com/OnePLoom/oneploom/issues/8)이다. 첫 변경 묶음에서 등록된 WIKI와 위치표의 읽기 전용 확인을 구현하고 Windows 전체 검사 96개를 통과했다. 당시 연결 저장과 실제 Codex 실행은 후속이었으며 현재 내부 구현 범위는 위 상태를 따른다. [첫 단계의 관측과 한계](../evidence/experiments/runtime/2026-11-28_16-53-13-wiki-connect.md)를 구분한다.

후속 묶음에서는 연결 저장에 필요한 기존 SQLite DB의 열기와 짧은 트랜잭션을 구현했다. 새 23개를 포함한 Windows 전체 119개가 통과했으며 [기록 보호의 확인 범위](../evidence/experiments/recovery/2026-11-28_17-57-33-state-connection.md)를 남겼다. 당시에는 최초 DB 생성, 변경 계획/승인과 실제 설정 파일 반영이 연결 전이었으며 최신 범위는 위 현재 상태를 따른다.

다음 준비 묶음은 기존 파일의 Windows 보호 읽기다. 새 21개를 포함한 전체 140개가 통과했으며 [배타적 접근과 새 하드 링크의 한계](../evidence/experiments/recovery/2026-11-28_20-15-24-file-protection.md)를 확인했다. 이 함수는 읽기 전용이며, 실제 쓰기 전에 파일 반영 방식의 경합 조건을 재검토한다. DB 생성/계획/확인 기록과 Codex 실행의 미완료 범위는 그대로 남는다. [파일 반영의 후속 비교](../evidence/experiments/recovery/2026-11-29_00-12-43-file-replacement.md)로 다음 후보와 경로 공백/권한 보존의 추가 검증 조건을 정리했다. 이후 [보호된 이름 변경](../evidence/experiments/recovery/2026-11-29_03-30-29-file-rename.md)을 구현하고 신규 27개를 포함한 Windows 전체 167개를 확인했다. 빈 부모 보호, 자체 공유 충돌과 상대 목적지 API 오류를 수정했다. 이 내부 단위는 아직 CLI 연결 저장이나 전체 재개 기능에 적용되지 않았다. 이후 [새 후보 생성](../evidence/experiments/recovery/2026-11-29_06-46-10-file-candidate.md)을 구현하고 신규 21개를 포함한 전체 188개를 확인했다. 메타데이터 복사는 합성 관측 단계이며 DB/설정 반영과 연결 전이다. [후속 보안 비교](../evidence/experiments/recovery/2026-11-30_05-02-19-file-security.md)는 기본 입력의 보정과 본문 복사 전 실패 차단을 확인했다. 다른 부모의 상속 두 경우와 전체 감사 정보 보존은 해결되지 않아 제품 복사/연결 저장의 완료로 표시하지 않는다.

독립 코드/WIKI의 준비와 MIT 적용 뒤 첫 발견 기능을 구현하고, 2026-11-27 양쪽 PR의 main 반영과 작업 마감까지 확인한 단계다. 명령, 대상 선택과 설정 읽기의 Windows 자동 검사 59개는 구현 당시의 통과 결과이며, 병합된 코드와 검사 입력의 동일성을 확인해 재사용했다. 실제 WIKI/권한 연결, Codex 실행, 설치 패키지와 릴리스는 아직이다. [첫 구현 기록의 「병합과 작업 마감」](../evidence/experiments/runtime/2026-11-25_16-13-58-project-discovery.md)에서 실제 PR과 최종 커밋을 확인한다. 첫 기능의 main 반영과 제품 전체의 배포 완료를 구분한다.

현재 구조 보완에서는 [공통 오류와 Windows 구현의 분리](../evidence/experiments/recovery/2026-12-01_06-30-18-windows-boundary.md)를 먼저 적용했고, 기존 Windows 291개 검사를 유지해 재검증했다. 이어서 [계획 패키지와 고정 값](../evidence/experiments/recovery/2026-12-01_07-38-09-plan-boundary.md)을 분리했고 Windows 전체 301개가 통과했다. 이후 [DB 기반과 초기화 분리](../evidence/experiments/recovery/2026-12-01_08-16-18-state-boundary.md)를 적용해 기존 301개와 새 경계 3개를 포함한 Windows 전체 304개가 통과했다. [내부 함수 명명 보완](../evidence/experiments/recovery/2026-12-01_08-42-53-internal-interfaces.md)에서도 같은 Windows304개를 재확인했다. [프로젝트 책임 분리](../evidence/experiments/runtime/2026-12-01_09-03-42-project-boundary.md)에서 discovery/config/connection/store와 CLI 선택을 정리했고 같은 Windows304개를 재검증했다. 기존 DB의 실제 WIKI 입력 계획 작성은 위 최신 결과를 따르며, 최초 준비와 확인/적용 연결은 이어서 진행한다.

## 순서

| 단계 | 작업과 완료 조건 | 현재 상태 |
| --- | --- | --- |
| 설계 | 필수 범위, 조건부 탐색/검증, 상태/복구, 설치와 보존의 책임/계약 | 채택 원칙과 상세 명세 있음. 미확정 인터페이스는 해당 문서에 표시 |
| 개발 준비 | 두 저장소, 문서 범위와 Git 규칙, 첫 준비 커밋 | 초기 준비 커밋, MIT 적용과 원격 main 공유 완료 |
| 첫 실행 | 입력/도움말, 프로젝트 발견, 설치본 식별, WIKI 연결과 현재 Codex로 시작 | WIKI 연결/실행 인계와 두 공식 설치의 실제 사용을 검증하고 main 반영 완료 |
| 설치/관리 | 공식 자료, 계정별 명령 준비, 프로젝트 설치, 중단 후 인계와 정리, 실제 단계/처리량의 진행 표시 | 이슈11의 사용자 공통 wheel/관리 ZIP과 등록·복구·제거 완료. 이슈13의 프로젝트 최초 준비/중단 복구와 기존 규칙 통합을 main 반영 완료. 이슈17에서 설치 진행 표시와 용도가 끝난 명령/최초 인계 자료 정리를 구현하고 검증했다. 코드 PR18/WIKI PR12와 main 검사를 마쳤으며 전체 갱신/해제와 최종 배포 통합은 남음 |
| 조건부 작업 | 필요한 지침/검사 선택, 원래 실패 재시도, 세션 문맥과 실행 재개 | 이슈13에서 이식과 실제 문서 기반 구현/수동 압축 재개를 확인. 기존 규칙 의미 통합을 보완하고 main 반영 완료. 자동 압축과 최종 지원 조합은 남음 |
| 지식 복원 | 코드/이력 분석, 상세 후보, 근거/관계, 재실행과 사용자 변경 보존 | [이슈 19](https://github.com/OnePLoom/oneploom/issues/19)에서 범위 선택부터 후보 검토, 승인 반영과 중단 재개까지 구현했다. [실제 분석](../evidence/experiments/knowledge/2026-12-11-reconstruction-preview.md#요구사항과-인용-범위-대조), [여러 문서 반영](../evidence/experiments/knowledge/2026-12-11-reconstruction-preview.md#여러-문서-반영과-누락-대조), [설정 대조와 분할 복원](../evidence/experiments/knowledge/2026-12-11-reconstruction-preview.md#설정-대조와-분할-복원의-완료-범위), [중단과 위치표 재점검](../evidence/experiments/knowledge/2026-12-11-reconstruction-preview.md#복원-중단과-위치표-재점검)으로 검증했다. 대규모 실사용에서의 누락과 비용은 별도로 평가한다 |
| 원격 연계 | [이슈 27](https://github.com/OnePLoom/oneploom/issues/27)의 준비된 브랜치와 PR 연계를 병합했다. [이슈 29](https://github.com/OnePLoom/oneploom/issues/29)에서 [선택한 Git 작업](../design/sync.md#선택한-git-작업)을 확장했다. | [Windows와 GitHub 관측](../evidence/experiments/runtime/2026-12-15_01-34-13-git-workflow.md)과 최종 배포 조합의 검증 범위를 구별한다. |
| 이식/배포 | 실제 Windows 설치/사용, 기본/선택 기능, 갱신/복구, README와 라이선스 | 개발 패키지와 대표 실제 사용 확인. 공식 릴리스, 전체 관리/선택 기능과 최종 지원 조합은 미완료 |

최소 실행 경계가 생기면 이름과 구조가 다른 사례에 조기 적용한다. 전체 구현이 끝날 때까지 이식 시험을 미루지 않는다. 문서가 풍부한 사례의 연결과 빈 문서의 역공학을 별도로 검증한다.

## 다음 구현 단위

명령 설치 PR 검토 중 추가한 제안은 [확장 순서와 설계 조건](../discussions/development/improvement-sequence.md)에 연결한다. 당시 이슈11에는 늘어난 검사의 CI 시간 상한을 보완했다. 별도 CI 개선은 이슈15에서 측정/분류/필수 결과의 검증과 병합을 마쳤고, 내부 WIKI 신규/기존 자료 연결은 아래 기존 v1 설치/복원 단위에서 검증한다. 기여자 공통 자산은 별도 개발 환경 작업, 새 예방 훅은 v1 기준을 보존한 P1 비교, 병렬 작업 지원은 P2로 구분한다.

[일반 개발 중 WIKI 탐색과 반영 이슈23](https://github.com/OnePLoom/oneploom/issues/23)은 [첫 배포의 하네스 동작 기준](../design/module.md#첫-배포의-하네스-동작-기준)에 따라 복원한 문서를 사용하는 단계다. [선택한 범위의 대조와 실제 반영](../evidence/experiments/knowledge/2026-12-14-document-reviews.md)을 확인했다.

[이슈25](https://github.com/OnePLoom/oneploom/issues/25)에서는 같은 개발 대화에서 필요한 테스트만 보강하고 중단된 검사를 이어간다. [검증 재개와 반복 문제 대응](../evidence/experiments/runtime/2026-12-14-verification-recovery.md)에서 실제 실행과 모의 중단을 구분한다. [출시 준비 점검](release-readiness.md)에서 대표 프로젝트의 연속 작업과 압축, 선택 문서 확장, 제품 PR 연계와 최종 배포 검증을 확인한다. 구조별 성능 비교는 [출시 후 우선 작업](backlog.md#출시-후-우선-개선)에 둔다.

제품 연결 확장의 선행 작업인 [개발 검증 CI](ci.md#main-병합과-검사)는 2026-11-28 양쪽 main 반영과 병합 후 검사까지 완료했다. 코드 69개, WIKI 27개와 전체 내부 링크 검사가 통과했고, 양쪽 main의 필수 검사도 유지되고 있다. 기존 실패와 수정 근거는 CI 기록에 보존한다. 개발 CI의 완료를 제품의 조건부 검증/원격 연계 기능 완료로 계산하지 않는다.

공개 검증 기록은 재현에 필요한 조건, 실패, 관측 결과와 한계를 남긴다. 남은 항목은 [실행 설계](../design/runtime/entry.md), [개발 대응](migration.md), [수용 기준](../verification/acceptance.md)을 함께 대조한다. 기존 발견 결과를 실행 허가로 보거나 기기 파일과 PATH의 기록·복구를 생략하지 않는다.

## 후속 범위

MCP, 로컬 AI, 다른 플랫폼/호스트, WSL/Linux 제품 지원은 후속 검토다. 필요한 상세 WIKI 복원과 선택 문서 확장, [Git 자동화](../design/sync.md#선택한-git-작업)는 첫 제공의 필수 범위에서 임의로 빼지 않는다. 토큰/시간/품질은 실제 같은 조건에서 비교하고 추가 기능 때문에 필수 검증을 줄이지 않는다.

### 백업 유실 복구의 기록 기반

같은 DB에 복구 준비와 후보 관측을 보존하고, 검증한 동일 내용의 출처가 있을 때 유실 백업을 복구한다. [복구 실행과 중단 재개](../evidence/experiments/recovery/2026-12-06_00-31-51-backup-repair-execution.md)에 이어 [최초 인계의 수신과 활성화](../evidence/experiments/recovery/2026-12-06_05-39-07-handoff-execution.md), [사용자 연결 명령](../evidence/experiments/runtime/2026-12-06_05-56-52-connection-command.md)까지 연결했다. 출처까지 유실된 자료의 복원, 일반 사용자 파일의 모든 보안 속성 보존과 전체 설치기는 완료 범위에 포함하지 않는다. 현재 기능 상태는 위 「현재 위치」를 따른다.
