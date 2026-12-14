# 개발 검증 CI

## 검사별 책임

코드와 WIKI의 변경을 GitHub에서 자동 검사하는 개발 도구다. 사용자 프로젝트에 설치할 조건부 검증 기능과는 별도다. 공통 실행 규칙과 코드 검사 명령은 [코드 CONTRIBUTING의 「검사와 문서」](https://github.com/OnePLoom/oneploom/blob/main/CONTRIBUTING.md#검사와-문서)가 소유한다.

| 검사 | 확인할 범위 | 현재 단계 |
| --- | --- | --- |
| 코드의 Windows tests | 변경 분류와 필요한 Windows 전체 검사의 최종 결과 | main 필수 검사로 운영. 최신 제출의 결과는 해당 PR에서 확인 |
| WIKI 내부 링크 | 검사기 자체와 저장소 내부 문서 파일/섹션의 연결 | main 필수 검사로 운영. 최신 제출의 결과는 해당 PR에서 확인 |

최초 구성과 완료 근거는 [공통 이슈 4](https://github.com/OnePLoom/oneploom/issues/4)와 아래 병합 기록에 연결한다. 현재 실행 조건과 코드 검사 명령은 CONTRIBUTING을 따른다.

## 실행 코드와 권한의 분리

초안은 YAML의 `run`에 Python 환경 확인과 테스트 발견/판정을 직접 넣었다. 문법상 가능하지만 로컬 기여 안내는 `unittest`를 직접 호출해, 빈 검사와 건너뛴 검사를 실패로 처리하는 기준이 서로 달랐다. 실행 순서를 고치는 파일과 검사 기준을 고치는 파일도 뒤섞였다.

현재 구조는 다음과 같다.

| 위치 | 맡는 책임 |
| --- | --- |
| 코드 `.github/workflows/windows-tests.yml` | 이벤트와 경로 선택, 실행기/Python 준비, 토큰 권한, 동시 실행과 시간 상한, PR 최종 결과 대조 |
| 코드 `tools/run_tests.py` | 환경 확인, 저장소의 테스트 발견, 실행과 성공 판정. 로컬과 CI가 함께 호출 |
| 코드 `tests/test_runner.py` | 빈 검사, 실패, 건너뜀, 로딩 오류, 경고와 중단이 성공으로 바뀌지 않는지 검사 |
| 코드 `CONTRIBUTING.md` | 실행 명령과 실패 대응의 안내 원본 |

검사 명령의 Python 옵션은 바이트코드 파일 생성 방지, UTF-8 입출력과 폐기 예정 API 경고의 오류 처리를 지정한다. YAML의 환경 변수와 Python 버전 재확인 코드는 제거했다. CI 버전 선택은 `setup-python`, 테스트 실행 정책은 공통 스크립트와 동일한 실행 옵션이 담당한다. Python 옵션은 실행한 검사 인터프리터에 적용하며, 테스트가 따로 여는 제품 프로세스의 설정까지 자동 강제하는 것으로 해석하지 않는다.

[Requests의 검사 workflow](https://github.com/psf/requests/blob/main/.github/workflows/run-tests.yml)는 `make ci`, [pip의 검사 workflow](https://github.com/pypa/pip/blob/main/.github/workflows/ci.yml)는 Nox를 호출한다. 환경 준비와 실제 검사 진입점을 나눠 유지하는 사례로 참고했다. OnepLoom은 표준 라이브러리 검사만 있으므로 Make/Nox 같은 추가 도구 없이 작은 Python 스크립트를 사용한다. 사례의 구성 전체를 복제하지 않는다.

비슷한 단계라도 권한, 입력과 실패 기준이 다르면 합치지 않는다. 코드 검사와 WIKI 검사는 서로 다른 저장소/검증 대상을 갖고, 향후 배포나 이슈 갱신은 쓰기 권한이 필요하다. 현재 한 검사만을 위해 재사용 workflow나 composite action을 추가하지 않는다. 실제 중복된 책임이 생기면 [GitHub의 재사용 단위](https://docs.github.com/en/actions/concepts/workflows-and-actions/reusing-workflow-configurations)와 대조해 선택한다.

## Windows 검사 환경을 고른 이유

현재 제품의 첫 대상은 Windows이며, 기존 테스트에는 Windows 사용자 폴더 API, 파일 공유 거부와 PowerShell 호출이 있다. Linux에서 건너뛴 Windows 검사를 성공으로 계산하지 않도록 Windows 실행기를 사용한다. GitHub가 제공하는 `windows-2025`는 Windows Server 2025이므로 실제 Windows 11의 설치와 사용 검증을 대신하지 않는다. [실행기 이미지의 공개 구성](https://github.com/actions/runner-images/blob/main/images/windows/Windows2025-Readme.md)에서 설치 도구와 이미지 변경을 확인할 수 있다.

Python은 현재 직접 검증한 3.13 계열로 시작한다. 검사를 실행한 정확한 패치 버전, Git과 PowerShell 버전은 로그로 확인한다. 실행기 기본 Python에 맡기면 이미지 변경에 따라 검사 환경이 바뀔 수 있어 공식 `setup-python`으로 선택한다. 이는 CI의 검사 환경이며 배포 사용자의 Python이나 Codex 버전을 강제로 바꾸는 기능이 아니다. 다른 지원 버전은 실제 호환성 검증 범위가 정해질 때 추가한다. [GitHub의 Python 검사 안내](https://docs.github.com/en/actions/tutorials/build-and-test-code/python)를 참고했다.

## 실패와 중복 실행

PR은 병합 대상과 합쳐질 변경을 검사하고, main push는 실제 반영된 상태를 확인한다. 작업 브랜치의 push에 별도 실행을 추가하지 않아 같은 제출을 push와 PR에서 반복 검사하는 비용을 줄인다. 필수 검사에서 경로 필터로 실행 자체를 건너뛰면 결과가 계속 대기할 수 있으므로 PR에 파일 경로 필터를 두지 않는다. 같은 PR 또는 같은 이벤트/참조에 새 실행이 생기면 이전 실행을 취소하고 최신 결과를 확인한다. [workflow 실행 조건과 동시 실행 제어](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax)를 따른다.

실행 대상으로 선택한 테스트는 하나도 발견하지 못하거나 하나라도 건너뛰면 실패로 처리한다. 문서 전용 PR의 의도적인 제품 검사 생략은 아래 변경 분류로 구분하고 최종 판정이 선택 범위와 결과를 대조한다. 준비 실패, 테스트 실패와 시간 초과를 성공으로 바꾸지 않는다.

### 시간 상한과 수동 실행

job 상한은 시작 뒤 준비와 검사에 쓸 최대 시간이다. 작업 대기열 시간이나 제품 사용자의 실행 시간을 제한하지 않는다. [GitHub의 기본 job 상한은 360분](https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax#jobsjob_idtimeout-minutes)이어서, 멈춘 프로세스를 오래 방치하지 않도록 별도 상한을 둔다.

처음에는 두 검사 모두 15분으로 시작했다. 2026-12-08 명령 설치 검사가 늘어난 뒤 [코드의 정상 실행](https://github.com/OnePLoom/oneploom/actions/runs/48071137198)이 14분 1초 걸려, 코드 job만 25분으로 조정했다. [WIKI 정상 실행](https://github.com/OnePLoom/oneploom-wiki/actions/runs/48071224997)은 27초여서 15분을 유지한다. 실행 조건/검사 대상/성공 판정은 바꾸지 않았다. 코드의 현재 설정은 [CONTRIBUTING의 Windows CI](https://github.com/OnePLoom/oneploom/blob/main/CONTRIBUTING.md#windows-ci)에 연결한다.

25분도 실측 최적값이나 목표 실행 시간이 아니다. 한 번의 성공으로 정상 최악 시간을 확정하지 않고 이후 여러 실행의 준비/검사 시간을 대조한다. 멈춤/교착이면 상한 증가로 숨기지 않는다. 상한 조정은 속도 개선과 별도이며 시간 초과는 검증 통과가 아니다.

빈 `workflow_dispatch:`는 미구현 항목이 아니라 별도 입력 없는 수동 시작 이벤트다. 현재는 PR과 main 변경이 검사의 출발점이며 별도 수동 실행 목적이 없어 제거했다. 일시적 준비 실패는 [기존 실행의 재시도](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs)로 처리한다. 재시도는 원래 커밋을 검사하므로 수정한 코드의 검증은 새 커밋에서 확인한다.

## 변경별 선택과 독립 실행

[변경 선택과 분할](https://github.com/OnePLoom/oneploom/issues/15)에 [실행 시간에 따른 배정](https://github.com/OnePLoom/oneploom/issues/21)을 적용한다. 실행기와 workflow의 현재 명령은 코드 CONTRIBUTING이 소유한다.

| 단계 | 동작 | 보존할 조건 |
| --- | --- | --- |
| 변경 선택 | PR은 `dorny/paths-filter`로 변경 파일을 조회하고, main은 GitHub `paths`로 workflow 시작을 선택 | 제품/검사 입력 경로를 명시. PR 조회 실패와 예상 밖 출력은 통과시키지 않음 |
| Windows 검사 | 모듈별 예상 시간에 따라 8개 독립 job에 분할 | 같은 모듈/클래스의 준비와 정리 유지. 전체 발견 오류·중복·미발견·skip은 실패 |
| PR 최종 판정 | GitHub `needs` 결과와 선택 출력으로 통과 여부를 계산 | 기존 필수 이름 `Windows tests` 유지. 실패/취소/예상 밖 생략은 실패 |

검사 대상은 제품, 설치 자산, 검사/개발 도구와 패키지 및 CI/Git 입력이다. 정확한 목록은 같은 workflow 안의 `on.push.paths`와 PR 필터에 둔다. 새 최상위 실행 경로를 만들 때 두 목록을 함께 갱신하며, 기존 대상 아래 새 파일은 자동 포함된다. 루트 안내, 이슈/PR 양식 등의 대상 밖 파일만 바뀌면 Windows 검사를 하지 않는다. 확장자가 `.md`라는 이유로 `oneploom/harness/templates`의 실행 지침을 제외하지 않는다. 실제 배포 산출물의 검증은 출시 검증 범위이며 일반 문서 변경에 전체 기능 검사를 붙여 대신하지 않는다.

PR은 필수 결과를 보고해야 하므로 가벼운 선택과 최종 판정을 유지한다. main은 대상 밖 변경만 있으면 workflow 자체를 시작하지 않고, 대상 변경이면 별도 선택/최종 판정 job 없이 전체 Windows 검사를 수행한다. PR은 검토할 병합 결과, main은 실제 통합 결과를 같은 실행기로 확인한다. `needs`로 연결한 PR 선택 job이 main에서 생략되더라도 테스트가 실행되도록 테스트 조건에 `!cancelled()`를 명시한다.

직접 작성한 Python 변경 분류/최종 판정과 그 전용 검사는 제거한다. 파일 이동은 Action이 이전 경로 삭제와 새 경로 추가로 처리한다. 변경 목록 조회 실패는 분류 실패로 남고 최종 필수 검사도 실패한다. GitHub의 경로 필터와 PR 파일 API에는 비교 범위와 파일 수 한계가 있으므로 대규모 구조 이동에서 누락 없이 분류한다고 무제한 보장하지 않는다. [공식 경로 필터](https://docs.github.com/en/actions/how-tos/write-workflows/choose-when-workflows-run/trigger-a-workflow)와 [PR 파일 조회](https://docs.github.com/en/rest/pulls/pulls#list-pull-requests-files)를 따른다.

[pip](https://github.com/pypa/pip/blob/main/.github/workflows/ci.yml)과 [FastAPI](https://github.com/fastapi/fastapi/blob/master/.github/workflows/test.yml)는 관련 경로를 `dorny/paths-filter`로 선택하고 조건부 테스트와 최종 검사를 연결한다. OnepLoom은 같은 역할의 Action을 사용하되 최종 판정은 단순한 GitHub 표현식으로 처리해 추가 Action을 넣지 않는다. 작은 경로 목록의 중복을 없애기 위한 별도 생성기도 만들지 않는다.

분할 기준은 테스트 함수가 아니라 Python 모듈이다. `setUpModule`/`setUpClass`가 있는 테스트를 서로 다른 job으로 나누거나 스레드에서 Windows 프로세스 전역 상태를 공유하지 않는다. 새 테스트는 발견 즉시 소속 모듈의 예상 시간에 포함된다. 각 job은 전체 발견 후 자기 부분만 실행한다. 고르게 분산된다는 보장은 없으므로 실행 시간으로 다시 확인한다.

### 비용 측정과 선택 근거

개선 전 [코드 검사](https://github.com/OnePLoom/oneploom/actions/runs/48685219597)는 job 1,478초, 검사 step 1,463초, checkout 9초, Python 준비 1초 미만이었다. 준비 캐시보다 검사 실행이 주요 비용이었다. 동일 코드의 뒤이은 [main 검사](https://github.com/OnePLoom/oneploom/actions/runs/48693920680)는 job 735초였다. 실행 간 편차가 있으므로 느린 한 번을 고정 기준이나 정상 예상 시간으로 사용하지 않는다. 같은 1,392개를 Windows 11/Python 3.13.9에서 측정한 기준은 746.191초이며 설치 58개와 하네스 73개가 약 63.1%를 사용했다. 서로 다른 실행기의 시간을 개선 전후로 비교하지 않는다.

첫 분할 후보는 기존 1,392개와 새 실행기/선택 검사 11개, 총 1,403개를 로컬에서 실행해 모두 통과했다. 4개 분할은 298/420/340/345개이며 합집합에 기존 검사 누락 0, 중복 0, 실패·오류·skip 0이었다. 같은 Windows 11에서 동시에 실행한 경과 시간은 309.245초로 기준보다 58.6% 짧았다. 분할 실행 시간 합계는 966.170초로 더 길었다. 같은 컴퓨터의 자원 경쟁과 새 11개 검사 비용이 포함되므로 이 차이를 별도 GitHub 실행기의 총 비용이나 반복 측정 평균으로 해석하지 않는다. 원격 관측은 아래에 구분한다.

[개선 PR의 실제 CI](https://github.com/OnePLoom/oneploom/actions/runs/48696487781)도 Windows 1,403개, Linux 선택 검사 6개와 최종 `Windows tests`가 통과했다. 첫 job 시작부터 최종 job 종료까지 초기 대기열을 제외한 348초(5분 48초)로, 직전 main의 735초보다 52.7% 짧았다. 4개 Windows job은 각각 230/335/184/312초이며 선택 4초와 최종 판정 5초를 합친 job 시간은 1,070초다. 직전 단일 job 735초보다 합산 실행 시간은 늘었고, 이전 1,478초 실행과도 편차가 있어 비용 전체 감소나 일정한 개선율을 보장하지 않는다. 표준 public hosted runner를 유지한다.

위 수치는 Python 분류기를 사용한 첫 후보의 관측이다. 이후 분류를 Action으로 바꾸고 전용 검사 6개를 제거해 당시 검사 수는 1,397개였다. 기존 전체 검사 1,392개와 실행기 회귀 검사 5개는 보존됐으며 4개 분할 목록의 누락/중복은 없다. 실제 Action 릴리스에 모의 PR API 응답을 전달해 안내 문서, 제품 지침/SQL, 혼합 변경, 이동/삭제, 페이지 이동과 조회 실패 등 19사례를 확인했다. YAML의 최종 결과 표현식/셸은 100개 상태 조합, 테스트 실행 조건은 80개 조합으로 확인했고 Windows 실행기 회귀 검사 15개도 통과했다. 이 로컬 확인을 GitHub 스케줄러나 실제 문서 전용 PR의 관측으로 확대하지 않는다. main 이벤트의 실제 실행은 병합 뒤 확인한다.

최종 경로 선택 후보의 [GitHub 실행](https://github.com/OnePLoom/oneploom/actions/runs/48705502965)은 1,397개 전체와 최종 필수 검사를 통과했다. 분할은 298/420/340/339개이며 전체 흐름은 333초(5분 33초), job 시간 합계는 1,124초였다. 선택과 최종 판정은 각각 3초였다. 직전 후보의 348초와 차이가 있지만 실행 편차와 검사 수 변화가 있어 15초를 분류기 교체의 고정 절감 효과로 해석하지 않는다. 문서 전용 PR 생략과 main 이벤트는 이번 코드 변경 PR의 관측에 포함되지 않는다.

| 대안 | 판단 |
| --- | --- |
| 의존성 캐시 추가 | 현재 검사에 외부 Python 의존성 설치가 없고 준비 시간이 짧아 우선하지 않음 |
| 실제 설치/복구를 모의 검사로 치환 | 빨라질 수 있지만 실제 Windows 동작 확인이 줄어 채택하지 않음 |
| 가변 설치 환경 공유 | PATH/레지스트리/중단 상태가 섞일 수 있어 독립 유지. 불변 자료 재사용은 생성 비용을 별도로 측정한 뒤 검토 |
| 모듈별 독립 job | 기존 범위를 유지하면서 병렬 실행 가능. 실행기 준비 비용과 총 사용 시간, 분할 간 불균형은 관측 필요 |
| main 전체 검사 제거 | 제품 관련 변경의 실제 통합 검사는 유지. 대상 밖 변경의 workflow만 생략 |

[pip의 workflow](https://github.com/pypa/pip/blob/16e24adacc627af2b19354326d59210716d76c5c/.github/workflows/ci.yml)는 변경 분류와 Windows 분할, [uv](https://github.com/astral-sh/uv/blob/7eafc3549bedf4621d1ce0913c34de78df6df0f9/.github/workflows/ci.yml)는 목적별 job과 Windows 분할, [CPython](https://github.com/python/cpython/blob/88bf258941452cf4f6d4892fe5cea5eabaa1d1a1/.github/workflows/build.yml)은 변경별 검사를 사용한다. 구조 참고이며 코드를 복제하지 않았다. 다른 저장소의 검사 범위와 실행기가 달라 소요 시간을 산업 평균으로 보지 않는다.

분할의 누락/중복, 모듈·클래스 준비/정리, import 실패, 잘못된 분할 번호, 빈 분할과 skip 판정을 회귀 검사한다. 선택/결과 판정은 실제 Action의 PR API 처리와 성공·실패·취소·생략/출력 누락 조합으로 확인한다. 원격 workflow 발동과 최종 필수 검사는 실제 PR에서 별도로 확인한다.

[GitHub 필수 검사 안내](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks)에 따라 의존 job의 생략을 최종 성공으로 숨기지 않는다. `always()`로 최종 판정을 실행하되 필요한 결과를 직접 대조한다. 취소된 workflow 자체를 통과로 취급하지 않는다.

현재 public 저장소의 표준 hosted runner는 [공식 과금 기준](https://docs.github.com/en/actions/concepts/billing-and-usage)상 무료지만 [동시 실행/시간/저장 한도](https://docs.github.com/en/actions/reference/limits)는 별도다. 병렬 실행으로 늘어나는 준비 비용과 총 실행기 사용 시간은 사용자가 기다린 시간과 구분해 측정한다. 공개 PR을 개인 self-hosted 환경에서 실행하는 전환은 하지 않는다. WIKI의 약 26초 검사는 이번에 분할하거나 캐시를 추가하지 않는다.

### Windows 검사 시간에 따른 분산

[이슈 21](https://github.com/OnePLoom/oneploom/issues/21)의 변경 전 [PR](https://github.com/OnePLoom/oneploom/actions/runs/49178462150)과 [main](https://github.com/OnePLoom/oneploom/actions/runs/49184259133)은 각각 1,781건을 검사했다. main의 네 검사 시간은 338초, 692초, 1,284초, 661초였다. 세 번째 묶음에 복원 검사 세 모듈이 몰려 약 928초를 차지했다. 모듈별 시간은 개별 테스트 종료 로그의 시각 차이로 추정했다.

**배정 방법**은 [PyTorch의 실행 시간 기반 분산](https://github.com/pytorch/pytorch/blob/main/tools/testing/test_selections.py#L165-L184)을 참고했다. [CircleCI의 이력 활용](https://circleci.com/docs/guides/optimize/use-the-circleci-cli-to-split-tests/)처럼 최근 실행별 기록을 계속 가져오려면 모든 실행기가 동일한 이력을 받아야 한다. 여기서는 측정에서 차이가 컸던 공통 준비 유형만 구분한다. 추가 다운로드나 실행 이력 저장 권한이 필요 없고 로컬에서도 같은 배정을 재현할 수 있다.

1. 각 모듈에 들어 있는 검사의 예상 시간을 더한다. PR과 main의 건당 관측값은 일반 검사 약 0.3초, 프로젝트 연결 1.5~1.8초, 복원 9.7~9.8초, 명령 설치 22~23초였다. 여러 종류가 섞인 모듈의 시간은 검사 수에 비례해 나눈 근삿값이다. 복원은 아래 반복 준비 절감분을 반영해 8초로 추정한다.
2. 무거운 모듈부터 합계가 가장 작은 묶음에 넣는다. 동점은 모듈 이름과 분할 번호 순으로 정한다. 실행은 원래 발견 순서를 따른다. 무거운 검사에 새 사례가 붙으면 같은 준비 유형의 비용을 자동으로 반영한다.
3. 기존 main에서 검사 시간 합계는 약 2,975초, 가장 긴 단일 모듈은 약 406초였다. 네 묶음이면 이상적으로 나눠도 약 744초가 든다. 여덟 묶음부터는 개별 모듈 시간이 제약이 되므로 우선 여덟 개로 운영한다. 분모는 [GitHub의 `strategy.job-total`](https://docs.github.com/en/actions/reference/workflows-and-actions/contexts#strategy-context)에서 받는다.

기존 모듈별 시간을 새 배정에 그대로 대입하면 PR과 main에서 각각 가장 긴 묶음이 약 628초와 498초다. 준비 비용 절감과 실행기 대기·변동을 포함하지 않은 계산이다. 실제 GitHub 소요 시간은 새 PR의 Windows 실행 결과와 비교한다.

**반복 비용**은 [느린 파일부터 확인하는 GitLab의 방식](https://docs.gitlab.com/development/testing_guide/unhealthy_tests/#fix-a-slow-file)과 [Google의 검사 범위 선택 기준](https://testing.googleblog.com/2015/04/just-say-no-to-more-end-to-end-tests.html)을 참고했다. 같은 Windows 복원 검사 세 건에서 고정된 AI 응답으로 CLI를 34회 호출했다. 한 사례 안에서 폴더별 Git 실행 환경을 재사용하자 외부 프로세스 실행은 1,570회에서 1,192회로, 한 차례 측정 시간은 48.1초에서 38.8초로 줄었다. 세 사례에서 실제 Git 자료 조회는 전후 모두 966회였다. Git 실행 환경 자체를 바꾸는 검사는 별도의 사례에서 원래 준비 과정을 거친다. 작업 사본의 실제 파일 조회, 제외 판정, 사용자 변경과 재개 검증은 매번 유지한다.

2026-12-14에 같은 Windows 11 PC와 Python 3.13.9에서 변경 전후를 각각 한 번 측정했다. 동시에 최대 네 프로세스를 실행하고, 변경 후에는 빈 자리가 나면 다음 분할을 실행했다. 전체 경과 시간에는 실행 준비가 포함되고, 분할 시간은 각 테스트 실행 구간을 잰 값이다.

| 측정 항목 | 변경 전 4분할 | 변경 후 8분할 |
| --- | ---: | ---: |
| 전체 경과 시간 | 1,031.3초 | 807.0초 |
| 가장 오래 걸린 분할 | 1,029.9초 | 484.9초 |
| 분할 실행 시간 합계 | 2,630.6초 | 2,627.4초 |
| 앞서 편중된 복원 세 모듈 합계 | 770.9초 | 692.5초 |
| 통과한 검사 | 1,781건 | 1,782건 |

기존 검사에 배정 기준을 검증하는 한 건을 추가했다. 전체 목록과 각 분할의 실행 순서를 대조해 108개 모듈에서 누락·중복·실패·오류·건너뜀이 없음을 확인했다. 대기 시간은 21.7% 짧아졌고 합산 시간의 차이는 0.1%였다. 같은 PC에서 여러 프로세스가 경합한 단일 측정이므로 전체 자원 절감이나 GitHub 실행 속도를 보장하지 않는다.

같은 동작을 다시 확인하려면 전체 목록과 모든 분할의 결과를 대조한다. 누락, 중복, 한 모듈이 여러 곳에서 실행된 경우와 순서 변경을 구분한다. 이후 여러 실행에서 같은 모듈이 계속 지연되면 그 모듈의 반복 준비와 검증 범위를 먼저 살핀다. 전체 시간이 비슷한데 특정 묶음만 길어지면 공통 비용 추정치를 검토한다. 실행기 수를 늘리거나 시간 제한을 바꾸기 전에 대기 시간과 합산 실행 시간을 함께 본다.

## Actions 버전과 비밀값

### 버전 지정의 선택

| 방식 | 장점 | 고려할 점과 현재 판단 |
| --- | --- | --- |
| 메이저 태그 `@v7` | 읽기 쉽고 같은 메이저의 수정 사항을 자동으로 받음 | 실행 코드가 바뀌며 회귀 오류 가능성은 남음. 현재 공식 테스트 Action 두 개에 사용 |
| 구체 릴리스 태그 `@v7.0.1` | 선택한 릴리스가 명확함 | 후속 수정은 직접 반영해야 하며 일반 태그의 이동 가능성은 별도 고려 |
| 전체 SHA와 버전 주석 | 실행할 커밋을 고정하면서 사람이 버전을 읽을 수 있음 | 자동 수정 수신을 멈추므로 SHA/주석 갱신과 검토가 필요 |
| 태그와 Actions 의존성 lockfile | 태그의 가독성과 잠긴 실행 코드/의존성 확인을 함께 제공 | 현재 공식 사용 조건이 GitHub Enterprise Cloud이므로 Free 운영에 도입하지 않음 |

현재는 `actions/checkout@v7`과 `actions/setup-python@v7`을 선택한다. [GitHub의 Action 릴리스 안내](https://docs.github.com/en/actions/how-tos/create-and-publish-actions/manage-custom-actions#using-release-management-for-actions)와 [공식 Actions 버전 운영 안내](https://github.com/actions/toolkit/blob/main/docs/action-versioning.md)는 같은 메이저의 호환되는 수정 사항을 받고, 문제가 있을 때 구체 릴리스나 SHA 고정을 검토하는 흐름을 설명한다. 메이저 태그는 새 메이저로 자동 전환되지 않는다.

OnepLoom의 CI는 저장소 쓰기 권한, 사용자 Secret과 배포 단계를 갖지 않는다. 공식 Action 두 개에는 기존 메이저 태그 정책을 유지한다. 이 범위에서는 실행 커밋을 매번 수동 갱신하는 비용보다 같은 메이저의 수정 수신과 간결한 유지관리를 우선한다. 초안의 SHA 고정 권고는 실행 코드의 고정에 무게를 두었지만 현재 운영 범위를 다시 대조해 변경했다. 외부 변경 분류 Action은 별도로 확인한 `dorny/paths-filter@v4.0.3`을 사용한다. 구체 릴리스로 자동 갱신 범위를 줄이되 태그를 불변 SHA와 같은 보장으로 취급하지 않는다. 배포와 추가 외부 Action은 해당 권한과 위험에 맞춰 평가한다.

SHA 고정도 정상적인 보안 관례다. 위 Requests와 pip의 실제 workflow에서도 사용하며, [GitHub 보안 지침](https://docs.github.com/en/actions/reference/security/secure-use)은 변경 가능한 태그보다 고정한 실행 코드의 장점을 설명한다. 전체 SHA는 비밀 토큰이 아닌 공개 커밋 식별자이며 호환성보다 코드가 바뀌지 않는다는 보장을 위한 선택이다. 반대로 메이저 태그의 호환성 원칙은 회귀 오류나 실행기 변경의 영향을 없애지는 않는다. 실패하면 원인을 확인한 뒤 필요한 경우 정상 동작한 릴리스나 SHA로 일시 고정한다. 읽기 권한만 부여해도 실행 코드를 신뢰해야 하는 위험은 남는다.

[Actions 의존성 lockfile](https://docs.github.com/en/actions/how-tos/secure-your-work/lock-workflow-dependencies)은 현재 공식 사용 조건이 GitHub Enterprise Cloud이므로 Free 운영에 도입하지 않는다. 태그 선택을 이유로 모든 외부 도구의 고정 정책을 일괄 바꾸지 않는다.

### 검증 작업의 최소 권한

workflow 기본 권한을 `{}`로 두고 PR 변경 선택에 `pull-requests: read`, Windows 검사에 `contents: read`를 부여한다. 최종 판정은 checkout이나 저장소 토큰 권한이 필요 없다. [공식 checkout의 권장 권한](https://github.com/actions/checkout#recommended-permissions)에 맞춰 저장소를 읽는 데 사용하며 커밋, 이슈 수정과 배포 권한은 필요 없다. GitHub API 토큰 권한과 실행기 파일시스템 권한은 다르므로 테스트의 임시 파일 쓰기는 가능하다. 새 job은 필요한 권한을 별도로 명시한다.

checkout의 자격증명 보존은 끄고 사용자 PAT, 다른 저장소 토큰이나 배포 비밀값은 전달하지 않는다. `pull_request`로 외부 코드를 검사하며 높은 권한의 `pull_request_target`으로 교체하지 않는다. 현재 workflow에는 PR 제목 같은 외부 입력을 실행할 스크립트 본문에 삽입하는 구문도 없다. [GitHub의 외부 입력과 권한 경계](https://docs.github.com/en/actions/reference/security/secure-use)를 따른다.

`paths-filter`는 PR API로 파일 이름을 조회하며 PR 코드를 checkout/실행하지 않는다. 기본 `list-files: none`을 유지하고 파일 목록을 셸 명령에 삽입하지 않는다. GitHub가 제공하는 임시 토큰을 사용하며 제품 설치물에는 Action을 포함하지 않는다.

현재 사용자가 등록할 Secret은 없다. 이후 비밀값이 필요한 기능을 실제 추가할 때만 필요한 저장소/환경과 job에 한정해 등록한다. 등록 위치와 노출 시 대응은 코드 CONTRIBUTING의 「CI의 비밀값 관리」가 소유한다. 비밀값 탐지 검사에서 발견하지 못했다는 사실이 모든 자격증명과 보안 문제의 부재를 보증하지는 않는다.

## WIKI 내부 링크 검사

WIKI의 검사 명령과 준비 방법은 [WIKI CONTRIBUTING의 「개발 검사」](../CONTRIBUTING.md)에서 관리한다. Markdown 해석, 제목 식별과 저장소 검사의 책임을 구분한다.

| 위치 | 맡는 책임 |
| --- | --- |
| [tools/check-links.js](../tools/check-links.js) | Git 공유 대상 목록을 읽고 문서 파일과 제목 연결을 검사. 파일은 수정하지 않음 |
| [tests/check-links.test.js](../tests/check-links.test.js) | 임시 Git 저장소에서 정상, 누락, 표기, 경로와 실행 실패를 확인 |
| [package.json](../package.json), [package-lock.json](../package-lock.json) | 개발 의존성과 공통 실행 명령, 실제 설치할 버전과 무결성 값 |
| [.github/workflows/document-checks.yml](../.github/workflows/document-checks.yml) | PR/main 이벤트, 실행기 준비, 최소 권한과 검사 순서 |

### 표준 라이브러리의 선택과 경계

[markdown-it](https://github.com/markdown-it/markdown-it)으로 Markdown을 해석하고, [github-slugger](https://github.com/Flet/github-slugger)로 GitHub식 제목 식별자를 만든다. 전자는 [VS Code의 Markdown 기능](https://github.com/microsoft/vscode/blob/main/extensions/markdown-language-features/package.json)에서도 사용하는 파서다. OnepLoom의 검사 코드는 파일 경로와 문서 간 연결을 확인하며 Markdown 문법이나 Unicode 제목 변환을 직접 재구현하지 않는다.

Node.js는 이 WIKI의 개발 검사에만 필요하다. 제품과 코드 저장소의 Python 실행 환경을 바꾸거나 배포 사용자에게 Node.js를 추가로 요구하지 않는다. 현재 Windows 개발 환경에서 확인한 Node.js 22 계열로 CI를 구성하며, 정확한 실행 버전은 job 로그에서 확인한다.

다음 후보를 실제 입력과 비교했다.

| 후보 | 확인한 결과와 판단 |
| --- | --- |
| lychee 0.24.2의 오프라인 파일/앵커 검사 | 원본 164문서에서 제목 연결 177건이 GitHub식 앵커와 다르게 해석됨. 기존 제목 표기를 유지하는 검사에 그대로 적용하지 않음 |
| Python Markdown 해석기와 github-slugger 0.0.3 포트 | Python 3.13.9에서 포트의 import가 UnicodeEncodeError로 실패. 라이브러리를 임시 수정하거나 실패를 무시해 사용하지 않음 |
| JavaScript 원본 파서와 제목 변환기 | 기존 제목 표기와 GitHub 앵커를 구분하고 저장소 경계만 검사 코드에서 다룸. Node.js 준비 비용을 수용하고 선택 |

기존 제목 링크는 [Obsidian의 제목 연결](https://help.obsidian.md/links)과 GitHub의 해석이 다르다. 검사기는 GitHub식 앵커 또는 제목 원문이 실제로 존재하는지 확인하며, 제목 원문으로만 확인한 링크 수를 따로 출력한다. 예를 들어 `#사용%20방법`과 `#사용-방법`은 검사 대상 문서에 `사용 방법` 제목이 있는지 각각 확인한다. 전자가 GitHub에서 같은 방식으로 이동한다는 뜻은 아니다. 기존 링크를 자동 치환하거나 검사에서 제외하지 않는다. 두 화면의 실제 클릭과 위치 확인은 별도 검증이다.

### 검사 범위와 실패 처리

- Git이 추적하는 파일과 ignore되지 않은 새 파일 중 Markdown을 검사한다. 개발 중 새 문서도 포함하고, 이미 추적된 파일이 로컬에서 사라지면 실패한다. 로컬 전용 파일은 검사에 넣지 않으며 그 파일을 가리키는 공유 문서의 링크는 실패한다.
- 일반 Markdown 링크, 참조형 링크, 이미지와 표 안의 링크를 해석한다. 코드 블록, 인라인 코드와 HTML 주석 안의 예시는 실행할 링크로 취급하지 않는다.
- 파일과 폴더의 존재, 정확한 대소문자, URL 인코딩과 Markdown 제목을 확인한다. 제목의 강조/인라인 코드와 중복 제목의 GitHub식 번호도 구분한다.
- 저장소 밖 상대 경로, 절대 경로, 로컬 파일 URL, symlink/junction, 지원하지 않는 scheme/query를 거부한다. UTF-8을 해석하지 못하거나 대상 파일을 읽지 못해도 성공으로 처리하지 않는다.
- HTTP(S), 메일과 외부 호스트 링크는 개수만 알리고 네트워크 요청을 보내지 않는다. HTML 링크/직접 지정한 HTML 앵커, Obsidian 전용 `[[...]]` 문법, PDF 내부 위치, 정의되지 않은 참조의 의도나 일반 본문의 절 이름은 자동 검사 범위가 아니다. 현재 작성 규칙은 저장소 내부 Markdown 상대 링크다.
- 오류에는 문서와 해당 문단/표 셀의 시작 행을 출력한다. 긴 문단의 링크가 있는 정확한 열이나 화면상의 위치까지 뜻하지 않는다.

정상은 종료 코드 0, 문서/연결 오류는 1, 준비/인자 오류나 Markdown이 하나도 없는 경우는 2다. 로컬과 CI는 같은 명령을 사용한다. 명령이 성공했다고 문서 내용의 정확성이나 모든 렌더러의 호환성이 입증되는 것은 아니다.

CI는 `npm ci --ignore-scripts --no-audit --no-fund`로 잠금 파일의 개발 의존성을 설치한다. [npm ci](https://docs.npmjs.com/cli/v11/commands/npm-ci)는 선언과 잠금 파일이 다르면 실패하며, 설치 과정의 패키지 스크립트는 끈다. 설치가 끝난 뒤 검사기 테스트와 전체 WIKI 검사를 각각 실행한다. 작은 의존성 묶음에는 별도 캐시를 추가하지 않았다. [setup-node](https://github.com/actions/setup-node)의 자동 캐시도 끈다. 네트워크가 필요한 준비 단계와 오프라인 문서 검사 단계를 구분한다.

PR/main 이벤트, 이전 실행 취소, 저장소 읽기 권한과 초기 15분 상한은 앞의 공통 기준을 따른다. 새 Secret은 필요하지 않다. 향후 쓰기 권한을 가진 배포/이슈 처리 작업에 이 검사 job을 그대로 재사용하지 않는다.

## 검증 상태

2026-11-28의 로컬 Windows 검사, 첫 GitHub 실행과 WIKI 수정 후 재검증 결과다. 로컬 결과와 원격 결과를 구분한다.

| 확인 | 관측 |
| --- | --- |
| 환경 | Windows 11, Python 3.13.9, Git 2.52.0.windows.1, Windows PowerShell 5.1.26100.10068 |
| 전체 테스트 | 공통 진입점으로 기존 59개와 실행기 회귀 검사 10개, 총 69개 통과. 실패/건너뜀 없음. 테스트 실행 6.400초 |
| 실패 전달 | 정상, 빈 검사, assertion 실패, 단독/혼합 건너뜀, import/setUp 오류, 폐기 예정 API 경고와 중단을 실제 Python 자식 프로세스로 확인. 필수 도구가 없을 때와 다른 작업 폴더에서의 진입도 확인 |
| 정적 구문 | actionlint 1.7.12에서 workflow 오류 없음 |
| Action 참조 변경 | 2026-11-28 공식 Git 참조 조회에서 두 `v7` 태그가 각각 기존에 확인한 checkout v7.0.1, setup-python v7.1.0의 커밋과 같음. 이후 태그 이동까지 보장하는 결과는 아님 |
| 비밀값 탐지 | Gitleaks CLI 8.30.1로 공개 대상 파일과 로컬에서 접근 가능한 양쪽 Git 이력을 검사. 탐지/검사 오류 없음. 배포 CI로 추가한 것은 아님 |
| WIKI 검사기 | 첫 Windows 11/Node.js 22.12.0 검사에서 24개 통과, 실패/건너뜀 없음. 테스트 3.841초. 원격 실패 뒤 루트 판별을 보완한 후보는 기존 24개와 새 경계 3개, 총 27개 통과. 실패/건너뜀 없음, 테스트 4.262초 |
| WIKI 전체 문서 | 첫 로컬 검사에서 Markdown 164개, 내부 링크 2,293개 확인, 오류 0개. 제목 원문 일치 177개를 별도 집계하고 외부 링크 1,043개는 제외. 결과 문서를 보완한 수정 커밋의 원격 검사는 아래에 구분 |
| WIKI 준비/의존성 | npm ci 성공, 잠금 파일과 설치 파일 해시 보존. 8개 개발 패키지의 npm audit에서 알려진 취약점 0개. 보안 문제 전체의 부재를 보증하지 않음 |
| 원격 실행 | 코드 69개 통과. WIKI 첫 실행은 21개 실패/3개 통과, 전체 문서 검사 미실행. 수정 후 27개와 전체 문서 검사 통과. 아래 실제 실행 링크 참고 |
| 필수 검사 | 코드 main의 Windows tests와 WIKI main의 Document links 등록 완료. 출처는 GitHub Actions이며 기존 보호 규칙 보존 확인 |

초안의 첫 로컬 실행에서는 WSL에서 Windows로 전달한 Python 환경 변수 세 개가 누락돼 경고 오류화 조건이 적용되지 않았다. Windows 프로세스에서 환경을 구성하도록 시험 실행부를 수정한 뒤 기존 59개와 합성 입력 6개 전체를 다시 확인했다. 이후 실행기 분리에서는 로컬/CI 명령의 Python 실행 옵션으로 바꾸고 위 69개를 다시 확인했다. 과거 결과를 새 실행기의 검증으로 대신하지 않았으며 두 실행의 테스트 수가 달라 속도 개선으로 비교하지 않는다.

정적 구문 검사는 GitHub의 권한, 실행기 준비, 이벤트 발동이나 필수 검사 연결을 증명하지 않는다. 실행 방법과 실패 시 재실행 절차는 코드 CONTRIBUTING의 「Windows CI」를 따른다.

Action 참조를 메이저 태그로 변경할 때는 제품 코드, 테스트와 공통 검사 진입점이 그대로임을 확인해 위 69개 결과를 재사용했다. workflow 구문 검사는 변경 후 다시 수행했고, 이후 첫 GitHub 실행에서 아래 결과를 확인했다.

WIKI 검사기의 첫 회귀 검사에서 폴더 경로 끝의 `/`를 중복 처리하는 오류를 발견했다. 경로 정규화에서 수정한 뒤 원래 실패 사례를 포함한 전체 24개를 재검증했다. 원문 파일/제목이 없는 경우와 표기 차이를 구분하며, 원문 문서를 변경해 통과시키지 않았다.

### 첫 GitHub 실행과 준비 비용

[코드 PR 5](https://github.com/OnePLoom/oneploom/pull/5)와 [WIKI PR 4](https://github.com/OnePLoom/oneploom-wiki/pull/4)의 첫 실행과 WIKI 수정 후 실행을 확인했다. 모두 `pull_request` 이벤트와 Windows Server 2025 실행기를 사용했다.

| 실행 | 실제 결과 | 준비와 검사 시간 |
| --- | --- | --- |
| [Windows tests](https://github.com/OnePLoom/oneploom/actions/runs/46089684006) | Python 3.13.17, Git 2.56.1에서 69개 통과 | job 26초. checkout 7초, Python 준비 1초 미만, 검사 step 13초. 그 안의 테스트 실행 7.963초 |
| [Document links 첫 실행](https://github.com/OnePLoom/oneploom-wiki/actions/runs/46089690847) | Node.js 22.23.5, Git 2.56.1에서 검사기 테스트 실패. 전체 WIKI 검사는 건너뜀 | job 28초. checkout 7초, Node 준비 5초, npm 설치 4초, 실패한 테스트 step 6초 |
| [Document links 수정 후](https://github.com/OnePLoom/oneploom-wiki/actions/runs/46093640899) | 같은 Node.js/Git 버전에서 27개 통과, 실패/건너뜀 없음. 164문서/내부 링크 2,293개 오류 0, 제목 원문 177개와 외부 제외 1,050개 | job 32초. checkout 7초, Node 준비 5초, npm 설치 5초, 테스트 step 8초, 전체 링크 검사 2초. 테스트 실행 6.589초 |

job과 step 시간은 GitHub API의 시작/종료 시각 차이며 대기열 시간은 포함하지 않는다. 각 결과는 한 번의 관측이고 첫 WIKI 실행은 실패했으므로 수정 전후의 속도 개선이나 정상 최악 시간으로 사용하지 않는다. 현재 성공 실행의 의존성 설치는 5초였고 검사 전체도 짧아, 별도 캐시나 변경 파일 판별기를 추가하지 않는다. 의존성과 실행 비용이 늘어나면 실제 설치/검사 시간을 다시 확인한다.

코드의 `Windows tests`와 WIKI의 `Document links`를 각각 기존 main ruleset에 추가하고 기존 PR, 대화 해결, 선형 이력과 삭제/강제 push 방지 규칙을 보존했다. 결과 출처는 실제 성공을 보고한 GitHub Actions로 지정했다. 병합 전 최신 main을 포함하는 검사를 요구하는 기본 strict 방식을 사용한다. 다른 PR이 먼저 병합되면 작업 브랜치 최신화와 재검사가 필요할 수 있다. [GitHub의 strict/loose 비교](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/available-rules-for-rulesets)를 따른다.

PR 생성과 수정 커밋, 아래 main 병합 후 push에서 실제 실행을 확인했다. 작업 브랜치 push의 별도 실행이 없고 PR에 경로 필터가 없다는 설정도 대조했다. 실행이 겹쳤을 때의 취소는 아직 직접 관측하지 않았으며, 설정 검토를 해당 이벤트의 실증으로 바꾸지 않는다. 이후 제출의 최종 검사 상태는 PR 화면에서 최신 커밋 기준으로 확인하며, 문서에 성공 실행의 자기 커밋 식별자를 계속 덧붙이지 않는다.

### main 병합과 검사

2026-11-28 [코드 PR 5](https://github.com/OnePLoom/oneploom/pull/5), [WIKI PR 4](https://github.com/OnePLoom/oneploom-wiki/pull/4) 순서로 main에 병합됐다. 양쪽 최종 반영 커밋의 전체 파일 내용은 각각 검토한 PR head와 같으며, 병합 후 `push`로 실행된 검사를 별도로 확인했다.

| 저장소와 최종 반영 커밋 | main 검사 결과 | 실행 시간 |
| --- | --- | --- |
| 코드 [6e70a3a](https://github.com/OnePLoom/oneploom/commit/6e70a3a6195c2c97977067efe3e4a823b1d8ae30) | [Windows tests](https://github.com/OnePLoom/oneploom/actions/runs/46111228110): 69개 통과 | 테스트 4.792초, job 18초 |
| WIKI [3b6aca3](https://github.com/OnePLoom/oneploom-wiki/commit/3b6aca3019e6de92ab47d8ad68e6f5a620696a64) | [Document links](https://github.com/OnePLoom/oneploom-wiki/actions/runs/46111248449): 27개 통과, 실패/건너뜀 없음. 164문서/내부 링크 2,293개 오류 0, 외부 링크 1,052개는 검사 제외 | job 34초 |

필수 검사와 양쪽 반영을 확인한 뒤 [CI 작업 이슈](https://github.com/OnePLoom/oneploom/issues/4)를 완료 처리했다. 위 시간도 각 실행의 관측값이며 이전 PR 실행과의 속도 개선 수치로 해석하지 않는다. 개발 CI의 main 반영 완료와 제품 전체의 Windows 설치/사용 검증 완료는 별개다.

### Windows 루트 경로 판별 실패와 수정

첫 WIKI 실행에서는 테스트용 임시 Git 저장소를 최상위 폴더로 인정하지 못했다. 실패 지점은 Git이 보고한 경로와 Node.js의 `realpathSync` 결과를 문자열로 비교하는 부분이었다. 해당 로그에는 비교한 두 경로 값이 없어 GitHub 실행기에서 어떤 표기 차이가 생겼는지는 확정하지 않는다.

별도 Windows 재현에서 같은 폴더 경로를 대문자 또는 소문자로 전달하면 기존 검사가 실패했다. [Node.js의 realpath 설명](https://nodejs.org/download/release/latest-jod/docs/api/fs.html#fsrealpathpath-options-callback)은 대소문자를 구분하지 않는 파일시스템에서도 대소문자를 통일하지 않는다고 명시한다. 따라서 문자열 일치만으로 저장소 최상위 여부를 판단하는 전제를 제거한다.

`repositoryFiles(root)`는 [Git rev-parse](https://git-scm.com/docs/git-rev-parse.html)의 `--is-inside-work-tree`와 `--show-prefix`를 함께 사용한다. 작업 트리 안이고 최상위로부터의 상대 경로가 비어 있을 때만 파일 목록을 읽는다. 하위 폴더에서 일부 문서만 검사하거나 `.git`과 bare 저장소의 관리 파일을 검사하는 것은 계속 거부한다. 문서 링크에 적힌 파일명 자체의 대소문자 검사는 변경하지 않는다.

추가한 회귀 검사는 같은 루트의 대소문자 표기, `.git` 디렉터리, bare 저장소다. 수정본은 로컬 Windows에서 전체 27개와 WIKI 전체 링크 검사를 통과한 뒤 [수정 커밋](https://github.com/OnePLoom/oneploom-wiki/commit/49146c19fb52b68e8bdf783881cd400f4f72b627)으로 제출했다. 같은 GitHub workflow에서도 27개와 전체 WIKI 검사가 통과해 관측한 실행 실패의 해결을 확인했다. 기존 검사를 줄이거나 실패를 무시하지 않았다. 이 결과가 첫 실행의 구체적인 경로 표기를 소급해 입증하는 것은 아니다.

## 외부 도구와 고지

| 도구 | 확인한 버전과 이용 조건 | 사용 범위 |
| --- | --- | --- |
| actions/checkout | [v7.0.1](https://github.com/actions/checkout/releases/tag/v7.0.1), [MIT](https://github.com/actions/checkout/blob/3d3c42e5aac5ba805825da76410c181273ba90b1/LICENSE) | CI 작업 사본 준비 |
| actions/setup-python | [v7.1.0](https://github.com/actions/setup-python/releases/tag/v7.1.0), [MIT](https://github.com/actions/setup-python/blob/6d4fd22b20465ccc0f7354476588e8df7c9ca0e0/LICENSE) | CI Python 환경 선택 |
| actions/setup-node | [v7](https://github.com/actions/setup-node/tree/v7), [MIT](https://github.com/actions/setup-node/blob/v7/LICENSE) | WIKI CI의 Node.js 준비 |
| dorny/paths-filter | [v4.0.3](https://github.com/dorny/paths-filter/releases/tag/v4.0.3), [MIT](https://github.com/dorny/paths-filter/blob/v4.0.3/LICENSE) | PR 변경 파일 조회와 검사 대상 선택. Node.js 24 Action이며 제품에 포함하지 않음 |
| markdown-it | [15.0.3](https://www.npmjs.com/package/markdown-it/v/15.0.3), MIT | WIKI의 Markdown 문법 해석 |
| github-slugger | [2.0.0](https://www.npmjs.com/package/github-slugger/v/2.0.0), ISC | 제목의 GitHub식 식별자와 중복 번호 생성 |
| actionlint | [v1.7.12](https://github.com/rhysd/actionlint/releases/tag/v1.7.12), [MIT](https://github.com/rhysd/actionlint/blob/v1.7.12/LICENSE.txt) | 개발 중 workflow 정적 검사. 제품/CI 실행 의존성으로 추가하지 않음 |
| Gitleaks CLI | [v8.30.1](https://github.com/gitleaks/gitleaks/releases/tag/v8.30.1), [MIT](https://github.com/gitleaks/gitleaks/blob/v8.30.1/LICENSE) | 이번 공개 대상과 Git 이력의 비밀값 탐지. 제품/CI 실행 의존성으로 추가하지 않음 |

외부 도구의 코드를 저장소에 복사하지 않는다. actionlint와 Gitleaks CLI는 공식 릴리스의 체크섬을 대조해 실행했다. 후자는 서버나 유료 GitHub Action을 설치한 것이 아니며, 발견 내용의 원문/비밀값을 출력하거나 보관하지 않는 방식으로 검사했다. Python의 검사 발견/실행/결과 판정은 [unittest의 공개 API](https://docs.python.org/3.13/library/unittest.html)를 사용한다.

WIKI 개발 의존성 8개의 실제 배포본에서 라이선스 파일을 확인했다. 직접 사용하는 두 패키지 외에 mdurl, linkify-it, punycode.js, uc.micro는 MIT, entities는 BSD-2-Clause, argparse는 PSF-2.0이다. 패키지의 원래 고지는 설치된 의존성에 보존되며 소스를 이 저장소나 제품 배포물에 복사하지 않는다. 갱신 시 잠금 파일, 이용 조건과 실제 검사 결과를 함께 검토한다.
