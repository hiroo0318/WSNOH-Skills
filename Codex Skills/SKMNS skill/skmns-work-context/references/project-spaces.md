# 실무 스페이스 추가 조회

Some business records live outside MST without labels. When the user selects one of these projects, search both its listed project space and the relevant MST records. Use the page tree for older/hierarchical collections when needed.

| Business | Additional location | Search focus |
|---|---|---|
| `업무-세일즈콘` | SAL | Quarterly work pages, patch pages, runbooks, SOPs. Use page status and patch validation results to judge completion. |
| `업무-컨텐츠쿠폰` | PD3 > 업무 관리 (`307104507`) | Requirements, shared materials, external integration, operations (`311198015`, `311198019`). Deployment/open status may be in Jira macro J007; if unavailable, mark “Jira 확인 필요.” |
| `업무-skb` (TV Index) | STI > 00 관리 (`349176298`); monthly SCRUM under `349176293` | Daily records, shared materials, external meetings. Treat only explicitly “결정·확인 완료” items as decisions. |
| `업무-쿠폰플랫폼` | CPLT | Requirements/policies, scrum, schedule, launch preparation, Kafka tests. |

Do not read all pages indiscriminately. Search by the user's date range and task keywords; fully read only pages needed to answer (normally no more than 8). If available connector limits prevent pagination or exhaustive retrieval, disclose that instead of claiming a complete audit.


## 조회 범위

| 위치 | 기간·계층 조회 예시 |
|---|---|
| SAL | space = SAL AND lastmodified >= "기준일" |
| PD3 | ancestor = 307104507 AND lastmodified >= "기준일". 상태는 Jira 매크로와 대조한다. |
| STI | space = STI AND lastmodified >= "기준일". 월별 SCRUM은 349176293 아래에서 해당 월을 고른다. |
| CPLT | space = CPLT AND lastmodified >= "기준일". 요건·일정·오픈 준비 및 검증 자료를 본다. |

업무 코드 사전의 서비스 이름과 제휴사명을 키워드로 사용한다. 별도 스페이스를 사용자가 지정하면 해당 출처도 확인한다. 조회한 스페이스를 답변에 표시한다.
