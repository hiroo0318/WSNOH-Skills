# 컨텍스트 카드 생성

Collect relevant labeled source pages and recent weekly/monthly summaries for the last four months, plus the appropriate project space. If the tool cannot retrieve all results, explain the limit and do not call the search exhaustive. Read the pilot card for format. Draft:

1. What this work is and its scope.
2. Current status, each item with evidence.
3. Decisions and reasons with dates and links.
4. Unresolved decisions.
5. Incident history and recurring patterns.
6. Pitfalls.
7. Source links, separated by MST and any unlabelled project space.
8. Update history.

Use a top properties/details table for business code, scope, related codes, status, recorded owners (mark uncertain), refresh date, and latest source date. Include an info note explaining that the card summarizes source records and can be corrected by the user. Every factual row needs a source link; inferred claims must say `(확인 필요)`.

If using `contentbylabel`, include its `cql` parameter as well as `labels`, `operator=AND`, `spaces=MST`, `max`, `sort=creation`, and `reverse=true`. Build the CQL so every selected label and `space="MST"` are joined with `and`. Read the pilot card's raw storage to confirm exact macro syntax.

Before posting, show a section summary, counts, uncertainties, business code/labels, and project-space sources; wait for explicit approval. After approval, create under `374772786` in storage format, add labels one at a time, re-read in storage format, and verify macros and labels. Return the page link.


## 원천 수집과 저장 전 확인

- 업무 라벨로 조회할 때 가능하면 페이지네이션 결과를 확인한다. 유형별로 회의록·리스크리뷰, 장애의 원인·재발방지, 연동규격·자료 링크를 나눠 수집한다. 별도 실무 스페이스는 페이지 트리와 최근 수정 문서, 진행 과제를 본다.
- '확인 필요'로 남길 과제는 과제명으로 한 번 더 검색해 완료 근거가 없는지 확인한다. 실무 스페이스의 자료 위치와 최신 반영 기록을 카드에 표시한다.
- 제목은 `[컨텍스트 카드] 업무명 (부가 설명)`을 사용한다. 저장 후 각 contentbylabel 매크로의 cql이 포함됐는지 raw storage에서 대조한다.
