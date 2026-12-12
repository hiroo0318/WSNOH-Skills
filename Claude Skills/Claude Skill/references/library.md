# 스킬 라이브러리 (Skill Library)

> 마지막 업데이트: 2026-12-12
> 총 스킬 수: 18개 (`library/` 폴더 기준)
> 버전·분류·관계도의 기준 문서입니다. README.md의 스킬 목록 표는 skill-factory가 이 문서와 함께 갱신합니다.
> SKMNS 팀 공통·개인용·오픈 스킬은 상위 `Claude Skills/` 폴더에서 별도 관리하며 여기에 포함하지 않습니다.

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
| 7 | ui-publisher | IA/기능 정의 → Front/Admin 화면 설계·퍼블리싱 + 화면 검토 | **1.2.0** | UI/UX | **2026-11-18** |
| 8 | vibe-coding | 기획 의도 → 즉시 실행 가능한 코드 빠른 구현 | 1.0.0 | 개발 협업 | - |
| 9 | rfp-proposal | RFP 분석 → 배점 최대화 제안 전략·제안서 초안 | 1.2.0 | 제안/사업 | 2026-08-04 |
| 10 | legal-contract-assistant | 계약서/동의서/서비스 법무 설계 한국 법률 기준 지원 | 3.0 | 법무 | - |
| 11 | skill-factory | 스킬/프롬프트 설계·생성·라이브러리 관리 시스템 | 2.1.0 | 시스템 | 2026-08-04 |
| 12 | dev-requirements-writer | 기획 초안/메모/외부 규격서 → 개발팀 전달용 개발요건서 압축·구조화 | 1.1.0 | 개발 협업 | - |
| 13 | legal-designer | 개인정보 동의·제3자 제공·마케팅 동의 등 서비스 흐름 기반 법무 구조 설계 | 1.0.0 | 법무 | - |
| 14 | service-planning-hub | 서비스 단위 요청을 분석해 등록 스킬로 자동 라우팅·조율하는 통합 허브 | 1.1 | 오케스트레이션 | 2026-07-23 |
| 15 | proposal-ppt-builder | 제안서 장표 초안 → 사내 표준 레이아웃 판단·배치 후 PPTX 생성 | - | 제안/사업 | 2026-09-19 |
| 16 | planning-harness-generator | 개인 프로젝트 폴더에 Claude Code·Codex 공용 기획 하네스 생성·보완 | **1.0.0** | 시스템 | **2026-12-12** |
| 17 | codex | Claude Code 로컬 세션에서 Codex CLI 호출 (리뷰·검사·질문·문서/이미지 제작) | - | 외부 모델 연동 | 2026-12-12 |
| 18 | gemini | Claude Code 로컬 세션에서 Gemini(agy) 호출 (웹 검색·질문·이미지 제작) | - | 외부 모델 연동 | 2026-12-06 |

---

## 🗂️ 카테고리별 목록

### 📝 문서 작성
| 스킬명 | 설명 | 주요 트리거 |
|--------|------|-----------|
| meeting-writer | 회의록 + Planner Insight 자동 정리 | 회의록 정리, 미팅 정리, STT 정리, 회의 요약 |
| email-writer | 업무 이메일 작성 (외부/내부) | 이메일 써줘, 메일 작성, 보고 메일, 협업 메일 |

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
| ui-publisher | Front/Admin 화면 설계·퍼블리싱 + 화면 검토 | 화면 설계, 퍼블리싱, UI 만들어줘, Admin 화면, 화면 검토, 디자인 검토 |

### 📑 제안/사업
| 스킬명 | 설명 | 주요 트리거 |
|--------|------|-----------|
| rfp-proposal | RFP 분석 + 배점 최대화 제안서 작성 | RFP 분석, 제안서 작성, 제안 전략, 입찰 준비 |
| proposal-ppt-builder | 확정된 장표 초안 → 사내 표준 레이아웃·사업별 프리셋 적용 PPTX 생성 (내용 기획 제외) | 제안서 PPT, 장표로 만들어줘, PPTX 생성, 레이아웃 잡아줘 |

### ⚖️ 법무
| 스킬명 | 설명 | 주요 트리거 |
|--------|------|-----------|
| legal-contract-assistant | 계약서·동의서·법무 설계 (한국 법률 기준) | 계약서 작성, 개인정보 동의, NDA, SLA, 법무 검토 |
| legal-designer | 개인정보 동의·제3자 제공·마케팅 동의 등 동의 UX 구조 설계 (계약서는 제외) | 서비스 법무 설계, 수집이용동의, 동의 화면 설계, 위탁동의 |

### 🛠️ 시스템
| 스킬명 | 설명 | 주요 트리거 |
|--------|------|-----------|
| skill-factory | 스킬/프롬프트 설계·생성·라이브러리 관리 | 스킬 만들자, 프롬프트 만들어줘, 라이브러리 관리 |
| planning-harness-generator | 개인 프로젝트용 공용 하네스(AGENTS.md·CLAUDE.md·PROJECT_CONTEXT·DECISIONS·WORKLOG) 생성·보완. 회사 업무는 Living Plan 사용 | 기획 하네스 만들어줘, 기본 하네스 보완해줘, 하네스 세팅해줘 |

### 🔌 외부 모델 연동 (Claude Code 로컬 전용)
| 스킬명 | 설명 | 주요 트리거 |
|--------|------|-----------|
| codex | Codex CLI에 문서·코드 리뷰, 코드 검사, 질문, 문서·이미지 제작 위임 | 코덱스한테 물어봐, Codex 리뷰 돌려줘, 코드 검사 돌려줘 |
| gemini | Gemini(agy)에 웹 검색, 질문, 이미지 제작 위임 | 제미나이로 검색해줘, 제미나이한테 물어봐, 구글 검색으로 확인해줘 |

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
  meeting-writer / skmns-meeting-minutes(별도 관리: SKMNS skill/) 구분:
    단순 정리·요약만 필요 → meeting-writer
    SKMNS 위키(컨플루언스) 게시까지 필요 → skmns-meeting-minutes

사업 제안:
  rfp-proposal → proposal-ppt-builder (장표 초안 확정 후 PPTX화)
  rfp-proposal → service-planner (수주 후 기획 전환)

법무 흐름:
  legal-designer → legal-contract-assistant (동의 구조 설계 → 계약 조항 반영)

허브(오케스트레이션):
  service-planning-hub → 위 기획·개발·문서·법무·제안 스킬 (요청 분석 후 자동 라우팅/순차·병렬 조율/리뷰)
  허브 미경유(직접 호출): planning-harness-generator, codex, gemini, proposal-ppt-builder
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
| 회의 내용 → 위키(컨플루언스) 자동 게시까지 | skmns-meeting-minutes (별도 관리) |
| 제안서 장표 초안 → PPTX | proposal-ppt-builder |
| 개인 프로젝트 하네스 세팅 (Codex·Claude Code 교대 작업) | planning-harness-generator |
| 다른 모델에게 리뷰·검색·이미지 위임 | codex / gemini |

---

## 📝 버전 히스토리 (주요 변경)

| 스킬명 | 버전 | 주요 변경 내용 |
|--------|------|-------------|
| planning-harness-generator | **v1.0.0** | Codex 하네스 최신본 기반 Claude용 신규 등록 — 공용 AGENTS.md + CLAUDE.md(@AGENTS.md) + PROJECT_CONTEXT(요건 R-xx)·DECISIONS(D-xxx)·WORKLOG(인계, 30개 초과 시 보관). Claude 환경 섹션(폴더 접근 조건, `.claude/` 하네스 금지, CLAUDE.md 위치별 import 경로) 추가 |
| codex · gemini | - | 외부 모델 연동 스킬 신규 등록 (Claude Code 로컬 전용, .skill 패키지 보관) |
| ui-publisher | **v1.2.0** | 화면 검토(기획 정합성·시각 완성도) 기능 추가, `references/visual-review.md` 분리. .zip 패키지로 보관 |
| proposal-ppt-builder | - | 라이브러리 등록 (.skill 패키지 보관, 사업별 presets 포함) |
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
