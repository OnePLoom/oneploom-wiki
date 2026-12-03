# 실행 패키지의 책임과 디렉터리 구성

조사일: 2026-12-01. **전체 배치 방향을 채택했다. 구현은 공통 오류와 Windows 분리부터 단위별로 진행하며 전체 전환/검증은 아직 완료하지 않았다.** [ADR 0026](../../decisions/architecture/0026-package-layout.md)이 채택 범위를 기록한다. 아래 현행 코드 분석은 Windows 첫 분리 직후의 상태다. 이후 계획 자료형/검증/저장의 분리 결과는 [개발 공간](../../development/workspace.md#실행%20코드의%20책임%20분리)에서 확인한다. 현행 규칙은 [개발 공간](../../development/workspace.md)의 「실행 코드의 책임 분리」, 설계 원칙은 [아키텍처](../../design/architecture.md)의 「확장을 위한 경계」가 소유한다.

## 결론과 조사 범위

현재 Windows 패키지 분리는 첫 단계로 유효하지만 전체 배치의 최종안으로는 부족하다. 실제 코드에는 프로젝트 선택 화면과 설정 판독, 계획 자료형과 SQL 저장, DB 수명과 최초 작업 생성이 섞여 있다. **기능별 묶음과 작은 공통 기반을 함께 두는 방식**을 추천한다. 디렉터리 개수나 대기업의 폴더 이름을 정답으로 삼지 않는다.

비교 대상으로 Python CLI인 pip, Poetry, Hatch, pipx와 Microsoft Azure CLI를 선택했다. 작은 라이브러리의 반례로 Requests, 기능 안의 세부 책임 분리 사례로 Django의 DB 코드를 확인했다. 각 저장소의 특정 커밋에서 디렉터리 목록과 대표 실행 파일의 import 및 호출을 읽었다. 전체 소스의 품질 감사나 해당 프로젝트의 설계 의도를 모두 입증한 조사는 아니다.

이전 Windows 분리의 근거는 Python 패키지/오류 주입 규칙과 일부 공개 코드, 운영체제 API 경계에 집중돼 있었다. 이번에는 제품 패키지 전체의 현행 책임과 이동 대상을 대조했다. 공개 코드의 구조를 관측한 사실과 OnepLoom에 적용하는 판단을 아래에서 구분한다.

프로젝트의 연결 변경은 `projects/planning.py`가 계획을 준비하고 `projects/changes.py`가 승인된 계획을 같은 DB에 반영한다. 실제 위치표 식별/본문 관측은 `projects/connection.py`의 `read_map_state`를 공유한다. `plans`는 변경 종류를 보존하고 `state/sql`은 종류별 관측과 완료 관계를 강제한다. 현용 연결을 바꾸는 업무를 DB 연결 수명 관리에 넣지 않는다.

## 공개 구현에서 확인한 방식

| 공개 구현 | 확인한 코드와 관측 | OnepLoom 적용 판단 | 라이선스 |
| --- | --- | --- | --- |
| [pypa/pip](https://github.com/pypa/pip/tree/0d0a297457c29ebde0dad0341ed66ca36ad7db67/src/pip/_internal) | [대표 코드](https://github.com/pypa/pip/blob/0d0a297457c29ebde0dad0341ed66ca36ad7db67/src/pip/_internal/commands/install.py)의 확인 결과: cli, commands, models, operations, network 같은 역할별 묶음. install 명령이 여러 책임을 조합 | 명령 조합과 실제 작업의 위치를 구분하되 pip 전체 계층을 복제하지 않음 | [MIT](https://github.com/pypa/pip/blob/0d0a297457c29ebde0dad0341ed66ca36ad7db67/LICENSE.txt) |
| [python-poetry/poetry](https://github.com/python-poetry/poetry/tree/3cc663a738522c90dc2b50fcadc74e39ada4b73a/src/poetry) | [대표 코드](https://github.com/python-poetry/poetry/blob/3cc663a738522c90dc2b50fcadc74e39ada4b73a/src/poetry/installation/installer.py)의 확인 결과: console, config, installation, repositories 등으로 분리. Installer가 Executor/Transaction과 저장소를 사용 | 큰 기능 안에서 실행/저장 책임을 나누는 근거 | [MIT](https://github.com/python-poetry/poetry/blob/3cc663a738522c90dc2b50fcadc74e39ada4b73a/LICENSE) |
| [pypa/hatch](https://github.com/pypa/hatch/tree/893fa13ccd6129550194a4964c22c1cc6b63bc0d/src/hatch) | [대표 코드](https://github.com/pypa/hatch/blob/893fa13ccd6129550194a4964c22c1cc6b63bc0d/src/hatch/project/core.py)의 확인 결과: cli, config, project, env, publish 등 기능 패키지. project/core가 환경과 파일/실행 기능을 참조 | 프로젝트 관련 기능을 모으는 사례. 모든 내부 의존이 순수한 단방향이라고 일반화하지 않음 | [MIT](https://github.com/pypa/hatch/blob/893fa13ccd6129550194a4964c22c1cc6b63bc0d/LICENSE.txt) |
| [Azure/azure-cli](https://github.com/Azure/azure-cli/tree/55a0fae4a1f1a48209e105aa6faf273c96607e0c/src/azure-cli-core/azure/cli/core) | [대표 코드](https://github.com/Azure/azure-cli/blob/55a0fae4a1f1a48209e105aa6faf273c96607e0c/src/azure-cli-core/azure/cli/core/commands/__init__.py)의 확인 결과: commands 패키지 안에 constants, parameters, validators가 있으며 명령 조합 코드가 이를 사용. core 루트에도 많은 파일이 남음 | 관련 정의를 기능 가까이에 두는 사례. 대기업 구현이라는 이유로 큰 core나 긴 파일까지 모방하지 않음 | [MIT](https://github.com/Azure/azure-cli/blob/55a0fae4a1f1a48209e105aa6faf273c96607e0c/LICENSE) |
| [pypa/pipx](https://github.com/pypa/pipx/tree/2f62ad629ce50acbd0604c43280fd8553439bb98/src/pipx) | [대표 코드](https://github.com/pypa/pipx/blob/2f62ad629ce50acbd0604c43280fd8553439bb98/src/pipx/main.py)의 확인 결과: commands와 backends를 나누면서 main/options/paths 등은 같은 깊이에 유지 | 기능 패키지와 작은 루트 모듈을 함께 둘 수 있음. 폴더 수를 최대화하는 근거가 아님 | [MIT](https://github.com/pypa/pipx/blob/2f62ad629ce50acbd0604c43280fd8553439bb98/LICENSE) |
| [psf/requests](https://github.com/psf/requests/tree/3c7baaa05ab4aa49cc819ce3a819d260de19c157/src/requests) | [대표 코드](https://github.com/psf/requests/blob/3c7baaa05ab4aa49cc819ce3a819d260de19c157/src/requests/api.py)의 확인 결과: api, sessions, models, adapters 등 대부분 같은 깊이. api가 sessions를 호출 | 범위가 좁은 라이브러리의 평면 구조도 유효함. OnepLoom의 계획/저장/OS 혼합을 그대로 둘 근거는 아님 | [Apache-2.0](https://github.com/psf/requests/blob/3c7baaa05ab4aa49cc819ce3a819d260de19c157/LICENSE) |
| [django/django](https://github.com/django/django/tree/fe7b7dc8b47937e6e4e7979a8b2ec1ba0fa122b2/django/db) | [대표 코드](https://github.com/django/django/blob/fe7b7dc8b47937e6e4e7979a8b2ec1ba0fa122b2/django/db/migrations/executor.py)의 확인 결과: db 아래 backends, migrations, models를 나눔. migration Executor가 Loader/Recorder/State를 사용 | 기능별 묶음 안에서 세부 책임을 나눌 수 있음. Django/ORM을 도입하자는 의미가 아님 | [BSD-3-Clause](https://github.com/django/django/blob/fe7b7dc8b47937e6e4e7979a8b2ec1ba0fa122b2/LICENSE) |

사례에서 공통으로 얻을 수 있는 판단은 다음과 같다.

- 기능이 커지면 관련 동작을 패키지로 묶지만, 작은 오류 정의나 진입 파일까지 모두 하위 폴더에 넣지는 않는다.
- 기능별 분리와 기술별 분리는 함께 쓰인다. 한 가지 전역 계층 규칙을 모든 파일에 적용하는 것이 유일한 표준은 아니다.
- 상위 명령이 기능을 조합하고 하위 모듈이 실제 일을 맡는 관계를 볼 수 있다. 다만 큰 저장소에도 긴 파일과 상호 참조가 있으므로 그대로 복제할 이유는 없다.
- `src/`의 존재와 패키지 내부 책임의 분리는 서로 다른 판단이다. Requests도 `src/`를 쓰지만 내부 파일은 대부분 같은 깊이에 있다.

위 항목은 확인한 범위의 종합이며, 모든 기업이나 Python 프로젝트가 같은 구조를 쓴다는 주장이 아니다. 외부 구현을 제품에 복사하거나 새 라이브러리를 추가하지 않았다. 참고한 저장소의 라이선스는 각 행에 연결했다.

## 현행 코드에서 확인한 문제

이 절은 전체 배치를 검토한 시점의 관측이다. 아래 원래 파일/함수 이름은 판단 근거로 보존하며 이후 분리 결과의 현재 위치표로 사용하지 않는다.

현재 작업 트리의 `oneploom/` 바로 아래에는 Python 파일 8개와 SQL 파일 3개가 있고, Windows 코드는 하위 패키지로 나뉘어 있다. 파일 수 자체보다 다음 변경 책임의 혼합이 문제다.

| 현재 위치 | 함께 들어 있는 책임 | 보완할 이유 |
| --- | --- | --- |
| `project.py` | Git 작업 사본 발견, JSON 판독, 설치 설정, 등록 목록, 터미널 선택 입력 | 선택 화면을 바꾸는 일이 설정 판독 모듈에 들어감. 사용자 입출력은 CLI가 소유하는 편이 명확함 |
| `connection.py` | 저장된 연결 값의 형식 검사와 실제 WIKI/위치표 접근 | DB 조회가 `parse_settings`를 쓰기 위해 실제 WIKI 확인 모듈까지 불러옴. 값 해석과 파일 접근을 나눌 근거가 있음 |
| `plan_store.py` | 계획/검사/확인 자료형, 고정 값 검사, 관계 검증, 직렬화와 SQL | 자료형만 필요한 코드도 저장 구현을 함께 읽음. Enum을 넣는 것만으로 이 혼합이 없어지지 않음 |
| `storage.py` | Windows 파일 확보/경로 확인, SQLite 연결/트랜잭션, DDL 실행, 첫 작업 생성 | 공통 DB 수명 관리가 `TaskPlan`과 `prepare_task`를 import함. Windows API 호출도 일부 남아 있음 |

현재 `TaskPlan.records()`가 검증과 JSON 직렬화까지 수행한다. 자료형만 새 파일로 옮기고 이 메서드가 저장/검증 모듈을 역으로 불러오게 하면 순환 참조를 만들 수 있다. 함수가 속할 책임부터 정해야 한다.

`connection_store.read_settings()`는 DB 값 외에도 실제 작업 사본의 동일성을 확인한다. 이것을 순수 SQL 함수라고 잘못 분류하거나, 디렉터리 정리를 이유로 `samefile` 등의 검사를 제거해서는 안 된다.

## 대안 비교

| 방식 | 이점 | 비용과 한계 | 판단 |
| --- | --- | --- | --- |
| Windows만 분리하고 나머지 평면 배치 유지 | 이동이 적고 현재 import를 대부분 보존 | 위의 입력/검증/저장 혼합이 남음. 기능 확장 시 수정 위치를 찾기 어려움 | 중간 단계로만 유지 |
| 기능별 패키지와 공통 DB/OS 경계 | 프로젝트 연결과 계획 변경을 관련 위치에서 찾음. 공통 저장 기반은 재사용 | 이동표, import, SQL 탐색과 테스트를 함께 바꿔야 함 | 현재 추천 |
| 전역 `models/`, `services/`, `repositories/` 계층으로 전면 분리 | 기술 역할은 일정하게 보임 | 한 기능의 변경이 여러 전역 폴더에 퍼짐. 현재 없는 인터페이스와 위임을 만들 가능성 | 현재 규모와 호출 구조에는 우선하지 않음 |

세 번째 방식 자체가 잘못된 것은 아니다. 이 제품에서는 현재 함께 바뀌는 기능을 모으면서 실제 공통 기반만 분리하는 편이 더 직접적이라는 판단이다. 성능이나 토큰 절감량을 측정한 결론은 아니다.

## 추천 배치와 파일별 대응

아래는 현재 구현된 책임에 대해 채택한 목표 배치다. 하위 패키지의 `__init__.py`는 생략했다. 이름은 기능 구현과 연결해 확정하며 아직 없는 기능을 빈 디렉터리로 미리 생성하지 않는다.

```text
oneploom/
  __init__.py
  cli.py
  errors.py
  projects/
    discovery.py
    loading.py
    config.py
    connection.py
    planning.py
    store.py
  plans/
    models.py
    validation.py
    store.py
    review.py
  state/
    database.py
    header.py
    initialization.py
    sql/
      schema.sql
      connection.sql
      plan_decisions.sql
  platforms/
    windows/
      paths.py
      files.py
      constants.py
```

`oneploom`은 Python에서 이 제품의 코드를 구별하는 최상위 패키지다. 모든 코드가 그 아래에 있다는 사실은 자연스럽다. 그 안에서 서로 다른 기능을 같은 깊이에 계속 늘리는 것을 개선한다. `cli.py`와 `errors.py`는 현재 크기와 역할상 별도 하위 패키지를 만들 필요가 없다.

| 목표 위치 | 이전 코드에서 가져올 책임 | 함께 조정할 연결 |
| --- | --- | --- |
| `cli.py` | 기존 명령 해석과 실행 조합, `_choose_project`의 화면 입력/출력 | 선택 화면의 테스트와 실제 CLI 호출. 프로젝트 검사 규칙을 CLI에 복제하지 않음 |
| `projects/discovery.py` | `_git_root`, `resolve_project`, `read_catalog`, `find_module`과 실제 경로 경계 검사 | config의 JSON 판독과 자료형 사용. Git 경계와 설치 경로를 같은 발견 책임에 두며 목록 선택 화면은 CLI에 둠 |
| `projects/config.py` | `Module`, `read_json`, `parse_settings`, `_execution_settings`와 JSON 판독 보조 함수 | JSON 읽기와 운영 선택의 형식을 소유. Git 발견이나 실제 WIKI 조회는 불러오지 않고 중복 키/잘못된 값 거부를 유지 |
| `projects/connection.py` | `Connection`, `resolve_connection`, `read_map_state` | config에서 해석한 값으로 실제 WIKI 경계와 위치표 식별/본문을 확인 |
| `projects/planning.py` | 실제 WIKI 입력과 현용 연결을 변경/검증 계획으로 구성 | 발견/설정/WIKI 확인과 plans의 저장/확인을 조합. 현용 값과 SQL/DB 수명은 직접 변경하지 않음 |
| `projects/changes.py` | `_connection_change`, `apply_connection` | 기존 범위/승인/현용 값과 실제 연결 대조 뒤 같은 DB에 적용 사실 기록. 트랜잭션 시작/종료와 사용자 대기는 호출자가 담당 |
| `projects/store.py` | `SavedSettings`, `read_settings` | config의 값 검사를 재사용. DB 식별/변경 번호와 실제 작업 사본 대조를 유지 |
| `plans/models.py` | `TaskPlan`, `PlanCheck`, `VerificationPlan`, `PlanChange`, `PlanUnit`, `DecisionRequest`, `PlanReference`, `PlanReview`, 의미별 고정 값 | SQL과 CLI를 import하지 않음. Enum의 외부 문자열 표현은 기존 DB/JSON 계약과 동일하게 유지 |
| `plans/validation.py` | 식별자/텍스트/JSON 및 계획의 선행 관계, 중복과 검사 의무 검증 | models를 읽되 DB를 열지 않음. 자료형이 validation을 역으로 불러오는 순환을 피함 |
| `plans/store.py` | 검증한 자료의 저장 표현, `prepare_task`, `prepare_plan`, `save_decisions`와 조회 | 받은 SQLite 연결 사용. 이 파일 안에서 새 트랜잭션을 열거나 먼저 commit하지 않음 |
| `plans/review.py` | 저장된 전체 계획의 범위와 해시, 확인 기록 전 재대조 | store의 조회와 저장/재전달을 재사용. 사용자 대기/실제 파일 적용은 호출자에 둠 |
| `state/database.py` | SQLite 실행 조건, DB 식별, 연결과 transaction 수명 | plans의 자료형/저장 함수를 import하지 않는 기반으로 분리 |
| `state/initialization.py` | SQL 로드, 구조와 첫 작업 생성, 저장 뒤 재확인 | database와 plans.store를 조합하되 기존 하나의 저장 묶음을 유지 |
| `state/sql/` | 현행 세 SQL 파일 | 테이블별 소유는 구분하되 같은 DB 스키마의 리소스로 함께 관리. 이번 폴더 변경만으로 DDL/DB 버전을 바꾸지 않음 |
| `platforms/windows/` | 현재 Windows 구현과 storage에 남은 실제 파일/API 조작 | 경로/파일의 OS별 구현은 이곳에 모음. DB 의미의 오류 변환과 소유 판정은 호출 책임에 남김 |

`models.py`는 제품 전체 자료형을 모으는 전역 파일이 아니라 변경 계획이라는 같은 기능의 자료형이다. 고정 값도 실제 의미가 같을 때만 같은 Enum으로 재사용한다. 프로젝트별 설정이나 모든 오류 문자열까지 한 Enum 파일에 합치지 않는다.

## 호출 방향과 보존할 계약

추천하는 흐름은 다음과 같다. 화살표는 호출 또는 참조 방향이며 모든 단계가 매 명령마다 실행된다는 뜻은 아니다.

```text
cli → projects.discovery / projects.loading
projects.loading → discovery / config / store / connection + state.database.inspect_database
연결 작업 조합 → state.database.transaction → projects.store / plans.store
최초 준비 → state.initialization → state.database + plans.store
plans.store → plans.validation → plans.models
실제 파일 접근 → platforms.windows
각 책임의 오류 전달 → errors.Problem
```

예를 들어 DB를 처음 만드는 과정은 initialization이 조합한다. database는 연결과 BEGIN/COMMIT/ROLLBACK을 관리하고, plans.store는 그 연결로 첫 작업을 저장한다. **소스 파일을 나눠도 DB 파일을 나누거나 중간 commit을 추가하지 않는다.** 기존의 구조+첫 작업 동시 저장과 실패 시 취소 조건을 유지한다. 최초 연결 준비는 projects.planning이 동기 준비 함수를 전달해 같은 트랜잭션에 기준과 계획을 더한다. 초기화 모듈은 이 함수를 호출하고 저장 수명을 관리하며 프로젝트 업무를 import하지 않는다. 별도 초기화 후 연결 INSERT를 COMMIT하는 분기를 늘리지 않는다.

현재 지원 대상이 Windows라는 조건도 유지한다. 디렉터리 이동만으로 다른 OS 지원이나 완전한 의존성 역전이 구현됐다고 주장하지 않는다. OS 교체 시 영향을 모으되, 현재 사용하지 않는 인터페이스/등록 프레임워크는 만들지 않는다.

테스트는 `tests/projects/`, `tests/plans/`, `tests/state/`, `tests/platforms/`처럼 실제 제품 책임에 대응하도록 함께 정리할 수 있다. CLI/프로세스 통합 검사는 필요하면 tests 바로 아래에 둔다. 다른 테스트 파일에서 가져오는 준비 함수, 자식 프로세스 코드, 오류 주입 위치와 SQL 파일 경로도 이동 대상이다. [Python 3.13 unittest의 discovery](https://docs.python.org/3.13/library/unittest.html#test-discovery)는 하위 검사 패키지의 import 가능 조건을 요구하므로 폴더 이동 후 발견한 검사 목록을 이전과 대조해야 한다.

## 호출 경계와 내부 함수 이름

파일 분리로 import가 늘어났다는 이유만으로 모든 보조 함수를 호출용 인터페이스로 바꾸지 않는다. 내부 구현 표시와 다른 기능이 의존할 진입점을 먼저 정한다. `_`는 Python의 관례이며 호출 차단 기능이 아니다.

| 근거 | 확인한 사실과 적용 범위 |
| --- | --- |
| [PEP 8: 공개와 내부 인터페이스](https://peps.python.org/pep-0008/#public-and-internal-interfaces) | 내부 이름의 접두어와 문서화된 공개 경계를 구분한다. import 가능 여부만으로 공개 계약을 판단하지 않음 |
| [CPython 3.13.9 unittest/case.py](https://github.com/python/cpython/blob/v3.13.9/Lib/unittest/case.py#L15-L16) | 같은 패키지의 util에서 `_count_diff_all_purpose`, `_count_diff_hashable`, `_common_shorten_repr`를 명시적으로 import한다. 여러 모듈이 공유하는 내부 함수의 실제 사례 |
| [Requests 2.32.5 sessions.py](https://github.com/psf/requests/blob/v2.32.5/src/requests/sessions.py#L12-L14)와 [_internal_utils.py](https://github.com/psf/requests/blob/v2.32.5/src/requests/_internal_utils.py) | `_basic_auth_str`는 함수에, `to_native_string`은 소유 모듈에 내부 표시가 있다. 모든 이름에 같은 표식을 기계적으로 붙이는 방식은 아님 |
| [SciPy 1.16.2의 API 범위](https://docs.scipy.org/doc/scipy-1.16.2/reference/index.html#api-definition) | 접두어뿐 아니라 문서에 공개 모듈 범위를 정한다. 접두어 부재를 외부 호환 보장의 유일한 증거로 삼지 않음 |

이를 현재 코드에 적용하는 선택은 다음과 같다. 아래 판단은 위 프로젝트의 구조를 그대로 복제하는 것이 아니다.

| 방식 | 장점과 비용 | 판단 |
| --- | --- | --- |
| 다른 파일에서 쓰면 `_` 제거 | 짧은 import가 되지만 내부 조합 함수를 일반 호출용으로 오해할 수 있음 | 호출 개수나 파일 위치만으로 판단하지 않음 |
| 호출 진입점은 유지하고 내부 보조 함수에 `_` | 현재 역할과 필요한 검사 순서가 드러나며 작은 이름/호출 수정으로 적용 가능 | 현재 DB 단위에 적용 |
| `_database.py`와 재노출 계층으로 분리 | 큰 라이브러리의 내부 모듈 전체를 감출 때 유용하지만 현재 작은 DB 기반에는 이동/재노출 관리가 늘어남 | 현재 추가하지 않음 |

`state.database.transaction`과 `state.initialization.initialize_database`는 다른 기능이 사용할 진입점이다. DB 경로/식별/환경/입력 확인과 저수준 트랜잭션 조합은 `_state_path`, `_check_identity`, `_check_runtime`, `_check_request`, `_open_transaction`으로 표시한다. 초기화 모듈은 같은 state 기능 안에서 이 보조 함수를 직접 import한다. 의존 방향은 그대로이며 내부 호출을 숨기려고 한 줄 위임 함수를 추가하지 않는다.

특히 `_open_transaction`에는 기존 DB 식별 확인이 포함되지 않는다. 일반 저장은 `transaction`을 사용하고, 최초 생성기만 입력과 새 파일 확보를 먼저 확인한 뒤 공통 연결을 사용한다. 이 구분이 필요한 이유는 안전한 호출 순서를 명확히 하기 위해서이며 `_` 자체가 오용을 실행 시 차단하지는 않는다. `__all__`이나 재노출 계층만으로 이 검사 경계를 대신하지 않는다.

현재 제품은 외부에서 import해 사용하는 Python SDK의 호환 API를 제공하지 않는다. 개발 내부의 진입점 구분을 SDK 배포/호환 보장으로 확대하지 않는다. 별도로 검토한 Windows 파일 보호의 호출 계약과 실제 OS 검사는 유지하며 무관한 이름을 접두어 규칙만으로 한꺼번에 바꾸지 않는다.

참고 코드의 [CPython PSF 고지](https://github.com/python/cpython/blob/v3.13.9/LICENSE), [Requests Apache-2.0 고지](https://github.com/psf/requests/blob/v2.32.5/LICENSE), [SciPy BSD-3-Clause 고지](https://github.com/scipy/scipy/blob/v1.16.2/LICENSE.txt)를 확인했다. 이번에는 명명/호출 사례를 비교했으며 외부 소스나 새 의존성을 제품에 편입하지 않았다.

현재 입력과 실제 Windows 확인은 [내부 함수 명명 검증](../../evidence/experiments/recovery/2026-12-01_08-42-53-internal-interfaces.md)에 보존한다.

## 프로젝트 발견과 설정의 의존 방향

프로젝트 분리 구현 때 초안의 `config.find_module` 배치를 조정했다. 설치 위치 확인은 Git 작업 사본의 경계 확인이 필요하고, discovery의 등록 목록 읽기는 config의 JSON 판독이 필요하다. 초안 그대로면 config와 discovery가 서로를 불러오므로 실제 위치를 찾는 `find_module`과 `_inside`를 discovery에 둔다. 발견 시점의 프로젝트 식별/설치 필드 대조도 기존 순서로 함께 유지한다.

```text
cli → projects.discovery / projects.loading
projects.loading → discovery / config / store / connection + state.database.inspect_database
projects.discovery → projects.config + Windows 경로 검사
projects.connection → projects.config + Windows 경로 검사
projects.store → projects.config + plans.models + Windows 경로/객체 식별
projects.recovery → discovery / loading / store / connection + state.database / state.setup + plans.review
```

config는 JSON을 읽고 운영 선택을 해석하며 Git 발견, WIKI 확인이나 DB 조회를 호출하지 않는다. store는 확인한 DB 연결에서 현재 값을 읽어 같은 형식 검사에 전달한다. 실제 WIKI 접근이 필요한 호출자가 connection을 조합한다. config에서 discovery를 함수 안에 늦게 import해 순환을 숨기거나 별도 공통 Git 모듈을 추가하는 대신 기존 발견 책임을 한곳에 모았다.

`git_root`는 discovery 내부의 `_git_root`, 실행 옵션 일부만 검사하는 함수는 config의 `_execution_settings`, 화면 선택은 CLI 내부의 `_choose_project`로 표시한다. 다른 기능이 사용할 `resolve_project`, `read_catalog`, `find_module`, `read_json`, `parse_settings`, `resolve_connection`, `read_settings`는 현재 이름을 유지한다. 접두어의 의미는 위 내부 함수 기준을 따른다.

기존 프로젝트/연결 테스트는 `tests/projects/`로 함께 옮겼다. JSON/설정, 발견/목록, 실제 WIKI, DB 조회를 나누고 기존 CLI/프로세스 검사는 진입점에서 유지한다. 오류 주입 경로와 SQL 상대 경로, 하위 기반의 금지 의존 검사도 새 위치에 맞췄다. 테스트 발견 목록을 대조해 기존304개가 유지됐고 실제 Windows 전체 검사가 통과했다. 독립 Python 프로세스에서도 config와 store가 발견/실제 WIKI/CLI/DB 수명 모듈을 불러오지 않는지 확인했다.

2026-12-03 최초 기록 재조회에서는 `changes._connection_change`를 `store.parse_connection_change`로 옮겼다. 단일 연결 계획의 해석을 적용과 조회가 함께 사용하므로 모듈 내부 전용 접두어를 제거했다. 함수 본문의 기존 검사는 유지한다. `loading._database_location`도 `find_state_database`로 공개해 부재, 실제 DB와 남은 복구 파일의 구별을 재사용한다. 정상 `load_connection`은 복구 모듈이나 외부 최초 공간을 역으로 불러오지 않는다.

새 `recovery.load_setup_review`는 이 기능과 기존 계획 조회/실제 WIKI 확인을 조합한다. 폴더 발견기에 프로젝트 업무를 넣거나 같은 해석 코드를 복사하지 않는다. 재조회는 생성/승인/반영과 분리하며 반환 뒤 쓰기 단계에서 현재성을 다시 확인한다. [검사와 한계](../../evidence/experiments/recovery/2026-12-03_21-00-03-setup-inspection.md)를 함께 읽는다.

[프로젝트 패키지 검증](../../evidence/experiments/runtime/2026-12-01_09-03-42-project-boundary.md)에 함수 본문의 대응과 실제 검사, 남은 사용자 실행 범위를 보존한다. 이 분리는 CLI가 운영 값을 DB에서 읽도록 전환하거나 전체 연결 명령을 구현한 결과가 아니다.

후속 시작 조회에서는 `projects/loading.py`가 기존 발견/설정/저장/WIKI 검사와 읽기 전용 DB 수명을 조합한다. JSON/DB의 이전 상태 판단을 CLI나 저수준 DB 코드에 넣지 않는다. `state/header.py`는 SQLite 파일 규격을 state 안에 모으고 `_check_header`를 같은 기능의 내부 검사로 표시한다. Windows 파일 보호의 읽기 공유 선택은 기존 파일 모듈이 소유한다. 별도 전역 상수 파일이나 한 줄 위임 계층은 추가하지 않았다. 이 후속 범위는 [시작 전 조회의 관측](../../evidence/experiments/recovery/2026-12-01_19-02-40-connection-entry.md)을 따른다.

후속 제외 검사는 `projects/exclusion.py`가 Git의 index/ignore 결과와 Windows 보호 수명을 조합한다. 발견과 제외 조회가 공유하는 저장소 환경 준비는 같은 기능 영역의 `projects/git.py`로 옮겼다. `_git_environment`와 `_check_exclusion`은 내부 함수이며 다른 기능의 공개 진입점으로 늘리지 않는다. `projects.planning`만 새 DB 준비의 실제 선행 조건으로 연결하고 `state`는 프로젝트 업무를 import하지 않는다. [관측과 검증](../../evidence/experiments/recovery/2026-12-02_06-10-45-state-prerequisites.md)에서 새 입력과 기존 발견 검사 보존을 확인한다.

실행 소유는 `platforms/windows/ownership.py`가 실제 폴더 식별에 따른 커널 객체 획득/반환과 오류를 맡는다. DB/계획을 import하지 않으며, `projects.planning`이 최초 준비에서 입력 재대조/생성/재조회를 조합한다. 비정상 종료 관측을 계획 취소나 생성 허가로 해석하는 책임을 OS 모듈에 넣지 않는다. [실제 검증](../../evidence/experiments/recovery/2026-12-02_11-33-47-state-ownership.md)에서 내부/외부 DB 위치가 같은 루트로 조정되는지 확인한다.

DB 사본의 실제 책임은 `state/backup.py`에 둔다. Windows 파일 확보와 DB 연결을 조합하며 프로젝트/계획의 실행 허가는 다루지 않는다. Backup API가 대상 트랜잭션을 직접 소유하므로 `database._connect`에서 연결 설정/종료를 공유하고, 기존 `_open_transaction`은 일반 DB 작업의 BEGIN/COMMIT/ROLLBACK을 유지한다. 상위 업무 import 없이 기존 연결 정책을 재사용하는지 [사본 검사](../../evidence/experiments/recovery/2026-12-03_22-21-31-database-backup.md)에서 확인했다.

기록 당시 폴더 대조를 연결하면서 `FILE_ID_INFO` 자료형과 조회를 `platforms/windows/files.py`의 `file_identity`로 모았다. `ownership`은 기존 잠금 이름에 이를 사용하고, `directory_identity`는 생성 시각까지 읽어 저장용 관측을 반환한다. 최초 연결 준비와 `projects/store.py`가 같은 관측을 저장/대조한다. Windows 모듈은 DB의 필드나 재사용 승인 규칙을 알지 않는다. [관측 검증](../../evidence/experiments/recovery/2026-12-02_19-08-14-project-binding.md)은 같은 파일 조회를 재사용하면서 잠금과 기록의 서로 다른 수명을 유지했는지 확인한다.

## src 배치와 배포의 구분

[PyPA의 src/flat 비교](https://packaging.python.org/en/latest/discussions/src-layout-vs-flat-layout/)는 저장소 루트에서 import되는 개발 사본과 설치된 패키지를 구별하는 장단점을 설명한다. `src/oneploom/`은 설치 누락을 찾는 데 도움이 되지만 개발 실행에도 설치 준비가 필요하다. 이 문서는 `projects`나 `plans` 같은 내부 기능 분류의 표준을 정하지 않는다.

현재는 저장소 루트에서 `py -m oneploom.cli`로 실행하며 제품 전체의 빌드/설치 검증은 아직 없다. 따라서 이번 책임 분리에서 `src/`를 동시에 적용해 실행 전제를 조용히 바꾸지 않는 것을 추천한다. 배포 명세에서 소스 실행과 설치된 패키지의 관계를 확정할 때 다시 판단한다. 이미 채택한 기기 명령 연결용 wheel을 제품 전체 패키징 완료로 확대하지 않는다.

SQL은 DB 분리 단위에서 `state/sql/`로 옮기고 기존 `Path(__file__).with_name(...)`을 [표준 importlib.resources](https://docs.python.org/3.13/library/importlib.resources.html)로 전환했다. 제품 내부에서 정한 패키지/파일명만 읽는다. 다른 작업 폴더에서 실행하거나 SQL을 못 읽는 경우도 [실제 Windows 검사](../../evidence/experiments/recovery/2026-12-01_08-16-18-state-boundary.md)에 포함했다. 실제 배포 파일에 SQL이 포함되는지는 별도 빌드/설치 검사로 확인하며 API의 존재만으로 배포 성공을 보장하지 않는다.

## 적용 단위와 검증 조건

전체 목표를 먼저 고정한 뒤 다음과 같이 검토 가능한 변경으로 나눈다. 서로 연결된 import와 테스트를 다음 커밋으로 미뤄 중간 상태를 깨뜨리지는 않는다.

1. 공통 오류와 Windows 구현 분리: 공통 오류와 Windows 경로/파일 구현을 먼저 모았다. 새 DB 파일의 Windows 확보는 아래 DB 책임 분리 단위에서 함께 이전했다.
2. 계획 책임과 고정 값: 자료형/검증/저장 경계를 나누고 StrEnum, 문자열 변환과 DB CHECK의 일치를 함께 검사한다. 파일 위치만 바꾼 뒤 값의 의미를 후속에서 따로 수선하지 않는다.
3. DB 기반과 최초 준비: SQL 로드, 파일 보호, 트랜잭션과 초기화 조합을 분리하고 같은 DB 및 중단 계약을 재검증한다.
4. 프로젝트 발견과 연결: 설정 검사, 실제 파일 접근, DB 조회와 CLI 선택을 옮기고 명령/입력/오류를 대조한다.

각 단위의 완료 조건은 변경된 호출/저장/소비가 실제 Windows에서 이어지는 것, 검사 발견 누락이나 순환 import가 없는 것, 기존 정상/오류/중단 의미가 보존되는 것이다. SQL과 JSON의 기존 값, 오류 코드, 저장 후 재조회, 승인/취소 이력, 실제 파일 보호를 확인한다. 제품 코드 이동과 해당 테스트/사용 안내는 같은 단위에서 닫는다.

기존 첫 Windows 분리의 291개 통과는 그 변경의 근거다. 아직 구현하지 않은 위 전체 구조의 성공 근거로 재사용하지 않는다. 연결 저장, JSON 이전/복구와 Codex 실행 등 원래 기능의 미완료 항목도 이 정리로 완료 처리하지 않는다.
