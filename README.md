# Skills

Claude와 Codex에서 사용하는 서비스 기획, 개발 협업, 문서 작성, 개인 업무 스킬을 모아 둔 라이브러리입니다.

## 폴더 구성

| 분류 | Claude | Codex |
| --- | --- | --- |
| 기획·개발·업무 스킬 | [Claude Skill/library](Claude%20Skills/Claude%20Skill/library/) | [library](Codex%20Skills/library/) |
| 개인 업무 | [개인용](Claude%20Skills/개인용/) | [개인용](Codex%20Skills/개인용/) |
| 회사 업무 | [SKMNS skill](Claude%20Skills/SKMNS%20skill/) | [SKMNS skill](Codex%20Skills/SKMNS%20skill/) |
| 외부 공개 스킬 | [오픈 skill](Claude%20Skills/오픈%20skill/) | [오픈 skill](Codex%20Skills/오픈%20skill/) |

Claude 공통 템플릿과 변환 기준은 [references](Claude%20Skills/Claude%20Skill/references/)에 있습니다. Claude 스킬의 상세 목록은 [Claude 라이브러리 README](Claude%20Skills/Claude%20Skill/README.md)를 참고하세요.

## 주요 스킬

- [서비스 기획 허브](Codex%20Skills/library/service-planning-hub/SKILL.md)는 요청에 따라 서비스 기획, 화면 설계, 개발요건, QA 등 전문 스킬을 연결합니다.
- [기획 하네스 생성](Codex%20Skills/library/planning-harness-generator/SKILL.md)은 개인 프로젝트에서 Codex와 Claude Code가 작업을 이어갈 수 있도록 공통 지침, 프로젝트 현황, 결정 기록, 작업 인계 파일을 준비합니다.
- [Claude CLI](Codex%20Skills/개인용/claude-cli/SKILL.md)와 [Gemini CLI](Codex%20Skills/개인용/gemini-cli/SKILL.md)는 Codex에서 외부 모델을 호출하는 스킬입니다. Claude Code에서 Codex를 호출하는 패키지는 [Claude 쪽 codex 폴더](Claude%20Skills/Claude%20Skill/library/codex/)에 있습니다.

## 사용 및 업데이트

1. 사용하는 도구에 맞는 폴더에서 스킬을 찾습니다. `SKILL.md`가 있는 스킬은 참조 파일, 템플릿, 스크립트를 포함한 폴더 단위로 설치합니다. `.skill` 또는 `.zip`만 있는 항목은 해당 패키지를 사용합니다.
2. 스킬을 동기화할 때는 본문, 예시, 템플릿, 참조 파일을 보존하고 도구 호출, 경로, 연결 방식처럼 실행 환경에 따라 달라지는 부분을 조정합니다.
3. 실제로 쓰는 설치본과 이 저장소의 라이브러리 사본을 맞춘 뒤 변경 사항을 커밋합니다.

## GitHub로 옮길 때

기존 Claude 라이브러리는 `Claude Skills/Claude Skill/` 자체가 Git 저장소입니다. 이 폴더의 파일을 상위 `Skills/` 저장소에서 직접 추적하려면 기존 Git 이력을 어떻게 보존할지 먼저 정하고, 상위 저장소에서 해당 파일이 일반 파일로 추적되는지 확인하세요.

회사 전용 스킬과 첨부 템플릿이 포함되어 있으므로, 첫 푸시 전에 저장소 공개 범위와 사내 자료의 공유 가능 여부를 확인하세요.
