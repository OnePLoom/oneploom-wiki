# 프로젝트 발견과 설정의 책임 분리 검증

관측일: 2026-12-01. [패키지 구성](../../../discussions/development/package-layout.md#프로젝트%20발견과%20설정의%20의존%20방향)에 따라 기존 명령의 동작을 유지하며 프로젝트 관련 책임을 나눴다.

## 변경 전후

기존 project.py에는 JSON과 자료형, Git/설치 발견과 번호 선택이 함께 있었다. connection.py는 실행 옵션의 형식과 실제 WIKI 접근을 함께 처리했다. 분리 후 discovery는 실제 Git/설치/목록 발견, config는 JSON과 운영 선택 형식, connection은 WIKI 접근, store는 받은 DB의 현용 연결 조회를 담당한다. 번호 선택은 CLI로 옮겼다.

초안의 config에 find_module을 두면 config와 discovery가 서로를 불러오므로, Git 경계를 확인하는 설치 발견은 discovery에 유지했다. 발견 시 식별/소유 경계 검사를 생략하거나 함수 안 import로 의존 문제를 숨기지 않았다.

함수/자료형19개는 이름3개를 대응시킨 구문 트리의 본문이 같다. 테스트의 import, 오류 주입 대상과 SQL 상대 경로 및 하위 기반의 금지 의존 검사를 함께 조정했다. 이전 경로에 재노출용 파일을 남기거나 새 라이브러리를 추가하지 않았다. SQL세파일은 바이트가 같다.

## 실제 Windows 검사

```powershell
py -3 -B -X utf8 -W error::DeprecationWarning tools/run_tests.py
```

Windows11/Python3.13.9/Git2.52.0.windows.1/PowerShell5.1.26100.10068에서 기존304개가 실패/오류/skip0으로 통과했다. 이동 전후 테스트 목록도304개로 같고 누락/추가0이다. 검사19.645초, 명령21.714초이며 성능 개선율이 아니다. 실제 Python과 PowerShell CLI 호출, 프로젝트별 WIKI 분리, Git 경계와 기존 파일 보존 검사는 원래 전체 범위에 포함된다.

별도 Windows Python 프로세스3개에서 config와 store의 독립 import 및 CLI import를 확인했다. config/store는 discovery, connection, CLI와 DB 수명 모듈을 불러오지 않았다. 검사 입력49개와 원래 SQL/저장 로직의 보존을 대조한다. [출력](2026-12-01_09-03-42-project-boundary.log)과 [판정/입력](2026-12-01_09-03-42-project-boundary.json)에 근거를 보존한다.

## 검증의 한계

현재 CLI는 이전 합의대로 JSON의 운영 값을 읽는다. DB 소비 전환, 실제 연결 변경/사용자 확인, JSON 이전과 중단 자동 재개, 설치 및 현재 Codex 실행은 미완료다. 기존 E-032의 파일 보안 보존 문제도 열린 상태다. 내부 패키지 분리를 전체 제품 사용 검증이나 배포 완료로 표시하지 않는다.
