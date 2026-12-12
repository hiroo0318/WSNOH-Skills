# Skills

Claude와 Codex에서 사용하는 서비스 기획, 개발 협업, 문서 작성, 개인 업무 스킬을 모아 둔 라이브러리입니다. 20년차 모바일 서비스 기획자(노완순)이 관리합니다.

## 폴더 구성

| 분류 | Claude | Codex |
| --- | --- | --- |
| 기획·개발·업무 스킬 | [Claude Skill/library](Claude%20Skills/Claude%20Skill/library/) | [library](Codex%20Skills/library/) |
| 개인 업무 | [개인용](Claude%20Skills/개인용/) | [개인용](Codex%20Skills/개인용/) |
| 회사 업무 | [SKMNS skill](Claude%20Skills/SKMNS%20skill/) | [SKMNS skill](Codex%20Skills/SKMNS%20skill/) |
| 외부 공개 스킬 | [오픈 skill](Claude%20Skills/오픈%20skill/) | [오픈 skill](Codex%20Skills/오픈%20skill/) |

Claude 공통 템플릿과 변환 기준은 [references](Claude%20Skills/Claude%20Skill/references/)에 있습니다. Claude 스킬의 상세 목록은 [Claude 스킬 목록](#claude-스킬-목록)를 참고하세요.

## 주요 스킬

- [서비스 기획 허브](Codex%20Skills/library/service-planning-hub/SKILL.md)는 요청에 따라 서비스 기획, 화면 설계, 개발요건, QA 등 전문 스킬을 연결합니다.
- [기획 하네스 생성](Codex%20Skills/library/planning-harness-generator/SKILL.md)은 개인 프로젝트에서 Codex와 Claude Code가 작업을 이어갈 수 있도록 공통 지침, 프로젝트 현황, 결정 기록, 작업 인계 파일을 준비합니다.
- [Claude CLI](Codex%20Skills/개인용/claude-cli/SKILL.md)와 [Gemini CLI](Codex%20Skills/개인용/gemini-cli/SKILL.md)는 Codex에서 외부 모델을 호출하는 스킬입니다. Claude Code에서 Codex를 호출하는 패키지는 [Claude 쪽 codex 폴더](Claude%20Skills/Claude%20Skill/library/codex/)에 있습니다.

## 사용 및 업데이트

1. 사용하는 도구에 맞는 폴더에서 스킬을 찾습니다. `SKILL.md`가 있는 스킬은 참조 파일, 템플릿, 스크립트를 포함한 폴더 단위로 설치합니다. `.skill` 또는 `.zip`만 있는 항목은 해당 패키지를 사용합니다.
2. 스킬을 동기화할 때는 본문, 예시, 템플릿, 참조 파일을 보존하고 도구 호출, 경로, 연결 방식처럼 실행 환경에 따라 달라지는 부분을 조정합니다.
3. 실제로 쓰는 설치본과 이 저장소의 라이브러리 사본을 맞춘 뒤 변경 사항을 커밋합니다.

## Claude 라이브러리 구조

```
Claude Skill/
├── library/                     (스킬 설명은 아래 목록 참고)
│   ├── skill-factory/
│   ├── planning-harness-generator/
│   ├── service-planner/
│   ├── service-planning-hub/
│   ├── dev-architect/
│   ├── dev-requirements-writer/
│   ├── qa-sheet-writer/         (SKILL.md + .skill + references/ + scripts/)
│   ├── ui-publisher/            (.zip 패키지만 보관, v1.2)
│   ├── tech-reviewer/
│   ├── vibe-coding/
│   ├── rfp-proposal/
│   ├── proposal-ppt-builder/    (.skill 패키지만 보관)
│   ├── legal-contract-assistant/
│   ├── legal-designer/
│   ├── meeting-writer/
│   ├── email-writer/
│   ├── codex/                   (.skill 패키지만 보관)
│   └── gemini/                  (.skill 패키지만 보관)
└── references/                  (공통 참고자료 — 설명은 아래 참고자료 목록 참고)
    ├── library.md
    ├── templates.md
    ├── quality-checklist.md
    └── convert-guide.md
```

---

## Claude 스킬 목록

| 스킬 | 설명 |
|---|---|
| `skill-factory` | 스킬/프롬프트 설계·생성·라이브러리 관리 시스템 |
| `planning-harness-generator` | 개인 프로젝트 폴더에 Claude Code·Codex 공용 기획 하네스(AGENTS.md·CLAUDE.md·컨텍스트·결정·인계 기록) 생성·보완 |
| `service-planner` | 아이디어/RFP → 서비스 전략·정책·IA·기능 정의 전 과정 |
| `service-planning-hub` | 서비스 단위 요청을 분석해 등록 스킬로 자동 라우팅·조율 (Supervisor) |
| `dev-architect` | 기획 결과물 → 개발 설계·아키텍처·협업 문서 + 코딩 |
| `dev-requirements-writer` | 기획 초안/메모 → 개발팀 전달용 개발요건서 압축·구조화 |
| `qa-sheet-writer` | 기획서/기능 목록 → 실무 QA 테스트 시트 자동 생성 |
| `ui-publisher` | IA/기능 정의 → Front/Admin 화면 설계·퍼블리싱 + 화면 검토(기획 정합성·시각 완성도) |
| `tech-reviewer` | 기술 개념/설정 → 기획자 관점 실무 설명 및 검토 |
| `vibe-coding` | 기획 의도 → 즉시 실행 가능한 코드 빠른 구현 |
| `rfp-proposal` | RFP 분석 → 배점 최대화 제안 전략·제안서 초안 |
| `proposal-ppt-builder` | 제안서 장표 초안 → 사내 표준 레이아웃 판단·배치 후 PPTX 생성 |
| `legal-contract-assistant` | 계약서·동의서·서비스 법무 설계 (한국 법률 기준) |
| `legal-designer` | 개인정보 동의·제3자 제공·마케팅 동의 등 동의 UX 구조 설계 |
| `meeting-writer` | 회의 STT/메모 → 실무 회의록 + Planner Insight |
| `email-writer` | 메모/요점 → 발송 가능한 완성형 업무 이메일 |

**외부 모델 연동** (Claude Code 로컬 세션 전용)

| 스킬 | 설명 |
|---|---|
| `codex` | Codex CLI 호출 — 문서·코드 리뷰, 코드 검사, 질문, 문서·이미지 제작 위임 |
| `gemini` | Antigravity CLI(agy)로 Gemini 호출 — 웹 검색, 질문, 이미지 제작 위임 |

> 버전·최종수정일·분류·스킬 간 관계도는 [Claude 스킬 인덱스](Claude%20Skills/Claude%20Skill/references/library.md)를 참고하세요.

---

## Claude 참고자료 목록

| 파일 | 설명 |
|---|---|
| [library.md](Claude%20Skills/Claude%20Skill/references/library.md) | 전체 스킬 인덱스 — 유일한 소스 (상세 표/분류/관계도/버전이력) |
| [templates.md](Claude%20Skills/Claude%20Skill/references/templates.md) | 스킬 출력 템플릿 |
| [quality-checklist.md](Claude%20Skills/Claude%20Skill/references/quality-checklist.md) | 스킬 품질 검증 기준 |
| [convert-guide.md](Claude%20Skills/Claude%20Skill/references/convert-guide.md) | 스킬 변환·통합 가이드 |

---

## Claude 사용 방법

### 기획 허브(service-planning-hub) 사용법

#### 1. 일반 채팅 (Claude.ai)
1. **프로젝트 지침으로 사용**: 프로젝트 지침(Instructions) 탭에 허브 스킬을 등록해두면, 이 프로젝트 안의 모든 대화가 요청에 맞는 스킬로 자동 라우팅된다.
2. **스킬로 불러와서 사용**: 별도 설정 없이, 대화 중 "서비스 기획 허브", "이 프로젝트 기준으로" 같은 문구나 `/service-planning-hub` 호출로 그때그때 실행한다.

#### 2. Cowork
1. **프로젝트 지침으로 사용**: Cowork 프로젝트를 만들고 지침에 허브 스킬을 등록해두면, 이 프로젝트 안의 모든 대화가 자동 라우팅된다.
2. **스킬로 불러와서 사용**: 별도 설정 없이 트리거 문구나 슬래시 호출로 그때그때 실행한다.
3. **CLAUDE.md로 폴더에 심어서 사용**: 작업할 서비스 폴더에 CLAUDE.md 하나만 만들어두면, 그 폴더에서 작업하는 동안은 트리거 문구 없이도 허브가 항상 켜져 있다.

#### 3. 기획 허브는 이렇게 동작한다

기획 허브는 별도 기능이 아니라, 요청 내용을 보고 라이브러리의 다른 스킬 중 가장 적합한 것으로 자동 연결해주는 상위 지침이다.

- 요청 하나가 여러 스킬에 걸치면 처리 순서를 먼저 안내하고 순차로 진행한다 (예: 기능 정의 → 개발요건서 순).
- 계약서·법무·개발요건서·API/DB 설계처럼 리스크가 큰 산출물은 작성 후 리스크 재검토 단계를 자동으로 거친다.
- 프로젝트 진행 단계(기획중/개발중/QA중/운영중)에 따라 같은 요청이라도 산출물 깊이를 다르게 조정한다.
- 이전에 확정한 내용을 기억하고, 새 요청이 그와 충돌하면 산출물보다 먼저 알려준다.

예: "쿠폰 발급 정책 정의해줘"라고 하면 자동으로 서비스 기획 스킬이 실행되고, 이어서 "이거 개발팀 전달용으로 정리해줘"라고 하면 개발요건서 스킬로 자연스럽게 넘어간다.

### 하네스·외부 모델 스킬

- `planning-harness-generator`, `codex`, `gemini`는 허브(service-planning-hub)가 자동 연결하지 않는다. 트리거 문구로 직접 호출한다.
- `planning-harness-generator`는 개인 프로젝트용이며, 회사 업무는 Living Plan(lv-init)을 쓴다. Codex에서 만든 하네스도 `CLAUDE.md`의 `@AGENTS.md`를 통해 Claude Code에서 그대로 이어서 작업할 수 있다.

### 새 스킬 추가
[Claude skill-factory](Claude%20Skills/Claude%20Skill/library/skill-factory/SKILL.md)에 “스킬 만들자” 요청
→ 자동 설계 → Claude 라이브러리에 `[스킬명]/SKILL.md` 저장 → [Claude 스킬 인덱스](Claude%20Skills/Claude%20Skill/references/library.md) 갱신

---

## Claude 기타 분류

아래 스킬은 이 저장소의 `Claude Skills/` 아래에 분류별로 보관합니다.

| 폴더 | 스킬 |
|---|---|
| `SKMNS skill/` (팀 공통) | skmns-ai-native-journal, skmns-ax-library, skmns-meeting-minutes, skmns-wiki-diagram, skmns-work-context |
| `개인용/` | daily-log-writer, weekly-writer |
| `오픈 skill/` | getdesign-md |

## GitHub로 옮길 때

상위 `Skills/`를 Git 저장소 루트로 사용합니다. Claude와 Codex 스킬은 이 저장소에서 일반 파일로 함께 관리합니다.

회사 전용 스킬과 첨부 템플릿이 포함되어 있으므로, 첫 푸시 전에 저장소 공개 범위와 사내 자료의 공유 가능 여부를 확인하세요.
