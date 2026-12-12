# 상세 WIKI 복원의 준비 조회

2026-12-11. [이슈19](https://github.com/OnePLoom/oneploom/issues/19)의 모델/인증 조회와 코드·WIKI 범위 미리보기 관측이다. 상세 복원 실행과 품질 검증은 포함하지 않는다.

## 확인한 동작

Windows, Python 3.13.14에서 다음 검사 **67개 통과, skip 0**을 확인했다.

```powershell
python -B -X utf8 -m unittest tests.wiki.test_sources tests.commands.test_reconstruct tests.test_cli tests.codex.test_models tests.codex.test_metadata -q
```

| 경계 | 확인 |
| --- | --- |
| 모델 조회 | 모든 페이지, 숨김 항목 제외, 추가 필드와 새 추론 이름 수용, 실패한 뒷 페이지/반복 cursor의 부분 목록 거부 |
| 선택/인증 | 사라진 모델·추론 강도의 재선택, 로그인 부재, 기존 공급자/프로필 유지, 계정 상세의 결과 제외 |
| 코드 범위 | 상대/절대 경로, 중첩 정리, 현재 하위 위치, 미추적 파일, 명시한 제외 설정 파일, Git 충돌/삭제 구분 |
| WIKI | 내부/외부, Git 없는 로컬 폴더, 손상 Git의 오류 유지, junction과 조회 도중 폴더 변경에 외부 탐색 없음 |
| 원문 보존 | 실제 명령 미리보기 후 연결 DB와 기존 파일 동일, AI 시작/후보 쓰기 없음 |

기존 Git 환경·프로젝트 발견·문서 조회 회귀 **30개**도 통과했다.

```powershell
python -B -X utf8 -m unittest tests.projects.test_git tests.projects.test_discovery tests.commands.test_documents -q
```

## 설치된 Codex와 연결

공식 npm 진입의 **Codex 0.176.0**에서 준비 명령의 모델 조회를 실행했다. 현재 계정에 반환된 모델은 8개였다. 호출은 `initialize`, `account/read`, `model/list`였고 분석 turn은 시작하지 않았다. 합성 프로젝트에서 실제 `reconstruct --preview --json`과 `reconstruct --models --json` 경로를 실행한 뒤 기존 파일과 DB가 보존됐음을 확인했다. 원시 계정/환경 출력은 이 문서에 포함하지 않는다.

목록 수는 이 실행 시점의 응답이다. [공식 모델 목록 계약](https://learn.chatgpt.com/docs/app-server#models)에 따라 모델명과 강도를 고정하지 않는다. [인증 상태 조회](https://learn.chatgpt.com/docs/app-server#1-check-auth-state)는 기존 인증 방식의 확인이며 실제 추론 성공이나 남은 한도 보장이 아니다.

## 채팅용 요약과 스킬 발견

2026-12-12 Windows Python 3.13.9에서 복원 명령, 범위, CLI와 모델 관련 검사 70개, 하네스 배치와 재개, 통합 및 패키지 검사 65개가 통과했다. 스킬 이름과 설명 형식도 확인했다.

실제 Hatch wheel을 빌드하고 배포용 ZIP, wheel과 소스의 스킬 원문이 같은지 대조했다. 격리한 Git 프로젝트의 한글과 공백이 섞인 하위 폴더에 코드 100개와 제외할 환경 파일 하나, 연결한 WIKI에 위치표 한 개를 준비했다. 같은 wheel에서 꺼낸 프로그램의 CLI 모듈을 호출해 UTF-8 표준 출력의 크기를 비교했다. 아래는 해당 모듈이 검색 경로에 있는 시험 환경에서 실행한 입력이다.

```powershell
python -B -X utf8 -m oneploom.cli reconstruct --preview --scope "소스 예시" --json
python -B -X utf8 -m oneploom.cli reconstruct --preview --scope "소스 예시" --json --summary
```

| 관측 | 상세 목록 | 요약 |
| --- | ---: | ---: |
| 코드 후보 / 제외 | 100 / 1 | 100 / 1 |
| WIKI 후보 | 1 | 1 |
| JSON 출력 크기 | 16,523바이트 | 645바이트 |

파일 목록과 절대 경로를 빼고도 대상 건수와 후보의 총 바이트가 일치했다. 기존 파일과 DB는 그대로였다. 경로와 이름에 따라 출력 크기는 달라진다. 이는 한 사례의 전달량이며 입력 파일 조사량, 실제 모델에 전달된 토큰이나 시간의 절감률은 측정하지 않았다.

제품이 배치할 자산을 시험 프로젝트에 두고 설치된 Codex CLI 0.177.3의 [공식 스킬 조회](https://learn.chatgpt.com/docs/app-server#skills)를 호출했다. 프로젝트의 `oneploom-reconstruct`가 예상 경로에 한 번, 활성 상태로 발견됐다. 이 조회와 위 미리보기에 추가 분석 요청은 없었다. 실제 대화에서 모델이 인자를 바르게 전달하는지, 사용량이 얼마나 드는지와 생성 후 재개 가능 여부는 별도로 검증해야 한다.

## 기능과 문서 선택

2026-12-12 Windows Python 3.13.9에서 복원 명령·위치표·자료 범위·모델 관련 검사 108개와 하네스 설치·재개·패키지 검사 65개를 확인했다. 처음 시도한 Linux Python 3.10은 패키지가 요구하는 버전보다 낮아 검사를 시작하지 못했다. 배포 빌드에는 Hatchling이 있는 별도 환경을 사용했다.

Hatch wheel과 관리 ZIP의 복원 스킬과 문서 선택 코드가 소스와 일치했다. 임시 실행 환경에 이 wheel을 설치하고 생성된 `oneploom.exe`로 합성 프로젝트 두 개를 확인했다. 하나는 외부 로컬 WIKI, 하나는 같은 Git 프로젝트 안의 WIKI를 사용했다.

1. `--choices --feature payment --feature refund`의 순서를 바꿨다. 두 경우 모두 금액 계약 한 문서에 공통 단위와 결제 승인, 환불 취소의 연결 세 개가 유지됐다.
2. 공백과 한글이 포함된 결제 폴더에서 한 파일을 직접 제외하고 환경 파일은 기본 제외했다. 결제 기능과 금액 문서, 착수량 1을 지정한 미리보기에서 코드 후보 1개, 제외 2개, WIKI 자료 2개였다. 상세와 요약의 후보 수와 크기가 같았고 선택한 문서에는 공통과 결제 연결 두 개가 남았다.
3. 미등록 기능은 확인이 필요한 상태로 반환했고 문서 후보가 비어 있었다. 조회 전후 프로젝트와 WIKI의 파일·DB 내용을 대조했다. Git 내부 파일은 비교에서 제외했다.

외부 WIKI 사례에서 Codex 0.177.3이 해당 복원 스킬 하나를 활성 상태로 발견했다. 추가 AI 요청은 없었다. 대화 속 자연어와 번호 해석, 본문에 적힌 금액 정책의 충돌 해결, 저장과 재개는 이 조회로 확인할 수 없다.

## 대화와 명령 실행의 차이

2026-12-12 Windows Codex CLI 0.177.3의 비대화형 실행으로 복원 스킬에 결제 경로, 제외 파일, 문서 하나와 이번 한도 1개를 한글 문장으로 지정했다. **실제 대화 1회는 첫 목록 조회에서 실패했다.** 명령에 경로, 제외, 기능이 포함됐지만 PowerShell에서 명령을 찾지 못했다고 응답했다. 내부 명령 종료 코드는 1, 대화 프로세스 종료 코드는 0이었다. 원문과 DB 포함 17개 파일이 일치했다. 문서 선택과 착수 한도의 전달은 확인하지 못했다.

이후 추가 대화 없이 [Codex 앱 서버의 명령 실행](https://learn.chatgpt.com/docs/app-server)으로 시험 폴더 생성 조건을 바꿨다. 일반 PowerShell에서는 모두 실행기를 찾았고, 샌드박스 안에서도 검색 경로에 해당 항목이 있었다.

| 설치본 폴더 | 프로젝트 폴더 | 샌드박스 관측 |
| --- | --- | --- |
| 보호된 임시 폴더 | 보호된 임시 폴더 또는 일반 폴더 | 두 경우 모두 실행 파일을 찾지 못함 |
| 일반 폴더 | 보호된 임시 폴더 | 실행기를 찾았으나 미리보기 실패 |
| 일반 폴더 | 일반 폴더 | 명령 이름과 전체 경로로 미리보기 성공 |

[CPython 3.13의 임시 폴더 생성](https://github.com/python/cpython/blob/3.13/Lib/tempfile.py)은 [Windows에서 접근이 제한되는 모드](https://docs.python.org/3.13/library/os.html#os.mkdir)를 지정한다. 별도의 접근 설정 변경 없이 보통 폴더에 합성 설치와 프로젝트를 준비해 같은 입력을 다시 확인했다. 목록 한 문서와 두 절의 연결, 요약의 코드 후보 1개·제외 2개, WIKI 2개, 선택 1개·착수 한도 1개가 터미널 결과와 같았다. 두 명령의 전체 JSON도 일치했다. 시험 폴더에 따른 차이를 모든 설치 환경이나 자연어 요청의 성공으로 일반화하지 않는다.

2026-12-12 상위 Git 표식과 분리한 일반 폴더에서 같은 결제 요청을 한 번 더 실행했다. 같은 Codex 버전에서 스킬을 명시한 자연어 요청 한 건으로 목록과 미리보기 명령이 차례로 종료 코드 0을 반환했다. 문서 선택과 한도 각 1개를 포함해 요약 JSON 전체가 터미널과 일치했고 원문·DB 포함 17개 파일을 보존했다. 이 시험은 문서명을 직접 지정한 비대화형 요청이다. 대화식 번호 선택이나 실제 문서 생성까지 검증한 것은 아니다.

## 현재 본문과 과거 파일의 점검

Windows Python 3.13.9와 3.14.0에서 관련 명령·문서·이력·모델 조회 등 같은 검사 122개씩 통과했다. 3.13.9에서 하네스 설치·재개·패키지 검사 65개도 통과했다. 동일한 내용 길이의 미커밋 수정, 접근할 수 없는 자료, 문서 연결 변경, 얕은 복제, 같은 이름 패턴의 다른 파일, 잘못된 Git 응답과 중단을 포함했다.

wheel과 관리 ZIP의 점검 코드와 스킬을 대조했다. wheel을 설치한 명령으로 결제 코드 한 개와 금액 계약을 선택했다. 최초 커밋에 합성 의심값을 넣고 다음 커밋에서 지웠다. 제외한 파일에도 합성값을 남겼다. 내부·외부 WIKI에서 각 행의 결과를 터미널과 앱 서버로 비교했다.

| 점검 | 관측 | 종료 코드 |
| --- | --- | ---: |
| 현재 파일 | 코드 1개와 문서 1개 확인, 의심값 발견 없음 | 0 |
| 관련 이력 최대 2건 | 두 커밋의 파일 버전 2개 중 과거 버전 1개 보류 | 3 |
| 관련 이력 최대 1건 | 마지막 변경 전후를 대조해 과거 버전 보류, 추가 이력 존재 표시 | 3 |

여섯 입력의 JSON이 양쪽에서 일치했고 합성값은 출력되지 않았다. 각 프로젝트에서 Git 내부 자료를 제외한 원문과 DB 포함 17개 파일이 같았다. AI 요청은 없었다. 이 검증은 모든 비밀값의 검출이나 과거 의도 복원을 증명하지 않는다.

## 복원 계획과 하위 모델 조회

2026-12-12 Windows에서 [복원 계획](../../../design/knowledge/wiki.md#모델과-작업량-확인)을 확인했다. Python 3.13.9에서 명령·자료·모델 관련 134개와 하네스·배포 관련 65개를 함께 실행해 199개가 통과했다. Python 3.14.0에서도 같은 앞 134개가 통과했다. 번호 입력과 취소 검사는 대화형 입력을 모의했다.

```powershell
python -B -X utf8 -m unittest -q tests.commands.test_reconstruction_plan tests.commands.test_reconstruct tests.wiki.test_selection tests.wiki.test_sources tests.wiki.test_mapping tests.commands.test_documents tests.test_cli tests.codex.test_models tests.codex.test_metadata tests.wiki.test_inspection
python -B -X utf8 -m unittest -q tests.harness.test_bundle tests.harness.test_installation tests.harness.test_recovery tests.harness.test_first_use tests.harness.test_integration tests.installation.test_package
```

설치한 wheel에서 결제 폴더와 제외 파일, 등록된 공통 문서 하나와 착수 한도 1개를 지정했다. 현재 목록에서 지원하는 모델과 강도를 대조했다. Windows Codex CLI 0.177.3의 [명령 실행](https://learn.chatgpt.com/docs/app-server)과 일반 터미널을 비교했다. 이 검사에서는 AI 분석을 시작하지 않았다.

| 실행 위치와 동작 | 외부 WIKI | 내부 WIKI |
| --- | --- | --- |
| 일반 터미널에서 모델·강도·계획 확인 | 코드 1개, 문서 1개, 49바이트 | 동일 |
| Codex 명령 실행 안에서 같은 계획 확인 | 모델 조회 실패, 종료 3 | 동일 |
| 조회 실패 안내 후 모델 없는 별도 파일 점검 | 터미널의 같은 점검 결과와 일치 | 동일 |
| 원래 터미널에서 같은 계획을 다시 확인 | 최초 계획과 일치 | 동일 |
| 원문과 DB 보존 | 17개 일치 | 17개 일치 |

별도 진단에서 양쪽 모두 Codex 버전을 읽었다. 일반 터미널의 앱 서버는 초기화에 성공했다. Codex 안에서 다시 시작한 앱 서버는 초기화 응답 전에 자체 SQLite 상태를 열지 못하고 종료했다. [SQLite 코드 14](https://www.sqlite.org/rescode.html#cantopen)는 파일 열기 실패를 나타낸다. 이 코드만으로 구체적인 파일이나 권한 원인을 확정할 수 없다. [Windows 샌드박스](https://learn.chatgpt.com/docs/windows/windows-sandbox)의 권한, 인증과 사용자 설정을 변경하지 않았다.

같은 두 조건에서 다시 확인했을 때 `required: model_catalog`와 다음 행동이 반환됐다. **제한된 환경 자체에서 모델 목록까지 조회하는 흐름은 실패 상태다.** 위 미리보기 성공은 별도 앱 서버로 모델을 다시 조회하지 않는 범위에 한정한다.

## Windows 실행 계정과 상태 DB

2026-12-12. Windows Codex CLI 0.177.3의 [명령 실행 API](https://learn.chatgpt.com/docs/app-server)에서 AI 요청 없이 확인했다. 위 실패는 [이슈19](https://github.com/OnePLoom/oneploom/issues/19)의 터미널과 대화 공통 절차에 영향을 주므로 같은 작업에서 다룬다.

### 실패한 단계

일반 실행과 하위 명령에 상속된 사용자 폴더는 같았지만 [Windows가 반환한 현재 계정의 프로필](https://learn.microsoft.com/en-us/windows/win32/api/shlobj_core/nf-shlobj_core-shgetknownfolderpath)은 달랐다. [Codex의 기본 홈 결정](https://github.com/openai/codex/blob/rust-v0.177.3/codex-rs/utils/home-dir/src/lib.rs#L1-L58)은 별도 홈이 없을 때 [실행 사용자 폴더](https://docs.rs/dirs/latest/dirs/fn.home_dir.html)를 따른다. [SQLite 초기화](https://github.com/openai/codex/blob/rust-v0.177.3/codex-rs/state/src/runtime.rs#L129-L154) 중 상태 DB 열기가 실패하면 모델 조회까지 가지 못한다. OnepLoom의 연결 DB는 이 프로세스가 여는 대상과 다르다.

### 같은 디렉터리에서 생성 조건만 바꾼 시험

합성 프로젝트 안의 빈 시험 폴더를 별도 Codex 프로세스의 SQLite 위치로 지정했다. 제품에는 이 설정을 넣지 않았다. 같은 설치본과 폴더에서 순서대로 명령을 실행하고, 폴더에 파일을 추가할 권리와 DB 생성 전후, 실패한 파일 경로 일치 여부를 대조했다.

| 명령 실행 조건 | 실행 전 상태 DB | 폴더에 파일 추가 | 초기화 결과 | 계정 조회 |
| --- | --- | --- | --- | --- |
| 시험 호스트의 기본 정책 | 없음 | Windows 오류 5 | SQLite 14 | 도달하지 않음 |
| 읽기 전용 | 없음 | Windows 오류 5 | SQLite 14 | 도달하지 않음 |
| 시험 작업 폴더 쓰기 허용 | 없음 | 가능 | DB 생성, 성공 | 로그인 필요 |
| 같은 위치를 다시 읽기 전용으로 실행 | 있음 | Windows 오류 5 | 성공 | 로그인 필요 |

첫 두 실행은 오류가 가리킨 파일이 시험 디렉터리의 `state_5.sqlite`와 일치했다. [Windows 오류 5](https://learn.microsoft.com/en-us/windows/win32/debug/system-error-codes--0-499-)가 발생한 폴더에서 새 DB를 만들지 못하는 조건을 재현했다. 기존 파일이 있을 때의 결과는 이 시험의 계정과 접근 조건에 한정된다. 최초 장애 당시 폴더의 DB 존재 여부까지 소급해 확정할 자료는 없다. 별도 위치에서 생성에 성공한 뒤에도 로그인은 이어지지 않았다.

### 수정 후 동일 입력

하위 계정에서는 새 앱 서버를 시작하기 전 `required: user_context`를 반환한다. 배포 후보를 설치하고 모델 목록, 모델 선택 전 계획, 선택 후 계획을 내부·외부 WIKI 각각에서 확인했다. 원래 사용자 환경에서 같은 인자로 이어간 결과 6건 모두 기준 JSON과 일치했다. 별도 `--inspect`는 하위 명령에서도 두 기준과 일치했고 원문과 DB는 각 17개가 보존됐다. 일반 환경 실행을 직접 대조했으며 실제 대화의 승인창과 사용자 응답은 이 시험에 포함하지 않았다.

위 두 검사 명령의 대상에 프로필·명시한 홈·무단 재시도 방지 검사 3개를 추가했다. Windows Python 3.13.9에서 202개, 3.14.0에서 하네스·배포 65개를 제외한 동일 범위 137개가 통과했다.

### 승인 요청과 실제 조회

모델 목록을 묻는 실제 대화 한 건에서 원래 계정으로 조회할 승인 요청까지 도달했다. 검증 클라이언트가 명령 표기와 PowerShell의 종료값을 예상과 다르게 해석해 거절했다. 이 요청으로 목록을 얻었다고 판정하지 않았다.

이후 같은 설치본과 프로젝트에서 모델 응답만 고정한 두 경로를 대조했다. 승인한 경우 터미널과 같은 9개 모델이 조회됐고 거절한 경우에는 원래 계정으로 명령을 실행하지 않았다. 각각 원본 17개가 유지됐다. 실제 승인 화면에서 사용자 응답 후 자연어 답변까지 이어지는지는 미확인이다.

## 선택한 절과 원문 구간

2026-12-12 Windows에서 wheel을 격리 설치하고 ZIP과 wheel의 관련 실행 파일 5개가 소스와 같은지 대조했다. 내부·외부 WIKI에 각각 같은 합성 문서를 준비했다. 각 명령 전후로 원문과 로컬 상태를 비교했다. 두 환경에서 각각 10회 조회했으며 AI 분석은 실행하지 않았다.

| 입력 | 두 환경에서 관측한 결과 |
| --- | --- |
| 공통 금액 단위, 결제 승인, 그 아래 환불 전용 취소와 영수증 | 결제만 선택한 `--inspect`와 모델을 선택한 `--plan`이 모두 1~3줄과 6~7줄을 반환했다. 요약에는 절 2개만 집계했다. |
| 환불까지 선택 | 1~7줄로 합쳤다. |
| 승인 제목 중복 | `--preview`, `--choices`는 위치를 반환했다. `--inspect`는 중복을 보고하고 이 문서의 부분 구간을 반환하지 않았다. |
| 제외할 취소 제목 변경, 제외할 절에 의심값 삽입 | 각각 `section_missing`, `sensitive_content`로 보류했다. 두 경우 모두 종료 코드는 3이었다. |

이전 모델 선택 검사 범위에 절 단위 검사와 원문·계획 연동 사례를 추가했다. Windows Python 3.14.0에서 150개, 설치 패키지 검사 8개를 더한 3.13.9에서 158개가 통과했다. 일반적인 ATX·Setext 제목, 코드 예제, 제목 중복과 누락, 점검 중 같은 길이의 제목 변경을 포함한다. [지원하는 표기와 한계](../../../design/knowledge/map.md#문서-안의-절-선택)를 따른다. 이 결과로 원문 전송이나 분석 품질을 판정하지 않는다.

## 남은 범위

자연어 대화의 전체 흐름, 제한된 하위 실행에서의 분석, 전송할 입력과 출력 검토, 의미 단위 분할, 분석 사용량 확인, 후보 품질과 누락 검사, 승인 반영과 전체 완료는 후속 구현·검증이다.
