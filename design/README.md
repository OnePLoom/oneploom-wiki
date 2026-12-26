# 상세 설계 안내

[요구사항](../REQUIREMENTS.md)에서 기대 동작을 확인한 뒤 아래 해당 절과 연결된 결정을 읽는다. [출시 준비 점검](../development/release-readiness.md)은 구현과 검증의 차이를, [개발 순서](../development/roadmap.md)는 남은 일의 선행 조건을 설명한다. 결정 번호와 출시 항목 번호는 우선순위가 아니다.

| 문서 | 위치 |
| --- | --- |
| [구조와 책임](architecture.md) | `design/architecture.md` |
| [검증 계약](workflow/verification.md) | `design/workflow/verification.md` |
| [선택형 보조 역할](integration/local-ai.md) | `design/integration/local-ai.md` |
| [모듈의 소유와 구성](module.md) | `design/module.md` |
| [WIKI 문서 구성과 읽기 경로](knowledge/documents.md) | `design/knowledge/documents.md` |
| [WIKI의 역할과 연결](knowledge/wiki.md) | `design/knowledge/wiki.md` |
| [WIKI 위치표 명세](knowledge/map.md) | `design/knowledge/map.md` |
| [작업 상태와 복구](workflow/recovery.md) | `design/workflow/recovery.md` |
| [검증과 복구 기록](workflow/records.md) | `design/workflow/records.md` |
| [SQLite 저장 규칙](workflow/storage.md) | `design/workflow/storage.md` |
| [복구 자료의 백업과 정리](workflow/maintenance.md) | `design/workflow/maintenance.md` |
| [현재 저장 구조와 이전 SQL의 경계](workflow/storage.md#DDL과%20저장%20코드의%20경계) | 제품 SQL은 코드 저장소, `design/workflow/schema.sql`은 고정된 예비 검사 입력 |
| [진입과 프로젝트 연결](runtime/entry.md) | `design/runtime/entry.md` |
| [설치와 기존 자료 보존](runtime/install.md) | `design/runtime/install.md` |
| [갱신과 복원](runtime/update.md) | `design/runtime/update.md` |
| [프로젝트 설치본 발견과 실행 인계](runtime/project-entry.md) | `design/runtime/project-entry.md` |
| [프로젝트 선택 명령과 사용자별 목록](runtime/project-selection.md) | `design/runtime/project-selection.md` |
| [설치와 명령 관리](runtime/management.md) | `design/runtime/management.md` |
| [MCP의 WIKI 읽기와 검색](integration/mcp.md) | `design/integration/mcp.md` |
| [앱과 WIKI의 작업 연계](sync.md) | `design/sync.md` |

## 주제별 읽기

| 확인하려는 상황 | 먼저 볼 설계 | 함께 대조할 근거 |
| --- | --- | --- |
| 새 계정에서 명령을 설치한 뒤 처음 실행한다 | [설치와 버전](runtime/management.md#설치-위치와-실행-중인-버전) → [첫 WIKI 선택](runtime/project-entry.md#첫-wiki의-경로와-폴더-생성) → [프로젝트 준비](runtime/install.md) | [팀 자산](../decisions/runtime/0019-project-install.md)과 [개인 명령](../decisions/runtime/0023-command-registration.md)의 구분 |
| 기존 지침이나 훅을 쓰는 프로젝트에 도입한다 | [기존 구성을 유지하는 기준](runtime/install.md#기존-지침과-훅을-함께-쓰는-기준) → [갱신과 해제](runtime/update.md#skill과-hook의-업데이트) | [보존 결정](../decisions/runtime/0011-preservation.md#기존-자동화와-역할이-겹칠-때)과 [동작 확인](../verification/acceptance.md#기존-하네스와의-공존) |
| 창마다 다른 프로젝트를 열거나 경로를 바꾼다 | [목록과 이동](runtime/project-selection.md) → [연결과 인계](runtime/entry.md) | [대상 선택](../decisions/runtime/0024-project-selection.md)과 [WIKI 원본](../decisions/knowledge/0016-storage.md) |
| 평소 대화에서 구현하거나 직접 작성한 코드를 검토한다 | [조건부 실행](architecture.md) → [원문과 변경 대조](knowledge/map.md) → [코드 정렬](workflow/verification.md#기존-포맷터로-변경한-코드-정렬) → [검증과 재시도](workflow/verification.md) | [문서 반영](../evidence/experiments/knowledge/2026-12-14-document-reviews.md), [팀 명령](../evidence/experiments/runtime/2026-12-16_23-01-53-format-changes.md), [IDE 정렬](../evidence/experiments/runtime/2026-12-23_05-33-44-ide-format.md), [정렬 지침과 실행 비용](../evidence/experiments/runtime/2026-12-23_08-39-41-format-cost.md), [검사 재개](../evidence/experiments/runtime/2026-12-14-verification-recovery.md) |
| 빠진 지식을 복원하거나 보류한 답을 전달한다 | [자료를 열기 전](knowledge/wiki.md#복원-전-본문-점검) → [판본 선택](knowledge/wiki.md#복원할-코드의-기준) → [현재 동작과 과거 결정](knowledge/wiki.md#선택한-변경과-결정-근거-보강) → [보류 후 재개](knowledge/wiki.md#보류한-질문에-답하고-재개) → [승인과 저장](knowledge/wiki.md#여러-문서의-승인-반영) | [현재 실행 방식](../decisions/knowledge/0018-reconstruction.md#현재-실행-방식), [기존 방식의 한계](../evidence/experiments/knowledge/2026-12-17_21-44-24-wiki-links.md), [저장한 문서만으로 다시 찾은 결과](../evidence/experiments/knowledge/2026-12-20_23-14-37-wiki-coverage.md#원래-팀-문서에서-다시-시작해도-답을-찾을-수-있는가) |
| 하던 일을 바꾸거나 대화와 저장이 도중에 끊겼다 | [작업 선택](workflow/recovery.md#작업을-선택하는-순서)과 [전환이 끊긴 시점](workflow/recovery.md#전환이-끊겼을-때)을 확인한다. [WIKI 복원](knowledge/wiki.md#중단된-보강-확인)은 대화와 실제 문서, 설치와 갱신은 [저장한 작업 기록](workflow/storage.md)을 확인한다 | [저장 결정](../decisions/workflow/0021-recovery-storage.md)과 [보존·정리](workflow/maintenance.md) |
| 업데이트 실패 뒤 기존 작업으로 돌아간다 | [갱신과 복원](runtime/update.md) → [사용자 변경 보존](../decisions/runtime/0011-preservation.md) | [수용 입력](../verification/acceptance.md)과 [갱신 및 전체 복원 관측](../evidence/experiments/runtime/2026-12-15_16-02-16-project-update.md) |
| 선택한 Git 작업을 맡긴다 | [기능 선택](module.md) → [코드와 WIKI 연결](sync.md) | [원격 연계 결정](../decisions/integration/0017-work-sync.md)과 [설치본의 게시와 마감 확인](../evidence/experiments/runtime/2026-12-23_11-28-06-git-flow.md) |

[로컬 AI](integration/local-ai.md)와 [MCP](integration/mcp.md)는 비교·검토 자료다. 첫 배포의 기본 사용을 위해 별도 서비스를 설치할 필요는 없다.
