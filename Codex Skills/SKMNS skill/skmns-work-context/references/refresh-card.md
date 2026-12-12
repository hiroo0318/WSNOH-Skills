# 컨텍스트 카드 갱신

1. Fetch the card in raw storage format (`convert_to_markdown: false`) and review its page history/diff. Preserve user-authored edits made since the last recorded assistant refresh. If source evidence conflicts with a user edit, ask rather than overwrite.
2. Read relevant records changed since the card's latest-source date, including project-space records and weekly/monthly summaries. Never modify source records.
3. Update current status, append new decisions without deleting history, remove resolved open items only when source evidence supports resolution, and add relevant incidents. Fix a missing `contentbylabel` CQL parameter if present.
4. Update refresh date, latest-source date, and the append-only refresh log.
5. Show added/changed/removed sections and labels, then wait for explicit approval.
6. After approval, send the complete preserved storage body with `confluence_update_page`, verify the updated page and labels, and return the link.

Do not send email results or private data into wiki cards. A wiki write always requires a preview and the user's explicit approval.

## 이력 보존과 반영 기준

- 마지막 갱신 기록과 페이지 diff를 기준으로 사용자 편집을 식별한다. 작성자 이름만으로 자동 갱신과 사용자 편집을 구분하지 않는다.
- 새 결정이 과거 결정을 대체하면 과거 항목에 변경 날짜와 근거 링크를 남긴다. 해결된 미결은 문서에 해결 근거를 옮겨 추적 가능하게 한다.
- 상단 갱신일과 반영된 최신 기록을 갱신하고, 실제 반영 범위를 갱신 기록에 한 줄 추가한다. 저장 뒤 원문과 라벨을 재조회한다.
