# Windows CI의 소유자와 파일 이동 관측 보완

## 문제와 재현 범위

WIKI 연결 PR의 첫 GitHub Windows 전체 검사는 1,194개 중 실패 8개와 오류 30개였다. 원인을 구분하는 두 검사를 추가한 전체 1,196개에서도 실패 10개와 오류 30개가 발생했다. 로컬 Windows에서 통과했던 기능을 다른 Windows 환경에서 다시 실행하며 발견한 차이다.

| 확인 지점 | 첫 실행 | 진단을 추가한 실행 |
| --- | --- | --- |
| 코드 기준 | `136c2b3` | `e0bb505` |
| 환경 | Windows Server 2025, Python 3.13.17, Git 2.56.1.windows.1 | 같은 CI 구성 |
| 전체 검사 | 1,194개, 실패 8개/오류 30개 | 1,196개, 실패 10개/오류 30개 |
| 검사 시간 | 542.315초 | 411.423초 |
| 근거 | [첫 CI](https://github.com/OnePLoom/oneploom/actions/runs/47626917714) | [진단 CI](https://github.com/OnePLoom/oneploom/actions/runs/47629015573) |

실패의 중심은 새 내부 파일의 소유자 비교와 백업 복구 사본의 이름 변경이었다. 이 실패를 로컬 성공이나 문서 CI 성공으로 대체하지 않았다. 검사 시간은 각 실행의 관측이며 성능 개선 비율을 계산할 비교 조건은 아니다.

## 원인과 수정

### 자식 파일의 소유자

새 내부 폴더는 현재 사용자, SYSTEM과 Administrators에 접근을 허용하는 정책으로 준비한다. 기존 자식 검사는 부모와 소유자가 무조건 같아야 했다. CI에서는 새 자식의 소유자가 Administrators이고 접근 허용 목록은 기대값과 같은 경우에도 중단됐다.

이름이 비슷한 계정을 추측하지 않고 Windows의 TokenUser, TokenOwner와 IsWellKnownSid를 사용한다. 새 객체의 기본 소유자가 기존 허용 범위 밖이면 생성 전에 멈춘다. 상속받은 자식은 기존 허용 주체 안의 소유자를 인정하고, DACL(실제 접근 허용 목록)은 그대로 엄격히 비교한다. 직접 준비한 루트의 소유자 검사는 유지한다. 다른 사용자나 Everyone에게 허용된 파일을 채택하거나 기존 권한을 수정하는 변경은 아니다.

근거는 [새 객체의 기본 소유자](https://learn.microsoft.com/en-us/windows/win32/secauthz/owner-of-a-new-object), [TOKEN_OWNER](https://learn.microsoft.com/en-us/windows/win32/api/winnt/ns-winnt-token_owner), [표준 SID 검사 API](https://learn.microsoft.com/en-us/windows/win32/api/securitybaseapi/nf-securitybaseapi-iswellknownsid)다. 정책 소유 위치는 [내부 상태 준비](../../../design/runtime/install.md)다.

### 삭제된 목적지 이름의 재사용

예를 들어 삭제된 `backup.dat`를 복구하려고 검증한 `copy.tmp`를 같은 이름으로 옮긴다. CI에서 파일 ID와 본문은 그대로인데 생성 시각만 달라졌다. Windows 파일시스템은 이름을 재사용할 때 이전 메타데이터를 잠시 보존하는 동작이 있다. 생성 시각까지 포함한 기존 식별값을 이동 전후에 같다고 요구하면 이 이동을 잘못 거부한다.

`FileObservation`에 볼륨/128비트 파일 ID의 지문인 `file_id`를 추가했다. 일반 조회와 이동 직전에는 기존 생성 시각 포함 관측도 모두 비교한다. 기록된 이동 직후에는 같은 파일 ID와 본문/크기를 확인한 뒤 실제 새 관측을 저장한다. 인계 목록과 수신 JSON, 복구 기록과 그 소비부도 같은 형식으로 맞췄다.

이동 직후 기록 전에 종료된 경우에는 `VERIFIED` 단계, 기존 후보 부재와 목적지의 파일 ID/본문을 함께 확인해 이어간다. `PLACED`를 저장한 뒤에는 다시 관측 전체를 비교하므로 이후의 생성 시각 변경은 허용하지 않는다. 내용만 같은 다른 파일이나 기존 목적지 파일은 덮거나 완료로 채택하지 않는다.

[Windows 파일 식별의 수명](https://learn.microsoft.com/en-us/windows/win32/api/fileapi/ns-fileapi-by_handle_file_information), [파일 이름 재사용의 메타데이터 보존](https://learn.microsoft.com/en-us/windows-hardware/drivers/ddi/fltkernel/nf-fltkernel-fltgettunneledname)을 참고했다. 정책과 처리 순서는 [복구 실행과 재개](../../../design/workflow/maintenance.md#준비된-복구의-실행과-재개), 형식은 [파일 관측과 인계](../../../design/workflow/storage.md)가 소유한다.

## 검증 상태

소유자 관련 로컬 79개와 CLI 17개가 통과했다. 최초 CLI 명령의 잘못된 모듈 경로는 수정한 뒤 같은 CLI 범위를 실행했다. 배치와 인계 관련 146개에서는 단계 거부 검사의 오류 유형 불일치 1개를 보완한 뒤 동일 범위를 모두 통과했다. 인계 참조의 파일 ID 불일치도 별도 입력으로 추가했다.

수정한 [코드 4c3eba5](https://github.com/OnePLoom/oneploom/commit/4c3eba55522ae2d2082f7eb6135f783ac8bff93c)의 로컬 Windows 전체 **1,205개가 308.584초에 통과**했다. 건너뜀은 없으며 검사 입력 137개가 실행 전후 같았다. 같은 커밋의 [GitHub Windows 전체 검사](https://github.com/OnePLoom/oneploom/actions/runs/47631778371)도 **1,205개가 504.576초에 통과**했다. 기존 두 실패는 수정한 제품 코드로 재검증했으며, 검사 생략이나 CI 조건 완화는 하지 않았다. [검증 요약](2026-12-06-windows-ci.json)에 실행 기준과 결과를 보존한다.

## 적용 범위와 한계

- 첫 배포 전의 현재 형식을 일관되게 변경하며 DB 형식 번호 1은 유지한다. 미배포 후보의 자동 변환은 추가하지 않는다.
- 파일 ID는 삭제 후 재사용될 수 있다. 기록된 배치 단계, 실행 소유, 등록된 위치와 내용 대조를 합쳐 판단하며 파일 ID만을 영구 소유 증명으로 취급하지 않는다.
- 일반 파일의 모든 보안 속성 복사와 [E-032](../../issues.md#e-032--배타적-파일-접근-중에도-새-하드-링크-추가-가능)는 별도 범위다. 일반 사용자 파일의 저장 경로로 이 내부 상태 처리를 확대하지 않는다.
- Codex의 승인/권한 정책이나 전역 설정을 변경하지 않는다. 이번 수정에는 새 AI 요청이 없었다.
