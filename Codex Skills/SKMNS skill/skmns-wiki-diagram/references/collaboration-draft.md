# 요건 페이지 기반 협의 초안

When the user supplies a requirements page and asks for a design diagram, create a discussion draft based only on that source. Do not fill missing API direction, sync/async behavior, transaction boundaries, or failure behavior with conventional assumptions. Mark each unresolved item in a note. If posting is requested, include a visible “협의 중인 초안” notice, obtain approval, and retain that notice and `[확인 필요]` markers until the user confirms agreement.

If an existing page is edited, read it in storage format first; `confluence_update_page` replaces the full body. Preserve all content and macro structure. Never claim a render succeeded solely because saving succeeded.

## 협의 흐름

1. 지정한 요건 페이지를 읽고 API·연동은 시퀀스, 정책·조건 분기는 액티비티로 작성한다. 출처가 되는 요건이나 결정 번호를 구간 이름 또는 노트에 남긴다.
2. 호출 주체·방향, 동기/비동기, 롤백 범위, 사용자에게 보이는 예외 경로는 각각 근거를 확인한다. 모르는 항목은 해당 화살표나 단계에 [확인 필요] 노트를 붙인다.
3. 명백한 오기만 수정하고 협의 사항을 남긴다. 게시 요청이 있으면 삽입 위치, 전체 코드, 초안 문구를 보여 주고 승인을 받는다.
4. 초안 문구는 다이어그램 바로 앞에 둔다. 이후 확인된 협의 내용을 반영하고, 사용자가 확정을 알려 준 항목에 한해 표시를 제거한다.

```xml
<ac:structured-macro ac:name="info" ac:schema-version="1"><ac:parameter ac:name="title">협의 중인 초안</ac:parameter><ac:rich-text-body><p>요건을 바탕으로 작성한 협의 초안입니다. [확인 필요] 항목에 대한 의견은 인라인 코멘트로 남겨 주세요.</p></ac:rich-text-body></ac:structured-macro>
```
