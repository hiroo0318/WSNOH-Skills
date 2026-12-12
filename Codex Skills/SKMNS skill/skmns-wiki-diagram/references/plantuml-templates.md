# 유형별 PlantUML 템플릿

SKMNS 위키에서 검증된 템플릿 모음. 필요한 유형을 골라 내용만 교체해 사용한다.

> ⚠️ **SKMNS 위키 서버에는 Graphviz(dot)가 미설치 상태다.** 각 템플릿 제목의 표시를 확인할 것.
> ✅ = 바로 사용 가능 / ❌ = Graphviz 설치 후 사용 가능
>
> | 유형 | 상태 |
> |---|---|
> | 1. 시퀀스 | ✅ |
> | 2. 액티비티(순서도) | ✅ |
> | 3. 컴포넌트 | ❌ |
> | 4. 상태 | ❌ |
> | 5. Flowchart(DOT) | ❌ |

---

## 1. 시퀀스 다이어그램 ✅ (가장 많이 쓰임)

시스템 간 주고받는 흐름, 업무 프로세스, API 호출 순서에 적합하다.

```
@startuml
skinparam shadowing false
skinparam sequence {
  ArrowColor #333
  LifeLineBorderColor #6c8ebf
  ParticipantBorderColor #6c8ebf
  ParticipantBackgroundColor #dae8fc
  ParticipantFontName "맑은 고딕"
  ActorFontName "맑은 고딕"
  NoteFontName "맑은 고딕"
}

title 업무 처리 흐름
autonumber "<b>#. </b>"

actor 담당자 as OP
participant "처리 시스템" as SYS
participant "외부 연동\n(API)" as EXT
database "데이터 저장소" as DB

== 1. 요청 접수 ==
OP -> SYS: 처리 요청
activate SYS
SYS -> DB: 기준 정보 조회
DB --> SYS: 조회 결과

== 2. 분기 처리 ==
alt 정상 케이스
  SYS -> EXT: 연동 호출
  EXT --> SYS: 성공 응답
else 예외 케이스
  SYS -> SYS: 자체 처리
  note right: 예외 사유를 로그로 남김
end

SYS --> OP: 결과 회신
deactivate SYS
@enduml
```

### 주요 문법

| 문법 | 의미 |
|---|---|
| `->` | 실선 화살표 (요청) |
| `-->` | 점선 화살표 (응답) |
| `->>` | 얇은 화살촉 (비동기) |
| `actor` / `participant` / `database` / `boundary` / `control` | 참여자 유형 |
| `== 제목 ==` | 구간 구분선 |
| `activate` / `deactivate` | 활성 구간 표시 |
| `note left` / `note right` / `note over A,B` | 노트 |
| `alt` / `else` / `end` | 조건 분기 |
| `loop` / `end` | 반복 |
| `par` / `and` / `end` | 병렬 처리 |
| `autonumber "<b>#. </b>"` | 자동 번호 |

---

## 2. 순서도 / 액티비티 다이어그램 ✅

분기·판단이 있는 업무 절차에 적합하다.

**이 위키에서 순서도를 그릴 때는 반드시 이 유형을 쓴다.** Flowchart Macro는 Graphviz가 필요해 현재 동작하지 않는다.

```
@startuml
skinparam shadowing false
skinparam ActivityFontName "맑은 고딕"
skinparam ActivityDiamondFontName "맑은 고딕"
skinparam NoteFontName "맑은 고딕"

title 신규/기존 분기 처리 절차

start
:요청 접수;
:기준 정보 조회;

if (기존 이력 존재?) then (있음)
  :과거 이력 기반 처리;
else (없음)
  :유사 사례 조회;
  if (유사 사례 있음?) then (있음)
    :표준 문구로 보완;
  else (없음)
    #ffcccc:[확인 필요] 표기;
    note right: 추론 금지
  endif
endif

:검증 단계 수행;

if (검증 통과?) then (통과)
  :결과 반영;
  stop
else (실패)
  :담당자 검토 요청;
  stop
endif
@enduml
```

### 주요 문법

| 문법 | 의미 |
|---|---|
| `start` / `stop` / `end` | 시작·종료 |
| `:작업 내용;` | 처리 상자 (세미콜론 필수) |
| `if (조건) then (예) ... else (아니오) ... endif` | 분기 |
| `while (조건) ... endwhile` | 반복 |
| `fork` / `fork again` / `end fork` | 병렬 |
| `#ffcccc:작업;` | 상자 배경색 지정 |
| `partition 그룹명 { ... }` | 구간 묶음 |

---

## 3. 컴포넌트 / 아키텍처 다이어그램 ❌

시스템 구성 요소와 의존 관계를 보여줄 때 사용한다.

> ❌ **현재 SKMNS 위키에서 렌더링되지 않는다** (Graphviz 필요). 대안은 액티비티의 `partition` 문법.

```
@startuml
skinparam shadowing false
skinparam componentFontName "맑은 고딕"
skinparam packageFontName "맑은 고딕"
skinparam component {
  BackgroundColor #dae8fc
  BorderColor #6c8ebf
}

title 시스템 구성도

package "사용자 환경" {
  [작업 도구] as TOOL
}

package "처리 계층" {
  [공통 규칙] as COMMON
  [개별 규칙] as INDIV
  [검증 모듈] as VALID
}

package "데이터 계층" {
  database "운영 데이터" as OPDB
  database "이력 데이터" as HISTDB
}

TOOL --> COMMON : 항상 로드
TOOL --> INDIV : 선택 로드
TOOL --> VALID : 출력 전 검증
VALID --> OPDB : 반영
INDIV ..> HISTDB : 참조
@enduml
```

### 주요 문법

| 문법 | 의미 |
|---|---|
| `[컴포넌트]` 또는 `component "이름" as X` | 컴포넌트 |
| `package "그룹" { }` | 그룹 묶음 |
| `database` / `queue` / `cloud` / `node` | 특수 노드 |
| `-->` 실선 / `..>` 점선 | 의존 관계 |
| `A --> B : 라벨` | 관계 설명 |

---

## 4. 상태 다이어그램 ❌

문서·요청의 상태 전이를 보여줄 때 사용한다.

> ❌ **현재 SKMNS 위키에서 렌더링되지 않는다** (Graphviz 필요).

```
@startuml
skinparam shadowing false
skinparam StateFontName "맑은 고딕"

title 콘텐츠 승인 상태 전이

[*] --> 작성중
작성중 --> 검토요청 : 담당자 제출
검토요청 --> 수정필요 : 반려
수정필요 --> 검토요청 : 재제출
검토요청 --> 승인완료 : 승인
승인완료 --> [*]

state 검토요청 {
  [*] --> 형식검토
  형식검토 --> 내용검토
  내용검토 --> [*]
}
@enduml
```

---

## 5. Flowchart Macro (Graphviz DOT) ❌

> ❌ **현재 SKMNS 위키에서 사용 불가.** 매크로는 인식되지만 서버에 Graphviz가 없어
> `There is an issue with your Dot/Graphviz installation` 오류가 발생한다.
> 순서도가 필요하면 위 2번 액티비티 다이어그램을 쓴다. 아래는 Graphviz 설치 후를 위한 참고용.

```
digraph G {
  rankdir=TB;
  node [shape=box, style="rounded,filled", fillcolor="#dae8fc",
        color="#6c8ebf", fontname="맑은 고딕"];
  edge [fontname="맑은 고딕"];

  START [label="시작", shape=ellipse, fillcolor="#d5e8d4"];
  CHECK [label="조건 확인", shape=diamond, fillcolor="#fff2cc"];
  A [label="처리 A"];
  B [label="처리 B"];
  END [label="종료", shape=ellipse, fillcolor="#f8cecc"];

  START -> CHECK;
  CHECK -> A [label="예"];
  CHECK -> B [label="아니오"];
  A -> END;
  B -> END;
}
```

### 주요 문법

| 문법 | 의미 |
|---|---|
| `rankdir=TB` / `LR` | 방향 (위→아래 / 왼→오른) |
| `shape=box` / `ellipse` / `diamond` / `cylinder` | 노드 모양 |
| `A -> B [label="설명"]` | 연결선 |
| `subgraph cluster_0 { label="그룹명"; ... }` | 그룹 묶음 |
| `style="rounded,filled"` | 둥근 모서리 + 배경 채우기 |

---

## 공통 스킨 옵션

```
skinparam shadowing false          ' 그림자 제거 (권장)
skinparam backgroundColor #FFFFFF  ' 배경색
skinparam dpi 100                  ' 크기 축소 (기본 96, 낮출수록 작아짐)
skinparam defaultFontName "맑은 고딕"
skinparam monochrome true          ' 흑백 출력 (인쇄용)
```

**참고**: SKMNS 위키는 `"맑은 고딕"` 정상 동작이 확인되었다(2026-08-07). 다른 환경에서 네모(□)로 표시되면 폰트 지정 줄을 모두 삭제한다.

---

## 색상 팔레트 (SKMNS 위키 권장)

| 용도 | 색상 코드 |
|---|---|
| 기본 배경 | `#dae8fc` |
| 기본 테두리 | `#6c8ebf` |
| 강조 / 신규 | `#d5e8d4` (녹색) |
| 주의 / 확인 필요 | `#fff2cc` (노랑) |
| 오류 / 리스크 | `#f8cecc` (빨강) |
| 중립 / 비활성 | `#f5f5f5` (회색) |
