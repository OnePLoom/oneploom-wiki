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

## 남은 범위

미리보기는 경로와 목록/크기 확인이다. 본문 근거와 Git 이력의 수집, 민감 내용 검토, 의미 단위 분할, 모델 선택과 분석 사용량 확인, 후보 품질/누락 검사, 승인 반영과 전체 완료는 후속 구현/검증이다. 원문을 아직 읽지 않은 파일은 분석 완료로 세지 않는다. 합성 서버 검사와 실제 모델 생성 품질은 서로 다른 근거다.
