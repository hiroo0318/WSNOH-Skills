# 스킬 라이브러리 (Skill Library)

> 마지막 업데이트: 2026-08-06
> 총 스킬 수: 15개
> 이 문서가 스킬 목록의 유일한 소스입니다. README.md는 이 문서를 링크만 하며 표를 중복 보유하지 않습니다.

---

## 📋 전체 목록

| # | 스킬명 | 한줄 설명 | 버전 | 카테고리 | 최종 수정 |
|---|--------|---------|------|---------|---------|
| 1 | meeting-writer | 회의 STT/메모 → 실무 회의록 + Planner Insight 자동 정리 | 2.2.0 | 문서 작성 | 2026-04-14 |
| 2 | email-writer | 메모/요점 → 발송 가능한 완성형 업무 이메일 변환 | 1.0.0 | 문서 작성 | - |
| 3 | service-planner | 아이디어/RFP → 서비스 전략·정책·IA·기능 정의 전 과정 | **2.1.0** | 서비스 기획 | **2026-08-06** |
| 4 | qa-sheet-writer | 기획서/기능 목록 → 실무 QA 테스트 시트 자동 생성 | **1.4.0** | 개발 협업 | **2026-08-06** |
| 5 | dev-architect | 기획 결과물 → 개발 설계·아키텍처·협업 문서 + 코딩 | **2.1** | 개발 협업 | **2026-04-19** |
| 6 | tech-reviewer | 기술 개념/설정 → 기획자 관점 실무 설명 및 검토 | 1.0.0 | 개발 협업 | - |
| 7 | ui-publisher | IA/기능 정의 → Front/Admin 화면 설계 및 퍼블리싱 | 1.1.0 | UI/UX | - |
| 8 | vibe-coding | 기획 의도 → 즉시 실행 가능한 코드 빠른 구현 | 1.0.0 | 개발 협업 | - |
| 9 | rfp-proposal | RFP 분석 → 배점 최대화 제안 전략·제안서 초안 | 1.2.0 | 제안/사업 | 2026-08-04 |
| 10 | legal-contract-assistant | 계약서/동의서/서비스 법무 설계 한국 법률 기준 지원 | 3.0 | 법무 | - |
| 11 | skill-factory | 스킬/프롬프트 설계·생성·라이브러리 관리 시스템 | 2.1.0 | 시스템 | 2026-08-04 |
| 12 | dev-requirements-writer | 기획 초안/메모/외부 규격서 → 개발팀 전달용 개발요건서 압축·구조화 | 1.1.0 | 개발 협업 | - |
| 13 | legal-designer | 개인정보 동의·제3자 제공·마케팅 동의 등 서비스 흐름 기반 법무 구조 설계 | 1.0.0 | 법무 | - |
| 14 | service-planning-hub | 서비스 단위 요청을 분석해 등록 스킬로 자동 라우팅·조율하는 통합 허브 | 1.1 | 오케스트레이션 | 2026-07-23 |
| 15 | skmns-meeting-minutes | 비정형 회의 메모/녹취 → 표준 회의록 정리 + SKMNS 컨플루언스 위키 자동 게시 | 1.0.0 | 문서 작성 (위키 연동) | 2026-07-23 |

---

## 🗂️ 카테고리별 목록

### 📝 문서 작성
| 스킬명 | 설명 | 주요 트리거 |
|--------|------|-----------|
| meeting-writer | 회의록 + Planner Insight 자동 정리 | 회의록 정리, 미팅 정리, STT 정리, 회의 요약 |
| email-writer | 업무 이메일 작성 (외부/내부) | 이메일 써줘, 메일 작성, 보고 메일, 협업 메일 |
| skmns-meeting-minutes | 회의록 정리 + SKMNS 컨플루언스 "2026년 회의록" 페이지에 자동 게시 (Confluence 커넥터 필요) | 회의록 작성해줘, 위키에 올려줘/게시해줘, 회의 내용 위키 정리 |

### 🗺️ 서비스 기획
| 스킬명 | 설명 | 주요 트리거 |
|--------|------|-----------|
| service-planner | 서비스 전략→정책→구조→UI/UX→운영 전 과정 (v2.1.0, 허브 미경유 단독 사용 가능) | 서비스 기획, 기획서 작성, 기능 정의, IA 설계, 아이디어:, 문서: |

### ⚙️ 개발 협업
| 스킬명 | 설명 | 주요 트리거 |
|--------|------|-----------|
| dev-architect | 기획 결과물 → 개발 설계·협업 문서 + 코딩 (v2.1) | 개발 설계, API 설계, DB 설계, ERD, 시스템 아키텍처, 구현해줘 |
| qa-sheet-writer | QA 테스트 시트 자동 생성 | QA 시트, TC 만들어줘, 테스트 케이스, QA 설계 |
| tech-reviewer | 기술 개념 설명 및 검토 | 기술 검토, 개발 설명해줘, Spring Boot, Docker, CI/CD |
| vibe-coding | 빠른 프로토타입 코드 구현 | 바이브코딩, 코드 짜줘, 프로토타입 만들자, 구현해줘 |
| dev-requirements-writer | 기획 내용 → 개발팀 전달용 개발요건서 압축·구조화 | 개발요건서, 개발팀에 전달, 요건 정리, 개발 범위 정리 |

### 🖥️ UI/UX
| 스킬명 | 설명 | 주요 트리거 |
|--------|------|-----------|
| ui-publisher | Front/Admin 화면 설계 및 퍼블리싱 | 화면 설계, 퍼블리싱, UI 만들어줘, 컴포넌트, Admin 화면 |

### 📑 제안/사업
| 스킬명 | 설명 | 주요 트리거 |
|--------|------|-----------|
| rfp-proposal | RFP 분석 + 배점 최대화 제안서 작성 | RFP 분석, 제안서 작성, 제안 전략, 입찰 준비 |

### ⚖️ 법무
| 스킬명 | 설명 | 주요 트리거 |
|--------|------|-----------|
| legal-contract-assistant | 계약서·동의서·법무 설계 (한국 법률 기준) | 계약서 작성, 개인정보 동의, NDA, SLA, 법무 검토 |
| legal-designer | 개인정보 동의·제3자 제공·마케팅 동의 등 동의 UX 구조 설계 (계약서는 제외) | 서비스 법무 설계, 수집이용동의, 동의 화면 설계, 위탁동의 |

### 🛠️ 시스템
| 스킬명 | 설명 | 주요 트리거 |
|--------|------|-----------|
| skill-factory | 스킬/프롬프트 설계·생성·라이브러리 관리 | 스킬 만들자, 프롬프트 만들어줘, 라이브러리 관리 |

### 🧭 오케스트레이션
| 스킬명 | 설명 | 주요 트리거 |
|--------|------|-----------|
| service-planning-hub | 서비스 단위 요청을 분석해 등록 스킬로 자동 라우팅·순차/병렬 조율 (Supervisor) | 서비스 기획 허브, 이 프로젝트 기준으로, 허브 스킬로 |

---

## 🔗 스킬 경계 및 관계

```
서비스 기획 흐름:
  service-planner → dev-architect → qa-sheet-writer
                 ↘ dev-requirements-writer (개발팀 전달 압축본)
                 ↘ ui-publisher

빠른 구현 흐름:
  service-planner → vibe-coding (개인 프로젝트 즉시 구현)
  dev-architect   → vibe-coding (BUILD 모드 연계)

문서 작업:
  meeting-writer → email-writer (회의 결과 → 후속 메일)
  meeting-writer / skmns-meeting-minutes 구분:
    단순 정리·요약만 필요 → meeting-writer
    SKMNS 위키(컨플루언스) 게시까지 필요 → skmns-meeting-minutes

사업 제안:
  rfp-proposal → service-planner (수주 후 기획 전환)

법무 흐름:
  legal-designer → legal-contract-assistant (동의 구조 설계 → 계약 조항 반영)

허브(오케스트레이션):
  service-planning-hub → 위 전체 스킬 (요청 분석 후 자동 라우팅/순차·병렬 조율/리뷰)
```

### 스킬 선택 가이드
| 상황 | 사용 스킬 |
|------|---------|
| 서비스 아이디어 → 기획서 | service-planner |
| 기획서 → 개발팀 설계 문서 | dev-architect (REVIEW FULL) |
| 특정 기능 → 개발팀 협의 | dev-architect (REVIEW FOCUS) |
| 개인 프로젝트 → 즉시 코딩 | dev-architect (BUILD) 또는 vibe-coding |
| 화면 설계 → 퍼블리싱 | ui-publisher |
| 기능 정의 → QA 시트 | qa-sheet-writer |
| 기술 용어/구조 이해 | tech-reviewer |
| RFP 입찰 → 제안서 | rfp-proposal |
| 계약·동의서 작성 | legal-contract-assistant |
| 회의 내용 → 회의록 | meeting-writer |
| 업무 이메일 작성 | email-writer |
| 기획 내용 → 개발팀 전달용 압축 문서 | dev-requirements-writer |
| 개인정보 동의·법무 구조 설계 | legal-designer |
| 서비스 단위 여러 스킬 자동 라우팅/조율 | service-planning-hub |
| 회의 내용 → 위키(컨플루언스) 자동 게시까지 | skmns-meeting-minutes |

---

## 📝 버전 히스토리 (주요 변경)

| 스킬명 | 버전 | 주요 변경 내용 |
|--------|------|-------------|
| qa-sheet-writer | **v1.4.0** | Notion "QA 테스트 설계 GPT" 비교 검토 후 반영 — TC 구성 수량 규칙 규모 조건부화(단일 화면 QA에 무리한 수량 강제 방지), `/Jira` 명령어 추가, API 추가 항목에 중복요청·재시도·멱등성 점검, 공통 항목에 뒤로가기·새로고침·다중탭 상태유지 점검, QA 설계 요약 조건부 필수(Full QA 필수/단일 기능 축약) 신설. REGRESSION 모드·테스트유형 명칭은 유지 |
| service-planner | **v2.1.0** | Notion "서비스 기획 GPT"(v5)와 비교 검토 후 반영 — IDEA/DOCUMENT 모드 추가, "사용자 초안 우선 원칙" 신설, ✅/🔲/❓ 정보 상태 표기를 스킬 자체 고정 규칙으로 내장(허브 미경유 단독 사용 대비), IMPROVE 모드 전용 12단계 구조 추가, Step2 정책 표에 예외·제한 컬럼, Step4에 적용범위·시작이벤트 필드 분리, `/예외` `/제안` `/확인` 명령어 추가 |
| qa-sheet-writer | **v1.3.0** | REGRESSION 모드 신설 — 기존 서비스 수정 건은 기존 QA 시트+변경분으로 영향 범위(회귀 대상 포함) 분석 후 사용자 확인을 거쳐 TC 생성. TC 표에 구분(신규/변경/회귀유지) 컬럼 추가, `/영향범위` `/회귀만` 명령어 추가 |
| skill-factory | **v2.1.0** | 저장소 재구조화 반영 — references/README 상대경로 수정, 카테고리 체계 통일, 업무용/개인용 저장 분기, LIBRARY 모드가 README.md 스킬 목록도 함께 갱신, CREATE/IMPROVE에 병렬 처리 판단 기준 추가 |
| rfp-proposal | **v1.2.0** | 병렬 작성 기준 추가 — 제안서 챕터가 5개 이상이면 Agent 툴로 챕터별 병렬 초안 작성 후 종합 |
| qa-sheet-writer | **v1.2.0** | 병렬 생성 기준 추가 — 화면·기능이 5개 이상이면 Agent 툴로 화면·기능별 병렬 TC 생성 후 종합 |
| dev-architect | **v2.1** | 입력 유형 자동 감지(TYPE-A/B/C), 프로젝트 유형 자동 판별, REVIEW FOCUS 운영/QA 섹션 추가, BUILD 모드 📐선택 이유 필수화, 톤 전환("참조용 초안" → "기획자 설계안 + 검토 요청") |
| dev-architect | v2.0 | REVIEW FULL/FOCUS 분리, 정책→개발 매핑 구조화, 화면 처리 흐름 통합 |
| dev-architect | v1.x | SHARE/CODE 2모드 운영 (구버전) |
| meeting-writer | v2.2.0 | Planner Insight 섹션, 3단계 결론 상태, 회의 유형별 처리 |
| legal-contract-assistant | v3.0 | B2B 계약 + B2C 동의서 통합, 서비스 법무 설계 추가 |
| ui-publisher | v1.1.0 | React/Vue/HTML 멀티 프레임워크 지원 |
| dev-requirements-writer | v1.1.0 | 개발요건서 정리 전담 스킬 신규 등록 |
| legal-designer | v1.0.0 | 서비스 흐름 기반 법무 설계 전담 스킬 신규 등록 (계약서는 legal-contract-assistant로 분리) |
| service-planning-hub | v1.1 | Harness(팀 아키텍처 패턴) 검토 반영, Producer-Reviewer(고위험 산출물 리뷰) 규칙 추가, Supervisor 역할 명시 |
| skmns-meeting-minutes | v1.0.0 | 기존에 개별 스킬로 사용하던 것을 라이브러리에 신규 등록. meeting-writer와 달리 Confluence 위키 자동 게시 기능 포함 |


## Codex 라이브러리 인덱스

# Codex Skills 라이브러리

> 기준 경로: `/Users/wsnoh/Documents/AI/Skills/Codex Skills/`
> Codex에서 실제로 호출할 설치본은 `~/.codex/skills/[skill-name]/`에 둔다.
> 이 목록은 파일 라이브러리의 길잡이다. Skill 목록과 회사/개인 구분의 원본 상태는 연결된 Notion 인덱스를 우선한다.

## 라이브러리 구성

| 분류 | 경로 | 내용 |
|---|---|---|
| 일반 업무 스킬 | `library/[skill-name]/` | 서비스 기획 허브와 12개 전문 스킬 |
| 회사 스킬 | `SKMNS skill/[skill-name]/` | SKMNS 위키·업무 컨텍스트 스킬 |
| 개인용 | `개인용/[skill-name]/` | 개인/팀 전용 리포팅 등 |
| 오픈 스킬 | `오픈 skill/[skill-name]/` | 공개 배포·외부 공유 대상 |

`오픈 skill/`은 현재 등록된 항목이 없으며, 실제 항목이 추가될 때 폴더를 만든다.

## 일반 업무 스킬 (`library/`)

| 스킬명 | 설명 |
|---|---|
| `service-planning-hub` | 서비스 단위 요청을 전문 스킬로 라우팅하고 복합 업무와 고위험 산출물을 조율 |
| `service-planner` | 아이디어와 문서를 정책·구조·기능·IA·운영 기획으로 전환 |
| `dev-requirements-writer` | 기획 초안과 메모를 개발팀 전달용 요건서로 정리 |
| `ui-publisher` | IA·정책을 UI/UX 설계와 Front/Admin 구현 결과로 전환 |
| `dev-architect` | 서비스 기획 결과를 API·DB·아키텍처·개발 협업 설계로 구체화 |
| `qa-sheet-writer` | 기능·화면 기준 QA 테스트 케이스와 서식화된 XLSX 생성 |
| `tech-reviewer` | 기술 개념·구조·설정·트러블슈팅을 기획자 관점으로 검토 |
| `meeting-writer` | 회의 녹취·메모를 실행 가능한 회의록과 Planner Insight로 정리 |
| `email-writer` | 업무 메모를 외부 발송용·내부 보고용 이메일로 작성 |
| `legal-designer` | 서비스 흐름에 맞춘 개인정보·동의 구조와 UX 설계 |
| `legal-contract-assistant` | 계약서·조항·서비스 법무 위험을 한국 법률 맥락에서 검토·초안화 |
| `rfp-proposal` | RFP 분석, 평가전략, 제안서 구조·초안 작성 |
| `skill-factory` | Codex/Claude/GPT 지침의 생성·개선·변환·관리 |

## 회사 스킬 (`SKMNS skill/`)

| 스킬명 | 설명 |
|---|---|
| `skmns-ai-native-journal` | AI Native 변화·실험 여정록 작성 및 위키 게시 |
| `skmns-ax-library` | AX 적용 사례를 표준화해 라이브러리에 게시 |
| `skmns-cardnews` | SKMNS AX서포터즈 카드뉴스 원고·이미지 제작, 검수 및 게시 준비 |
| `skmns-meeting-minutes` | SKMNS 표준 회의록 작성 및 위키 게시 |
| `skmns-wiki-diagram` | SKMNS Confluence용 PlantUML 생성·게시 |
| `skmns-work-context` | MST 업무 자료를 근거로 업무 질의·인수인계·진행 점검 |

## 개인용 스킬 (`개인용/`)

| 스킬명 | 설명 |
|---|---|
| `weekly-writer` | Notion 업무 로그·계획을 근거로 팀 주간보고 초안을 작성 |

## 대표 업무 흐름

- 서비스 기획 → 개발 설계/요건서 → QA: `service-planner` → `dev-architect` 또는 `dev-requirements-writer` → `qa-sheet-writer`
- 회의 정리 → 후속 메일: `meeting-writer` → `email-writer`
- 제안 수주 → 상세 기획: `rfp-proposal` → `service-planner`
- 개인정보 동의 구조 → 계약 조항 검토: `legal-designer` → `legal-contract-assistant`
- 회사 위키 게시·업무 컨텍스트 조회는 일반 스킬 대신 해당 `skmns-*` 스킬을 사용한다.

## 등록·변경 원칙

- Codex Skill은 `SKILL.md`와 실제 필요한 지원 파일을 각 스킬 폴더에 함께 둔다.
- 회사/개인 원본과 비교 상태를 Notion에서 관리 중이면, 사용자가 동기화를 요청한 경우에만 Notion 인덱스도 함께 갱신한다.
- 폴더 구조·기술적 유효성은 Codex 시스템 `skill-creator` 지침에 따라 확인한다.
