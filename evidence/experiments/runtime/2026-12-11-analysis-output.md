# 최초 규칙 분석의 임시 출력 수명

2026-12-11, 프로젝트 최초 설치 PR의 분석 결과 수신을 검증했다. 구현은 [코드 PR14](https://github.com/OnePLoom/oneploom/pull/14)의 `oneploom/harness/analysis.py`와 관련 테스트에 있다.

## 문제와 변경

이전 구현은 분석마다 임시 디렉터리에 스키마와 최종 응답을 썼다. 정상 반환과 예외 때는 정리됐지만, 프로세스를 강제 종료하면 Python의 종료 처리가 실행되지 않아 파일이 남을 수 있었다. 정상 흐름의 통과만으로 이 경우까지 검증한 것으로 보지 않았다.

| 대상 | 이전 | 변경 후 |
| --- | --- | --- |
| 응답 형식 | Python 함수가 JSON 스키마를 만들고 매 분석마다 파일로 저장 | 같은 형식의 고정 JSON을 배포 자산에서 읽음 |
| 최종 응답 | `--output-last-message`로 임시 폴더의 `result.json`에 기록 | 공식 최종 stdout을 `TemporaryFile`로 받아 읽음 |
| 정리 | Python이 임시 디렉터리 정리 코드를 실행해야 함 | Windows가 모든 출력 핸들이 닫힐 때 임시 파일을 제거 |
| 후보와 원문 보호 | 구조 검사, 원문 대조와 별도 승인 적용 | 유지. 검증한 후보는 기존 로컬 계획에 저장 |

새 폴더 정리 서비스나 상태 폴더 전체 탐색을 추가하지 않았다. 원문 복원본과 사용자 파일은 임시 응답의 삭제 대상이 아니다.

## 재현과 관측

관련 명령은 코드 저장소 루트에서 실행한다.

```powershell
py -3 -B -X utf8 -m unittest tests.harness.test_integration tests.harness.test_analysis_output tests.installation.test_package
```

Windows Python 3.13.9에서 관련 37개 검사, 30.823초, 실패 0을 관측했다. 별도 모델 요청은 실행하지 않았다.

| 검사 | 실제 확인 |
| --- | --- |
| 최종 stdout 수신 | 실제 자식 Python 프로세스의 한글 JSON을 `run_console`로 수신하고 후보 검사 완료. 실행 전후 상태 폴더 목록 동일 |
| 강제 종료 | 분석 중 부분 응답을 쓴 부모 프로세스를 `os._exit(37)`로 종료. 종료 코드 37과 다음 실행 없이 임시파일 제거 확인 |
| 무관한 자료 보존 | 같은 폴더에 둔 사용자 파일의 내용과 이름 보존. 후보 준비가 AGENTS를 쓰지 않음 |
| 후보 거부와 원문 변경 | 기존 거부/변경 대조 검사 유지. 입력 원문을 오류 메시지로 노출하지 않음 |
| 배포 | 실제 sdist와 wheel, 관리 ZIP 생성. 세 배포 형태의 스키마 원문 일치, wheel 108항목과 ZIP 107항목 확인 |
| 설치 후 조회 | 별도 위치에 wheel 설치 후 해당 설치본의 스키마와 검사 항목 일치, CLI 도움말 실행 확인. 검사 임시 산출물 정리 완료 |

첫 전체 검사에서는 1,392개 중 관리 명령 검사 6개가 준비 단계에서 실패했다. 실제 빌드와 별도로 시험용 wheel을 만드는 `tests/installation/fixtures.py`가 새 스키마를 누락했고, 배포 파일 목록 대조가 이를 거부했다. 해당 시험 자료에도 같은 공개 스키마만 포함하도록 수정했으며, 파일 목록 검사를 약하게 하거나 실패한 관리 명령을 검사 대상에서 빼지 않았다. 수정 후 `py -3 -B -X utf8 -W error::DeprecationWarning tools/run_tests.py`로 같은 전체 범위를 다시 실행해 **1,392개 통과, 756.263초, 실패/건너뜀 0**을 확인했다. 실행 전후 제품·테스트·배포 도구 입력의 변경은 없었다.

이 관측은 테스트 프로세스의 수신과 종료를 검증하며 새 실제 Codex 모델 응답의 관측으로 대신하지 않는다. 이전 실제 모델의 규칙 비교/적용 결과는 [규칙 통합 관측](2026-12-09-rule-integration.md)에 보존한다.

## 근거와 한계

[Codex 공식 일괄 실행](https://learn.chatgpt.com/docs/non-interactive-mode)은 진행을 stderr, 최종 응답을 stdout으로 제공한다. `--output-schema`는 최종 응답의 형식을 지정한다. 이 공개 인터페이스를 사용하며 모델/인증/신뢰 설정을 새로 관리하지 않는다.

[Python 3.13 tempfile](https://docs.python.org/3.13/library/tempfile.html)의 Windows 임시 파일은 기본 삭제 설정을 사용한다. [Windows CreateFileW](https://learn.microsoft.com/en-us/windows/win32/api/fileapi/nf-fileapi-createfilew)의 `FILE_FLAG_DELETE_ON_CLOSE`는 복제된 핸들을 포함해 모든 핸들이 닫힐 때 제거한다. 자식 프로세스가 계속 실행 중이면 닫힐 때까지 파일이 남을 수 있다. 실행 중 디스크 임시파일이 전혀 없다는 뜻은 아니다.

강제 종료 검사는 Python의 정상 종료 처리를 건너뛴 프로세스 종료다. 전원 차단, 파일시스템 손상과 모든 보안 제품의 간섭까지 검증하지 않았다. 명령 관리의 이전 환경과 최초 인계 원본의 정리 등 [V1-05의 다른 조건](../../../development/release-readiness.md)은 별도 미완료 범위다.
