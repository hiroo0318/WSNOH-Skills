# AI Native 여정록 — 페이지 storage 포맷 골격

실제로 게시에 성공한 포맷이다 (2026-08-20, pageId 364620202). 그대로 골격으로 삼고 내용만 교체한다.

## 전체 골격

```xml
<ac:structured-macro ac:name="toc" ac:schema-version="1"><ac:parameter ac:name="outline">false</ac:parameter><ac:parameter ac:name="style">disc</ac:parameter><ac:parameter ac:name="maxLevel">3</ac:parameter><ac:parameter ac:name="minLevel">2</ac:parameter></ac:structured-macro>

<h2>📋 논의 개요</h2>
<table><tbody>
<tr><th>항목</th><th>내용</th></tr>
<tr><td>논의일</td><td>YYYY-MM-DD (요일)</td></tr>
<tr><td>참석자</td><td>이름1, 이름2, 이름3 (불참: 이름4)</td></tr>
<tr><td>관련 회의록</td><td><a href="회의록 URL">회의록 제목</a></td></tr>
<tr><td>관련 사례</td><td><a href="사례 URL">사례 제목</a></td></tr>
</tbody></table>

<h2>💬 우리가 나눈 고민</h2>

<h3>1. {{질문형 소제목}}</h3>
<p>{{배경과 논의 내용을 서술형으로. 결정 나열이 아니라 고민의 흐름 위주}}</p>
<!-- 필요시 여기에 PlantUML 매크로 삽입 (아래 "다이어그램 매크로 포맷" 참고) -->

<h3>2. {{다음 소제목}}</h3>
<p>...</p>

<h2>🔑 이번 토론에서 도달한 공통 이해</h2>
<ul>
<li>{{합의/인사이트 1}}</li>
<li>{{합의/인사이트 2}}</li>
</ul>

<h2>🌱 다음 실험 / 액션 (있는 경우만)</h2>
<p>{{다음 회의·실습 계획}}</p>

<h2>🌱 어떻게 활용할까</h2>
<ul>
<li>{{팀원이 바로 해볼 수 있는 실천 1}}</li>
<li>{{실천 2}}</li>
</ul>

<h2>🔗 관련 사례 · 도움 사이트</h2>

<h3>사내 사례</h3>
<table><tbody>
<tr><th>구분</th><th>링크</th></tr>
<tr><td>{{구분}}</td><td><a href="URL">{{제목}}</a></td></tr>
</tbody></table>

<h3>대외 유사 사례</h3>
<table><tbody>
<tr><th>사례</th><th>핵심 내용</th><th>우리 논의와의 연결점</th></tr>
<tr><td><a href="URL">{{사례명}}</a></td><td>{{한두 문장 요약, 원문 직접인용 금지}}</td><td>{{왜 관련 있는지}}</td></tr>
<tr><td><a href="URL">{{리스크성 사례}}</a></td><td>{{요약}}</td><td><strong>[리스크 참고]</strong> {{왜 주의가 필요한지}}</td></tr>
</tbody></table>
```

## 다이어그램 매크로 포맷 (검증됨, 변경 금지)

```xml
<ac:structured-macro ac:name="plantuml" ac:schema-version="1"><ac:parameter ac:name="atlassian-macro-output-type">INLINE</ac:parameter><ac:plain-text-body><![CDATA[@startuml
...PlantUML 코드...
@enduml]]></ac:plain-text-body></ac:structured-macro>
```

- 매크로 이름은 `plantuml` (소문자), CDATA 안에 코드를 넣는다. CDATA 안에 `]]>` 문자열이 들어가면 안 된다.
- `ac:macro-id`는 생략 가능 (컨플루언스가 자동 생성).

### 액티비티(순서도) 예시 — 조건 분기가 있는 흐름

```
@startuml
title {{제목}}
start
:{{단계1}};
if ({{조건}}?) then (예)
  :{{분기A}};
else (아니오)
  :{{분기B}};
endif
stop
@enduml
```

### 파이프라인/구성 예시 — partition으로 구간을 나눌 때 (컴포넌트 다이어그램 대체, Graphviz 미설치라 컴포넌트 유형은 사용 불가)

```
@startuml
title {{파이프라인 제목}}
start
partition "{{구간1}}" {
  :{{작업}};
}
partition "{{구간2}}" {
  :{{작업}};
}
stop
@enduml
```

### 시퀀스 예시 — 주체 간 주고받는 흐름

```
@startuml
actor {{주체1}} as A
participant "{{주체2}}" as B

A -> B: {{요청}}
B --> A: {{응답}}
note over A: {{보충 설명}}
@enduml
```

### 미확정/구상 단계 표시

```
#fff2cc:[확인 필요] {{아직 확정되지 않은 부분}};
```
노란 배경 상자로 표시해, 이 부분이 팀 합의가 아니라 개인 구상이나 미확정 사항임을 시각적으로 드러낸다.

## 주의
- 컴포넌트·상태·ERD 다이어그램은 SKMNS 위키 서버에 Graphviz가 없어 렌더링되지 않는다. 반드시 액티비티(+partition) 또는 시퀀스로 대체한다.
- 참여자/파티션은 8개 이하를 권장한다. 넘어가면 다이어그램을 분할한다.
- 게시 후에는 반드시 페이지를 열어 다이어그램이 실제로 렌더링됐는지 확인하도록 사용자에게 안내한다 (저장 성공 ≠ 렌더링 성공).
