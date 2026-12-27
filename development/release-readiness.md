# 첫 배포 준비 점검

이 표는 [첫 배포 요구](../REQUIREMENTS.md)에 대한 **검증 기준**이다. V1 번호는 같은 조건을 계속 추적하기 위한 식별자다. [실제 개발 순서](roadmap.md#다음-구현-단위)는 사용자 자료에 미칠 영향, 다른 기능을 막는지와 남은 실사용 검증을 기준으로 정한다.


새 문제의 우선순위와 후속 버전 분류는 [후속 개선의 기준](backlog.md#우선순위와-버전의-구분)을 따른다. 필수 입력/취소의 일관성과 실패 뒤 해결 안내는 [공통 입력 계약](../design/runtime/entry.md#명령-입력과-결과-안내) 및 [실패 안내](../design/runtime/install.md#실행-전-안내와-중단-시-도움)에 따라 해당 기능의 완료 조건으로 확인한다.

## 판단 기준과 관리 방식

내부 WIKI는 빈 문서 위치와 기존 원문이 있는 경우를 구분한다. [최초 준비](../evidence/experiments/runtime/2026-12-09-harness-initialization.md), [상세 복원](../evidence/experiments/knowledge/2026-12-11-reconstruction-preview.md), [일반 개발](../evidence/experiments/knowledge/2026-12-14-document-reviews.md)의 근거를 함께 본다. [기여자용 도구](../evidence/experiments/development/2026-12-15-contributor-skills.md)는 제품의 Git 자동화 검증에 합산하지 않는다.

데이터 유실, 권한 확대, 다른 프로젝트의 변경, 필수 기능의 실패 또는 완료 오보고는 첫 배포 전에 해결한다. 이미 채택한 필수 기능에 구현이나 실제 검증이 남았다면 같은 기준을 적용한다. 단순히 아직 구현되지 않았다는 이유로 다음 버전으로 옮기지 않는다.

필수 기능의 결함과 해당 기능의 완료에 필요한 보완은 같은 작업에서 처리한다. 독립된 구현은 [선행 관계](roadmap.md)에 맞춘다. 선택 기능의 확대와 측정 후 개선은 [후속 목록](backlog.md)에 분리한다.

[첫 배포의 조건부 실행](../design/module.md#첫-배포의-하네스-동작-기준)은 복원한 문서를 이후 개발에서 올바르게 찾아 쓰는 과정까지 포함한다. V1-08의 복원과 V1-06의 일반 갱신은 각각 확인한다. V1-07은 작업 전환과 대화별 복구까지 포함한다. 일반 검사의 [추가 DB 기록과 비용 비교](https://github.com/OnePLoom/oneploom/issues/10)는 출시 후 진행한다.

과거 실험의 실패와 당시 미완료 설명은 남긴다. 현재 판정은 후속 코드, 회귀 검사와 실제 사용 근거까지 대조해 갱신한다. 이슈는 실제로 시작할 작업과 완료 조건을 관리하고, 커밋마다 새 이슈/댓글을 만들지는 않는다. 배포 기능을 새로 시작할 때 이 표의 관련 행을 작업 이슈에 연결한다. PR 병합만으로 미실행 출시 조건을 완료로 처리하지 않는다.

참고한 공개 사례와 이번 적용은 다음과 같다. 외부 절차를 참고했으며 코드나 문서 양식을 복제하지 않았다.

| 공개 근거 | 확인한 방식 | 이번 적용 |
| --- | --- | --- |
| [CPython 분류](https://devguide.python.org/triage/labels/) | 현재/다음 출시를 막는 문제를 따로 표시하고 릴리스 담당자가 판단 | 출시 필수와 단순 개선을 구분. 후속 필수 작업을 완료로 숨기지 않음 |
| [Kubernetes 우선순위](https://www.kubernetes.dev/docs/guide/issue-triage/) | 핵심 기능/빌드/보안의 긴급 문제와 출시를 막지 않는 개선을 구분 | 영향과 실패 결과로 우선순위를 판단. 테스트 개수로 중요도를 정하지 않음 |
| [VS Code 분류](https://github.com/microsoft/vscode/wiki/Issues-Triaging) | 채택된 backlog와 미채택 후보, 구체 iteration을 구별 | 후속 후보에 다음 버전 번호나 날짜를 임의 약속하지 않음 |
| [React Native Windows 분류](https://github.com/microsoft/react-native-windows/wiki/Triage-Process) | Release, Next, Backlog가 서로 다른 실행 의사를 표시 | 같은 v1 안의 후속 개발과 v1 이후 확장을 구별 |
| [GitHub milestone](https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones) | 이슈/PR 묶음으로 진행을 추적 | 현행 이슈 중심 Project를 유지. 목록 정리만을 위해 원격 자동화와 별도 상태 체계를 늘리지 않음 |

## WIKI 연결부터 확인한 결함과 후속 검증

다음은 [WIKI 연결과 Codex 시작](https://github.com/OnePLoom/oneploom/issues/8)에서 출발한 결함과 후속 검증 기록이다. 전체 제품의 남은 일은 아래 V1 항목을 따른다.

2026-12-09 이슈11의 [사용자 설치와 팀 공유 경계](../design/runtime/install.md#사용자-설치와-팀-공유의-경계)를 보완했다. 공통 프로그램은 사용자 wheel에 포함하고 소비 프로젝트의 실행 코드/공유 발견 파일 의존을 제거했다. [실제 패키지와 Windows 검증](../evidence/experiments/runtime/2026-12-09-user-runtime.md)에서 내부/외부 WIKI 첫 연결·재사용과 개인 상태 제외를 확인했다. 전체 조건부 하네스 이식과 공식 제품 릴리스는 아래 v1 미완료 조건을 유지한다.

[기록별 한계 대조](../evidence/cases/wiki-connect-review.md)에 기존 실험 50개의 한계 52개 절을 각각 연결했다. 아래는 중복된 원인을 묶은 현재 판단이다.

| 항목 | 문제와 현재 처리 | 근거/남은 경계 |
| --- | --- | --- |
| 연결과 기록의 불일치 | 현용 값과 적용 기록을 같은 DB 트랜잭션으로 저장. JSON 운영 값의 중복 비교 제거 | [저장 책임](../discussions/runtime/connection-storage.md), [연결 적용](../evidence/experiments/recovery/2026-12-01_12-12-08-connection-apply.md). DB 밖의 WIKI 편집까지 한 트랜잭션으로 보장하지 않음 |
| 다른 작업 사본/이미 적용한 요청의 재사용 | 실제 프로젝트 관측, 계획 해시와 직전 결정을 대조. 옛 요청이 이후 변경을 덮지 않음 | [작업 폴더 대조](../evidence/experiments/recovery/2026-12-02_19-08-14-project-binding.md), [연결 명령](../evidence/experiments/runtime/2026-12-06_05-56-52-connection-command.md) |
| Git 제외와 읽기 전용 조회의 부작용 | 기존 제외 보존, 없는 내부 규칙만 준비. 대소문자/추적 파일을 검사하고 WAL을 조회 전에 거부 | [자동 제외](../evidence/experiments/recovery/2026-12-04_20-08-53-state-exclusion.md), [E-033/E-034](../evidence/issues.md). 강제 Git 등록을 차단하거나 과거 원격 이력을 지우는 기능은 아님 |
| 최초 DB/파일 인계 중단 | 기록된 사본과 현재 파일을 대조해 수신/원본 확인/활성화를 재개. 모르는 빈 파일과 미등록 자료는 보존 | [인계 실행](../evidence/experiments/recovery/2026-12-06_05-39-07-handoff-execution.md). 전체 설치의 완료가 아님 |
| 백업 사본 유실 | 동일 내용이 확인되는 출처로 새 후보를 준비하고 기록된 배치만 재개 | [백업 복구 실행](../evidence/experiments/recovery/2026-12-06_00-31-51-backup-repair-execution.md). 출처까지 없으면 내용을 만들어 복구하지 않음 |
| 내부 상태의 접근 범위 | 새 내부 위치에 전용 접근 정책을 먼저 준비. 특수 스트림/저장 속성/조직 접근 조건은 생략하지 않고 중단 | [접근 정책](../evidence/experiments/recovery/2026-12-06_04-17-03-handoff-access-policy.md), [실제 인계](../evidence/experiments/recovery/2026-12-06_05-39-07-handoff-execution.md). 일반 사용자 파일의 보안 정보 복사를 대신하지 않음 |
| Windows 실행 환경 차이 | 허용한 기본 소유자와 정확한 DACL을 대조. 기록된 rename 직후만 파일 ID/본문/크기로 확인하고 새 관측 저장 | [Windows CI 보완](../evidence/experiments/recovery/2026-12-06-windows-ci.md). 파일 ID를 영구 인증값으로 사용하지 않음 |
| Codex 권한과 현재 설정 | 사용자 설정을 상속하고 옵션을 인계. OnepLoom에 권한을 별도 저장하거나 넓은 권한으로 재시도하지 않음 | [설정 상속](../evidence/experiments/runtime/2026-12-06_08-03-10-codex-settings.md), [두 공식 설치의 실제 사용](../evidence/experiments/runtime/2026-12-06_09-03-24-wiki-user-flow.md) |
| 확인 전 중단한 연결의 취소 | 이전 plan_ref 출력이나 대상 WIKI가 없어도 저장된 미확인 계획을 조회해 취소한 뒤 새 연결 준비. 승인/인계 중 작업은 제외 | [취소 계약](../design/runtime/entry.md#저장된-미확인-연결의-취소), [재검증](../evidence/experiments/runtime/2026-12-06-pending-connection.md) |
| 준비물/현재 상태 안내 | 실제 검증하지 않은 Python 3.12를 확인된 사용 조건처럼 안내하지 않음. 과거 ‘후속’과 현재 미완료를 분리 | 코드 README, 이 표와 [검증 계획](../verification/README.md). 최소 지원 버전 확정은 아래 V1-03 |

## v1 전에 남은 필수 작업

이슈13의 [최초 하네스 준비 후보](../evidence/experiments/runtime/2026-12-09-harness-initialization.md)는 V1-01/V1-06/V1-07의 일부 구현이다. 실제 설치 exe의 내부/외부 자산 적용과 보존에 이어 Codex 네 요청에서 문서 기반 구현, 같은 대화 재개와 수동 compact 후 복구, 팀 skill 재사용과 단순 질문의 도구 미호출을 확인했다. 자동 압축과 최종 배포본 지원 조합 전체의 검증은 별도다. 이 부분 관측으로 아래 항목 전체를 완료하지 않는다.

아래 표에서 개발본으로 확인한 결과와 첫 배포 전에 남은 검증을 구분한다. 같은 결과는 관련 입력이나 환경이 바뀔 때 다시 확인한다.

| 관련 조건 | 현재 확인한 차이 | 출시 전 확인할 결과 |
| --- | --- | --- |
| V1-02·06·07·08 | [기존 시작 알림과 분석 동의를 확인했다](../evidence/experiments/runtime/2026-12-16_12-59-25-harness-conflicts.md). [대화 재개와 압축이 겹친 시험](../evidence/experiments/runtime/2026-12-17_05-54-36-project-flow.md)에서는 같은 안내가 두 번 도착했다. 안내 처리기가 작업 파일을 다시 읽지 않았고, 원래 계정에서 승인한 문서 저장과 재조회를 확인했다. | [기존 하네스와의 공존](../verification/acceptance.md#기존-하네스와의-공존). 배포 후보의 실제 승인 화면에서 거절·재시도와 같은 대화로 돌아오는 과정을 확인한다. 지원 프로필과 사용자 편집, 중복 조회와 작업 여부를 대조한다. |
| V1-08 | [Codex 대화에서 두 기능을 복원](../evidence/experiments/knowledge/2026-12-20_23-14-37-wiki-coverage.md#원래-팀-문서에서-다시-시작해도-답을-찾을-수-있는가)한 뒤, 새 독자가 저장한 WIKI만 보고 답을 찾는지 확인했다. [기존 팀 WIKI 시험](../evidence/experiments/knowledge/2026-12-23_03-27-48-wiki-resume.md)에서는 저장 중 강제 종료 뒤 직접 편집을 지키고 남은 문서와 위치표를 채웠다. 압축 뒤 무관한 자료를 여는 문제도 고쳤다. | 최종 Windows 지원 조합에서 배포 후보 설치부터 대화, [저장 중단과 재개](../verification/acceptance.md#완료-후-재실행의-검증-입력)까지 확인한다. 처음 보는 대규모 사본의 전체 복원과 독립 평가가 남았다. |
| V1-01·04 | [첫 WIKI 연결 검증](../evidence/experiments/runtime/2026-12-16_19-57-46-wiki-location.md)에서 기존 문서 선택과 새 폴더 생성, 승인 전 취소와 중단 후 재개를 확인했다. Codex의 실행 계정이 다르면 첫 기록 준비와 반영에 각각 실행 승인이 필요했다. | [첫 WIKI 선택과 생성](../verification/acceptance.md#첫-wiki-선택과-생성). 최종 설치본에서 실제 입력과 실행 승인 화면을 확인한다. 이동·권한·유실 문제로 새 폴더를 만들지 않는다. |
| V1-01·03·08 | [첫 설치와 재개](../evidence/experiments/runtime/2026-12-24_00-55-30-windows-first-run.md)에서 같은 Windows의 첫 로그인, 내부와 외부 WIKI 대화 재개를 확인했다. 모델 변경 뒤 저장 도중에 중단했다가 사용자 편집을 보존한 채 빠진 연결을 채웠다. | 처음 훅을 확인할 때와 추가 쓰기 폴더를 거절했을 때 사용자가 설정을 직접 검토했다. [수정본](../evidence/experiments/runtime/2026-12-24_00-55-30-windows-first-run.md#설치-안내를-바꾼-뒤-같은-조건에서-확인한-결과)에서는 분석 출력 보호와 중단 안내, 로그인 화면 진입까지 대조했다. 배포 후보에서는 기본 설정과 사용자가 선택한 조건을 구분해 실제 대화와 승인, 저장을 다시 확인한다. |
| V1-02·04 | [두 사본을 옮기고 WIKI를 바꾼 뒤 갱신과 해제를 확인했다](../evidence/experiments/runtime/2026-12-17_08-21-29-project-lifecycle.md). 각각 중단 후 복원과 재시도를 마쳤다. 스킬에 사용자 편집이 남아 있으면 해제를 보류했다. | 배포 후보에서 실제 승인 화면과 지원 환경별 연결, 갱신 후 대화 재개와 사용자 편집 보존을 확인한다. |
| V1-06 | [기존 팀 명령](../evidence/experiments/runtime/2026-12-16_23-01-53-format-changes.md)과 [Windows IntelliJ의 파일 정렬 명령](../evidence/experiments/runtime/2026-12-23_05-33-44-ide-format.md)으로 변경한 파일 전체를 정렬했다. 사용자 편집과 부분 스테이징을 보존했다. 선택 정렬 실패와 필수 검사 실패를 구분했다. [팀 명령과 정렬 지침의 비용](../evidence/experiments/runtime/2026-12-23_08-39-41-format-cost.md)을 나눠 측정했다. | 최종 설치본에서 팀 프로필로 직접 정렬한 파일과 결과를 대조하고 [사용자 편집 보존과 비용](../verification/acceptance.md#프로젝트-포맷터와-사용자-편집)을 확인한다. 열린 편집기의 직접 제어와 다른 IDE는 이번 관측에 포함하지 않았다. 프로젝트 신뢰와 훅 동작도 별도로 확인한다. |
| V1-06·09b·10 | [Windows에서 답변과 Git 초안을 확인했다](../evidence/experiments/runtime/2026-12-17_04-17-28-writing-guide.md). 기존 팀의 언어와 양식을 유지했다. 글쓰기 안내를 고치거나 지우고 갱신 후보를 비교했다. [일반 문서와 Git의 첫 조회 및 게시 범위](../evidence/experiments/runtime/2026-12-22_01-53-23-share-scope.md)도 별도 사본에서 확인했다. 계정 명령 교체 후의 역할과 게시 기록, 팀 지침 검토 후의 갱신과 재개까지 [개발본에서 대조했다](../evidence/experiments/runtime/2026-12-22_01-53-23-share-scope.md#설치한-다음에도-같은-작업을-이어-갈-수-있는가). | 최종 설치본에서 [사용자 편집을 보존하는 갱신](../verification/acceptance.md#기존-하네스와의-공존)과 승인한 Git 작업의 실제 게시 결과를 확인한다. |
| V1-10 | [팀에 전달한 하네스의 고지](../evidence/experiments/runtime/2026-12-25_06-45-06-harness-notices.md)를 대조했다. 개발본을 적용한 뒤 Git으로 받은 사본에는 OnepLoom의 고지와 허가문이 한 번만 들어 있었다. 프로젝트와 WIKI의 기존 라이선스는 바뀌지 않았다. | [v1.0.0 후보와 팀 사본](../evidence/experiments/runtime/2026-12-27_09-07-15-backup-registration.md)에서도 일치했다. 최종 자산이 달라지면 다시 확인한다. 외부 구성 요소별 권리와 고지, 공개할 로그와 첨부 파일까지 별도로 확인한다. |

[계정 설치 위치와 버전 조회](../design/runtime/management.md#설치-위치와-실행-중인-버전)는 이미 구현했다. V1-01·10에서는 최종 ZIP과 설치 명령이 가리키는 버전을 각각 확인하고 배포 안내와 대조한다.

### 개발본에서 최종 배포 후보로 이어지는 검증

- **사용자 자료 보존과 정리.** V1-02에서 갱신과 해제의 중단 및 복원을 확인했다. 저장 중 새 이름이 생겼을 때의 복원과 정리 중단도 확인했다. V1-05에서 [프로젝트 백업 중단 진단과 선택 정리](../evidence/experiments/recovery/2026-12-16-backup-cleanup.md)를 확인했다. [저장 후 재시도와 해제한 설치의 사본 정리](../evidence/experiments/recovery/2026-12-16-recovery-cleanup.md)도 확인했다. 최종 출시 조합에서 실제 대화와 장기 반복 사용은 추가 검증한다.
- **개발본에서 확인한 기능을 연결해 검증한다.** V1-01·04에서 이동 후 선택한 문서까지 확인했다. 배포 후보에서는 같은 연결을 실제 대화에서 사용한다. V1-06·07·08은 일반 개발, 재개와 상세 복원을 한 프로젝트에서 대조한다. V1-09·09b는 사용자가 선택했을 때만 실제 원격 작업을 끝까지 확인한다.
- **배포 후보에서만 닫을 수 있다.** V1-03·10의 지원 조합, 도구 갱신, 실제 배포 자산과 사용 안내를 확인한다. 후보 변경 시 영향이 있는 검증만 다시 연다.

| 식별 | 필요한 결과 | 완료를 판단할 근거 | 현재 근거와 남은 조건 |
| --- | --- | --- | --- |
| V1-01 | [명령 기반과 직접 받은 공식 배포물](../design/runtime/management.md#공식-배포본으로-명령-설치와-갱신), 계정 등록과 갱신, 프로젝트 설치. 준비물 부족/재실행, 새 팀원 준비와 진행 표시까지 연결 | 실제 패키지에 Python/SQL/템플릿 등 필요한 자산 포함. README만으로 깨끗한 Windows 환경에서 설치/연결/사용, 중단 뒤 재개 | [설치](../design/runtime/install.md), [관리](../design/runtime/management.md). 이슈11에서 개발 배포 묶음과 사용자 명령 설치/복구/제거, [설치된 명령의 실제 사용](../evidence/experiments/runtime/2026-12-08-installed-command-flow.md)을 확인했다. 이슈13에서 첫 연결/프로젝트 하네스 준비와 실제 사용을 확인했다. [이슈 48](../evidence/experiments/runtime/2026-12-15_21-16-27-self-update.md)에서 시험 배포본의 계정 등록, 명령 갱신과 현재 하네스 선택을 확인했다. [v1.0.0 로컬 후보](../evidence/experiments/runtime/2026-12-27_09-07-15-backup-registration.md)로 Python 네 버전에서 명령 설치와 취소, 손상된 파일의 거절과 재시도를 확인했다. 공식 릴리스의 변경 잠금과 설치 블록, 깨끗한 지원 환경의 최종 통합 검증이 남았다. |
| V1-02 | 기존 사용자 파일을 수정하는 설치/갱신의 보존 및 전체 복원 | [E-032](../evidence/issues.md#e-032--배타적-파일-접근-중에도-새-하드-링크-추가-가능)의 하드 링크/메타데이터/경합을 실제 반영 전에 판정. 지원 입력은 보존해 반영/복원, 미지원은 원본 변경 전에 중단. 이후 사용자 편집과 이전 구성의 실제 사용 확인 | 이슈 13의 최초 설치와 [이슈 46의 갱신 검증](../evidence/experiments/runtime/2026-12-15_16-02-16-project-update.md)에서 사용자 변경을 보존했다. 중단 후 두 선택과 기존 명령 사용을 확인했다. [이슈 50의 프로젝트 해제](../evidence/experiments/runtime/2026-12-15_23-05-47-project-detach.md)에서 다른 사본 보존과 명시적 재적용을 확인했다. [이슈 52의 저장·정리 경합](../evidence/experiments/recovery/2026-12-16_00-32-52-file-preservation.md)에서 승인 후 편집, 저장 중 추가된 이름과 복원 미확인 시 중단을 대조했다. 마지막 확인 이후의 경합과 강제 종료 한계를 포함한 최종 배포 조합 확인이 남음 |
| V1-03 | 최소 지원 조합, 같은 배포본의 외부 업데이트 호환성과 최종 사용 검증 | 실제 Windows 11, 선택한 Python 최소/현재 지원 버전, 두 공식 Codex 설치와 내부/외부 WIKI를 지원표에 대응. OnepLoom을 바꾸지 않고 외부 도구를 갱신한 뒤 연결/읽기/수정/재개와 설치된 하네스 유지. 실험 API와 npm 실행용 파일 형식 의존 해소 및 공개 계약 변경의 처리 확인 | [개발본의 도구 갱신 전후](../evidence/experiments/runtime/2026-12-23_13-41-41-windows-support.md)와 [동일 배포본의 수용 조건](../verification/acceptance.md#codex-업데이트-전후의-동일-배포본-검증). [v1.0.0 후보](../evidence/experiments/runtime/2026-12-27_09-07-15-backup-registration.md)로 네 조합에서 외부 도구를 바꿔도 같은 대화의 WIKI 수정과 부분 스테이징이 유지됐다. 고정 응답으로 시험했다. Windows 첫 사용과 실제 승인, 복원은 따로 확인한다. |
| V1-04 | 첫 WIKI 선택, 프로젝트 이동과 WIKI 변경 | 이동과 복사를 구분한다. 다른 WIKI를 선택할 때 개인 연결만 바꾸고 이전 승인과 복원 기록을 분리한다. PC 전체 탐색, 문서 복사나 공유 설정 변경은 하지 않는다. | [프로젝트 선택](../design/runtime/project-selection.md), [연결 변경](../design/runtime/project-entry.md#wiki-변경과-기존-기록). Windows에서 [등록과 선택](../evidence/experiments/runtime/2026-12-15-project-catalog.md), [이동과 목록 재개](../evidence/experiments/runtime/2026-12-15_10-27-47-project-reconnect.md), [내부·외부 전환과 같은 경로의 폴더 교체](../evidence/experiments/runtime/2026-12-15_11-25-42-wiki-switch.md), [열린 대화에서 등록·변경하고 새 문서 읽기](../evidence/experiments/runtime/2026-12-15_14-47-13-chat-connect.md)를 확인했다. 배포 후보의 승인 화면과 권한별 재개는 별도 확인한다. |
| V1-05 | 백업 생성/복원, 미완료 자료의 진단, 불필요한 내부 자료의 자동 정리와 복원 범위를 줄이는 명시적 정리 | DB와 파일의 실제 복원 가능성, 유실/손상 시 다음 행동, 정리한 근거의 재사용 차단. 정상 반복의 불필요한 파일 누적 방지, 중단/취소/정리 실패 후 재개, 현재/사용 중/소유 불명 자료 보존. 활성화 후 원본 정리도 검사 | [유지 관리 — 「자동 정리와 보존의 경계」](../design/workflow/maintenance.md), [저장](../design/workflow/storage.md). 12/11 명령 중간 사본/이전 환경과 인계 원본의 자동 정리를 관리·연결 흐름에 구현했다. [관측](../evidence/experiments/runtime/2026-12-11-install-cleanup.md)의 보존/중단/재개 범위를 따른다. 12/15 [요청한 백업의 생성과 별도 복원 검사](../evidence/experiments/recovery/2026-12-15-project-backup.md)에서 중단 후 재실행과 손상 거부를 확인했다. 12/16 등록 백업과 해제한 설치의 사본 정리, 저장 후 자동 재시도를 확인했다. 등록 DB 유실 시 복구와 최종 배포 조합은 별도 |
| V1-06 | 조건부 실행과 runbook, 지침 통합, WIKI 탐색과 갱신 | 관련 원문과 필수 검사를 빠뜨리지 않고 단순 질문, 검토 중 반복 쓰기, 변경 없는 재검사를 구분한다. | [이식](migration.md), [실행](../design/runtime/entry.md), [이슈13의 규칙 통합](../evidence/experiments/runtime/2026-12-09-rule-integration.md), [이슈23의 문서 대조와 반영](../evidence/experiments/knowledge/2026-12-14-document-reviews.md). 내부·외부 사본에서 선택 갱신과 재개를 관측했다. [검증 재개와 반복 문제 대응](../evidence/experiments/runtime/2026-12-14-verification-recovery.md)에서는 누락된 사례 보강과 기존 검사 재사용, 관련 runbook만 확인하는 동작을 관측했다. [직접 편집과 대화 재개](../evidence/experiments/runtime/2026-12-22_19-57-09-session-resume.md)에서 필요한 변경만 반영하고 같은 문서를 다시 쓰지 않았다. 대표 프로젝트의 연속 작업은 남아 있다. |
| V1-07 | 개발 중 중단과 작업 전환 뒤 같은 조건으로 재개 | 대화별 선택, 같은 일의 역할과 변경 제한, 기존 기록과 첫 Windows 파일 작업의 순서, 실패와 결과 미확인, 중단된 전환과 작업별 백업을 대조한다. 단순 질문에 이전 본문을 넣거나, 첫 질문을 빠뜨리거나, 미확인 실행과 대기 중인 질문을 반복하거나, 허용된 입력의 변경을 놓치면 실패다. | [작업 선택](../design/workflow/recovery.md#작업을-선택하는-순서), [수용 조건](../verification/acceptance.md#작업-전환과-대화별-재개). [이슈 25의 재개 시험](../evidence/experiments/runtime/2026-12-14-verification-recovery.md), [이슈 76의 압축과 보호](../evidence/experiments/runtime/2026-12-22_19-57-09-session-resume.md), [이슈 88의 두 대화와 중단 후 재개](../evidence/experiments/recovery/2026-12-26_18-32-48-task-resume.md), [압축 전후의 변경과 같은 결정에 대한 중복 질문](../evidence/experiments/recovery/2026-12-27_02-38-25-resume-review.md), [같은 작업을 맡은 두 창과 중단된 첫 질문](../evidence/experiments/recovery/2026-12-27_03-55-54-resume-coupling.md)을 구분한다. [v1.0.0 후보](../evidence/experiments/runtime/2026-12-27_09-07-15-backup-registration.md)의 두 설치 방식에서 첫 접근과 도구 갱신 뒤의 재개, 백업 중 원본 변경과 재시도를 대조했다. 실제 대화의 승인과 중단 후 복원은 남아 있다. |
| V1-08 | 선택 범위의 WIKI 상세 복원, 재실행과 설명 확장 | [미확인 입력과 조합하면 드러나는 정보](../design/knowledge/wiki.md#민감-자료의-입력-경계)를 제외하고, [복원 기준](../design/knowledge/wiki.md#복원할-코드의-기준)에 맞춰 요구와 구현, 검증과 이력을 구별한다. [복원한 결정](../design/knowledge/wiki.md#선택한-변경과-결정-근거-보강)의 이유와 실제 적용 범위를 저장본에서 확인한다. 새로 드러난 차이는 저장 전에 알린다. [기능별 연결과 중복 검사](../verification/acceptance.md#요구와-근거를-올바른-문서에-반영하는-검사)를 거쳐 기존 편집을 보존하고, 보류 해소 후 관련 문서와 위치표를 다시 확인한다. | [개발본 시험](../evidence/experiments/knowledge/2026-12-20_13-29-16-wiki-direct.md)에서 Windows의 실행 인계와 일반 문서 조회, WSL Codex의 직접 복원과 대화 재개를 따로 확인했다. [자료 조회와 공유 범위 재검사](../evidence/experiments/knowledge/2026-12-20_16-35-22-wiki-privacy.md)에서 첫 조회와 이력·응답을 함께 확인했다. [판본과 승인 범위 시험](../evidence/experiments/knowledge/2026-12-20_18-19-54-wiki-revision.md)에서 초안을 검토하는 동안 바뀐 내용과 답에 따라 다시 확인할 범위를 대조했다. [승인한 범위와 실제 조회 결과](../evidence/experiments/knowledge/2026-12-20_20-33-49-wiki-approval.md)를 대조해 적용하지 않을 기능과 읽기 전용 참고도 확인했다. [처음 요청한 결과와 실제 저장 범위](../evidence/experiments/knowledge/2026-12-20_23-14-37-wiki-coverage.md)도 비교했다. [외부 WIKI에 저장한 결과](../evidence/experiments/knowledge/2026-12-23_03-27-48-wiki-resume.md#두-저장소에서-확인한-내용과-승인한-변경)에서는 보류한 질문, 승인한 변경, 실제로 저장한 문서를 구분했다. 이전 개발본의 검사 횟수와 저장 건수를 합산하지 않는다. 배포 후보의 지원 환경에서 처음부터 끝까지 실행하고 전체 범위를 독립적으로 채점하는 일은 [다음 검증 순서](roadmap.md#다음-구현-단위)에 남긴다. |
| V1-09 | 선택한 코드·WIKI PR 연계 | [실제 병합 대상과 충돌](../design/sync.md#시작점과-제출-직전-확인), 권한, 중복·부분 실패·병합과 각 제출본의 필수 검사를 대조한다. | [실제 두 PR의 순차 병합 범위](../evidence/experiments/runtime/2026-12-15_01-34-13-git-workflow.md)와 [응답 유실·비공개 참조·검사 실패 처리](../evidence/experiments/runtime/2026-12-15-git-recovery.md)를 구분한다. [설치본으로 이슈와 두 PR을 재조회](../evidence/experiments/runtime/2026-12-23_11-28-06-git-flow.md)했다. [실제 Git 충돌과 모의 PR 상태](../evidence/experiments/runtime/2026-12-24_20-29-54-git-connection.md#사용자가-해결하기-전과-후)를 구분해 확인했다. 최종 조합의 필수 검사와 승인 정책은 별도로 확인한다. |
| V1-09b | 이슈부터 제출과 마감까지의 선택 실행 | [사본별 공유 제한](../design/sync.md#어디에-공유할지-정하기), 기존 양식과 부분 stage 보존, 커밋·push, 요구 대조, 기존 Project 연결, 실제 병합 후 마감과 선택 정리를 개별·연속으로 확인한다. | [선택 실행 시험](../evidence/experiments/runtime/2026-12-15_01-34-13-git-workflow.md)의 실제 원격 이슈와 모의 응답을 나눠 본다. [추가 검증](../evidence/experiments/runtime/2026-12-22_01-53-23-share-scope.md)에서 응답 유실과 목록 지연, 단독 제출과 두 저장소 제출을 오갈 때의 번호 확인을 모의 응답으로 검증했다. [별도 시험 저장소](../evidence/experiments/runtime/2026-12-23_11-28-06-git-flow.md)에서 이슈 생성부터 두 PR의 직접 병합과 이슈 마감까지 확인했다. 개발본으로 [연결 변경과 로컬 설정 보존](../evidence/experiments/runtime/2026-12-24_20-29-54-git-connection.md#연결을-바꿔도-남아야-하는-것)을 대조했다. 최종 배포본에서 팀 양식과 기존 Project 연결을 함께 확인한다. |
| V1-10 | 최종 운영 안내와 배포 검사 | 실제 산출물/첨부/로그의 비밀값 검사, 라이선스/고지, 지원 불가/기록 유실 시 실행 가능한 다음 행동. 대표 규모의 시간/용량을 측정하고 실패와 한계를 공개 | [품질 기준](../REQUIREMENTS.md#품질과-완료), [수용 입력](../verification/acceptance.md). [후보 빌드와 고지](../evidence/experiments/runtime/2026-12-27_09-07-15-backup-registration.md)를 확인했다. 공식 배포물과 공개할 자료는 별도 검토한다. 자동 검사 시간으로 사용자 성능을 대신하지 않는다. |

설치/업데이트의 계약과 실패 복원은 v1 필수다. 다만 아직 배포되지 않은 개발 중 JSON/DB 형식을 과거 사용자 버전으로 취급하는 마이그레이션은 만들지 않는다. 실제 배포 이후 형식 변경이 생기면 그 변경 단위에서 이전/복원을 검증한다.

## 결함이나 후속 기능으로 오해하지 않을 경계

- 모든 출처를 잃은 파일은 기록만으로 원문을 재생성할 수 없다. v1은 보존/중단과 가능한 복구 수단을 안내해야 하며 임의 내용을 성공으로 기록하지 않는다.
- Git 제외는 암호화나 강제 add 방지가 아니다. 같은 사용자/관리자의 의도적인 원시 파일 조작을 완전히 막는 보안 경계도 아니다. 정상 제품 경로의 제외/소유 대조와 검증은 계속 필수다.
- 프로세스 강제 종료 검사는 실제 정전/저장 장치 고장 전체를 증명하지 않는다. 장치가 저장 요청을 무시하는 상황까지 무손실을 약속하지 않는다. 지원 범위의 중단, 손상/용량 부족 대응과 안내는 V1-03/V1-05에서 확인한다.
- Codex의 인증, 권한, 조직 정책과 선택 모델은 Codex가 소유한다. 이를 OnepLoom이 자동 변경하거나 자체 권한 캐시로 덮는 기능을 후속 목표로 다시 추가하지 않는다.
- 내부 상태의 감사 규칙 전체 복제는 채택한 새 위치 정책과 다르다. 일반 사용자 파일을 수정할 때의 보존 의무는 V1-02에 그대로 남는다.

## 갱신 조건

관련 작업을 시작할 때 해당 행의 현행 설계와 검증을 읽는다. 새 반례나 필수 기능 실패는 해당 이슈에 추가하고, 실제 수정/검증 후 이 표의 근거를 갱신한다. [후속 개선](backlog.md) 항목도 현재 지원 사용을 깨는 반례가 발견되면 v1 필수로 다시 판단한다. 단순 최적화 기회를 찾았다는 이유로 출시 조건을 계속 늘리지는 않는다. 구현과 검증이 끝났거나 이미 채택한 조건이 바뀌면 해당 행과 영향을 받는 선행 관계만 갱신한다. [처음 병합 검토를 요청하기 전에](documentation.md#pr-최종-검토-전-전체-문서-점검) 다른 항목의 선행 조건이나 다음 순서가 달라졌는지도 확인한다.
