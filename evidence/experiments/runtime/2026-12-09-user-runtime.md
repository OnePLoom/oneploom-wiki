# 사용자 공통 런타임과 개인 WIKI 연결 검증

작업일: 2026-12-09. [이슈 11](https://github.com/OnePLoom/oneploom/issues/11)의 공통 명령 설치 경계 보완이다. Windows 11 / Python 3.13.9에서 실행했다. 공식 릴리스나 전체 하네스 이식 완료의 근거는 아니다.

## 변경 전과 후

| 항목 | 이전 구현 | 이번 구현 |
| --- | --- | --- |
| 실행 | 작은 명령 wheel이 프로젝트 cli.py/lib를 찾아 실행 | 사용자 wheel의 oneploom.cli:main이 직접 처리 |
| 프로젝트 식별 | 공유 project.json과 발견용 local.json | private state.db의 UUID·실제 루트·폴더 관측 |
| WIKI | 공유 설정에서 내부 경로를 읽거나 외부 연결 저장 | 내부/외부 모두 입력 경로를 확인해 개인 DB에 저장 |
| 위치표 | 경로 연결에도 map 본문/해시 요구 | 경로 연결은 디렉터리 식별, map 의미·자동 준비는 전체 WIKI 준비 |
| 배포 | 명령 wheel과 프로젝트 실행 ZIP | 전체 공통 wheel과 외부 설치 관리 ZIP |

위치표를 확인하지 않은 연결 성공을 조건부 하네스 준비 완료로 보고하지 않는다. 같은 WIKI 폴더의 일반 문서 편집은 연결을 무효화하지 않지만 승인 전 폴더 객체 자체가 교체되면 거부한다.

## 실행 결과

| 검사 | 결과 |
| --- | --- |
| Windows 전체 회귀 | 1,245개, 건너뜀 0, 528.644초, PASS |
| 프로젝트 연결 범위 재검사 | 293개, 105.232초, PASS |
| CLI·설치 진입 범위 재검사 | 92개, 98.573초, PASS. 이후 추가된 entry-point 형식 검사는 전체 회귀에 포함 |
| 실제 Hatch wheel/소스 배포본 | 제품 Python/SQL 78파일 원본 바이트 및 목록 일치. 표준 메타데이터와 LICENSE 포함 |
| 외부 관리 ZIP | 82파일의 이름·해시와 공통 코드 일치. 별도 프로젝트 실행 ZIP 없음 |
| 실제 설치 명령 | CMD와 PowerShell에서 실행. A 내부 docs, B 외부 WIKI의 첫 준비·적용·재사용 PASS |
| 새 clone | 문서는 유지되고 개인 DB 없음. 첫 로컬 준비 확인 없이 자동 생성하지 않음 |
| 배포 경계 | 개인 자료·개발 skill/hook 불포함. 소비 프로젝트의 공통 실행 코드/공유 설정 생성 없음, private state Git 제외 |
| 제거와 환경 보존 | 시험 명령 제거 후 등록 환경 잔여 0. 실제 사용자 PATH 전후 동일, 원문 보존 |
| 실제 패키지 흐름 소요 | 38.122초. 단일 시험 관측이며 성능 기준값/개선율이 아님 |

초기 회귀에서는 삭제한 공유 ID/내부 WIKI 계약을 기대한 검사와 상태 폴더 충돌 검사 누락을 발견했다. 상태 배치 검사를 공통 프로젝트 확인에 연결하고 현재 계약으로 검사를 수정한 뒤 같은 범위를 재실행했다. 기존 검사를 무관한 PASS로 대체하지 않았다.

Hatch 소스 배포본은 다시 wheel을 빌드할 때 필요한 루트 `.gitignore`를 자동 포함했다. 처음에는 이를 예상하지 않은 검사로 실패했으며 [공식 설명](https://github.com/pypa/hatch/discussions/368)을 확인한 뒤 공개된 원본 `.gitignore`까지 정확한 목록/바이트 대조 대상으로 지정했다. 개인 상태나 추가 숨김 파일을 포괄적으로 허용하지 않았다. 설치 wheel과 관리 ZIP에는 이 파일이 없다.

## 근거와 한계

표준 [console_scripts](https://packaging.python.org/en/latest/specifications/entry-points/#use-for-scripts)로 설치된 명령을 직접 실행했다. [Hatch 파일 선택](https://hatch.pypa.io/latest/config/build/#file-selection)을 제품 Python/SQL로 제한하고 실제 압축 파일을 열어 목록을 대조했다. 외부 구현 코드를 복사하거나 새 실행 의존성을 추가하지 않았다. 기존 MIT 고지와 패키지 LICENSE는 유지한다.

이번 실제 패키지 검증은 AI 요청 0회다. Codex 프로세스 인계의 기존 회귀는 통과했으나 새 배치에서 모델의 실제 WIKI 편집을 다시 실행한 결과로 주장하지 않는다. 이전 실제 두 설치의 편집/재개는 [명령 관리 검증](2026-12-08-command-management.md)의 당시 관측으로 남긴다. 전체 하네스·위치표 자동 준비·문서 복원·최종 지원 조합은 [출시 준비](../../../development/release-readiness.md)의 후속 v1 범위다.
