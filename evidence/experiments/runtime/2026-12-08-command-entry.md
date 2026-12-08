# 사용자 명령에서 프로젝트 실행본으로 인계

## 목적과 변경

작업일/관측일은 2026-12-08이다. [사용자 명령 설치와 관리 이슈](https://github.com/OnePLoom/oneploom/issues/11)의 첫 구현 단위로, 표준 Python 명령이 프로젝트별 실행 코드를 사용하는지 확인했다. 공식 설치기와 PATH 등록 전체의 완료 기록은 아니다.

이전에는 개발 저장소에서 `python -m oneploom.cli`를 실행했다. 이번에는 명령 연결용 wheel과 프로젝트 실행 ZIP을 만들고, wheel 설치로 생성한 `oneploom.exe`가 선택한 프로젝트의 `cli.py`를 별도 프로세스로 호출한다. A/B 프로젝트는 자기 lib와 연결 DB를 사용한다. 기기 명령은 DB/Codex 코드를 import하지 않는다. 상세 파일 계약은 [프로젝트 인계 — 「실행 파일과 설치 기준」](../../../design/runtime/project-entry.md)에 있다.

## 환경과 공개 검사

Windows 11, Python 3.13.9에서 실행했다. 패키지 관측의 별도 빌드 환경은 build 1.6.1/Hatchling 1.33.0, 설치 환경은 pip 25.2/distlib 0.4.0이었다. 개발 버전은 `1.0.0.dev0`이며 정식 릴리스가 아니다.

코드 저장소의 `tests/launcher/test_entry.py`, `test_package.py`는 합성 Git 프로젝트, 실제 제품 ZIP/DB와 자식 Python으로 독립 실행할 수 있다. 전체 검사 명령은 다음과 같다.

```powershell
py -3 -B -X utf8 -W error::DeprecationWarning tools/run_tests.py
```

| 검사 | 결과 | 의미 |
| --- | --- | --- |
| 명령/프로젝트 인계, 패키지, 기존 CLI/프로세스/Codex 실행 관련 | 63개 통과, 19.067초 | 새 검사 19개와 직접 연결된 기존 검사 |
| Windows 전체 | 1,254개 통과, 362.445초, 건너뜀 0 | 기존 1,235개에 새 19개 추가. 검사 도중 소스 변경 없음 |
| 실제 wheel 설치 후 복사 명령 | 아래 두 프로젝트 흐름 통과 | 개발 모듈 직접 호출과 별도로 설치된 exe를 사용 |

시간은 해당 단건 실행의 검사 시간이며 제품 응답 시간이나 성능 개선율이 아니다. 처음 관련 검사의 1건 실패는 `subprocess.Popen` 모의 객체가 프로젝트 대조의 Git 호출까지 가린 테스트 구성 오류였다. 실제 Git 호출을 유지하면서 프로젝트 자식 호출만 확인하도록 수정하고 원래 범위를 다시 통과했다. Linux Python 3.10에서의 초기 실행은 `StrEnum` 미지원으로 제품 검사를 시작하지 못했으며 Windows 결과에 합산하지 않는다.

## 실제 설치된 명령으로 확인한 흐름

1. 명시한 파일만 들어간 wheel을 빌드하고 별도의 최종 위치에 venv를 생성했다. 로컬 wheel을 `--no-index --no-deps`로 설치했다. 이 설치의 자식 환경에서 pip 설정/환경 입력을 제한했으며 사용자 전역 설정은 바꾸지 않았다.
2. 생성된 `Scripts/oneploom.exe`만 별도 `bin/oneploom.exe`로 복사했다. 두 파일의 바이트가 같음을 확인했다.
3. 원래 Scripts의 exe와 설치에 사용한 wheel을 다른 이름으로 보존해 원래 경로에서 사용할 수 없게 했다. 복사 명령은 남아 있는 venv의 Python으로 정상 실행됐다. venv 자체를 옮긴 시험은 아니다.
4. A 프로젝트의 한글/공백/특수문자가 있는 하위 폴더에서 명령을 호출했다. JSON 표준 입력으로 연결 계획을 준비하고 확인 증거를 전달해 적용한 뒤 실제 DB를 다시 읽어 WIKI 경로를 대조했다.
5. B 프로젝트에서도 같은 명령 파일로 같은 흐름을 실행해 B의 저장 결과를 확인했다. 각 프로젝트에서 PowerShell의 명시 경로 실행과 버전 출력도 확인했다.
6. 실제 사용자 PATH의 값과 레지스트리 자료형이 실행 전후 같음을 확인했다. 새 AI 요청은 0회다.

이 별도 wheel 관측의 전체 준비/설치/두 흐름은 16.594초였다. 공개 테스트의 시간과 합산하거나 일반 설치 시간으로 제시하지 않는다. 위 단위 검사 파일은 공개하지만 이 관측을 수행한 환경별 실행 스크립트/원시 로그를 재현 패키지로 제공하는 것은 아니다. [관측의 공개 범위](../../recording.md)를 따른다.

## 보존과 실패 처리

- 같은 입력의 명시 경로 실행과 사용자 명령 실행에서 preview 결과를 대조했다. 상대 `--input`은 호출한 작업 폴더를 유지하며, 표준 입력은 기기 단계에서 소비하지 않는다.
- 합성 자식으로 인자 순서/빈 문자열/따옴표/특수문자, cwd, stdin과 종료 코드 7을 확인했다. 실제 Codex TUI의 중단 검사는 아니다.
- A의 직접 진입 코드로 B를 지정하면 DB 처리 전에 거부했다. 준비 이후 진입 파일 변경도 실제 프로젝트 프로세스 생성 전에 거부했다.
- 설치 기준/진입 파일 누락과 변경, 기준 JSON의 중복 키/잘못된 자료형, lib 유실은 실행 실패와 안내로 끝냈다. 다른 설치본으로 대체하거나 원본을 덮지 않았다.
- lib의 처리 코드 수정은 그대로 사용했다. 설치 기준 파일만 없을 때의 명시 경로 실행도 유지했다. 이 동작을 신뢰할 수 없는 프로젝트 코드의 안전성 증명으로 보지 않는다.
- ZIP은 같은 입력에서 같은 바이트로 만들고 기존 출력은 덮지 않는다. 코드/SQL/고지와 비교 기준만 포함하며 wheel에도 DB/Codex 처리 코드가 들어가지 않음을 실제 압축 목록에서 확인했다.

## 표준과 라이선스

[PyPA entry points](https://packaging.python.org/en/latest/specifications/entry-points/)의 console script와 [Hatch의 명시적 파일 선택](https://hatch.pypa.io/latest/config/build/#explicit-selection)을 사용했다. [Python venv](https://docs.python.org/3.13/library/venv.html)의 이동 제한에 따라 환경을 최종 위치에서 생성하고 활성화 스크립트 없이 실행했다. [pip의 설치 코드](https://github.com/pypa/pip/blob/main/src/pip/_internal/operations/install/wheel.py)는 distlib 기반 명령 생성의 공개 근거다.

OnepLoom wheel과 ZIP에는 자체 MIT 고지를 포함한다. Hatch는 [MIT](https://github.com/pypa/hatch/blob/master/LICENSE.txt), 설치에 사용한 distlib 0.4.0은 [PSF 계열 허가문](https://github.com/pypa/distlib/blob/0.4.0/LICENSE.txt)을 확인했다. 빌드/설치 도구의 소스를 제품에 복사하지 않았으며, 생성 exe는 시험 환경에서 만들었다. Python/pip/생성 exe를 별도로 재배포할 때 필요한 고지는 최종 배포물 구성에 맞춰 다시 확인해야 한다.

## 남은 범위

이 첫 단위의 관측 시점에는 사용자별 공식 등록/재사용/복구/제거와 PATH, 새 clone의 사용자 지정 위치 첫 연결이 남아 있었다. 이후 [명령 관리 관측](2026-12-08-command-management.md)과 [첫 연결 관측](2026-12-08-first-connection.md)에 구현과 결과를 별도로 연결했다. 설치된 명령 전체 경로의 실제 Codex 사용/콘솔 중단과 다른 Python 조합은 여전히 별도 확인 대상이다. 첫 단위의 성공을 이슈11 전체 완료나 첫 제품 릴리스 준비 완료로 계산하지 않는다.
