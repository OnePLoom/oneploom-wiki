# 개발 공간과 첫 커밋

## 코드와 WIKI

두 폴더는 같은 개발 프로젝트에 속하지만 독립 Git 저장소다. 코드 저장소에는 배포할 구현, 개발 규칙과 실행 안내를 둔다. WIKI에는 OnepLoom의 전체 개발 지식과 판단 근거를 둔다.

OnePLoom Organization 아래에서 다음 두 저장소를 관리한다.

| 저장소 | 역할 |
| --- | --- |
| [oneploom](https://github.com/OnePLoom/oneploom) | 제품 소스, 설치 자산, 테스트와 개발 안내 |
| [oneploom-wiki](https://github.com/OnePLoom/oneploom-wiki) | 요구사항, 상세 설계, 기술 토의, ADR과 검증 기록 |

```text
workspace/
├── oneploom/    코드 저장소
└── wiki/        개발 WIKI 저장소
```

위 경로는 배치 예시다. 사용자별 실제 위치를 공유 설정으로 고정하지 않는다. 두 로컬 저장소는 main으로 준비했고 2026-11-24 각각 대응하는 GitHub 저장소를 origin으로 등록했다. origin 등록은 로컬의 대상 주소 설정이며 원격 인증이나 push 성공을 뜻하지 않는다.

코드 저장소에는 제품 개발에 필요한 테스트, 빌드 설정과 개발 규칙도 함께 관리한다. 배포 파일은 실행 코드, 설치 자산과 필요한 안내를 패키징한 결과이며, 사용자의 프로젝트에는 설치 계획에 정한 구성만 생성하거나 통합한다. 개발 저장소 전체를 사용자 프로젝트에 복사하는 방식으로 구현하지 않는다. 개발용 AGENTS와 설치할 지침/템플릿도 책임을 구분한다. 제품의 상세 소유 기준은 [모듈의 소유 — 「원본과 적용본」](../design/module.md)을 따른다.

## 실행 코드의 책임 분리

제품 패키지 `oneploom/` 안에서 기능의 변경 이유와 호출 방향에 맞춰 하위 패키지를 둔다. 현재 위치와 파일별 책임은 코드 저장소 [CONTRIBUTING의 코드 구성](https://github.com/OnePLoom/oneploom/blob/main/CONTRIBUTING.md#코드-구성)이 소유한다. main 반영 전에는 작업 브랜치의 로컬 CONTRIBUTING에서 확인한다. 프로젝트 발견, 계획과 저장, 운영체제 구현을 구분하는 기준은 [확장을 위한 경계](../design/architecture.md#확장을%20위한%20경계)를 따른다.

첫 정리는 공통 오류와 Windows 구현의 분리다. 이전에는 공통 `Problem`과 Windows 경로 함수가 프로젝트 발견 파일에 있어서, 파일 보호와 DB 코드도 해당 모듈을 불러왔다. 공통 오류를 독립 모듈로 옮기고 Windows 경로/파일/API 정의를 `platforms/windows/`로 모아 이 의존을 제거했다. 파일 보호, 트랜잭션, 오류의 의미는 유지한다.

| 검토한 방식 | 장점과 비용 | 적용 판단 |
| --- | --- | --- |
| 기존 평면 배치에서 공통 오류만 분리 | 이동은 적지만 Windows 경로와 파일 구현이 여러 곳에 남음 | 공통 오류 분리는 적용하되 이것만으로 정리를 마치지 않음 |
| 실제 책임별 패키지와 호출부를 함께 정리 | 수정 위치와 의존 방향이 드러남. import와 테스트 호출을 함께 옮겨야 함 | 현재 선택. Windows 경계부터 기존 동작을 검증 가능한 단위로 분리 |
| 전체 제품 계층과 다중 OS 연결을 미리 구축 | 예상 확장 구조를 먼저 표현할 수 있지만 미사용 인터페이스와 이전 범위가 커짐 | 현재 범위에 불필요. 구현된 책임부터 구분 |

이동 단위에는 일반 import뿐 아니라 별도 프로세스에서 실행하는 코드와 오류 주입 대상도 포함한다. 테스트를 발견하지 못하거나 오류 주입이 실제 사용 위치에 도달하지 않으면 이동 완료가 아니다. [Python 패키지](https://docs.python.org/3.13/tutorial/modules.html#packages)와 [mock의 적용 위치](https://docs.python.org/3.13/library/unittest.mock.html#where-to-patch)는 해당 연결을 확인하는 기준이다. 외부 코드를 복제하거나 새 라이브러리를 추가하지 않았다.

다음 단위에서는 `plans/models.py`, `validation.py`, `store.py`로 계획의 자료형/고정 값, 입력 검사와 DB 저장을 분리했다. 표준 `StrEnum`으로 지정된 값만 정규화하며 SQL/JSON에는 기존 문자열을 저장한다. 기존 291개 검사에 경계 검사 10개를 추가한 Windows 전체 301개가 통과했다. [계획 분리의 관측](../evidence/experiments/recovery/2026-12-01_07-38-09-plan-boundary.md)에 실패 수정과 남은 범위를 남겼다. 공통 DB 기반은 다음 단위에서 아래와 같이 분리했으며 프로젝트 구성도 아래와 같이 분리했다. 기존 DB 값과 제약, SQL 리소스 탐색, 명령 진입점과 사용 흐름을 함께 검증하며, 하위 폴더가 생겼다는 사실만으로 전체 구조 분리를 완료 처리하지 않는다.

후속 [패키지 전체 배치 검토](../discussions/development/package-layout.md)는 공개 Python 구현 7개의 실제 분류와 호출을 비교하고, 프로젝트/계획/상태의 이동표 및 검증 순서를 제안한다. [ADR 0026](../decisions/architecture/0026-package-layout.md)에 따라 기능별 패키지와 공통 DB/OS 경계를 채택했다. 현재 `state/database.py`는 DB 연결 수명, `state/initialization.py`는 SQL과 첫 작업의 생성 조합, `state/sql/`은 제품 SQL을 소유한다. 새 DB 파일의 Windows 보호는 `platforms/windows/files.py`로 옮겼다. [Windows 전체 304개 검사](../evidence/experiments/recovery/2026-12-01_08-16-18-state-boundary.md)에서 기존 오류/중단과 단일 저장 묶음을 확인했다. 프로젝트 발견/설정/WIKI 확인/DB 조회는 `projects`의 discovery/config/connection/store로 분리했다. 화면 선택은 CLI에 두고, 설치 위치 발견은 Git 경계와 함께 discovery가 담당한다. [같은 Windows304개 재검증](../evidence/experiments/runtime/2026-12-01_09-03-42-project-boundary.md)과 독립 import 대조에서 기존 계약을 확인했다. 전체 연결 명령과 배포 패키지 검증은 이어서 진행한다.

## 최초 커밋과 기본 모듈

두 저장소에 각각 준비 내용을 커밋한다. 코드 쪽은 README, AGENTS, CONTRIBUTING과 Git 설정이 대상이며 아직 없는 제품 코드를 만들어 넣지 않는다. WIKI 쪽은 요구, 상세 설계, 토의/ADR, 검증 기록과 안내를 대상으로 한다. 커밋 전에 실제 공개 범위와 문서 연결을 확인한다.

이 첫 커밋은 개발 기록의 시작이다. 기존 합의의 ‘검증된 기본 모듈을 기준으로 기능 개선’은 이후 최소 동작이 구현/검증된 시점의 기준 커밋을 뜻하며 저장소의 첫 커밋일 필요가 없다. 설계 이력부터 기록하는 것과 기능 완료를 구분한다.

## 브랜치와 원격

코드와 WIKI는 main + 작업 브랜치를 기본으로 사용하고, 하위 PR의 독립 검토가 필요할 때만 임시 통합 브랜치를 둔다. main PR의 기본 병합 방식은 Rebase and merge다. 이름, 커밋/PR 형식과 예외의 원본은 [코드 CONTRIBUTING](https://github.com/OnePLoom/oneploom/blob/main/CONTRIBUTING.md)의 「브랜치와 변경 단위」부터 「PR 작성과 코드/WIKI 연결」까지다. 원격 게시 전에는 코드 폴더의 로컬 파일에서 확인한다.

두 저장소의 작업은 실제 PR로 연결하고 병합 뒤 필요한 최종 SHA를 확인한다. 변경 없는 저장소에 빈 커밋을 강제하지 않는다. 대안과 채택 이유는 [ADR 0012 — 「독립 모듈의 브랜치 운영」](../decisions/development/0012-branches.md)에 보존한다.

GitHub 원격의 소유자와 저장소 이름은 위 주소로 정했다. 인증, 접근 권한, 공개 조건과 push는 로컬 주소 등록/커밋과 별도로 확인한다. 같은 Organization에 있다는 이유로 두 저장소의 인증 권한이나 CI 실행을 자동 통합하지 않는다. 초기 커밋은 릴리스 태그가 아니며 기능별 검증과 배포 조건을 충족한 버전에만 릴리스한다. [ADR 0012](../decisions/development/0012-branches.md).
