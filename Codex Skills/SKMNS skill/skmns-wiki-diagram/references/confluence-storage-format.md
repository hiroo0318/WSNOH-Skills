# 컨플루언스 스토리지 포맷 — 다이어그램 게시 가이드

SKMNS 위키(wiki.skmns.co.kr)에 매크로를 포함한 페이지를 도구로 게시할 때 필요한 실무 정보.

---

## 1. 검증된 매크로 포맷

아래는 SKMNS 위키의 [PlantUML 사용법](https://wiki.skmns.co.kr/pages/viewpage.action?pageId=58431847) 페이지에서 **실제 원문을 확인한** 포맷이다. 그대로 사용하면 된다.

### PlantUML Macro

```xml
<ac:structured-macro ac:name="plantuml" ac:schema-version="1"><ac:parameter ac:name="atlassian-macro-output-type">INLINE</ac:parameter><ac:plain-text-body><![CDATA[@startuml
title 예시
A -> B: 메시지
@enduml]]></ac:plain-text-body></ac:structured-macro>
```

선택 파라미터 (필요할 때만 추가):

```xml
<ac:parameter ac:name="dropshadow">false</ac:parameter>
<ac:parameter ac:name="separation">false</ac:parameter>
```

### Flowchart Macro — 현재 사용 불가

매크로 이름 `flowchart`는 확인되었으나, **서버에 Graphviz가 없어 렌더링에 실패한다**
(`There is an issue with your Dot/Graphviz installation`). 순서도는 PlantUML 액티비티
다이어그램으로 대체한다. 아래는 Graphviz 설치 후를 위한 참고용.

```xml
<ac:structured-macro ac:name="flowchart" ac:schema-version="1"><ac:plain-text-body><![CDATA[digraph G {
  A -> B;
}]]></ac:plain-text-body></ac:structured-macro>
```

---

## 2. 기존 페이지에 다이어그램 추가하기

### 핵심 원칙

`confluence_update_page`는 **전체 본문을 교체**한다. 부분 수정 기능이 없으므로 기존 내용을 빠짐없이 다시 보내야 한다. 일부만 보내면 나머지는 삭제된다.

### 절차

**1단계 — 원문 확보 (필수)**

```
confluence_get_page(
  page_id = "대상 페이지 ID",
  convert_to_markdown = false,   ← 반드시 false
  include_metadata = false
)
```

`convert_to_markdown = true`로 읽으면 매크로·표 서식이 마크다운으로 변환되어 원본 구조가 손실된다. 게시 목적이면 항상 `false`.

**2단계 — 삽입 위치 결정**

기존 HTML에서 특정 `<h2>` 앞뒤 등 위치를 정한다. 회의록이라면 보통 "참고 자료" 섹션 직전이 자연스럽다.

**3단계 — 사용자 승인 (생략 금지)**

삽입 위치와 코드를 보여주고 승인을 받는다.

**4단계 — 업데이트**

```
confluence_update_page(
  page_id        = "대상 페이지 ID",
  title          = "기존 제목 그대로",     ← 변경 의도가 없으면 원래 제목 유지
  content        = "전체 본문 + 매크로 블록",
  content_format = "storage",              ← 필수
  version_comment = "무엇을 추가했는지"
)
```

`title`을 빠뜨리거나 다르게 쓰면 페이지 제목이 바뀐다. 반드시 원래 제목을 그대로 전달한다.

---

## 3. 스토리지 포맷 작성 시 주의점

| 항목 | 규칙 |
|---|---|
| CDATA | 코드 안에 `]]>` 문자열이 있으면 XML이 깨진다 |
| 태그 닫기 | 모든 태그를 닫는다. `<br/>`처럼 self-closing 형태 사용 |
| 특수문자 | 본문 텍스트의 `&` → `&amp;`, `<` → `&lt;`, `>` → `&gt;`. **단 CDATA 안에서는 이스케이프 불필요** |
| `ac:macro-id` | 생략 가능. 컨플루언스가 자동 생성한다 |
| 줄바꿈 | 매크로 태그는 한 줄로 붙여 써도 무방 |

### 자주 쓰는 태그

```xml
<h2>제목</h2>
<p>문단</p>
<ul><li>목록 항목</li></ul>
<strong>굵게</strong> / <em>기울임</em>
<code>인라인 코드</code>
<a href="URL">링크</a>
<table><thead><tr><th>헤더</th></tr></thead><tbody><tr><td>값</td></tr></tbody></table>
```

---

## 4. 매크로 이름 확인 방법

플러그인 버전에 따라 매크로 이름이 다를 수 있다. 확실히 하려면:

**방법 A — 기존 페이지 원문 읽기 (가장 확실)**

해당 매크로를 이미 쓰고 있는 페이지를 찾아 `convert_to_markdown = false`로 읽고 `ac:name=` 값을 확인한다.

```
confluence_search(query = "plantuml", limit = 5)
→ 결과 중 매크로를 쓴 페이지를 get_page로 원문 확인
```

**방법 B — 위키 편집기에서 확인**

편집 모드에서 `{` 를 입력하면 매크로 목록이 뜬다. 여기 표시되는 이름이 실제 `ac:name` 값이다.

---

## 5. 게시 후 확인 사항

PlantUML은 서버에서 이미지를 생성하므로, 저장에 성공해도 렌더링은 실패할 수 있다. 게시 후 반드시 페이지를 열어 확인하도록 안내한다.

| 증상 | 조치 |
|---|---|
| `Dot/Graphviz installation` 오류 | 서버에 Graphviz 미설치. 시퀀스·액티비티로 유형 교체 (근본 해결은 서버 설치) |
| 매크로는 인식되나 그림이 안 나옴 | 매크로와 코드 문법 불일치. `plantuml` 매크로에는 `@startuml`, `flowchart`에는 `digraph` |
| 글자가 □로 깨짐 | `skinparam`의 `FontName` 지정 줄을 모두 삭제 (SKMNS 위키는 맑은 고딕 정상) |
| 코드가 텍스트로 그대로 보임 | 매크로 이름 오타 또는 플러그인 미설치 (4번으로 확인) |
| 이미지 자리에 오류 메시지 | PlantUML 문법 오류. `@startuml`/`@enduml`, `alt`/`end` 짝 확인 |
| 저장 자체가 실패 | XML 오류. CDATA 내 `]]>`, 닫히지 않은 태그 확인 |
| 다이어그램이 지나치게 큼 | 참여자 수 축소, 또는 `skinparam dpi 100` 추가 |

---

## 6. 새 페이지로 만드는 경우

기존 페이지 수정이 아니라 다이어그램 전용 페이지를 새로 만들 때:

```
confluence_create_page(
  space_key      = "대상 스페이스 키",
  parent_id      = "부모 페이지 ID",
  title          = "페이지 제목",
  content        = "스토리지 포맷 본문",
  content_format = "storage"
)
```

스페이스 키와 부모 페이지 ID는 사용자에게 확인한다. 임의로 정하지 않는다.
