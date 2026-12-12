# 회의록 작성 절차

Extract meeting date, project, title, participants, agenda, discussion, decisions, actions, issues/risks, and references. Ask for the date if missing. Ask about the project if unclear or multiple projects fit. Leave unsupported fields blank or write `해당 없음`.

Title format: `[YYYY-MM-DD] 프로젝트명 : 회의 제목`.

Keep the template headings and `[DECISION]`, `[RISK]`, `[OPEN]` markers. Fill all substantive sections first, then write `📝 요약` using only the important points already recorded in the body. Do not add a separate H1 because the page title already identifies the meeting.

### 요약·논의 내용 들여쓰기

- 요약과 논의 내용은 상하 관계에 맞게 최대 3단계 불릿으로 구성한다. 단계마다 공백 4칸을 사용하고 탭은 쓰지 않는다.
- 1단계는 서비스·시스템·작업 주제만 짧게 쓰며, 요약의 카테고리는 굵게 표시한다. 2단계에는 현황·배경·원인·진행 내용과 결정/미결 태그를, 3단계에는 근거·수치·조건·후속 조치를 둔다.
- 2단계 아래 상세가 여러 개면 2단계는 제목만 쓰고 상세를 3단계에 둔다. 하나뿐이면 2단계에 이어 쓴다.
- 안건 소제목(`###`) 바로 아래의 `배경:`, `논의 요약`, `[DECISION]`, `[RISK]`, `[OPEN]`은 1단계에 두고 하위 내용을 2단계로 들여쓴다. 결정·액션·리스크 표에는 들여쓰기를 사용하지 않는다.


## 본문 근거와 표 작성

- [템플릿](template.md)의 헤더 단계와 표 열을 유지한다. 목적은 한두 줄로, 안건은 번호 목록으로 작성한다. 회의 제목을 특정할 수 없으면 먼저 확인한다.
- `[DECISION]`은 합의가 확인된 항목, `[RISK]`는 기록된 위험, `[OPEN]`은 결론이 남은 쟁점에 붙인다. 표의 담당자·기한·결정자·상태는 확인된 값만 넣는다.
- 요약은 논의·결정·액션·리스크 표를 다 채운 뒤 작성하고, 본문에 있는 핵심만 추린다. 관련 문서·디자인·Jira 링크는 확인된 경우만 포함한다.

불릿 예시

```
- **연동 검증**
    - 확인된 오류 유형
        - 타임아웃과 형식 오류가 각각 기록됨
        - 실패 응답 표기는 추가 확인 필요
```
