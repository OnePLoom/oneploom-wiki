# 최초 보존 기록의 프로젝트별 발견

2026-12-02 프로젝트 위치별 하위 영역을 채택했다. 설치 후 DB는 프로젝트 `.harness/state/state.db`에 유지한다. 이번 선택은 최초 제외 준비 전에 보존한 기록을 다음 실행에서 찾는 범위이며, 전체 설치/DB 인계의 검증 완료가 아니다.

## 요구와 가장 작은 예시

A 프로젝트의 첫 제외 준비가 중단되면 진행 DB와 필요한 사본을 보존해야 한다. 사용자가 작업 번호를 외워야 하거나 모든 프로젝트의 DB 본문을 매번 읽게 하는 흐름은 피한다. A에서 다시 실행하면 A 위치에 대응하는 기록부터 조사하되, 같은 경로나 프로젝트 이름만으로 기록을 이어 쓰지 않는다. 다른 프로젝트 B의 기록이 손상됐다는 이유로 B와 무관한 정상 운영까지 막지 않아야 한다.

실제 LocalAppData 아래 `OnepLoom/setup/<프로젝트 위치 구분값>/<작업 식별자>/`에 초기 상태를 둔다. 구분값은 열린 실제 프로젝트 경로를 Windows의 `normcase`로 정규화한 뒤 UTF-8 SHA-256으로 계산한다. 이는 분류용 값이며 암호화나 소유 증명이 아니다. 프로그램이 계산하며 사용자가 입력하지 않는다.

## 대안 비교

| 안 | 이점 | 비용과 선택 |
| --- | --- | --- |
| 작업 폴더만 나열 | 기존 `setup/<작업>/` 배치 그대로 유지 | 번호를 모르면 여러 기록의 대상을 확인해야 함. 손상된 기록의 대상이 불명확하면 건너뛰기와 전체 보류 사이의 추가 판단이 필요 |
| 프로젝트 위치별 하위 영역 | 같은 위치부터 조사하고 불완전한 자료도 그 위치의 잔여물로 보존. 별도 진행 DB/색인 없음 | 배치 명세 변경과 이동 시 이전 기록의 선택/대조 필요. 현재 채택 |
| 별도 JSON 색인 | 프로젝트와 작업을 바로 연결하고 이동 이력을 관리하기 쉬움 | DB와 색인의 갱신, 중단과 유실을 함께 처리해야 함. 현재 목적만으로 추가 상태 원본을 늘리지 않음 |

검색 범위를 줄인 효과의 시간/토큰 수치는 측정하지 않았다. 일반 코드의 경로 계산/열거에 AI 호출을 추가하지 않지만 실제 전체 비용 절감 실적으로 주장하지 않는다.

## 발견과 재사용은 다른 판단

| 관측 | 처리 |
| --- | --- |
| 정상 프로젝트 운영 DB | 기존 DB 사용. 외부 초기 기록 전체를 일반 시작의 필수 조회로 추가하지 않음 |
| 같은 위치의 작업 폴더 | 후보로 반환. DB 내용, 현재 작업 사본, 작업/시도와 인계 대응을 별도 대조 |
| 여러 후보 | 모두 보존하고 관계 확인. 최근 시각/정렬 첫 항목을 자동 선택하지 않음 |
| 빈 작업 폴더 또는 빈/손상/미지원 DB | 준비 완료나 새 설치로 바꾸지 않음. 폴더는 탐색 결과에 남기고 실제 DB 문제는 내용 조회 단계에서 구분 |
| 접근 거부, 링크 또는 열거 중 변경 | 오류와 부재를 구분. 일부 결과로 전체 탐색 완료를 보고하지 않음 |
| 프로젝트 이동/교체, 어느 쪽에도 자료 없음 | 이전 기록 선택과 대상 대조 필요. 발견 실패가 자동 신규 생성 허가를 뜻하지 않음 |
| 초기/프로젝트 양쪽 DB | 같은 논리 ID뿐 아니라 수신/원본 확인/활성화와 실제 자료 대조. 둘 다 진행 원본으로 쓰지 않음 |

위치 분류는 현재 열린 경로에 따른다. 같은 경로를 다른 프로젝트로 교체하면 분류값이 같을 수 있고, 같은 볼륨에서 이름을 바꾸면 값이 달라진다. 파일 ID도 영구 소유의 유일한 증거가 아니다. 기존 평면 보존 자료의 자동 이동이나 전체 드라이브 검색은 제공하지 않는다. 현재 제품에는 평면 외부 생성기가 배포된 적이 없으며, 발견한 외부 자료를 이름만으로 변환하지 않는다.

## 구현 경계

`state/setup.py`가 위치 규칙, 후보 발견과 새 작업 폴더 확보를 소유한다. `platforms/windows/paths.py`는 실제 사용자 폴더 조회를 프로젝트 목록과 공유한다. `files.py`는 보호한 부모를 기준으로 새 디렉터리를 확보하고 `ownership.py`는 같은 실제 작업 폴더의 짧은 생성 구간을 조정한다. 폴더 확보 안에서 기존 `prepare_initial_connection`과 DB 생성기를 사용할 수 있다.

조회 결과는 해당 호출의 관측이며 반환 뒤 변하지 않는 목록이 아니다. 생성은 실행 소유를 얻은 안쪽에서 다시 발견한 뒤 수행한다. 소비 단계도 재사용 직전에 실제 자료를 다시 확인해야 한다.

이번 단위는 폴더 후보를 반환할 뿐 DB 재사용을 승인하지 않는다. 기록에 물리 대상/인계 근거를 연결하고 소비자가 검증하는 일, 최초 제외 반영, 전체 인계와 실제 CLI 연결은 후속이다. 폴더 생성 전제도 호출자가 확인하며, 읽기 조회에서 자동 생성하지 않는다. 새 기록이 생겨도 오류/중단 뒤 자동 삭제하지 않는다.

## 공식 근거와 한계

- [Microsoft Known Folders](https://learn.microsoft.com/en-us/windows/win32/shell/knownfolderid)와 [SHGetKnownFolderPath](https://learn.microsoft.com/en-us/windows/win32/api/shlobj_core/nf-shlobj_core-shgetknownfolderpath): 현재 사용자의 실제 폴더 조회. 특정 계정/C 드라이브를 기본 경로로 고정하지 않음.
- [Windows 파일 생성](https://learn.microsoft.com/en-us/windows/win32/api/winternl/nf-winternl-ntcreatefile)과 [파일 접근권](https://learn.microsoft.com/en-us/windows/win32/fileio/file-access-rights-constants): 기존 이름을 열지 않는 생성, 디렉터리 옵션과 속성 조회 권한의 근거. SDK 정의는 필요한 값만 공통 상수에서 사용.
- [Python normcase](https://docs.python.org/3.13/library/os.path.html#os.path.normcase): Windows 경로의 대소문자/구분자 정규화. 현재 파일의 소유나 모든 파일시스템의 동일성 판정을 대신하지 않음.
- [FILE_ID_INFO](https://learn.microsoft.com/en-us/windows/win32/api/winbase/ns-winbase-file_id_info)와 [파일 ID의 수명](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/ntifs/ns-ntifs-file_id_extd_dir_information): 실제 객체 관측의 근거와 재사용 가능성. ID 하나로 영구 승인하지 않음.
- [WinGet CheckpointManager](https://github.com/microsoft/winget-cli/blob/f311fc21e6dd90a7d5eea6c8ad73a9823d834f1c/src/AppInstallerCLICore/CheckpointManager.cpp)와 [ResumeCommand](https://github.com/microsoft/winget-cli/blob/f311fc21e6dd90a7d5eea6c8ad73a9823d834f1c/src/AppInstallerCLICore/Commands/ResumeCommand.cpp): 사용자 데이터의 재개 식별자별 DB 경로와 실제 기록 확인을 나눈 공개 사례. 해당 기능은 참조 시점 experimental이며 프로젝트별 자동 발견의 검증 사례는 아니다. [MIT](https://github.com/microsoft/winget-cli/blob/f311fc21e6dd90a7d5eea6c8ad73a9823d834f1c/LICENSE) 고지를 확인했고 소스는 제품에 복제하지 않았다.

이 배치 자체를 업계 공통 표준으로 주장하지 않는다. 실제 Windows의 제한된 경로/식별 관측과 제품 검사는 구별하며 지원 환경의 이동, 권한, 동시 실행과 중단 후 소비를 계속 검증해야 한다.

제품 단위의 실행 결과와 첫 실패의 수정은 [Windows 생성/발견 검증](../../evidence/experiments/recovery/2026-12-02_14-40-11-setup-records.md)에 둔다.
