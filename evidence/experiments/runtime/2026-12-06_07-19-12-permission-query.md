# Windows 독립 Codex 실행과 권한 조회의 한계

2026-12-06. 공식 Windows x64 Codex 0.174.0의 실행 파일을 별도 시험 위치에서 호출했다. npm의 내부 바이너리를 독립 설치라고 간주하지 않았다. [구조화 결과](2026-12-06_07-19-12-permission-query.json)에 배포 자료의 식별, 실제 결과와 조회 형식의 근거를 남긴다.

## 범위와 결과

공식 release의 압축 파일 SHA-256을 발표 값과 대조하고, 일반 실행 파일 한 개만 별도 폴더에 풀었다. 파일명은 공식 직접 실행 방식의 `codex.exe`로 사용했다. 시스템 설치, PATH 변경이나 자격증명 복사는 하지 않았다. 독립 파일은 Node/npm 진입을 사용하지 않는다. 공식 설치 스크립트의 자동 설치와 갱신까지 시험한 결과는 아니다.

| 입력 | 결과 | 해석 |
| --- | --- | --- |
| 제품의 명시 경로 발견 | native 선택 | 설치 출처는 별도 release/hash 확인으로 대조 |
| 실제 버전/도움말/resume 도움말 | 모두 종료 0, 각각 0.505/0.022/0.022초 | 실제 실행 가능한 공개 진입 |
| 같은 프로젝트의 합성 대화 ID | 확인, 0.842초 | 본문 요청 없이 위치 확인 |
| 다른 프로젝트의 합성 대화 ID | 거부, 0.598초 | 잘못된 프로젝트의 재개 차단 |
| 선택한 설정 프로필 유지 조회 | 거부, 0.033초 | 프로필을 제거해 성공으로 만들지 않음 |
| 제품 start → Windows 콘솔 → Ctrl+C | 인증 화면, 종료 0, 7.131초 | 인증 이후 대화/문서 접근은 미확인 |

인증을 공급하지 않았고 모델 요청은 0회다. 합성 설정과 대화 기록의 메타데이터 조회 전후 해시를 대조했다. 메타데이터 조회에서는 원본이 같았으나, 별도 콘솔 시험에서는 Codex가 합성 설정에 `tui.screen_reader_detection_done = true`를 추가했다. 이 호스트 동작을 OnepLoom의 설정 변경이나 실제 사용자 전역 설정의 변경으로 기록하지 않는다.

## 저장 권한 재사용의 확인 경계

현재 설치본의 실제 App Server 응답과 생성한 JSON 스키마를 함께 대조했다.

- `config/read`는 디스크 설정과 출처를 제공하지만 기본 권한 값이 null일 수 있다. 최종 TUI의 모든 권한을 계산한 결과로 사용할 수 없다.
- `permissionProfile/list`는 ID, 설명과 선택 가능 여부를 제공한다. 프로필의 최종 파일/네트워크 범위와 선택 이유는 그 응답에 없다.
- `configRequirements/read`의 이번 생성 스키마에는 관리 제한의 일부 필드가 있지만 현재 문서에 설명된 전체 관리 네트워크 정의가 없다. 형식에 없는 정보를 없다고 추정하지 않는다.
- `windowsSandbox/readiness`는 준비 여부다. 특정 WIKI의 쓰기 허가 증명이 아니다.
- `doctor --json`은 구성/인증/실행 환경의 건강 상태를 진단한다. 빈 인증 환경의 인증 오류는 관측했지만 완전한 권한 판정 인터페이스로 확인하지 못했다.
- `--profile`을 유지한 App Server 조회는 이번 설치에서 지원되지 않았다. 새 시작과 ID 없는 재개 화면에 같은 프로필을 전달하는 경로는 별개다.

이는 확인한 0.174.0의 공개 인터페이스의 관측이다. 모든 미래 버전에서 불가능하다고 단정하지 않는다. `null`을 허용으로 바꾸거나 대화를 몰래 생성해 조회 부족을 보완하지 않았다. 이 시험 당시 제품은 과거 선택의 자동 적용을 보류하고 이번 명시 입력 또는 기본 상속을 인계했다.

## 대안과 결정 상태

[권한 재사용 책임의 비교](../../../discussions/runtime/permission-reuse.md)에 기존 조건 유지, 명시적인 프로젝트 실행 선택의 재사용, Codex 설정 직접 관리의 차이를 정리했다. 시험 뒤 12/06에 현재 Codex 설정과 이번 입력을 상속하는 방향을 채택했다. 저장 옵션 재사용과 전체 권한 사전 비교 후보를 종료하며 위 조회 결과 자체를 바꾸지는 않는다. 실제 WIKI 읽기/수정과 재개는 사용자 환경 검증이 필요하다.

## 출처와 권리

- [Codex 0.174.0 release](https://github.com/openai/codex/releases/tag/rust-v0.174.0): 시험 바이너리와 발표 해시.
- [같은 버전 Apache-2.0 라이선스](https://github.com/openai/codex/blob/rust-v0.174.0/LICENSE): 공식 바이너리의 이용 조건. 시험 자료를 제품에 동봉하지 않았다.
- [Codex App Server](https://learn.chatgpt.com/docs/app-server): config/read와 관리 조건 조회의 공식 계약.
- [설정 우선순위](https://learn.chatgpt.com/docs/config-file/config-basic): 명시 CLI 옵션은 프로젝트/사용자 기본값보다 우선한다.
- [권한 프로필](https://learn.chatgpt.com/docs/permissions): 기존 sandbox 선택과 새 프로필, 관리 제한의 상호작용.
- [공식 TypeScript 실행 코드](https://github.com/openai/codex/blob/main/sdk/typescript/src/exec.ts): sandbox와 추가 경로를 CLI 인자로 전달하는 사례. 별도 입력 계약이며 OnepLoom의 저장/변경 탐지까지 검증한 근거는 아니다.
- [공개 진단 기능 요청](https://github.com/openai/codex/issues/60396): 유사 조회 공백을 보고한 사례. 제품 지원 여부의 증명은 위 실제 응답/스키마를 기준으로 한다.
