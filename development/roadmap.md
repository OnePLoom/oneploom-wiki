# 개발 순서와 완료 상태

## 현재 위치

첫 배포를 준비하고 있다. 개발본에서 [기존 훅의 누락과 중복을 보완했다](../evidence/experiments/runtime/2026-12-16_12-59-25-harness-conflicts.md). 신뢰한 프로젝트에서 Codex 대화 재개와 WIKI 저장을 확인했다. [대화 중단과 재개](../evidence/experiments/runtime/2026-12-17_05-54-36-project-flow.md) 시험에서는 그사이 편집한 코드를 보존하고, 압축 뒤 파일 조회가 반복되던 문제와 계정이 달라 수정 전 사본을 열 수 없던 문제를 고쳤다. [첫 WIKI 연결](../evidence/experiments/runtime/2026-12-16_19-57-46-wiki-location.md)에서 위치 제안과 승인 후 생성, 중단 뒤 재개를 확인했다. 일반 대화에서는 [팀 포맷터로 변경한 파일 전체를 정렬하는 과정](../evidence/experiments/runtime/2026-12-16_23-01-53-format-changes.md)을 확인했다. [Codex 답변과 Git 초안](../evidence/experiments/runtime/2026-12-17_04-17-28-writing-guide.md)에서는 팀이 정한 언어와 양식을 유지했다.

[기존 두 사본을 옮겨 WIKI를 바꾼 뒤 갱신과 해제를 확인했다](../evidence/experiments/runtime/2026-12-17_08-21-29-project-lifecycle.md). [공개 소스 표본](../evidence/experiments/knowledge/2026-12-17_09-12-22-wiki-recovery.md)에서 요구와 상세 문서를 복원하고, 빠진 조건과 잘못된 근거를 대조했다. 일반 입력의 잘못된 보류를 고치고 [기능별 저장과 재조회](../evidence/experiments/knowledge/2026-12-17_09-12-22-wiki-recovery.md#빈-wiki에서-기능별로-찾아보기)를 별도 사본에서 확인했다.

[이슈 #72](https://github.com/OnePLoom/oneploom/issues/72)에서 [현재 Codex 대화에서 복원하는 방식](../decisions/knowledge/0018-reconstruction.md#현재-실행-방식)을 적용했다. [처음 만든 위치표로 답을 찾을 수 없던 문제](../evidence/experiments/knowledge/2026-12-20_13-29-16-wiki-direct.md)를 고친 뒤, 현재 동작과 당시 결정을 각각 조사하고 승인받은 문서를 저장했다. [저장한 WIKI만 받은 새 대화](../evidence/experiments/knowledge/2026-12-20_23-14-37-wiki-coverage.md#원래-팀-문서에서-다시-시작해도-답을-찾을-수-있는가)가 두 기능에서 각각 네 질문에 답했다. Windows에서는 역할별 조회 열 건으로 답이 있는 본문을 확인했다. 이 결과는 선택한 기능에 한정된다.

이전 개발본에서 [복원한 문서를 실제로 저장하고 다시 조회했다](../evidence/experiments/knowledge/2026-12-19_15-27-44-wiki-recovery.md). 당시 프로그램이 전송할 범위와 저장할 대상을 확인하고, Codex가 원문과 변경 이력을 해석해 원고를 작성하고 검토했다. 이후 [현재 대화와 별도 저장 명령을 함께 쓰는 방식](../evidence/experiments/knowledge/2026-12-20_04-54-31-wiki-conversation.md)으로 공개 사본 아홉 곳의 선택 범위와 여러 형태의 기존 WIKI를 확인했다. 파일이 저장된 뒤에도 정책을 결정할 질문과 확인할 수 없는 내용은 남을 수 있다.

| 이미 연결한 흐름 | 구현과 확인 범위 |
| --- | --- |
| 명령과 설치 | [프로젝트 발견](https://github.com/OnePLoom/oneploom/issues/1), [연결과 시작](https://github.com/OnePLoom/oneploom/issues/8), [사용자 명령](https://github.com/OnePLoom/oneploom/issues/11), [프로젝트 준비](https://github.com/OnePLoom/oneploom/issues/13), [진행 표시와 임시 자료 정리](https://github.com/OnePLoom/oneploom/issues/17) |
| 복원과 일상 개발 | [요구와 상세 문서의 복원](https://github.com/OnePLoom/oneploom/issues/19), [수동·대화형 변경의 WIKI 대조](https://github.com/OnePLoom/oneploom/issues/23), [테스트 보강과 재개](https://github.com/OnePLoom/oneploom/issues/25), [팀 포맷터 적용](https://github.com/OnePLoom/oneploom/issues/62) |
| 선택 Git 작업 | [PR 연계](https://github.com/OnePLoom/oneploom/issues/27), [이슈·커밋·PR과 기존 Project](https://github.com/OnePLoom/oneploom/issues/29), [게시 전 보호와 중단 뒤 대조](https://github.com/OnePLoom/oneploom/issues/33), [답변과 Git 작업 기록](https://github.com/OnePLoom/oneploom/issues/64), [이슈와 PR 재조회](https://github.com/OnePLoom/oneploom/issues/80), [Git 연결과 충돌 확인](https://github.com/OnePLoom/oneploom/issues/84). [검증 기록](../evidence/experiments/runtime/2026-12-24_20-29-54-git-connection.md)에서 게시 범위, 두 PR 사이에 발생한 충돌과 해결 후 재개를 확인했다. |
| 작업 사본 | [목록 등록과 선택](https://github.com/OnePLoom/oneploom/issues/36), [이동 후 재연결](https://github.com/OnePLoom/oneploom/issues/38), [WIKI 변경과 기록 분리](https://github.com/OnePLoom/oneploom/issues/40), [열린 대화에서 등록·변경](https://github.com/OnePLoom/oneploom/issues/44) |
| 설치 후 관리 | [프로젝트 갱신·복원](https://github.com/OnePLoom/oneploom/issues/46), [공식 배포본 설치와 계정 갱신](https://github.com/OnePLoom/oneploom/issues/48), [하네스 해제·재적용](https://github.com/OnePLoom/oneploom/issues/50), [저장 중 원본 보호](https://github.com/OnePLoom/oneploom/issues/52) |
| 기존 하네스 | [사용자 편집과 세션 복구의 공존](https://github.com/OnePLoom/oneploom/issues/58). 설치·갱신·해제 전후에 팀 훅과 편집을 보존한다. WIKI 복원도 현재 대화의 설정과 권한을 따른다. |
| 복구 자료 | [요청한 백업과 복원 확인](https://github.com/OnePLoom/oneploom/issues/42), [등록 백업의 선택 정리](https://github.com/OnePLoom/oneploom/issues/54), [저장 후 자동 정리와 과거 사본 보호](https://github.com/OnePLoom/oneploom/issues/56) |
| 개발 저장소 운영 | [변경별 검사와 시간 분산](ci.md), [기여자 공통 절차](https://github.com/OnePLoom/oneploom/issues/31), [검증 기록의 보존](https://github.com/OnePLoom/oneploom-wiki/pull/11). 배포 기능의 실행 증거와 구분한다. |

### 연결과 첫 실행의 확인 범위

[프로젝트별 WIKI 연결과 Codex 시작 이슈](https://github.com/OnePLoom/oneploom/issues/8)는 코드 PR9와 WIKI PR6의 병합을 확인해 완료했다. [사용자별 명령 설치와 관리 이슈11](https://github.com/OnePLoom/oneploom/issues/11)도 두 PR과 최종 main CI를 확인해 완료했다. [프로젝트 최초 준비와 조건부 하네스 이식 이슈13](https://github.com/OnePLoom/oneploom/issues/13)도 병합 후 마감했다. 앞선 단위의 완료 범위는 다음과 같다.

| 기능 | 현재 근거 | 남은 경계 |
| --- | --- | --- |
| 사용자별 프로젝트 등록과 선택 | [최초 등록, 목록 관리와 두 실행의 독립성](../evidence/experiments/runtime/2026-12-15-project-catalog.md), [이동 후 재연결](../evidence/experiments/runtime/2026-12-15_10-27-47-project-reconnect.md) | 최종 지원 환경별 확인 |
| 내부/외부 WIKI 연결 | [외부 연결](../evidence/experiments/runtime/2026-12-06_05-56-52-connection-command.md), [내부 첫 준비](../evidence/experiments/runtime/2026-12-06_07-13-00-internal-wiki-setup.md), [양방향 전환과 이전 기록 분리](../evidence/experiments/runtime/2026-12-15_11-25-42-wiki-switch.md) | 연결 변경은 개인 작업 사본에 적용. 기존 문서의 이동과 복사는 포함하지 않음 |
| 열린 Codex 대화 | [사본별 첫 등록과 변경, 취소와 접근 제한](../evidence/experiments/runtime/2026-12-15_14-47-13-chat-connect.md) | 배포 후보에서 실제 승인 화면과 권한별 재개 확인 |
| 최초 기록 인계와 재개 | [전체 인계](../evidence/experiments/recovery/2026-12-06_05-39-07-handoff-execution.md) | 사용자 파일의 모든 보안 속성 보존이나 전체 설치 완료를 뜻하지 않음 |
| Codex 발견/시작/재개 인계 | [실행 검증](../evidence/experiments/runtime/2026-12-06_06-19-12-codex-launch.md) | [현재 설정 상속](../evidence/experiments/runtime/2026-12-06_08-03-10-codex-settings.md)과 [실제 읽기/수정/재개](../evidence/experiments/runtime/2026-12-06_09-03-24-wiki-user-flow.md) 확인. 전체 설치기/다른 환경은 별도 |

이슈8 최종 제출본은 Windows 전체 1,235개를 통과했고 양쪽 main의 병합 후 CI도 성공했다([코드](https://github.com/OnePLoom/oneploom/actions/runs/48029538953), [WIKI](https://github.com/OnePLoom/oneploom-wiki/actions/runs/48029559226)). 취소 보완과 CI 실패/수정 이력은 [연결 취소](../evidence/experiments/runtime/2026-12-06-pending-connection.md), [Windows CI 보완](../evidence/experiments/recovery/2026-12-06-windows-ci.md)에 보존한다. 내부 WIKI의 공유 위치를 개인 경로로 복제하지 않고 같은 DB의 최초 준비/인계를 재사용한다. 외부 WIKI는 두 공식 설치에서 실제 네 요청의 읽기/수정/재개까지 확인했다.

이슈11의 사용자별 명령 설치·재사용·복구·제거와 중단 대응을 구현했다. 12/09에는 공통 프로그램을 사용자 설치 영역으로 옮기고 프로젝트 실행본/공유 project.json 의존을 제거했다. 내부/외부 WIKI의 첫 연결과 반복 사용은 개인 DB 하나로 처리한다. [현재 Windows 관측](../evidence/experiments/runtime/2026-12-09-user-runtime.md)에서 전체 1,245개 검사와 실제 패키지 설치를 확인했다. [초기 구현](../evidence/experiments/runtime/2026-12-08-command-entry.md)과 [관리 구현](../evidence/experiments/runtime/2026-12-08-command-management.md)의 수치는 당시 배치의 이력이며 현재 구조의 검증과 구분한다.

이슈13에서 [역할별 문서 위치 조회](../evidence/experiments/knowledge/2026-12-09-document-routing.md)에 이어 [최초 하네스 준비와 중단 복구](../evidence/experiments/runtime/2026-12-09-harness-initialization.md)를 구현하고 이번 범위를 검증했다. 첫 WIKI 입력, 프로젝트 자산의 보존/재사용, 미적용 계획 취소와 실제 설치 exe의 두 WIKI 구성을 확인했다. 이후 실제 Codex의 네 요청에서 문서 기반 구현, 수동 압축 후 복구, 기존 팀 skill의 재사용과 단순 질문의 도구 미호출을 확인했다. 첫 접근의 추가 승인과 시험 runtime 불일치 실패도 관측에 보존했다. 전체 출시 조건과 자동 압축, 상세 WIKI 복원은 별도다.

12/10에는 기존 규칙의 [의미 통합과 실제 지침 로드](../evidence/experiments/runtime/2026-12-09-rule-integration.md)를 보완했다. 사용자 방식의 재사용과 필수 충돌의 제한 변경을 구분하고, 같은 후보의 적용·원문 보존·추가 AI 없는 재실행을 확인했다. 이후 최종 PR 검사와 사용자 병합을 마쳤다. [CI 개선 이슈15](https://github.com/OnePLoom/oneploom/issues/15)의 변경 분류·분할 실행도 main에 반영했고, 검사 범위와 시간의 비교는 [CI 기준](ci.md#변경별-선택과-독립-실행)에 둔다.

## 첫 배포와 후속 개선의 구분

[출시 준비 점검](release-readiness.md)에 기능별 검증 근거와 남은 필수 조건을 모았다. 최초 설치와 조건부 사용/수동 압축 복구의 현재 구현은 위 관측을 따른다. 개발본에서 확인한 복원과 정리는 최종 배포 후보에서 실제 사용 흐름과 연결해 다시 확인한다. [후속 개선 목록](backlog.md)은 MCP, 로컬 AI, 추가 환경과 측정 후 최적화를 별도로 관리한다. 과거 근거의 ‘후속’을 무조건 다음 버전으로 해석하지 않는다.

이슈11에서는 사용자별 등록/PATH와 관리 중단 복구에 이어 [당시 배치 후보의 첫 연결](../evidence/experiments/runtime/2026-12-08-first-connection.md)을 연결했다. [설치된 명령의 사용자 흐름](../evidence/experiments/runtime/2026-12-08-installed-command-flow.md)에서 npm 시작과 native 재개, 외부 WIKI 편집 2회와 정상 종료를 확인했다. 당시 제출 소스의 Windows 전체 1,291개 검사도 통과했다. 이후 [공통 프로그램의 배치](../evidence/experiments/runtime/2026-12-09-user-runtime.md)를 바꿨으므로 과거 설치 위치를 현재 사용법으로 안내하지 않는다. 이슈8의 완료나 이번 명령 관리의 성공을 전체 제품의 출시 완료로 계산하지 않는다.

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
| 설치/관리 | 공식 자료, 계정별 명령 준비, 프로젝트 설치, 중단 후 인계와 정리, 실제 단계/처리량의 진행 표시 | 이슈11의 사용자 공통 wheel/관리 ZIP과 등록·복구·제거 완료. 이슈13의 프로젝트 최초 준비/중단 복구와 기존 규칙 통합을 main 반영 완료. 이슈17에서 설치 진행 표시와 용도가 끝난 명령/최초 인계 자료 정리를 구현하고 검증했다. [이슈 46](../evidence/experiments/runtime/2026-12-15_16-02-16-project-update.md)에서 승인한 하네스 갱신, 실패 후 재시도와 이전 구성 복원을 확인했다. [이슈 48](../evidence/experiments/runtime/2026-12-15_21-16-27-self-update.md)에서 첫 실행 도구, 직접 받은 ZIP, 계정 갱신과 현재 사본 선택을 확인했다. [이슈 50](../evidence/experiments/runtime/2026-12-15_23-05-47-project-detach.md)에서 한 사본의 해제와 재적용을 확인했다. 최종 배포 검증은 남음 |
| 조건부 작업 | 평소 요청과 직접 작성한 변경에서 필요한 WIKI와 테스트를 확인한다. | [변경과 원문 대조](../evidence/experiments/knowledge/2026-12-14-document-reviews.md), [누락 보강과 재개](../evidence/experiments/runtime/2026-12-14-verification-recovery.md)까지 확인했다. 개발본에서 [자동 압축 뒤 직접 편집과 추가 실패를 대조](../evidence/experiments/runtime/2026-12-22_19-57-09-session-resume.md)했다. 최종 설치 환경과 대표 프로젝트의 연속 사용은 남았다. |
| 지식 복원 | 원문과 이력 대조, 문서 작성과 재개, 사용자 편집 보존 | [현재 복원의 검증 범위](../verification/acceptance.md#wiki-문서-원본과-요구사항-작성의-검증)를 적용했다. [초기 구현](https://github.com/OnePLoom/oneploom/issues/19)에서 통과한 횟수를 합산하지 않는다. |
| 원격 연계 | 이슈·커밋·PR을 따로 또는 이어서 맡기고 제출본과 실제 병합을 확인한다. | [실제 원격과 모의 응답](../evidence/experiments/runtime/2026-12-15_01-34-13-git-workflow.md), [중단 뒤 확인](../evidence/experiments/runtime/2026-12-15-git-recovery.md)과 최종 조합의 검증 범위를 구별한다. |
| 이식/배포 | 실제 Windows 설치/사용, 기본/선택 기능, 갱신/복구, README와 라이선스 | 개발 패키지와 대표 실제 사용 확인. 공식 릴리스, 전체 관리/선택 기능과 최종 지원 조합은 미완료 |

최소 실행 경계가 생기면 이름과 구조가 다른 사례에 조기 적용한다. 전체 구현이 끝날 때까지 이식 시험을 미루지 않는다. 문서가 풍부한 사례의 연결과 빈 문서의 역공학을 별도로 검증한다.

## 다음 구현 단위

다음은 **아직 닫히지 않은 조건의 의존 순서**다. 이미 통과한 단위는 그 전제가 달라졌거나 목표 환경에서 다시 확인해야 할 때만 반복한다.

[일반 문서와 Git 작업의 조회 및 공유 범위](../evidence/experiments/runtime/2026-12-22_01-53-23-share-scope.md)를 개발본에서 확인했다. 평소 대화의 링크, 파일과 폴더 교체 시 조회와 스테이징, 두 저장소를 함께 맡겼다가 따로 재개하는 경우까지 확인했다. 기존 지침을 쓰는 팀이 [필수 동작의 변경을 검토](../design/runtime/update.md#팀-지침을-그대로-두고-갱신하기)한 뒤 갱신을 마치고 해제할 때까지 팀 원문이 보존됐다. [출시 조건](release-readiness.md#v1-전에-남은-필수-작업) V1-06, V1-09b, V1-10은 최종 설치 환경에서 다시 대조한다.

허용한 작업의 [변경 전후를 비교](../verification/README.md#변경-전후의-비교)했다. [문서 위치표](../design/knowledge/map.md#공통과-기능-범위)에 다른 기능의 보호 경로가 있어도 요청한 범위는 저장할 수 있었다. 계정 명령만 바꾼 경우에는 프로젝트에 적용한 스킬과 이전 제출 기록을 확인했다.

[한 프로젝트에서 수동 변경과 대화를 번갈아 진행](../evidence/experiments/runtime/2026-12-22_19-57-09-session-resume.md)했다. 파일을 확인하지 못하면 압축이 취소되던 문제를 고쳤다. 새 대화에서도 원래 실패와 추가 실패를 확인했고 승인한 수정 뒤에는 팀 편집과 부분 스테이징이 그대로 남았다. 실제 Windows 설치본과 WSL의 Codex를 연결한 결과다. 최종 Windows 지원 조합은 따로 확인한다.

[기존 팀 WIKI의 복원과 재개](../evidence/experiments/knowledge/2026-12-23_03-27-48-wiki-resume.md)를 개발본에서 확인했다. 팀원이 직접 고친 문서를 보존하면서 빠진 연결을 채웠다. 압축 뒤에 다른 일의 진행 기록이나 허용하지 않은 파일명을 조회하지 않는지 확인했다.

[IntelliJ의 팀 프로필로 직접 정렬한 결과](../evidence/experiments/runtime/2026-12-23_05-33-44-ide-format.md)와 일반 대화의 최종 파일을 대조했다. 사용자가 미리 편집한 줄과 부분 스테이징은 유지됐다. [후속 측정](../evidence/experiments/runtime/2026-12-23_08-39-41-format-cost.md)에서는 팀 명령 안에서 정렬을 실행한 시간과 Codex가 검증 지침을 읽고 사용한 토큰을 구분했다.

[Git 작업을 맡긴 두 시험 저장소](../evidence/experiments/runtime/2026-12-23_11-28-06-git-flow.md)에서 첫 PR을 만든 직후 중단하고 같은 작업으로 재개했다. PR을 더 만들지 않고 사람이 두 곳을 차례로 병합한 뒤 이슈를 마감했다. 이슈를 확인하지 못한 경우와 PR 버전이 달라진 경우의 안내를 구분했다.

[첫 설치 시험](../evidence/experiments/runtime/2026-12-24_00-55-30-windows-first-run.md)에서 계정 명령 준비가 멈춘 단계, 외부 WIKI 안내와 저장 뒤 확인할 항목을 구분했다. 팀이 하네스를 이미 준비했다면 Windows에서 공유 파일을 변경하지 않고 새 사본만 등록했다. WSL의 실제 대화에서는 문서 두 개를 쓴 뒤 중단했다. 재개할 때 사용자의 편집을 유지하고 남은 위치표만 반영했다.

새 Windows의 첫 시험은 설치 직전에 멈췄다. 수정된 미리보기부터 이어서 명령 설치, 첫 로그인, 두 WIKI의 대화 재개와 복원 도중 직접 쓴 내용의 보존까지 [같은 기기에서 확인했다](../evidence/experiments/runtime/2026-12-24_00-55-30-windows-first-run.md#같은-windows에서-처음-로그인한-뒤-이어-간-결과). 처음에는 프로젝트 훅을 확인하지 못했고 내부 WIKI의 기본 시작도 거절됐다. 이후 사용자가 직접 신뢰와 실행 설정을 검토했다.

수정본에서는 분석 중 나온 내부 지시를 화면에 내보내지 않는다. 파일 저장과 목록 등록, Codex에서 남은 설정 확인을 나눠 안내한다. Windows 시험 위치에서 첫 설치와 취소, 중단 뒤 재개, 제거와 대화 시작 조건을 다시 확인했다. 다음은 [배포 후보](release-readiness.md)에서 실제 첫 사용과 팀의 승인 절차를 확인하는 일이다. 로그인 화면까지 확인한 조합을 기본 설정에서 대화까지 성공한 조합으로 계산하지 않는다.

[프로젝트에 복사한 하네스의 고지](../evidence/experiments/runtime/2026-12-25_06-45-06-harness-notices.md)까지 개발본에서 확인했다. [v1.0.0 로컬 후보](../evidence/experiments/runtime/2026-12-27_06-18-37-v1-candidate.md)로 두 Codex 설치 방식과 내부 및 외부 WIKI를 조합해 확인했다. 같은 후보로 도구를 갱신하고 팀원이 Git으로 받은 사본까지 대조했다. 접근 규칙만 바뀐 첫 파일 작업에서는 진행 기록을 다시 확인한 뒤 백업까지 이어졌다. [백업 중 원본이 바뀌는 경우를 보완한 후보](../evidence/experiments/runtime/2026-12-27_09-07-15-backup-registration.md)로 같은 실행 순서와 이전 유효본의 보존을 다시 확인했다.

다음은 백업을 보완한 ZIP으로 Windows에서 실제 첫 설치와 사용자 승인을 확인하는 일이다. 이미 로그인한 환경에서는 로그인 과정을 새로 확인했다고 기록하지 않는다. 그 결과를 기다리는 동안에는 같은 후보를 별도 사본에 적용해 아래의 복원 품질 검증을 진행할 수 있다. 실제 첫 사용과 공개 후 다운로드는 각각 별도로 확인한다.

**배포 후보에서 다시 확인할 WIKI 복원 조건(V1-08)**

1. [요구와 검증 근거를 대조한다](../verification/acceptance.md#요구와-근거를-올바른-문서에-반영하는-검사). 잘못 연결된 설명과 명백한 중복을 걸러도 올바른 조건과 팀이 정한 검사 의무는 남아야 한다. [현재 파일과 과거 변경의 구분, 입력 보호, 분할 검토와 결정 문서 반영](../verification/acceptance.md#현재-작업-파일에서-저장된-문서까지-확인하는-검사)까지 배포 후보에서 다시 확인한다.
2. 기존 팀 문서에서 [시작 판본](../design/knowledge/wiki.md#복원할-코드의-기준)과 [과거 결정](../design/knowledge/wiki.md#선택한-변경과-결정-근거-보강)을 구분한다. 일부 질문에만 답해도 사용자가 직접 편집한 문장을 보존하며 관련 내용과 위치표를 보완하고 다시 찾을 수 있어야 한다.
3. 최종 Windows 지원 조합에서 설치한 뒤 실제 Codex 대화에서 자료 제공 동의, 모델 변경과 저장 승인을 확인한다. 여러 파일을 쓰는 도중 강제로 종료한 뒤 이미 반영한 부분과 남은 범위를 구분해 이어 가는지 살핀다.
4. 고정한 후보로 [전체 범위 복원과 표본 채점](../verification/acceptance.md#wiki-문서-원본과-요구사항-작성의-검증)을 진행한다. 저장해 다시 찾은 문서를 기준으로 삼고, 다른 구조의 독립 사본에서도 확인한다.

| 순서 | 남은 일 | 끝났다고 판단할 근거 |
| --- | --- | --- |
| 1. 실제 사용 흐름 연결 | V1-01·02·04~09b. 새 팀원과 기존 사용자의 설치·개발·복원·갱신·해제, 선택 기능과 정리 확인 | 내부·외부 WIKI, 이동·전환, 직접 작성과 대화형 변경, [같은 이벤트의 팀 훅과 복구 훅](../verification/acceptance.md#기존-하네스와의-공존), 자동 압축·재개, 권한 제한과 중단, 상세 복원과 원격 연계를 확인한다. 복구 중 필요한 자료가 남아 있어야 한다. |
| 2. 배포 후보 고정과 최종 확인 | V1-01·03·10. 실제 자산과 고지, 지원표, 설치·버전 안내, README와 기여 안내 마무리 | 깨끗한 Windows에서 실제 배포 절차를 따른다. 같은 배포본으로 외부 도구 갱신 전후를 비교한다. 보안 검사, 대표 사용 비용과 실패 시 다음 행동을 확인한다. |

앞 단계에서 실패하면 그 입력과 영향을 받은 경로부터 해결한다. 명령 설치·정리나 별도 사본 검사만으로 사용자 편집을 보존하는 전체 업데이트를 통과 처리하지 않는다. [출시 준비 점검](release-readiness.md)이 항목별 판정의 원본이다.

## 후속 범위

MCP, 로컬 AI, 다른 플랫폼/호스트, WSL/Linux 제품 지원은 후속 검토다. 필요한 상세 WIKI 복원과 선택 문서 확장, [Git 자동화](../design/sync.md#선택한-git-작업)는 첫 제공의 필수 범위에서 임의로 빼지 않는다. 토큰/시간/품질은 실제 같은 조건에서 비교하고 추가 기능 때문에 필수 검증을 줄이지 않는다.

### 백업 유실 복구의 기록 기반

최초 설치 인계에서는 같은 DB에 복구 준비와 후보 관측을 보존하고, 검증한 동일 내용의 출처가 있을 때 유실 백업을 복구한다. [복구 실행과 중단 재개](../evidence/experiments/recovery/2026-12-06_00-31-51-backup-repair-execution.md)에 이어 [최초 인계의 수신과 활성화](../evidence/experiments/recovery/2026-12-06_05-39-07-handoff-execution.md), [사용자 연결 명령](../evidence/experiments/runtime/2026-12-06_05-56-52-connection-command.md)까지 연결했다. 출처까지 유실된 자료의 복원, 일반 사용자 파일의 모든 보안 속성 보존과 전체 설치기는 완료 범위에 포함하지 않는다. 현재 기능 상태는 위 「현재 위치」를 따른다.
