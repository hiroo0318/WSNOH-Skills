#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
qa-sheet-writer 스킬 전용 — QA 결과 3-시트 xlsx 생성기.

완순님의 실제 QA_시트_샘플양식.xlsx 구조(요약 / QA 결과 요약 / QA 리스트)를
그대로 복제한다. 값을 하드코딩하지 않고, 모든 집계는 'QA 리스트' 시트를
참조하는 실제 COUNTIF/COUNTIFS 수식으로 생성한다.

사용법:
    python3 generate_qa_xlsx.py <input.json> <output.xlsx>

input.json 스키마: 이 파일 하단 SCHEMA_EXAMPLE 참고.
"""

import json
import sys
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

FONT_NAME = "맑은 고딕"
ORANGE = "C55A11"
HEADER_FILL = "D9E1F2"
LABEL_FILL = "F2F2F2"

QA_LIST_HEADERS = [
    "TC ID", "그룹", "테스트화면", "메뉴", "테스트시나리오", "입력조건", "예상결과",
    "테스트유형", "중요도", "테스트전략", "비고", "결과", "오류내용", "개발자의견", "최종확인",
]
# 0-indexed column letters for QA 리스트 (A..O)
COL = {name: get_column_letter(i + 1) for i, name in enumerate(QA_LIST_HEADERS)}


def f(size=10, bold=False, color=None):
    return Font(name=FONT_NAME, size=size, bold=bold, color=color)


def label_fill():
    return PatternFill(fill_type="solid", fgColor=LABEL_FILL)


def header_fill():
    return PatternFill(fill_type="solid", fgColor=HEADER_FILL)


def set_cell(ws, coord, value, font=None, fill=None, wrap=False):
    cell = ws[coord]
    cell.value = value
    if font:
        cell.font = font
    if fill:
        cell.fill = fill
    if wrap:
        cell.alignment = Alignment(wrap_text=True, vertical="top")
    return cell


def build_요약(wb, data):
    ws = wb.create_sheet("요약")
    title = data.get("title", "QA 시트")
    set_cell(ws, "A1", title, font=f(16, bold=True))

    meta = data.get("meta", {})
    meta_rows = [
        ("과제", meta.get("과제", "")),
        ("테스트 일시", meta.get("테스트일시", "")),
        ("테스트 장비", meta.get("테스트장비", "크롬")),
        ("테스트 담당자", meta.get("테스트담당자", "")),
        ("개발 담당자", meta.get("개발담당자", "")),
    ]
    r = 3
    for label, value in meta_rows:
        set_cell(ws, f"A{r}", label, font=f(10, bold=True), fill=label_fill())
        if value:
            set_cell(ws, f"B{r}", value, font=f(10))
        r += 1

    r += 1  # blank line
    set_cell(ws, f"A{r}", "■ QA 설계 요약", font=f(12, bold=True, color=ORANGE))
    r += 2
    summary = data.get("summary", {})
    summary_rows = [
        ("주요 사용자 흐름", summary.get("주요 사용자 흐름", "")),
        ("핵심 정책 포인트", summary.get("핵심 정책 포인트", "")),
        ("주요 리스크 영역", summary.get("주요 리스크 영역", "")),
        ("QA 커버리지", summary.get("QA 커버리지", "")),
        ("이번 범위에서 제외한 항목", summary.get("이번 범위에서 제외한 항목", "")),
        ("확인 필요사항", summary.get("확인 필요사항", "")),
    ]
    for label, value in summary_rows:
        set_cell(ws, f"A{r}", label, font=f(10, bold=True), fill=label_fill())
        if value:
            set_cell(ws, f"B{r}", value, font=f(10), wrap=True)
        r += 1

    r += 1
    set_cell(ws, f"A{r}", "■ 부록", font=f(12, bold=True, color=ORANGE))
    r += 2
    appendix = data.get("appendix", [])
    if appendix:
        for i, item in enumerate(appendix, start=1):
            set_cell(ws, f"A{r}", f"{i}. {item.get('title','')}", font=f(10, bold=True))
            set_cell(ws, f"B{r}", item.get("desc", ""), font=f(10), wrap=True)
            r += 1
    else:
        set_cell(ws, f"A{r}", "이 시트의 용도", font=f(10, bold=True))
        set_cell(
            ws, f"B{r}",
            "qa-sheet-writer 스킬이 QA 표를 생성할 때 항상 따르는 3-시트 구조 파일이다.",
            font=f(10), wrap=True,
        )

    ws.column_dimensions["A"].width = 22
    ws.column_dimensions["B"].width = 90
    return ws


def build_qa_list(wb, rows):
    ws = wb.create_sheet("QA 리스트")
    for i, h in enumerate(QA_LIST_HEADERS, start=1):
        cell = ws.cell(row=1, column=i, value=h)
        cell.font = f(10, bold=True)
        cell.fill = header_fill()

    for r_idx, row in enumerate(rows, start=2):
        values = [
            row.get("tc_id", ""),
            row.get("group", ""),
            row.get("screen", ""),
            row.get("menu", ""),
            row.get("scenario", ""),
            row.get("condition", ""),
            row.get("expected", ""),
            row.get("type", ""),
            row.get("importance", ""),
            row.get("strategy", ""),
            row.get("note", ""),
            row.get("result", ""),
            row.get("error", ""),
            row.get("dev_comment", ""),
            row.get("final_check", ""),
        ]
        for c_idx, v in enumerate(values, start=1):
            ws.cell(row=r_idx, column=c_idx, value=v).font = f(9)

    widths = [14, 8, 18, 12, 26, 28, 34, 10, 8, 20, 18, 10, 26, 22, 12]
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[get_column_letter(i)].width = w

    ws.freeze_panes = "A2"
    last_row = max(len(rows) + 1, 2)
    ws.auto_filter.ref = f"A1:{COL['최종확인']}{last_row}"

    dv_type = DataValidation(type="list", formula1='"정상,예외,회귀"', allow_blank=True)
    dv_result = DataValidation(
        type="list", formula1='"정상,수정,테스트 불가,추후진행,검토항목,QA제외"', allow_blank=True
    )
    dv_final = DataValidation(type="list", formula1='"수정확인"', allow_blank=True)
    for dv, col in ((dv_type, "테스트유형"), (dv_result, "결과"), (dv_final, "최종확인")):
        rng = f"{COL[col]}2:{COL[col]}1000"
        dv.add(rng)
        ws.add_data_validation(dv)

    return ws


def build_qa_summary(wb, groups):
    """groups: QA 리스트에 실제 등장한 그룹코드 리스트 (등장 순서, 중복 제거)."""
    ws = wb.create_sheet("QA 결과 요약")
    set_cell(ws, "A1", "QA 결과 요약", font=f(16, bold=True))

    A, L, O = COL["TC ID"], COL["결과"], COL["최종확인"]
    B, J = COL["그룹"], COL["테스트전략"]
    RNG = lambda col: f"'QA 리스트'!${col}$2:${col}$1000"

    set_cell(ws, "A3", "■ 전체 결과 요약", font=f(12, bold=True, color=ORANGE))
    for coord, text in (("A4", "구분"), ("B4", "건수"), ("D4", "항목"), ("E4", "갯수")):
        set_cell(ws, coord, text, font=f(10, bold=True), fill=header_fill())

    set_cell(ws, "A5", "테스트건수", font=f(10, bold=True))
    set_cell(ws, "B5", f'=COUNTIF({RNG(A)},"<>")', font=f(10))
    set_cell(ws, "D5", "정상", font=f(10, bold=True))
    set_cell(ws, "E5", f'=COUNTIFS({RNG(A)},"<>",{RNG(L)},"정상")', font=f(10))

    set_cell(ws, "A6", "미진행", font=f(10, bold=True))
    set_cell(ws, "B6", f'=COUNTIFS({RNG(A)},"<>",{RNG(L)},"")', font=f(10))
    set_cell(ws, "D6", "수정", font=f(10, bold=True))
    set_cell(ws, "E6", f'=COUNTIFS({RNG(A)},"<>",{RNG(L)},"수정")', font=f(10))

    set_cell(ws, "A7", "완료", font=f(10, bold=True))
    set_cell(
        ws, "B7",
        f'=COUNTIFS({RNG(A)},"<>",{RNG(L)},"정상")'
        f'+COUNTIFS({RNG(A)},"<>",{RNG(L)},"수정",{RNG(O)},"수정확인")'
        f'+COUNTIFS({RNG(A)},"<>",{RNG(L)},"검토항목",{RNG(O)},"수정확인")',
        font=f(10),
    )
    set_cell(ws, "D7", "테스트불가", font=f(10, bold=True))
    set_cell(ws, "E7", f'=COUNTIFS({RNG(A)},"<>",{RNG(L)},"테스트 불가")', font=f(10))

    set_cell(ws, "A8", "진행중", font=f(10, bold=True))
    set_cell(
        ws, "B8",
        f'=COUNTIFS({RNG(A)},"<>",{RNG(L)},"수정",{RNG(O)},"<>수정확인")'
        f'+COUNTIFS({RNG(A)},"<>",{RNG(L)},"추후진행")'
        f'+COUNTIFS({RNG(A)},"<>",{RNG(L)},"검토항목",{RNG(O)},"<>수정확인")',
        font=f(10),
    )
    set_cell(ws, "D8", "추후진행", font=f(10, bold=True))
    set_cell(ws, "E8", f'=COUNTIFS({RNG(A)},"<>",{RNG(L)},"추후진행")', font=f(10))

    set_cell(ws, "A9", "제외", font=f(10, bold=True))
    set_cell(
        ws, "B9",
        f'=COUNTIFS({RNG(A)},"<>",{RNG(L)},"테스트 불가")'
        f'+COUNTIFS({RNG(A)},"<>",{RNG(L)},"QA제외")',
        font=f(10),
    )
    set_cell(ws, "D9", "검토항목", font=f(10, bold=True))
    set_cell(ws, "E9", f'=COUNTIFS({RNG(A)},"<>",{RNG(L)},"검토항목")', font=f(10))

    set_cell(ws, "D10", "QA제외", font=f(10, bold=True))
    set_cell(ws, "E10", f'=COUNTIFS({RNG(A)},"<>",{RNG(L)},"QA제외")', font=f(10))

    # 그룹별 요약 (A~G) / 그룹별 진행 현황 (I~M), H열은 반드시 빈 칸
    set_cell(ws, "A13", "■ 그룹별 요약", font=f(12, bold=True, color=ORANGE))
    set_cell(ws, "I13", "■ 그룹별 진행 현황", font=f(12, bold=True, color=ORANGE))

    left_headers = ["그룹", "총건수", "Smoke", "Sanity", "Regression", "Exception", "Integration"]
    for i, h in enumerate(left_headers):
        col = get_column_letter(1 + i)  # A..G
        set_cell(ws, f"{col}14", h, font=f(10, bold=True), fill=header_fill())

    right_headers = ["그룹", "미진행", "진행중", "완료", "제외", "진행률"]
    for i, h in enumerate(right_headers):
        col = get_column_letter(9 + i)  # I..N
        set_cell(ws, f"{col}14", h, font=f(10, bold=True), fill=header_fill())

    start_row = 15
    for gi, g in enumerate(groups):
        row = start_row + gi
        # 그룹별 요약
        set_cell(ws, f"A{row}", g, font=f(9, bold=True))
        set_cell(ws, f"B{row}", f'=COUNTIF({RNG(B)},"{g}")', font=f(9))
        for ci, strat in enumerate(["Smoke", "Sanity", "Regression", "Exception", "Integration"]):
            col = get_column_letter(3 + ci)  # C..G
            set_cell(
                ws, f"{col}{row}",
                f'=COUNTIFS({RNG(B)},"{g}",{RNG(J)},"*{strat}*")',
                font=f(9),
            )
        # 그룹별 진행 현황
        set_cell(ws, f"I{row}", g, font=f(9, bold=True))
        set_cell(ws, f"J{row}", f'=COUNTIFS({RNG(B)},"{g}",{RNG(L)},"")', font=f(9))
        set_cell(
            ws, f"K{row}",
            f'=COUNTIFS({RNG(B)},"{g}",{RNG(L)},"수정",{RNG(O)},"<>수정확인")'
            f'+COUNTIFS({RNG(B)},"{g}",{RNG(L)},"추후진행")'
            f'+COUNTIFS({RNG(B)},"{g}",{RNG(L)},"검토항목",{RNG(O)},"<>수정확인")',
            font=f(9),
        )
        set_cell(
            ws, f"L{row}",
            f'=COUNTIFS({RNG(B)},"{g}",{RNG(L)},"정상")'
            f'+COUNTIFS({RNG(B)},"{g}",{RNG(L)},"수정",{RNG(O)},"수정확인")'
            f'+COUNTIFS({RNG(B)},"{g}",{RNG(L)},"검토항목",{RNG(O)},"수정확인")',
            font=f(9),
        )
        set_cell(
            ws, f"M{row}",
            f'=COUNTIFS({RNG(B)},"{g}",{RNG(L)},"테스트 불가")'
            f'+COUNTIFS({RNG(B)},"{g}",{RNG(L)},"QA제외")',
            font=f(9),
        )
        # 진행률 = (완료+제외) / 총건수
        n_cell = set_cell(ws, f"N{row}", f"=(L{row}+M{row})/B{row}", font=f(9))
        n_cell.number_format = "0.00%"

    sum_row = start_row + len(groups)
    set_cell(ws, f"A{sum_row}", "합계", font=f(9, bold=True), fill=label_fill())
    for col_letter in ["B", "C", "D", "E", "F", "G"]:
        set_cell(
            ws, f"{col_letter}{sum_row}",
            f"=SUM({col_letter}{start_row}:{col_letter}{sum_row-1})",
            font=f(9, bold=True), fill=label_fill(),
        )
    set_cell(ws, f"I{sum_row}", "합계", font=f(9, bold=True), fill=label_fill())
    for col_letter in ["J", "K", "L", "M"]:
        set_cell(
            ws, f"{col_letter}{sum_row}",
            f"=SUM({col_letter}{start_row}:{col_letter}{sum_row-1})",
            font=f(9, bold=True), fill=label_fill(),
        )
    n_sum_cell = set_cell(
        ws, f"N{sum_row}", f"=(L{sum_row}+M{sum_row})/B{sum_row}",
        font=f(9, bold=True), fill=label_fill(),
    )
    n_sum_cell.number_format = "0.00%"

    widths = {"A": 12, "B": 10, "C": 9, "D": 9, "E": 11, "F": 11, "G": 11,
              "H": 3, "I": 10, "J": 10, "K": 10, "L": 10, "M": 10, "N": 10}
    for col, w in widths.items():
        ws.column_dimensions[col].width = w

    return ws


import re

TC_ID_RE = re.compile(r"^TC-(.+)-(\d{2,3})$")


def check_tc_id_gaps(rows):
    """그룹코드별 순번 연속성(gap)을 검사해 경고 메시지 리스트를 반환한다.
    자동 수정은 하지 않는다 — 의도적 결번(예: 삭제된 TC)일 수 있으므로 사람이 판단한다."""
    by_group = {}
    for row in rows:
        tc_id = row.get("tc_id", "")
        m = TC_ID_RE.match(tc_id)
        if not m:
            continue
        group, seq = m.group(1), int(m.group(2))
        by_group.setdefault(group, []).append(seq)

    warnings = []
    for group, seqs in by_group.items():
        seqs_sorted = sorted(set(seqs))
        if len(seqs) != len(seqs_sorted):
            dup = [s for s in seqs if seqs.count(s) > 1]
            warnings.append(f"[중복] 그룹 {group}: 순번 {sorted(set(dup))} 중복 사용됨")
        expected = list(range(seqs_sorted[0], seqs_sorted[-1] + 1))
        missing = sorted(set(expected) - set(seqs_sorted))
        if missing:
            warnings.append(f"[결번] 그룹 {group}: 순번 {missing} 비어있음 (마지막 번호 {seqs_sorted[-1]})")
    return warnings


def main():
    if len(sys.argv) != 3:
        print("usage: python3 generate_qa_xlsx.py <input.json> <output.xlsx>")
        sys.exit(1)

    with open(sys.argv[1], encoding="utf-8") as fp:
        data = json.load(fp)

    rows = data.get("rows", [])
    # 그룹 순서: QA 리스트 행에 등장하는 순서대로, 중복 제거
    groups = []
    for row in rows:
        g = row.get("group", "")
        if g and g not in groups:
            groups.append(g)

    gap_warnings = check_tc_id_gaps(rows)
    if gap_warnings:
        print("⚠️  TC ID 연속성 경고 (의도적 결번이면 무시해도 됨):")
        for w in gap_warnings:
            print(f"  - {w}")

    wb = Workbook()
    wb.remove(wb.active)  # 기본 시트 제거, 순서대로 3개 생성

    build_요약(wb, data)
    build_qa_summary(wb, groups)
    build_qa_list(wb, rows)

    wb.save(sys.argv[2])
    print(f"saved: {sys.argv[2]} (groups={groups}, rows={len(rows)})")


if __name__ == "__main__":
    main()


SCHEMA_EXAMPLE = {
    "title": "[예시] 쿠폰 구매 서비스 QA 시트",
    "meta": {
        "과제": "쿠폰 구매 서비스 QA",
        "테스트일시": "",
        "테스트장비": "크롬",
        "테스트담당자": "",
        "개발담당자": "",
    },
    "summary": {
        "주요 사용자 흐름": "회원가입/로그인 → 쿠폰 구매 → 결제 → 발급 확인",
        "핵심 정책 포인트": "1인 1쿠폰 제한, PG 결제 연동",
        "주요 리스크 영역": "결제 실패 시 쿠폰 미발급 처리",
        "QA 커버리지": "로그인 상태, 결제 성공/실패, 중복 구매",
        "이번 범위에서 제외한 항목": "쿠폰 환불/취소 플로우",
        "확인 필요사항": "결제 실패 시 쿠폰 재고 롤백 로직 확인 필요",
    },
    "appendix": [],
    "rows": [
        {
            "tc_id": "TC-COUPON-01", "group": "COUPON", "screen": "쿠폰 구매 메인",
            "menu": "모바일 웹", "scenario": "서비스 진입", "condition": "쿠폰 구매 페이지 URL 직접 접속",
            "expected": "쿠폰 구매 페이지 정상 노출", "type": "정상", "importance": "상",
            "strategy": "Smoke", "note": "기획서 참고", "result": "", "error": "",
            "dev_comment": "", "final_check": "",
        },
    ],
}
