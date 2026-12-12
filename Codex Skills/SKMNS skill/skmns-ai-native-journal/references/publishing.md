# 여정록 게시·갱신

Before calling any create or update tool, show the proposed title, all labels and why each applies, a section-by-section summary, the planned diagrams, and the external examples selected. Wait for the user's explicit approval. Incorporate requested changes and show the revised preview before publishing. After approval, create under parent `364620063` in space `MST`, using the verified storage-format skeleton and 🧭 icon. Add labels one at a time and verify each result. Return the page URL and labels. Suggest the user open the page to confirm diagrams rendered.

For editing an existing entry, first retrieve the full original storage body, preserve all unrelated content, show the complete change summary, and obtain approval before updating. Never replace a page using a partial body.

- 미리보기의 다이어그램에는 목록과 함께 실제 PlantUML 코드를 보여 준다. 신규 페이지의 storage 본문에는 [템플릿](page-template.md)의 TOC와 매크로 형식을 사용한다.
- 기존 페이지는 storage 원문에 변경된 부분만 합쳐 전체 본문을 전송하고 버전 코멘트에 변경 범위를 남긴다. 조회가 가능한 경우 라벨을 확인해 누락된 고정 라벨을 승인된 범위에서 보완한다. 기존 라벨은 보존한다.
- 라벨은 순차 부착하고 각 응답을 확인한다. 실패한 라벨은 한 번 재시도하고, 여전히 실패하면 페이지 URL과 실패 항목을 알린다. 저장 성공과 매크로 렌더링 확인을 구분한다.
