# -*- coding: utf-8 -*-
"""
extract_design.py — PM이 색을 바꾼 샘플 PPTX에서 DESIGN.md를 갱신한다.

사용:
    python extract_design.py <PM이_색을_바꾼.pptx> --preset aigen
    python extract_design.py <PM이_색을_바꾼.pptx> <DESIGN.md 경로>

동작:
  1) 이 스킬로 만든 장표의 도형에는 `AIGEN:<토큰명>` 이름이 심어져 있다.
     PM이 채우기 색만 바꿔도 이름은 남으므로 역할별 색을 정확히 되읽는다.
  2) 표는 도형이 아니라서 이름이 없다 → 첫 행/첫 열 셀 색으로 판별한다.
  3) 텍스트 색은 역할 특정이 어려우므로 '후보'로만 보고하고,
     사람이 확인해 DESIGN.md에 반영한다.
  4) DESIGN.md의 표 구조는 그대로 두고 HEX 값만 교체한다.
"""
import sys, os, re, io, collections
from pptx import Presentation
from lxml import etree

A = '{http://schemas.openxmlformats.org/drawingml/2006/main}'


def walk(shapes):
    for sh in shapes:
        yield sh
        if sh.shape_type == 6:
            try:
                for s in walk(sh.shapes):
                    yield s
            except Exception:
                pass


def solid_hex(el):
    """<...>/solidFill/srgbClr 의 val 을 돌려준다."""
    if el is None:
        return None
    node = el.find('.//' + A + 'solidFill/' + A + 'srgbClr')
    return node.get('val').upper() if node is not None else None


def cell_fill(cell):
    """표 셀의 배경색. tcPr 안의 solidFill 만 본다(글자색과 혼동 금지)."""
    tcPr = cell._tc.find(A + 'tcPr')
    if tcPr is None:
        return None
    node = tcPr.find(A + 'solidFill/' + A + 'srgbClr')
    return node.get('val').upper() if node is not None else None


def shape_fill(sh):
    try:
        spPr = None
        for c in sh._element.iter():
            if etree.QName(c).localname == 'spPr':
                spPr = c
                break
        return solid_hex(spPr)
    except Exception:
        return None


def extract(path):
    prs = Presentation(path)
    fills = collections.defaultdict(collections.Counter)
    txt = collections.Counter()
    tbl = collections.Counter()

    for sl in prs.slides:
        for sh in walk(sl.shapes):
            # 1) 역할 이름이 심긴 도형
            name = getattr(sh, 'name', '') or ''
            if name.startswith('AIGEN:'):
                c = shape_fill(sh)
                if c:
                    fills[name[6:]][c] += 1
            # 2) 텍스트 색 수집
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    for r in p.runs:
                        if not r.text.strip():
                            continue
                        try:
                            if r.font.color is not None and r.font.color.type is not None:
                                txt[str(r.font.color.rgb).upper()] += len(r.text)
                        except Exception:
                            pass
            # 3) 표 — 첫 행 / 첫 열
            if int(sh.shape_type or 0) == 19:
                t = sh.table
                h = cell_fill(t.cell(0, 0))
                if h:
                    tbl[('TABLE_HEAD', h)] += 1
                if len(t.rows) > 1:
                    k = cell_fill(t.cell(1, 0))
                    if k:
                        tbl[('TABLE_KEY', k)] += 1

    found = {role: cnt.most_common(1)[0][0] for role, cnt in fills.items()}
    for (role, hexv), _ in tbl.most_common():
        found.setdefault(role, hexv)
    return found, txt


def update_design_md(found, md_path):
    """DESIGN.md 표의 HEX 값만 교체한다. 구조·설명은 건드리지 않는다."""
    lines = io.open(md_path, encoding='utf-8').read().splitlines(True)
    pat = re.compile(r"^(\s*\|\s*`([A-Z_0-9]+)`\s*\|\s*`?#?)([0-9A-Fa-f]{6})(`?\s*\|)")
    changed = []
    out = []
    for ln in lines:
        m = pat.match(ln)
        if m and m.group(2) in found and found[m.group(2)] != m.group(3).upper():
            changed.append((m.group(2), m.group(3).upper(), found[m.group(2)]))
            ln = pat.sub(lambda x: x.group(1) + found[x.group(2)] + x.group(4), ln, count=1)
        out.append(ln)
    io.open(md_path, 'w', encoding='utf-8').write(''.join(out))
    return changed


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    src = sys.argv[1]
    root = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
    if len(sys.argv) > 3 and sys.argv[2] in ('--preset', '-p'):
        md = os.path.join(root, 'presets', sys.argv[3], 'DESIGN.md')
    elif len(sys.argv) > 2:
        md = sys.argv[2]
    else:
        md = os.path.join(os.getcwd(), 'DESIGN.md')
    md = os.path.normpath(md)
    print("대상 DESIGN.md :", md)

    found, txt = extract(src)
    print("── 역할별 검출 색 (%d개)" % len(found))
    for k in sorted(found):
        print("   %-14s #%s" % (k, found[k]))

    if not os.path.exists(md):
        print("\n[!] DESIGN.md 를 찾을 수 없다:", md)
        sys.exit(1)
    changed = update_design_md(found, md)

    print("\n── DESIGN.md 갱신 (%d건)" % len(changed))
    for role, old, new in changed:
        print("   %-14s #%s → #%s" % (role, old, new))
    if not changed:
        print("   변경 없음 — 현재 DESIGN.md 와 동일하다.")

    print("\n── 텍스트 색 후보 (역할 자동 판별 불가, 사람이 확인)")
    for c, n in txt.most_common(6):
        print("   #%s   (%d자)" % (c, n))
    print("\n   강조 어구 색 → ACCENT / 본문 색 → TEXT 에 해당하는지 확인 후")
    print("   DESIGN.md 를 직접 수정한다.")
