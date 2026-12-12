# -*- coding: utf-8 -*-
"""
proposal-ppt-builder : SK엠앤서비스 제안서 PPTX 생성 헬퍼
--------------------------------------------------------------
형태(좌표·모서리반경·그리드)는 사내 표준 제안서 5종 299장 / 전 도형 7,698개
원본 XML 실측값이다. 전 사업 공용이며 호출부에서 좌표나 반경을 다시 쓰지 말 것.

색·폰트는 DESIGN.md 가 정한다. 탐색 순서:
  1) Deck(design="경로/DESIGN.md")     — 명시 지정
  2) Deck(preset="aigen")              — presets/<이름>/DESIGN.md
  3) 작업 폴더(및 상위 2단계)의 DESIGN.md — 진행 중인 제안 건
  4) 아래 TOKENS 기본값                 — 사내 표준색

사용:
    d = Deck(preset="aigen")     # 아이젠 제안서
    d = Deck()                   # 작업 폴더 DESIGN.md 또는 사내 표준색
"""
import os, io, re
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
from lxml import etree

# ── 공통 프레임 실측값 (단위 inch) ────────────────────────────────
SLIDE_W, SLIDE_H = 13.333, 7.5
CRUMB_L = (0.027, 0.058, 3.253, 0.283)   # 마스터 실측 (좌측 정렬)
CRUMB_R = (6.590, 0.058, 6.583, 0.283)   # 마스터 실측: 우측 끝 13.173 고정, 우측 정렬
BAND_TOP = (0.0, -0.05, 13.333, 0.40)
MSG     = (0.52, 0.77, 12.30, 0.56)     # 헤드 메시지 20pt
CONTENT = (0.52, 1.57, 12.28, 5.03)
BODY_Y, BODY_H = 1.70, 4.72             # 카드 기본 위치·높이
FOOTER  = (0.54, 6.72, 12.27, 0.41)     # 하단 결론 바 (완전 pill)
FOOTER_EMU = (493712, 6149163, 11218863, 376643)
#  ↑ 원본 실측 EMU (31.16 × 1.05 cm). 인치 반올림 오차를 없애려고 EMU 로 고정한다.
PAGENO  = (12.889, 7.102, 0.417, 0.399)  # 마스터 실측

# ── 모서리 반경 ───────────────────────────────────────────────────
# 299장 전수 실측: 사내 제안서는 adj 고정값이 아니라 **절대 반경**을 유지한다.
# (제안서별 카드 반경 중앙값 0.18 / 0.235in 두 갈래 → 표준 0.20in 채택)
# 도형 크기가 달라도 같은 라운드가 나오도록 adj = 반경 / min(w,h) 로 역산한다.
R_CARD_IN = 0.20        # 카드 본체·헤더 절대 반경(inch)
R_PILL    = 50000       # 배지·하단 결론 바 = 완전 pill (실측 85%)

# ── 컬럼 그리드 (최빈 패턴 실측) ──────────────────────────────────
GRID = {
    2: ([0.84, 6.86], 5.63),
    3: ([0.53, 4.72, 8.91], 3.89),
    4: ([0.54, 3.65, 6.82, 9.93], 2.86),
    5: ([0.53, 3.00, 5.46, 7.92, 10.38], 2.41),
    6: ([0.53 + n * 2.05 for n in range(6)], 2.00),
}

# ── 카드 내부 구조 실측값 ─────────────────────────────────────────
CARD_HEAD_H = 0.87      # 헤더 높이
CARD_BAND_H = 0.46      # 섹션 라벨 밴드 높이
CARD_PAD    = 0.15      # 본문 좌우 여백
BAND_TO_BODY = 0.50     # 밴드 top → 본문 top
CARD_TAIL   = 0.24      # 카드 하단 여백

# ── 유형별 실측 상수 ──────────────────────────────────────────────
GANTT_KEY_W   = 0.85    # 간트 구분열 폭
GANTT_TASK_W  = 2.05    # 간트 작업명열 폭
GANTT_HEAD_H  = 0.39    # 월 헤더 높이
GANTT_BAR_H   = 0.24    # 막대 높이 (실측 중앙값)
ARCH_HEAD_H   = 0.53    # 구성도 계층 헤더(오각형) 높이
PROFILE_PHOTO = 0.89    # 인력 프로필 원형 사진 지름
PROFILE_PHOTO_Y = 1.59  # 사진 y (카드 위로 걸침)
PROFILE_CARD_Y  = 1.90
PROFILE_CARD_H  = 4.74
ORG_NODE_H    = 0.50    # 조직도 노드 높이

# ── 토큰 기본값 (사내 표준 테마 실측) ─────────────────────────────
TOKENS = {
    # ── 사내 표준 기본값 (299장 전수 실측) ──────────────────────
    #    사업별 색은 DESIGN.md 로 덮어쓴다. 여기를 고치지 말 것.
    "ACCENT":      "3617CE",   # theme accent1 — 강조 어구, 번호, ✓불릿
    "ACCENT_2":    "5042DD",   # theme accent2
    "ACCENT_LT":   "8496B0",   # 다크 배경 위 서브텍스트
    "WASH":        "EEEBFC",   # 아이콘 원형 배경
    "POINT":       "FF664D",
    "POINT_WASH":  "FFEBE9",
    "CARD_HEAD":   "8497B0",   # 카드 헤더 배경
    "CARD_BORDER": "8497B0",   # 카드 외곽선 1pt
    "BAND":        "D6DCE5",   # 섹션 라벨 밴드
    "TABLE_HEAD":  "44546A",   # 표 헤더행
    "TABLE_KEY":   "44546A",   # 표 구분열
    "TABLE_KEY_TX":"FFFFFF",
    "CARD_BG":     "FFFFFF",
    "BAND_BG":     "F2F2F2",
    "LEADBOX_BG":  "E6EAEF",   # 리드 박스 배경
    "LEAD_LABEL":  "0072C6",   # 리드 박스 라벨·아이콘
    "DARK":        "10073F",   # theme accent3 — 표지·목차 배경
    "FOOTER_BG":   "10073F",   # 하단 결론 바
    "TEXT":          "0D1F3C",
    "TEXT_SUB":      "64748B",
    "CRUMB_TX":      "404040",   # 마스터 실측: tx1 lumMod75 (브레드크럼)
    "PAGENO_TX":     "0D1D34",   # 마스터 실측: 슬라이드 번호 10.5pt
    "TEXT_SUB2":     "3A5270",
    "TEXT_SUB_DARK": "B7BEC9",
    "LINE":          "DDE1E6",
    "WHITE":         "FFFFFF",
    "FONT_HEAD":    "페이퍼로지 5 Medium",
    "FONT_MSG":     "페이퍼로지 5 Medium",
    "FONT_TITLE":   "페이퍼로지 5 Medium",
    "FONT_BODY":    "페이퍼로지 5 Medium",
    "FONT_CAPTION": "페이퍼로지 5 Medium",
}

# ── 폰트 크기 실측값 ──────────────────────────────────────────────
SZ_MSG        = 20      # 헤드 메시지
SZ_CARD_TITLE = 16      # 카드 헤더 제목
SZ_CARD_SUB   = 10.5    # 카드 헤더 부제
SZ_BAND       = 12      # 섹션 라벨
SZ_BODY       = 12      # 카드 본문 (실측 최빈 10/12pt 중 가독성 기준 12)
SZ_DETAIL     = 10      # 세부·2차 본문
SZ_FOOTER     = 14      # 하단 결론 바
FOOTER_BOLD   = False   # 하단 결론 바 볼드 (아이젠 실측 5/5 비볼드)
SZ_CRUMB      = 10      # 마스터 실측 sz=1000
SZ_TABLE_HEAD = 10
SZ_TABLE_BODY = 9


def C(tok, T=None):
    T = T or TOKENS
    return RGBColor.from_string(T.get(tok, tok).lstrip("#").upper())


SKILL_DIR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
PRESETS   = os.path.join(SKILL_DIR, "presets")


THEME_ALIAS = {"tx1": "dk1", "bg1": "lt1", "tx2": "dk2", "bg2": "lt2"}


# PowerPoint 테마 팔레트 격자의 표준 명도 변주
#   (도형 채우기 > 테마 색 에서 각 열 아래로 늘어선 5칸)
THEME_VARIANT = {
    "light80": (0.20, 0.80, None), "light60": (0.40, 0.60, None),
    "light40": (0.60, 0.40, None), "dark25":  (None, None, 0.75),
    "dark50":  (None, None, 0.50),
}

# 슬라이드 XML 에 쓰는 표기 (원본 파일 실측과 동일)
THEME_XML = {
    "":        [],
    "light80": [("lumMod", 20000), ("lumOff", 80000)],
    "light60": [("lumMod", 40000), ("lumOff", 60000)],
    "light40": [("lumMod", 60000), ("lumOff", 40000)],
    "dark25":  [("lumMod", 75000)],
    "dark50":  [("lumMod", 50000)],
}
# 테마 스킴 이름 → 슬라이드에서 쓰는 이름
SCHEME_NAME = {"dk1": "tx1", "lt1": "bg1", "dk2": "tx2", "lt2": "bg2"}


def _lum(hexs, lm=None, lo=None, sh=None):
    import colorsys
    r, g, b = [int(hexs[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    h, l, sat = colorsys.rgb_to_hls(r, g, b)
    if lm is not None: l *= lm
    if lo is not None: l += lo
    if sh is not None: l *= sh
    l = max(0.0, min(1.0, l))
    r, g, b = colorsys.hls_to_rgb(h, l, sat)
    return "%02X%02X%02X" % (round(r * 255), round(g * 255), round(b * 255))


def theme_colors(path):
    """대상 PPTX 의 테마 컬러 스킴을 읽는다. {'accent1': '009A93', ...}"""
    import zipfile
    try:
        z = zipfile.ZipFile(path)
        names = sorted(n for n in z.namelist()
                       if re.match(r"ppt/theme/theme\d+\.xml$", n))
        if not names:
            return {}
        x = z.read(names[0]).decode("utf-8")
        seg = x.split("<a:clrScheme")[1].split("</a:clrScheme>")[0]
        out = {}
        for m in re.finditer(
                r'<a:(\w+)>\s*<a:(?:srgbClr val="|sysClr[^/]*lastClr=")([0-9A-Fa-f]{6})', seg):
            out[m.group(1)] = m.group(2).upper()
        for k, v in THEME_ALIAS.items():
            out.setdefault(k, out.get(v, "000000"))
        return out
    except Exception:
        return {}


def resolve_design(design=None, preset=None):
    """DESIGN.md 경로를 찾는다. 없으면 None(→ TOKENS 기본값)."""
    if design:
        return design if os.path.exists(design) else None
    if preset:
        p = os.path.join(PRESETS, preset, "DESIGN.md")
        return p if os.path.exists(p) else None
    # 작업 폴더 및 상위 2단계
    cur = os.getcwd()
    for _ in range(3):
        p = os.path.join(cur, "DESIGN.md")
        if os.path.exists(p):
            return p
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
    return None


def list_presets():
    """사용 가능한 사업별 프리셋 이름 목록."""
    if not os.path.isdir(PRESETS):
        return []
    return sorted(n for n in os.listdir(PRESETS)
                  if not n.startswith("_")
                  and os.path.exists(os.path.join(PRESETS, n, "DESIGN.md")))


def load_design(path):
    """DESIGN.md의 `| `TOKEN` | #HEX |` 행을 읽어 토큰 dict 로 돌려준다."""
    import re
    if not path or not os.path.exists(path):
        return {}
    out = {}
    pat = re.compile(r"^\s*\|\s*`([A-Z_0-9]+)`\s*\|\s*`?#?([0-9A-Fa-f]{6})`?\s*\|")
    thm = re.compile(r"^\s*\|\s*`([A-Z_0-9]+)`\s*\|\s*`?(theme:[A-Za-z0-9]+(?:/[A-Za-z0-9]+)?)`?\s*\|")
    pal = re.compile(r"^\s*\|\s*`(dk1|lt1|dk2|lt2|accent[1-6])`\s*\|"
                     r"\s*`?#?([0-9A-Fa-f]{6})`?\s*\|")
    fnt = re.compile(r"^\s*\|\s*`(FONT_[A-Z_]+)`\s*\|\s*`?([^|`]+?)`?\s*\|")
    for line in io.open(path, encoding="utf-8"):
        m = pat.match(line)
        if m:
            out[m.group(1)] = m.group(2).upper(); continue
        m = thm.match(line)
        if m:
            out[m.group(1)] = m.group(2); continue
        m = pal.match(line)
        if m:
            out["__theme_" + m.group(1)] = m.group(2).upper(); continue
        m = fnt.match(line)
        if m:
            out[m.group(1)] = m.group(2).strip()
    return out


def resolve_assets(design_path):
    """DESIGN.md 가 있는 폴더의 assets/ 를 브랜드 오브젝트 위치로 본다."""
    base = os.path.join(os.path.dirname(design_path), "assets") if design_path else ""
    def pick(*names):
        for n in names:
            p = os.path.join(base, n) if base else ""
            if p and os.path.exists(p):
                return p
        return None
    # 표지·클로징용 / 목차·간지용
    return (pick("brand_object.png"),
            pick("index_object.png", "icon_mint_solo.png"))



# ── 자유 조합용 배치 엔진 ─────────────────────────────────────────
GAP    = 0.16    # 컴포넌트 간 기본 간격
GAP_L  = 0.24    # 블록 간 간격
PAD    = 0.15    # 컨테이너 내부 여백 (= CARD_PAD)
PANEL_HEAD_H = 0.53   # 패널 제목바 (실측 중앙값)
PANEL_SUB_H  = 0.34   # 제목바 아래 설명 밴드
BAND_H       = 0.34   # 섹션 라벨 밴드 (실측 중앙값)
ITEM_H       = 0.47   # 미니 아이템 카드 (실측 중앙값)
BADGE_H      = 0.31   # pill 배지 (실측 중앙값)
ICON         = 0.44   # 아이콘 (실측 중앙값, 581건)
LEAD_Y, LEAD_H = 1.40, 0.30   # 헤드 메시지 아래 리드 문장 (선택)
LEADBOX = (0.518, 1.32, 12.291, 1.022)   # 리드 박스 (실측: roundRect adj 15980)
LEADBOX_R    = 0.163  # 모서리 반경 (절대 인치)
LEADBOX_ICON = 0.573  # 아이콘 크기
LEADBOX_ICON_XY = (0.773, 1.56)
LEADBOX_LABEL_XY = (1.609, 1.426, 2.50, 0.25)
LEADBOX_BODY_XY  = (1.679, 1.784, 11.026, 0.48)
BODY_BOTTOM  = 6.42   # 본문 하단 한계 (푸터 바 6.72 위 0.30)
INS_STD      = (0.10, 0.05)   # PowerPoint 기본 텍스트 여백 (좌우, 상하)
                              # 원본 bodyPr 103/121 이 이 기본값이다. 0 으로 두지 않는다.
FIT_FLOOR    = 0.80   # 자동 축소 하한 (이보다 더 줄여야 하면 넘침으로 보고)
CIRCLE_D     = 0.34   # 번호 원형


class Area:
    """직사각 영역. 나누기만 하고 그리지 않는다. 단위 inch."""
    __slots__ = ("x", "y", "w", "h")

    def __init__(self, x, y, w, h):
        self.x, self.y, self.w, self.h = float(x), float(y), float(w), float(h)

    def __repr__(self):
        return "Area(%.2f, %.2f, %.2f, %.2f)" % (self.x, self.y, self.w, self.h)

    def t(self):
        return (self.x, self.y, self.w, self.h)

    # 여백
    def pad(self, p=PAD, top=None, right=None, bottom=None, left=None):
        t = p if top is None else top
        r = p if right is None else right
        b = p if bottom is None else bottom
        l = p if left is None else left
        return Area(self.x + l, self.y + t, self.w - l - r, self.h - t - b)

    # 균등/비율 분할
    def cols(self, n=None, gap=GAP, ratios=None):
        ratios = ratios or [1] * (n or 2)
        tot = float(sum(ratios))
        avail = self.w - gap * (len(ratios) - 1)
        out, x = [], self.x
        for r in ratios:
            ww = avail * r / tot
            out.append(Area(x, self.y, ww, self.h))
            x += ww + gap
        return out

    def rows(self, n=None, gap=GAP, ratios=None):
        ratios = ratios or [1] * (n or 2)
        tot = float(sum(ratios))
        avail = self.h - gap * (len(ratios) - 1)
        out, y = [], self.y
        for r in ratios:
            hh = avail * r / tot
            out.append(Area(self.x, y, self.w, hh))
            y += hh + gap
        return out

    # 잘라쓰기 — (잘라낸 영역, 남은 영역)
    def _guard(self, need, have, axis):
        if need > have + 0.02:
            raise ValueError(
                "영역 초과: %s %.2f in 을 요청했으나 남은 %s 는 %.2f in 입니다. "
                "블록 높이/개수를 줄이거나 장표를 나누세요. (%r)"
                % (axis, need, axis, have, self))

    def cut_top(self, h, gap=0.0):
        self._guard(h + gap, self.h, "높이")
        return Area(self.x, self.y, self.w, h), \
               Area(self.x, self.y + h + gap, self.w, self.h - h - gap)

    def cut_bottom(self, h, gap=0.0):
        self._guard(h + gap, self.h, "높이")
        return Area(self.x, self.y + self.h - h, self.w, h), \
               Area(self.x, self.y, self.w, self.h - h - gap)

    def cut_left(self, w, gap=0.0):
        self._guard(w + gap, self.w, "폭")
        return Area(self.x, self.y, w, self.h), \
               Area(self.x + w + gap, self.y, self.w - w - gap, self.h)

    def cut_right(self, w, gap=0.0):
        self._guard(w + gap, self.w, "폭")
        return Area(self.x + self.w - w, self.y, w, self.h), \
               Area(self.x, self.y, self.w - w - gap, self.h)

    # 커서 이동 (band/badge 가 반환)
    def below(self, h, gap=GAP * 0.5):
        return Area(self.x, self.y + h + gap, self.w, max(self.h - h - gap, 0))

    def height(self, h):
        self._guard(h, self.h, "높이")
        return Area(self.x, self.y, self.w, h)

    def width(self, w):
        return Area(self.x, self.y, w, self.h)

    def move(self, dx=0.0, dy=0.0):
        return Area(self.x + dx, self.y + dy, self.w, self.h)


class Deck:
    def __init__(self, template=None, tokens=None, preset=None, design=None,
                 layout=None):
        """template : 기존 PPTX 경로. 주면 그 파일의 테마·마스터·레이아웃을 그대로 쓴다.
           layout   : 본문 장표를 만들 레이아웃 이름 (예: '2.2_기획 본문').
                      지정하면 브레드크럼·상단밴드·페이지번호를 직접 그리지 않고
                      레이아웃의 placeholder 를 채운다 → 서식이 마스터에서 상속된다."""
        self.design_path = resolve_design(design, preset)
        self.brand_object, self.brand_icon = resolve_assets(self.design_path)
        self.preset = preset
        self.template = template
        self.prs = Presentation(template) if template else Presentation()
        if not template:
            self.prs.slide_width = Inches(SLIDE_W)
            self.prs.slide_height = Inches(SLIDE_H)
        self.theme = theme_colors(template) if template else {}
        # 슬라이드 표기용 별칭도 해석되도록 (tx2 == dk2 등)
        for a, b in THEME_ALIAS.items():
            if b in self.theme:
                self.theme.setdefault(a, self.theme[b])
        self.base_n = len(self.prs.slides._sldIdLst)   # 원본 장표 수
        self.layout_name = layout
        self.overflows = []
        self.TREF = {}
        self.T = dict(TOKENS)
        loaded = load_design(self.design_path)
        # DESIGN.md 가 선언한 테마 팔레트 — 템플릿이 없을 때(모드 A) 이 값으로 해석한다
        declared = {k[len("__theme_"):]: v for k, v in loaded.items()
                    if k.startswith("__theme_")}
        if declared:
            for k, v in declared.items():
                self.theme.setdefault(k, v)
            for a, b in THEME_ALIAS.items():
                if b in self.theme:
                    self.theme.setdefault(a, self.theme[b])
        self.T.update({k: v for k, v in loaded.items()
                       if not k.startswith("__theme_")})
        if tokens:
            self.T.update(tokens)                      # 호출부 지정이 최우선
        self._resolve_theme_refs()
        self.page = 0

    def _resolve_theme_refs(self):
        self.TREF = {}
        """DESIGN.md 의 `theme:accent3` 같은 값을 대상 파일 테마색으로 치환."""
        miss = []
        for k, v in list(self.T.items()):
            if not (isinstance(v, str) and v.lower().startswith("theme:")):
                continue
            ref = v.split(":", 1)[1].strip()
            name, _, var = ref.partition("/")
            hexv = self.theme.get(name.strip())
            if not hexv:
                miss.append((k, ref))
                self.T[k] = TOKENS.get(k, "808080")
                continue
            var = var.strip().lower()
            if var:
                if var not in THEME_VARIANT:
                    miss.append((k, ref))
                    self.T[k] = hexv
                    continue
                hexv = _lum(hexv, *THEME_VARIANT[var])
            self.T[k] = hexv
            nm = name.strip()
            self.TREF[k] = (SCHEME_NAME.get(nm, nm), var)
        if miss:
            print("[테마 참조 미해결] %s — 기본값으로 대체했습니다. "
                  "변주는 light80/light60/light40/dark25/dark50 만 가능합니다."
                  % ", ".join("%s=theme:%s" % m for m in miss))

    def layouts(self):
        """대상 파일이 가진 레이아웃 이름 목록."""
        return [l.name for l in self.prs.slide_layouts]

    def _find_layout(self, name):
        for l in self.prs.slide_layouts:
            if l.name == name:
                return l
        return None

    # ── 저수준 ────────────────────────────────────────────────────
    def _blank(self):
        lay = self.prs.slide_layouts[6] if len(self.prs.slide_layouts) > 6 else self.prs.slide_layouts[-1]
        return self.prs.slides.add_slide(lay)

    @staticmethod
    def _set_adj(shape, names_vals):
        """prstGeom 의 adj 값을 원본과 동일하게 강제한다."""
        geom = shape._element.spPr.find(qn('a:prstGeom'))
        if geom is None:
            return
        av = geom.find(qn('a:avLst'))
        if av is None:
            av = etree.SubElement(geom, qn('a:avLst'))
        for gd in av.findall(qn('a:gd')):
            av.remove(gd)
        for name, val in names_vals:
            gd = etree.SubElement(av, qn('a:gd'))
            gd.set('name', name); gd.set('fmla', 'val %d' % val)

    @staticmethod
    def _adj_for(radius_in, w, h):
        """절대 반경(inch) -> prstGeom adj 값. 도형이 작으면 pill로 수렴."""
        return int(min(50000, max(0, radius_in / max(min(w, h), 0.01) * 100000)))

    @staticmethod
    def _autofit(tf, scale=1.0):
        """PowerPoint 가 편집 시에도 자동 축소하도록 normAutofit 지정."""
        try:
            from pptx.oxml.ns import qn
            bp = tf._txBody.find(qn('a:bodyPr'))
            for tagn in ('a:normAutofit', 'a:spAutoFit', 'a:noAutofit'):
                el = bp.find(qn(tagn))
                if el is not None:
                    bp.remove(el)
            na = bp.makeelement(qn('a:normAutofit'), {})
            if scale < 1.0:
                na.set('fontScale', str(int(scale * 100000)))
                na.set('lnSpcReduction', '10000')
            bp.append(na)
        except Exception:
            pass

    @staticmethod
    def _tag(shape, role):
        """도형 이름에 역할을 심는다 — PM이 색을 바꿔도 이름은 남아
        extract_design.py 가 역할별 색을 정확히 되읽을 수 있다."""
        if not role:
            return
        try:
            shape._element.nvSpPr.cNvPr.set("name", "AIGEN:" + role)
        except Exception:
            pass

    def box(self, sl, x, y, w, h, kind="rect", fill=None, line=None, lw=1.0,
            radius=None, role=None):
        """kind: rect(직각) / card(라운드) / card_head(위만 라운드) /
                 band(직각 라벨 밴드) / pill(완전 pill)"""
        r = R_CARD_IN if radius is None else radius
        a = self._adj_for(r, w, h)
        spec = {
            "rect":      (MSO_SHAPE.RECTANGLE, []),
            "band":      (MSO_SHAPE.RECTANGLE, []),
            "card":      (MSO_SHAPE.ROUNDED_RECTANGLE, [("adj", a)]),
            "card_head": (MSO_SHAPE.ROUND_2_SAME_RECTANGLE,
                          [("adj1", a), ("adj2", 0)]),
            "pill":      (MSO_SHAPE.ROUNDED_RECTANGLE, [("adj", R_PILL)]),
            "chevron":   (MSO_SHAPE.PENTAGON, []),          # homePlate — 단계 헤더
            "oval":      (MSO_SHAPE.OVAL, []),
        }[kind]
        s = sl.shapes.add_shape(spec[0], Inches(x), Inches(y), Inches(w), Inches(h))
        if spec[1]:
            self._set_adj(s, spec[1])
        if fill:
            s.fill.solid(); s.fill.fore_color.rgb = C(fill, self.T)
        else:
            s.fill.background()
        if line:
            s.line.color.rgb = C(line, self.T); s.line.width = Pt(lw)
        else:
            s.line.fill.background()
        s.shadow.inherit = False
        spPr = s._element.spPr
        if fill:
            self._theme_swap(spPr, fill)
        if line:
            self._theme_swap(spPr.find(qn("a:ln")), line)
        self._tag(s, role or (fill if isinstance(fill, str) else None))
        return s

    def _scheme_el(self, token):
        """theme: 참조 토큰이면 <a:schemeClr> 엘리먼트를 만든다."""
        # 템플릿이 없으면 이 파일의 테마는 python-pptx 기본 테마다.
        # schemeClr 로 쓰면 엉뚱한 색으로 해석되므로 계산된 HEX 를 그대로 쓴다.
        if not self.template:
            return None
        ref = self.TREF.get(token) if isinstance(token, str) else None
        if not ref:
            return None
        name, var = ref
        mods = "".join('<a:%s val="%d"/>' % (k, v)
                       for k, v in THEME_XML.get(var, []))
        return etree.fromstring(
            '<a:schemeClr xmlns:a="http://schemas.openxmlformats.org/'
            'drawingml/2006/main" val="%s">%s</a:schemeClr>' % (name, mods))

    def _theme_swap(self, host, token):
        """host 의 직속 solidFill 안 srgbClr 를 schemeClr 로 바꾼다.
           → 테마색을 바꾸면 이미 만든 장표도 함께 따라온다 (원본 장표와 동일 표기)."""
        if host is None:
            return
        el = self._scheme_el(token)
        if el is None:
            return
        sf = host.find(qn("a:solidFill"))
        if sf is None:
            return
        srgb = sf.find(qn("a:srgbClr"))
        if srgb is not None:
            sf.replace(srgb, el)

    def _grad(self, shape, c_from, c_to, ang=0):
        """좌→우 선형 그라데이션(ang=0). 원본 실측: <a:lin ang="0">."""
        spPr = shape._element.spPr
        for tag in ("a:solidFill", "a:noFill", "a:gradFill", "a:blipFill",
                    "a:pattFill", "a:grpFill"):
            el = spPr.find(qn(tag))
            if el is not None:
                spPr.remove(el)
        def stop(tok, pos):
            ref = self.TREF.get(tok) if self.template else None
            if ref:
                name, var = ref
                mods = "".join('<a:%s val="%d"/>' % (k, v)
                               for k, v in THEME_XML.get(var, []))
                body = '<a:schemeClr val="%s">%s</a:schemeClr>' % (name, mods)
            else:
                body = '<a:srgbClr val="%s"/>' % str(C(tok, self.T))
            return '<a:gs pos="%d">%s</a:gs>' % (pos, body)
        xml = (
            '<a:gradFill xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"'
            ' rotWithShape="1"><a:gsLst>%s%s</a:gsLst>'
            '<a:lin ang="%d" scaled="0"/></a:gradFill>'
            % (stop(c_from, 0), stop(c_to, 100000), ang * 60000))
        frag = etree.fromstring(xml)
        ln = spPr.find(qn("a:ln"))
        if ln is not None:
            ln.addprevious(frag)
        else:
            spPr.append(frag)
        return shape

    def grad_box(self, sl, x, y, w, h, kind="rect", c_from="GRAD_FROM",
                 c_to="GRAD_TO", ang=0, **kw):
        sh = self.box(sl, x, y, w, h, kind=kind, fill=None, **kw)
        return self._grad(sh, c_from, c_to, ang)

    def _has_grad(self):
        a, b = self.T.get("GRAD_FROM"), self.T.get("GRAD_TO")
        return bool(a and b and a != b)

    def line(self, sl, x, y, w=None, h=None, color="LINE", lw=0.75):
        """가로선(h 생략) 또는 세로선(w 생략). lw 두께 pt."""
        ww = w if w is not None else Pt(lw) / Inches(1)
        hh = h if h is not None else Pt(lw) / Inches(1)
        sh = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y),
                                 Inches(max(ww, 0.01)), Inches(max(hh, 0.01)))
        sh.fill.solid(); sh.fill.fore_color.rgb = C(color, self.T)
        self._theme_swap(sh._element.spPr, color)
        sh.line.fill.background(); sh.shadow.inherit = False
        return sh

    @staticmethod
    def _tw(ch):
        """글자 1개의 상대 폭 (em). 한글/전각 1.0, 영숫자 0.52, 공백 0.28."""
        o = ord(ch)
        if ch == " ":
            return 0.28
        if o > 0x1100:          # 한글·전각기호·CJK
            return 1.0
        return 0.52

    def _need_h(self, paras, size, w, space, ins_tb):
        """줄바꿈을 추정해 필요한 높이(inch)를 돌려준다."""
        avail_pt = max((w - 0) * 72.0, 1.0)
        lines = 0
        for para in paras:
            txt = "".join(t for t, _ in para)
            sizes = [ov.get("size", size) for _, ov in para] or [size]
            sz = max(sizes)
            width = sum(self._tw(c) * sz for c in txt)
            lines += max(1, int(width / avail_pt) + (1 if width % avail_pt else 0))
        return (lines * size * 1.22 * space) / 72.0 + ins_tb * 2

    def shape_text(self, shape, runs, size=SZ_BODY, font="FONT_BODY",
                   color="WHITE", bold=False, align="c", anchor="m",
                   space=1.0, italic=False, bullet=None, ins=None, fit=True):
        """이미 만든 도형 '안에' 텍스트를 넣는다.
           원본 실측: 하단 강조 바 5/5, 배지 33/36, 카드 헤더 7/11 이 도형 내부 텍스트.
           도형과 텍스트를 따로 두지 않는 것이 사내 표준이다."""
        li, ti = INS_STD if ins is None else ins
        w = Emu(shape.width).inches - li * 2
        h = Emu(shape.height).inches
        self._write_tf(shape.text_frame, runs, w, h, size, font, color, bold,
                       align, anchor, space, italic, bullet, (li, ti), fit)
        return shape

    def text(self, sl, x, y, w, h, runs, size=SZ_BODY, font="FONT_BODY",
             color="TEXT", bold=False, align="l", anchor="t", space=1.0,
             italic=False, bullet=None, ins=None, fit=True, tag=None,
             shift=True):
        """ins=(좌우, 상하) inch. None 이면 사내 표준(0.10 / 0.05).
           shift=True  — 주어진 x,y,w,h 를 '글자가 놓일 자리'로 보고
                         상자를 여백만큼 키운다. (컴포넌트 기본)
           shift=False — 주어진 값이 '상자 자체'의 실측 좌표일 때.
                         마스터 placeholder 를 재현하는 브레드크럼·페이지번호가 여기 해당.
           fit=True 면 넘칠 때 자동 축소 + PowerPoint autofit 지정 + 리포트."""
        li, ti = INS_STD if ins is None else ins
        if shift:
            tb = sl.shapes.add_textbox(Inches(x - li), Inches(y - ti),
                                       Inches(w + li * 2), Inches(h + ti * 2))
        else:
            tb = sl.shapes.add_textbox(Inches(x), Inches(y),
                                       Inches(w), Inches(h))
            w = w - li * 2
        self._write_tf(tb.text_frame, runs, w, h, size, font, color, bold,
                       align, anchor, space, italic, bullet, (li, ti), fit)
        return tb

    def _write_tf(self, tf, runs, w, h, size, font, color, bold,
                  align, anchor, space, italic, bullet, ins, fit):
        li, ti = ins if ins else (0.0, 0.0)
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(li)
        tf.margin_top = tf.margin_bottom = Inches(ti)
        tf.vertical_anchor = {"t": MSO_ANCHOR.TOP, "m": MSO_ANCHOR.MIDDLE,
                              "b": MSO_ANCHOR.BOTTOM}[anchor]
        paras = runs if isinstance(runs, list) else [runs]
        paras = [(p if isinstance(p, list) else [(p, {})]) for p in paras]
        scale = 1.0
        _all = "".join(t for pa in paras for t, _ in pa).strip()
        if fit and h > 0 and len(_all) > 3:   # 화살표·번호 등 1~3자는 제외
            need = self._need_h(paras, size, w - li * 2, space, ti)
            if need > h:
                scale = max(h / need, FIT_FLOOR)
                if need * FIT_FLOOR > h + 0.02:
                    self.overflows.append(
                        (self.page, round(need, 2), round(h, 2),
                         "".join(t for t, _ in paras[0])[:34]))
            if scale < 1.0:
                self._autofit(tf, scale)
        for idx, para in enumerate(paras):
            p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
            p.alignment = {"l": PP_ALIGN.LEFT, "c": PP_ALIGN.CENTER,
                           "r": PP_ALIGN.RIGHT}[align]
            p.line_spacing = space
            segs = para
            if bullet and idx >= 0:
                segs = [(bullet + " ", {"color": "ACCENT"})] + list(segs)
            for txt, ov in segs:
                r = p.add_run(); r.text = txt
                f = r.font
                f.name = self.T.get(ov.get("font", font), font)
                f.size = Pt(round(ov.get("size", size) * scale, 1))
                f.bold = ov.get("bold", bold)
                f.italic = ov.get("italic", italic)
                tok = ov.get("color", color)
                f.color.rgb = C(tok, self.T)
                self._theme_swap(r._r.find(qn("a:rPr")), tok)
        return tf

    def _hi(self, msg, hi):
        em = "MSG_HI" if self.T.get("MSG_HI") else "ACCENT"
        segs, rest = [], msg
        for term in sorted(hi or [], key=len, reverse=True):
            if term in rest:
                a, b = rest.split(term, 1)
                if a: segs.append((a, {}))
                segs.append((term, {"color": em}))
                rest = b
        segs.append((rest, {}))
        return segs

    # ── 공통 프레임 ───────────────────────────────────────────────
    def _bg(self, sl):
        """표지·목차·클로징 풀블리드 배경 (그라데이션 우선)."""
        if self._has_grad():
            self.grad_box(sl, 0, 0, SLIDE_W, SLIDE_H)
        else:
            self.box(sl, 0, 0, SLIDE_W, SLIDE_H, fill="DARK")

    def _footer_bar(self, sl, footer):
        """하단 결론 바. 도형 하나에 텍스트를 직접 넣는다(실측 5/5).
           GRAD_FROM/GRAD_TO 가 있으면 그라데이션, 없으면 단색."""
        fx, fy, fw, fh = FOOTER
        if self._has_grad():
            sh = self.grad_box(sl, fx, fy, fw, fh, kind="pill")
        else:
            sh = self.box(sl, fx, fy, fw, fh, kind="pill", fill="FOOTER_BG")
        # 원본과 EMU 단위까지 맞춘다 (1.05cm × 31.16cm)
        sh.left, sh.top, sh.width, sh.height = FOOTER_EMU
        self._set_adj(sh, [("adj", R_PILL)])
        self.shape_text(sh, footer, size=SZ_FOOTER, font="FONT_TITLE",
                        color="WHITE", bold=FOOTER_BOLD)

    def frame(self, sl, crumb_l="", crumb_r="", msg=None, msg_hi=None,
              footer=None, pageno=True, chrome=True):
        """chrome=False : 상단 밴드·브레드크럼·페이지번호를 그리지 않는다.
           (레이아웃이 이미 갖고 있을 때 — 템플릿 모드)"""
        if not chrome:
            if msg:
                base = ("MSG_TX" if self.T.get("MSG_TX") else "TEXT") if msg_hi else "ACCENT"
                self.text(sl, *MSG, [self._hi(msg, msg_hi)], size=SZ_MSG,
                          font="FONT_MSG", color=base, bold=True,
                          align="c", anchor="m")
            if footer:
                self._footer_bar(sl, footer)
            self.page += 1
            return
        self.box(sl, *BAND_TOP, kind="rect", fill="BAND_BG")
        if crumb_l:
            self.text(sl, *CRUMB_L, crumb_l, size=SZ_CRUMB, color="CRUMB_TX", anchor="m",
                      ins=INS_STD, shift=False)
        if crumb_r:
            self.text(sl, *CRUMB_R, crumb_r, size=SZ_CRUMB, color="CRUMB_TX", align="r",
                      anchor="m", ins=INS_STD, shift=False)
        if msg:
            # 실측(178건): 헤드 메시지는 '기본 텍스트색 + 강조 어구만 ACCENT' 혼합이
            # 표준(검정 시작 96 / ACCENT 시작 78). msg_hi 미지정 시에만 전체 ACCENT.
            base = ("MSG_TX" if self.T.get("MSG_TX") else "TEXT") if msg_hi else "ACCENT"
            self.text(sl, *MSG, [self._hi(msg, msg_hi)], size=SZ_MSG,
                      font="FONT_MSG", color=base, bold=True,
                      align="c", anchor="m")
        if footer:
            self._footer_bar(sl, footer)
        if pageno:
            self.page += 1
            self.text(sl, *PAGENO, str(self.page), size=10.5,
                      color="PAGENO_TX", align="r", anchor="m",
                      ins=INS_STD, shift=False)

    # ── 구조형 ────────────────────────────────────────────────────
    def cover(self, title_lines, quote="", wordmark="SK m&service",
              logo=None, obj="auto"):
        if obj == "auto":
            obj = self.brand_object
        sl = self._blank()
        self._bg(sl)
        if obj:
            sl.shapes.add_picture(obj, Inches(8.16), Inches(2.12), Inches(4.47), Inches(4.78))
        if logo:
            sl.shapes.add_picture(logo, Inches(0.64), Inches(0.56), Inches(0.86), Inches(0.86))
        self.text(sl, 0.76, 1.70, 7.41, 1.40, title_lines, size=28,
                  font="FONT_HEAD", color="WHITE", bold=True, space=1.15)
        if quote:
            self.text(sl, 0.70, 6.54, 7.93, 0.30, quote, size=12,
                      color="ACCENT_LT", italic=True)
        self.text(sl, 10.55, 6.43, 2.23, 0.41, wordmark, size=13,
                  font="FONT_TITLE", color="WHITE", bold=True, align="r", anchor="m")
        return sl

    def index(self, items, obj="auto", title="INDEX", sub=""):
        if obj == "auto":
            obj = self.brand_icon
        sl = self._blank()
        self._bg(sl)
        if obj:
            sl.shapes.add_picture(obj, Inches(8.46), Inches(2.31), Inches(4.87), Inches(4.87))
        self.text(sl, 1.07, 0.89, 5.2, 0.64, title, size=32,
                  font="FONT_HEAD", color="WHITE", bold=True)
        if sub:
            self.text(sl, 1.09, 1.62, 6.0, 0.34, sub, size=13, color="ACCENT_2")
        n = len(items)
        y0 = 2.30 if n <= 8 else 1.95
        rh = min(0.60, (6.40 - y0) / max(n, 1))
        for k, (no, name, pg) in enumerate(items):
            y = y0 + k * rh
            self.text(sl, 1.07, y, 0.54, rh, no, size=15, font="FONT_TITLE",
                      color="ACCENT_2", bold=True, anchor="m")
            segs = [(name, {"size": 14, "bold": True, "color": "WHITE"})]
            if pg:
                segs.append(("   " + pg, {"size": 10, "color": "TEXT_SUB_DARK"}))
            self.text(sl, 1.71, y, 6.2, rh, [segs], font="FONT_TITLE", anchor="m")
        return sl

    def divider(self, chapter, subs=None, obj="auto", dark=False):
        if obj == "auto":
            obj = self.brand_icon
        sl = self._blank()
        if dark:
            self._bg(sl)
        else:
            self.box(sl, 0, 0, SLIDE_W, SLIDE_H, fill="WHITE")
        if obj:
            sl.shapes.add_picture(obj, Inches(8.46), Inches(2.31), Inches(4.87), Inches(4.87))
        self.text(sl, 1.08, 0.89, 5.5, 0.70, chapter, size=32, font="FONT_HEAD",
                  color="WHITE" if dark else "ACCENT", bold=True)
        for k, (no, name) in enumerate(subs or []):
            n = len(subs)
            y0, hh = (5.39, 1.21) if n <= 3 else (4.60, 2.40)
            rh = hh / n
            y = y0 + k * rh
            self.text(sl, 1.08, y, 0.64, rh, no, size=14, font="FONT_TITLE",
                      color="ACCENT", bold=True, anchor="m")
            self.text(sl, 1.71, y, 4.2, rh, name, size=13,
                      color="WHITE" if dark else "TEXT", anchor="m")
        return sl

    def content(self, crumb_l, crumb_r, msg=None, msg_hi=None, footer=None):
        lay = self._find_layout(self.layout_name) if self.layout_name else None
        if lay is not None:
            sl = self.prs.slides.add_slide(lay)
            self._fill_crumbs(sl, crumb_l, crumb_r)
            self.frame(sl, msg=msg, msg_hi=msg_hi, footer=footer, chrome=False)
            return sl
        sl = self._blank()
        self.box(sl, 0, 0, SLIDE_W, SLIDE_H, fill="WHITE")
        self.frame(sl, crumb_l, crumb_r, msg, msg_hi, footer)
        return sl

    def _fill_crumbs(self, sl, crumb_l, crumb_r):
        """레이아웃 placeholder 에 브레드크럼을 넣는다.
           서식은 건드리지 않는다 — 마스터에서 상속되는 것이 맞다.
           우측(제목 ph)은 소제목, 좌측(본문 ph)은 대분류."""
        title, body = None, None
        for ph in sl.placeholders:
            t = str(ph.placeholder_format.type)
            if t.startswith("TITLE") or t.startswith("CENTER_TITLE"):
                title = ph
            elif t.startswith("BODY") or t.startswith("OBJECT"):
                if body is None:
                    body = ph
        if title is not None and crumb_r:
            title.text_frame.text = crumb_r
        if body is not None and crumb_l:
            body.text_frame.text = crumb_l
        for ph in (title, body):
            if ph is not None and not ph.text_frame.text.strip():
                ph._element.getparent().remove(ph._element)
        self._clone_slidenum(sl)

    @staticmethod
    def _clone_slidenum(sl):
        """python-pptx 는 슬라이드 번호 placeholder 를 복제하지 않는다.
           원본 장표에는 있으므로 레이아웃에서 그대로 복사해 넣는다."""
        import copy
        have = any(str(ph.placeholder_format.type).startswith("SLIDE_NUMBER")
                   for ph in sl.placeholders)
        if have:
            return
        for ph in sl.slide_layout.placeholders:
            if str(ph.placeholder_format.type).startswith("SLIDE_NUMBER"):
                sl.shapes._spTree.append(copy.deepcopy(ph._element))
                return

    # ── 카드 (사내 표준 구조: 헤더 + 섹션밴드 + 본문) ──────────────
    def card(self, sl, x, y, w, h, title, subtitle="", sections=()):
        """sections = [(라벨, [본문 줄...]), ...]"""
        self.box(sl, x, y, w, h, kind="card", line="CARD_BORDER", lw=1.0)
        hd = self.box(sl, x - 0.01, y, w + 0.01, CARD_HEAD_H,
                      kind="card_head", fill="CARD_HEAD")
        if subtitle:
            self.shape_text(hd, [[(title, {"size": SZ_CARD_TITLE, "bold": True})],
                                 [(subtitle, {"size": SZ_CARD_SUB})]],
                            font="FONT_TITLE", color="WHITE", space=1.15)
        else:
            self.shape_text(hd, title, size=SZ_CARD_TITLE, font="FONT_TITLE",
                            color="WHITE", bold=True)
        n = max(len(sections), 1)
        pitch = (h - CARD_HEAD_H - 0.01 - CARD_TAIL) / n
        for k, (label, lines) in enumerate(sections):
            by = y + CARD_HEAD_H + 0.01 + k * pitch
            bd = self.box(sl, x, by, w, CARD_BAND_H, kind="band", fill="BAND")
            self.shape_text(bd, "▪ " + label, size=SZ_BAND, font="FONT_TITLE",
                            color="TEXT", align="l", ins=(CARD_PAD, 0.0))
            ty = by + BAND_TO_BODY
            self.text(sl, x + CARD_PAD, ty, w - CARD_PAD * 2,
                      pitch - BAND_TO_BODY - 0.06,
                      [[(ln, {})] for ln in lines], size=SZ_BODY,
                      color="TEXT", space=1.35, bullet="✓")

    def cards(self, sl, items, y=BODY_Y, h=BODY_H, cols=None):
        """items = [dict(title=, subtitle=, sections=[(라벨,[줄...])]), ...]"""
        n = cols or len(items)
        xs, w = GRID[min(max(n, 2), 6)]
        for k, it in enumerate(items[:n]):
            self.card(sl, xs[k], y, w, h, it.get("title", ""),
                      it.get("subtitle", ""), it.get("sections", ()))

    # ── 프로세스 ──────────────────────────────────────────────────
    def steps(self, sl, labels, y=BODY_Y, h=1.60):
        """labels = [(단계 라벨, 설명), ...]"""
        n = len(labels)
        xs, w = GRID[min(max(n, 2), 6)]
        for k, (cap, body) in enumerate(labels):
            x = xs[k]
            self.box(sl, x, y, w, h, kind="card", line="CARD_BORDER")
            hd = self.box(sl, x - 0.01, y, w + 0.01, 0.47,
                          kind="card_head", fill="CARD_HEAD")
            self.shape_text(hd, cap, size=SZ_BAND, font="FONT_TITLE",
                            color="WHITE", bold=True)
            self.text(sl, x + CARD_PAD, y + 0.60, w - CARD_PAD * 2, h - 0.72,
                      body, size=12, color="TEXT", space=1.25)
            if k < n - 1:
                gx = x + w
                self.text(sl, gx, y + h / 2 - 0.20, xs[k + 1] - gx, 0.40, "›",
                          size=20, font="FONT_TITLE", color="TEXT_SUB",
                          bold=True, align="c", anchor="m")

    def two_panel(self, sl, left, right, y=BODY_Y, h=BODY_H,
                  l_label="AS-IS", r_label="TO-BE"):
        """left/right = dict(title=, sections=[(라벨,[줄...])])"""
        xs, w = GRID[2]
        for x, it, lab, head in [(xs[0], left, l_label, "CARD_HEAD"),
                                 (xs[1], right, r_label, "DARK")]:
            self.box(sl, x, y, w, h, kind="card", line="CARD_BORDER")
            hd = self.box(sl, x - 0.01, y, w + 0.01, CARD_HEAD_H,
                          kind="card_head", fill=head)
            self.shape_text(hd, [[(lab, {"size": SZ_CARD_SUB})],
                                 [(it.get("title", ""), {"size": SZ_CARD_TITLE, "bold": True})]],
                            font="FONT_TITLE", color="WHITE", space=1.15)
            n = max(len(it.get("sections", ())), 1)
            pitch = (h - CARD_HEAD_H - 0.01 - CARD_TAIL) / n
            for k, (label, lines) in enumerate(it.get("sections", ())):
                by = y + CARD_HEAD_H + 0.01 + k * pitch
                bd = self.box(sl, x, by, w, CARD_BAND_H, kind="band", fill="BAND")
                self.shape_text(bd, "▪ " + label, size=SZ_BAND,
                                font="FONT_TITLE", color="TEXT", align="l",
                                ins=(CARD_PAD, 0.0))
                self.text(sl, x + CARD_PAD, by + BAND_TO_BODY, w - CARD_PAD * 2,
                          pitch - BAND_TO_BODY - 0.06,
                          [[(ln, {})] for ln in lines], size=SZ_BODY,
                          color="TEXT", space=1.35, bullet="✓")
        self.text(sl, xs[0] + w, y + h / 2 - 0.20, xs[1] - xs[0] - w, 0.40, "▶",
                  size=18, font="FONT_TITLE", color="ACCENT", align="c", anchor="m")

    # ── 표 ────────────────────────────────────────────────────────
    def table(self, sl, header, rows, x=0.54, y=BODY_Y, w=12.26, h=None,
              key_col=True):
        nr, nc = len(rows) + 1, len(header)
        avail = (CONTENT[1] + CONTENT[3]) - y
        rh = max(0.30, min(0.56, avail / nr))
        h = h or min(avail, nr * rh)
        g = sl.shapes.add_table(nr, nc, Inches(x), Inches(y),
                                Inches(w), Inches(h)).table
        for r in g.rows:
            r.height = Inches(rh)
        def style(cell, txt, fill, color, size, bold, align):
            cell.text = str(txt)
            cell.fill.solid(); cell.fill.fore_color.rgb = C(fill, self.T)
            self._theme_swap(cell._tc.find(qn("a:tcPr")), fill)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            for p in cell.text_frame.paragraphs:
                p.alignment = align
                for r in p.runs:
                    r.font.size = Pt(size); r.font.bold = bold
                    r.font.name = self.T["FONT_BODY"]
                    r.font.color.rgb = C(color, self.T)
                    self._theme_swap(r._r.find(qn("a:rPr")), color)
        for c, t in enumerate(header):
            style(g.cell(0, c), t, "TABLE_HEAD", "WHITE",
                  SZ_TABLE_HEAD, True, PP_ALIGN.CENTER)
        for ri, row in enumerate(rows, start=1):
            for c, t in enumerate(row):
                is_key = key_col and c == 0
                style(g.cell(ri, c), t,
                      "TABLE_KEY" if is_key else "WHITE",
                      "TABLE_KEY_TX" if is_key else "TEXT",
                      SZ_TABLE_BODY, is_key,
                      PP_ALIGN.CENTER if is_key else PP_ALIGN.LEFT)
        return g

    # ── 실적 / 화면시안 ───────────────────────────────────────────
    def reference(self, sl, name, period, tags, summary, bullets, shots=()):
        self.text(sl, 0.60, 1.30, 4.60, 0.80, name, size=18, font="FONT_HEAD",
                  color="TEXT", bold=True, space=1.15)
        self.box(sl, 0.60, 2.20, 1.90, 0.32, kind="pill", fill="ACCENT")
        self.text(sl, 0.60, 2.20, 1.90, 0.32, period, size=10, font="FONT_TITLE",
                  color="WHITE", bold=True, align="c", anchor="m")
        if tags:
            self.text(sl, 0.60, 2.65, 4.60, 0.24, "  ".join("#" + t for t in tags),
                      size=9, color="TEXT_SUB")
        self.text(sl, 0.60, 3.05, 4.60, 0.60, summary, size=12,
                  font="FONT_TITLE", color="ACCENT", bold=True, space=1.2)
        self.text(sl, 0.60, 3.75, 4.60, 2.70, [[(b, {})] for b in bullets],
                  size=11, color="TEXT", space=1.35, bullet="·")
        if shots:
            xs, w = ([5.60, 9.20], 3.40) if len(shots) <= 2 else ([5.60, 8.05, 10.50], 2.30)
            for k, img in enumerate(shots[:len(xs)]):
                sl.shapes.add_picture(img, Inches(xs[k]), Inches(1.40), Inches(w))

    def screen(self, sl, mockup, insights):
        if mockup:
            sl.shapes.add_picture(mockup, Inches(0.54), Inches(1.70), Inches(7.30))
        for k, (t, d) in enumerate(insights[:4]):
            y = 1.70 + k * 1.35
            self.box(sl, 8.10, y, 4.66, 1.10, kind="card", line="CARD_BORDER")
            self.box(sl, 8.10, y, 4.66, 0.40, kind="card_head", fill="CARD_HEAD")
            self.text(sl, 8.10 + CARD_PAD, y, 4.66 - CARD_PAD * 2, 0.40, t,
                      size=12, font="FONT_TITLE", color="WHITE", bold=True, anchor="m")
            self.text(sl, 8.10 + CARD_PAD, y + 0.50, 4.66 - CARD_PAD * 2, 0.54,
                      d, size=11, color="TEXT", space=1.2)


    # ── L-23 중앙 집중형 ──────────────────────────────────────────
    def center_focus(self, sl, core, items, y=BODY_Y, h=BODY_H, inbound=True):
        """core = (제목, 부제) · items = [(라벨, 설명), ...] 4~6개를 좌우 대칭 배치"""
        cw, ch = 2.90, 1.90
        cx = (SLIDE_W - cw) / 2
        cy = y + (h - ch) / 2
        self.box(sl, cx, cy, cw, ch, kind="card", fill="DARK")
        self.text(sl, cx, cy + 0.30, cw, ch - 0.60,
                  [[(core[0], {"size": SZ_CARD_TITLE, "bold": True})]] +
                  ([[(core[1], {"size": SZ_CARD_SUB})]] if len(core) > 1 and core[1] else []),
                  font="FONT_TITLE", color="WHITE", align="c", anchor="m", space=1.2)
        n = len(items)
        left, right = items[:(n + 1) // 2], items[(n + 1) // 2:]
        bw, bh = 2.90, 1.00
        for side, group, bx in (("L", left, 0.53), ("R", right, SLIDE_W - 0.53 - bw)):
            if not group:
                continue
            gap = (h - len(group) * bh) / (len(group) + 1)
            for k, (label, desc) in enumerate(group):
                by = y + gap + k * (bh + gap)
                self.box(sl, bx, by, bw, bh, kind="card", line="CARD_BORDER")
                self.box(sl, bx - 0.01, by, bw + 0.01, 0.36, kind="card_head", fill="CARD_HEAD")
                self.text(sl, bx + CARD_PAD, by, bw - CARD_PAD * 2, 0.36, label,
                          size=11, font="FONT_TITLE", color="WHITE", bold=True, anchor="m")
                if desc:
                    self.text(sl, bx + CARD_PAD, by + 0.44, bw - CARD_PAD * 2, bh - 0.50,
                              desc, size=SZ_DETAIL, color="TEXT", space=1.25)
                ax = (bx + bw + 0.10) if side == "L" else (cx + cw + 0.10)
                aw = (cx - bx - bw - 0.20) if side == "L" else (bx - cx - cw - 0.20)
                mark = "▶" if (side == "L") == bool(inbound) else "◀"
                if aw > 0.15:
                    self.text(sl, ax, by + bh / 2 - 0.16, aw, 0.32, mark, size=13,
                              font="FONT_TITLE", color="ACCENT", align="c", anchor="m")

    # ── L-24 플로우 / 스윔레인 ────────────────────────────────────
    def swimlane(self, sl, lanes, y=BODY_Y, h=BODY_H):
        """lanes = [(레인명, [단계 문구, ...]), ...] — 세로 스택 + 레인 간 화살표"""
        n = len(lanes)
        xs, w = GRID[min(max(n, 2), 6)]
        for k, (name, steps) in enumerate(lanes):
            x = xs[k]
            self.box(sl, x, y, w, h, kind="card", line="CARD_BORDER")
            hd = self.box(sl, x - 0.01, y, w + 0.01, 0.47,
                          kind="card_head", fill="CARD_HEAD")
            self.shape_text(hd, name, size=SZ_BAND, font="FONT_TITLE",
                            color="WHITE", bold=True)
            m = len(steps)
            if not m:
                continue
            avail = h - 0.62
            bh = min(0.90, (avail - (m - 1) * 0.28) / m)
            for j, step in enumerate(steps):
                by = y + 0.58 + j * (bh + 0.28)
                self.box(sl, x + CARD_PAD, by, w - CARD_PAD * 2, bh,
                         kind="card", fill="BAND", radius=0.10)
                self.text(sl, x + CARD_PAD + 0.10, by, w - CARD_PAD * 2 - 0.20, bh,
                          step, size=SZ_DETAIL, color="TEXT", align="c",
                          anchor="m", space=1.2)
                if j < m - 1:
                    self.text(sl, x + w / 2 - 0.20, by + bh, 0.40, 0.28, "▼",
                              size=10, font="FONT_TITLE", color="TEXT_SUB",
                              align="c", anchor="m")
            if k < n - 1:
                gx = x + w
                self.text(sl, gx, y + h / 2 - 0.20, xs[k + 1] - gx, 0.40, "›",
                          size=20, font="FONT_TITLE", color="TEXT_SUB",
                          bold=True, align="c", anchor="m")

    # ── L-32 일정 / 간트 ──────────────────────────────────────────
    def gantt(self, sl, periods, rows, y=BODY_Y, milestones=()):
        """periods = ['1월','2월',...] · rows = [(구분, 작업명, 시작칸, 칸수, 단계레벨), ...]
           시작칸은 0-base. 단계레벨 0~2 는 ACCENT 명도 변주."""
        x0 = 0.54
        key_w, task_w = GANTT_KEY_W, GANTT_TASK_W
        bar_x = x0 + key_w + task_w
        bar_w = CONTENT[0] + CONTENT[2] - bar_x
        cw = bar_w / max(len(periods), 1)
        # 월 헤더
        for hx, hw, ht in ((x0, key_w, "구분"), (x0 + key_w, task_w, "주요 과업")):
            self.box(sl, hx, y, hw, GANTT_HEAD_H, kind="rect", fill="TABLE_HEAD",
                     line="WHITE", lw=0.75)
            self.text(sl, hx, y, hw, GANTT_HEAD_H, ht, size=SZ_TABLE_HEAD,
                      font="FONT_TITLE", color="WHITE", bold=True, align="c", anchor="m")
        for i, pname in enumerate(periods):
            self.box(sl, bar_x + i * cw, y, cw, GANTT_HEAD_H, kind="rect",
                     fill="TABLE_HEAD", line="WHITE", lw=0.75)
            self.text(sl, bar_x + i * cw, y, cw, GANTT_HEAD_H, pname, size=SZ_TABLE_HEAD,
                      font="FONT_TITLE", color="WHITE", bold=True, align="c", anchor="m")
        # 행
        top = y + GANTT_HEAD_H
        avail = (CONTENT[1] + CONTENT[3]) - top
        rh = max(0.34, min(0.56, avail / max(len(rows), 1)))
        tones = ["ACCENT", "ACCENT_2", "CARD_HEAD"]
        for j, row in enumerate(rows):
            key, task, start, span = row[0], row[1], row[2], row[3]
            level = row[4] if len(row) > 4 else 0
            ry = top + j * rh
            self.box(sl, x0, ry, key_w, rh, kind="rect", fill="BAND",
                     line="WHITE", lw=0.75)
            self.text(sl, x0 + 0.06, ry, key_w - 0.12, rh, key,
                      size=SZ_TABLE_BODY, font="FONT_TITLE", color="TEXT",
                      bold=True, align="c", anchor="m")
            self.box(sl, x0 + key_w, ry, task_w, rh, kind="rect",
                     fill="WHITE", line="LINE", lw=0.75)
            self.text(sl, x0 + key_w + 0.10, ry, task_w - 0.20, rh, task,
                      size=SZ_TABLE_BODY, color="TEXT", anchor="m")
            for i in range(len(periods)):
                self.box(sl, bar_x + i * cw, ry, cw, rh, kind="rect",
                         line="LINE", lw=0.75)
            bx = bar_x + start * cw + 0.05
            bw = max(span * cw - 0.10, 0.15)
            self.box(sl, bx, ry + (rh - GANTT_BAR_H) / 2, bw, GANTT_BAR_H,
                     kind="pill", fill=tones[min(level, 2)])
            if span >= 2:
                self.text(sl, bx, ry + (rh - GANTT_BAR_H) / 2, bw, GANTT_BAR_H,
                          "%d개월" % span, size=8, font="FONT_CAPTION",
                          color="WHITE", align="c", anchor="m")
        for (label, idx) in milestones:
            mx = bar_x + (idx + 0.5) * cw
            self.text(sl, mx - 0.60, y - 0.30, 1.20, 0.28, "◆ " + label, size=8,
                      font="FONT_CAPTION", color="ACCENT", align="c", anchor="m")

    # ── L-33 KPI 대시보드 ─────────────────────────────────────────
    def kpi(self, sl, tiles, y=BODY_Y, h=1.20):
        """tiles = [(숫자, 단위, 라벨), ...] 3~5개. 실측 숫자 24~28pt."""
        n = len(tiles)
        xs, w = GRID[min(max(n, 2), 6)]
        for k, t in enumerate(tiles[:n]):
            num, unit, label = (t + ("",) * 3)[:3]
            x = xs[k]
            self.box(sl, x, y, w, h, kind="card", line="CARD_BORDER")
            self.text(sl, x, y + 0.14, w, 0.50,
                      [[(str(num), {"size": 24, "bold": True, "color": "ACCENT"}),
                        (" " + unit if unit else "", {"size": 12, "color": "TEXT_SUB"})]],
                      font="FONT_HEAD", align="c", anchor="m")
            self.text(sl, x, y + 0.70, w, 0.36, label, size=SZ_DETAIL,
                      color="TEXT", align="c", anchor="m")

    # ── L-41 시스템 구성도 ────────────────────────────────────────
    def architecture(self, sl, tiers, y=BODY_Y, h=BODY_H, chevron=False):
        """tiers = [(계층명, [박스 문구, ...]), ...] — 계층 밴드 + 균등 박스"""
        n = len(tiers)
        gap = 0.15
        th = (h - (n - 1) * gap) / n
        for k, (tier, boxes) in enumerate(tiers):
            ty = y + k * (th + gap)
            self.box(sl, 0.54, ty, CONTENT[2], th, kind="card", line="CARD_BORDER")
            head_kind = "chevron" if chevron else "card_head"
            self.box(sl, 0.54, ty, 1.40, ARCH_HEAD_H, kind=head_kind, fill="CARD_HEAD")
            self.text(sl, 0.54, ty, 1.30, ARCH_HEAD_H, tier, size=10,
                      font="FONT_TITLE", color="WHITE", bold=True, align="c", anchor="m")
            m = len(boxes)
            if not m:
                continue
            inner_x = 0.54 + 1.55
            inner_w = CONTENT[2] - 1.55 - 0.15
            bw = (inner_w - (m - 1) * 0.14) / m
            bh = th - 0.24
            for j, label in enumerate(boxes):
                bx = inner_x + j * (bw + 0.14)
                self.box(sl, bx, ty + 0.12, bw, bh, kind="card",
                         fill="BAND", radius=0.08)
                self.text(sl, bx + 0.08, ty + 0.12, bw - 0.16, bh, label,
                          size=SZ_DETAIL, color="TEXT", align="c", anchor="m", space=1.2)
            if k < n - 1:
                self.text(sl, SLIDE_W / 2 - 0.20, ty + th - 0.02, 0.40, gap + 0.04, "▼",
                          size=9, font="FONT_TITLE", color="ACCENT",
                          align="c", anchor="m")

    # ── L-53 인력 프로필 ──────────────────────────────────────────
    def profiles(self, sl, people, y=PROFILE_CARD_Y, h=PROFILE_CARD_H):
        """people = [dict(name=, role=, tags=[], history=[], photo=None), ...] 4~5인"""
        n = len(people)
        if n == 4:
            xs, w = [0.53, 3.62, 6.71, 9.80], 3.00      # 실측(TAKA p17)
        else:
            xs, w = GRID[min(max(n, 2), 6)]
        for k, p in enumerate(people[:n]):
            x = xs[k]
            self.box(sl, x, y, w, h, kind="card", line="CARD_BORDER")
            pcx = x + (w - PROFILE_PHOTO) / 2
            if p.get("photo"):
                sl.shapes.add_picture(p["photo"], Inches(pcx), Inches(PROFILE_PHOTO_Y),
                                      Inches(PROFILE_PHOTO), Inches(PROFILE_PHOTO))
            else:
                self.box(sl, pcx, PROFILE_PHOTO_Y, PROFILE_PHOTO, PROFILE_PHOTO,
                         kind="oval", fill="BAND", line="CARD_BORDER")
                self.text(sl, pcx, PROFILE_PHOTO_Y, PROFILE_PHOTO, PROFILE_PHOTO,
                          p.get("name", "")[:1], size=20, font="FONT_HEAD",
                          color="CARD_HEAD", bold=True, align="c", anchor="m")
            self.text(sl, x, PROFILE_PHOTO_Y + PROFILE_PHOTO + 0.04, w, 0.30,
                      p.get("name", ""), size=14, font="FONT_TITLE", color="TEXT",
                      bold=True, align="c", anchor="m")
            self.text(sl, x + 0.10, PROFILE_PHOTO_Y + PROFILE_PHOTO + 0.38, w - 0.20, 0.28,
                      p.get("role", ""), size=SZ_BAND, font="FONT_TITLE",
                      color="ACCENT", bold=True, align="c", anchor="m")
            ty = PROFILE_PHOTO_Y + PROFILE_PHOTO + 0.70
            if p.get("tags"):
                self.text(sl, x + 0.10, ty, w - 0.20, 0.24,
                          "  ".join("#" + t for t in p["tags"]), size=8,
                          font="FONT_CAPTION", color="TEXT_SUB", align="c")
                ty += 0.30
            bd = self.box(sl, x, ty, w, CARD_BAND_H, kind="band", fill="BAND")
            self.shape_text(bd, "▪ 핵심 수행 이력", size=SZ_BAND,
                            font="FONT_TITLE", color="TEXT", align="l",
                            ins=(CARD_PAD, 0.0))
            self.text(sl, x + CARD_PAD, ty + 0.52, w - CARD_PAD * 2,
                      (y + h) - (ty + 0.62),
                      [[(t, {})] for t in p.get("history", [])], size=SZ_DETAIL,
                      color="TEXT", space=1.30, bullet="·")

    # ── L-54 조직도 ───────────────────────────────────────────────
    def orgchart(self, sl, root, branches, y=BODY_Y, right_panel=None):
        """root = '전체 PM' · branches = [(팀명, [구성원, ...]), ...]"""
        area_w = (CONTENT[2] - 4.90) if right_panel else CONTENT[2]
        rw = 2.50
        rx = 0.54 + (area_w - rw) / 2
        self.box(sl, rx, y, rw, ORG_NODE_H, kind="card", fill="DARK")
        self.text(sl, rx, y, rw, ORG_NODE_H, root, size=SZ_BAND, font="FONT_TITLE",
                  color="WHITE", bold=True, align="c", anchor="m")
        n = len(branches)
        if not n:
            return
        gap = 0.16
        bw = (area_w - (n - 1) * gap) / n
        by = y + ORG_NODE_H + 0.42
        self.line(sl, rx + rw / 2 - 0.01, y + ORG_NODE_H, 0.02, 0.42, color="TEXT_SUB")
        for k, (team, members) in enumerate(branches):
            bx = 0.54 + k * (bw + gap)
            self.box(sl, bx, by, bw, ORG_NODE_H, kind="card", fill="CARD_HEAD")
            self.text(sl, bx, by, bw, ORG_NODE_H, team, size=11, font="FONT_TITLE",
                      color="WHITE", bold=True, align="c", anchor="m")
            self.line(sl, bx + bw / 2 - 0.01, by - 0.22, 0.02, 0.22, color="TEXT_SUB")
            my = by + ORG_NODE_H + 0.16
            for j, mem in enumerate(members):
                mh = 0.40
                self.box(sl, bx + 0.10, my + j * (mh + 0.10), bw - 0.20, mh,
                         kind="card", fill="BAND", radius=0.08)
                self.text(sl, bx + 0.20, my + j * (mh + 0.10), bw - 0.40, mh, mem,
                          size=SZ_DETAIL, color="TEXT", align="c", anchor="m")
        if right_panel:
            header, rows = right_panel
            self.table(sl, header, rows, x=0.54 + area_w + 0.30, y=y,
                       w=CONTENT[2] - area_w - 0.30)

    # ── 단계 헤더 행 (오각형, 실측 46회) ──────────────────────────
    def chevron_row(self, sl, labels, y=BODY_Y, h=ARCH_HEAD_H, highlight_last=True):
        """labels = ['1단계', '2단계', ...] — homePlate 오각형 연결 헤더"""
        n = len(labels)
        gap = 0.06
        w = (CONTENT[2] - (n - 1) * gap) / n
        for k, label in enumerate(labels):
            x = 0.54 + k * (w + gap)
            fill = "DARK" if (highlight_last and k == n - 1) else "BAND"
            col = "WHITE" if fill == "DARK" else "TEXT"
            cv = self.box(sl, x, y, w, h, kind="chevron", fill=fill)
            self.shape_text(cv, label, size=SZ_BODY, font="FONT_TITLE",
                            color=col, bold=True, ins=(0.16, 0.0))

    # ══════════════════════════════════════════════════════════════
    #  자유 조합(컴포넌트) 모드
    #  L-xx 레이아웃에 없는 구조를 만들 때 쓴다. 좌표는 Area 가 계산하고
    #  색·라운드·폰트는 토큰/상수에서만 나오므로 기존 장표와 어긋나지 않는다.
    # ══════════════════════════════════════════════════════════════
    def body(self):
        """본문 작업 영역. 상단 BODY_Y(1.70) ~ 하단 BODY_BOTTOM(6.42) 고정.
           이 영역은 '다 채우는' 것이 원칙 — 남는 높이를 하단에 몰지 않는다."""
        return Area(CONTENT[0], BODY_Y, CONTENT[2], BODY_BOTTOM - BODY_Y)

    def lead(self, sl, text, indent=0.20, size=11):
        """헤드 메시지 아래 한 줄 리드 문장. 반환 = 남은 본문 영역."""
        self.text(sl, CONTENT[0] + indent, LEAD_Y, CONTENT[2] - indent, LEAD_H,
                  text, size=size, color="TEXT", anchor="m")
        y = LEAD_Y + LEAD_H + 0.10
        return Area(CONTENT[0], y, CONTENT[2], BODY_BOTTOM - y)

    def area(self, x, y, w, h):
        return Area(x, y, w, h)

    # ── 패널: 외곽 컨테이너 + 제목바(+ 서브밴드) ───────────────────
    def panel(self, sl, a, title=None, sub=None, align="l",
              tone="head", pad=True):
        """실측: round2SameRect 헤더 199건 / 컨테이너 라운드 0.20in.
           tone: head(회청) / dark(남색) / accent / band(연회색)
           반환 = 내부 작업 Area"""
        fill = {"head": "CARD_HEAD", "dark": "DARK",
                "accent": "ACCENT", "band": "BAND"}[tone]
        txcol = "TEXT" if tone == "band" else "WHITE"
        self.box(sl, a.x, a.y, a.w, a.h, kind="card",
                 line="CARD_BORDER", lw=1.0)
        y = a.y
        if title is not None:
            hd = self.box(sl, a.x - 0.01, y, a.w + 0.01, PANEL_HEAD_H,
                          kind="card_head", fill=fill)
            self.shape_text(hd, title, size=SZ_BAND, font="FONT_TITLE",
                            color=txcol, bold=True, align=align,
                            ins=(PAD, 0.0))
            y += PANEL_HEAD_H
        if sub is not None:
            self.box(sl, a.x, y, a.w, PANEL_SUB_H, kind="band", fill="BAND")
            self.text(sl, a.x + PAD, y, a.w - PAD * 2, PANEL_SUB_H, sub,
                      size=SZ_DETAIL, color="TEXT", anchor="m", align=align)
            y += PANEL_SUB_H
        inner = Area(a.x, y, a.w, a.y + a.h - y)
        return inner.pad(PAD) if pad else inner

    # ── 리드 박스 (헤드 메시지 아래 전폭 요약 박스) ────────────────
    def lead_box(self, sl, lines, label=None, icon=None, h=None):
        """실측(대상 파일 5p): roundRect 0.518/1.32/12.291×1.022, fill #E6EAEF,
           라벨 12pt 블루, 본문 12pt #17375E 불릿, 좌측 아이콘 0.573.
           반환 = 박스 아래 남은 본문 영역."""
        x, y, w, bh = LEADBOX
        bh = h or bh
        self.box(sl, x, y, w, bh, kind="card", fill="LEADBOX_BG",
                 radius=LEADBOX_R)
        ix, iy = LEADBOX_ICON_XY
        if icon:
            if isinstance(icon, str) and icon.lower().endswith((".png", ".jpg", ".svg", ".emf")):
                sl.shapes.add_picture(icon, Inches(ix), Inches(iy),
                                      Inches(LEADBOX_ICON), Inches(LEADBOX_ICON))
            else:
                self.box(sl, ix, iy, LEADBOX_ICON, LEADBOX_ICON,
                         kind="oval", fill="LEAD_LABEL")
                self.text(sl, ix, iy, LEADBOX_ICON, LEADBOX_ICON, str(icon),
                          size=14, font="FONT_TITLE", color="WHITE",
                          bold=True, align="c", anchor="m")
        lx, ly, lw, lh = LEADBOX_LABEL_XY
        if label:
            self.text(sl, lx, ly, lw, lh, label, size=12, font="FONT_TITLE",
                      color="LEAD_LABEL", bold=True, anchor="m")
        bx, by, bw, bhh = LEADBOX_BODY_XY
        if not label:
            by = ly
            bhh = bhh + (ly - LEADBOX_BODY_XY[1]) * -1 + 0.30
        if isinstance(lines, str):
            lines = [lines]
        self.text(sl, bx, by, bw, max(y + bh - by - 0.08, 0.2),
                  [[(t, {})] for t in lines], size=12, color="TEXT_SUB2",
                  space=1.30, bullet="•")
        ny = y + bh + 0.16
        return Area(CONTENT[0], ny, CONTENT[2], BODY_BOTTOM - ny)

    # ── 섹션 라벨 밴드 (패널폭/전폭 공용) ──────────────────────────
    def band(self, sl, a, text, tone="band", h=BAND_H, mark="▪"):
        fill = {"band": "BAND", "dark": "DARK", "head": "CARD_HEAD",
                "wash": "BAND_BG"}[tone]
        col = "TEXT" if tone in ("band", "wash") else "WHITE"
        bd = self.box(sl, a.x, a.y, a.w, h, kind="band", fill=fill)
        self.shape_text(bd, (mark + " " if mark else "") + text,
                        size=SZ_BAND, font="FONT_TITLE", color=col,
                        align="l", ins=(PAD, 0.0))
        return a.below(h)

    def note(self, sl, a, text, tone="head", mark="⚠", h=0.36):
        """주의·전제 밴드 (p19 하단형). 가운데 정렬."""
        fill = {"head": "CARD_HEAD", "dark": "DARK", "band": "BAND"}[tone]
        col = "TEXT" if tone == "band" else "WHITE"
        bd = self.box(sl, a.x, a.y, a.w, h, kind="band", fill=fill)
        self.shape_text(bd, (mark + " " if mark else "") + text,
                        size=SZ_DETAIL, color=col, ins=(PAD, 0.0))
        return a.below(h)

    # ── 미니 아이템 카드 (라벨 + 설명 + 근거 캡션) ─────────────────
    def item(self, sl, a, label, desc="", caption="", arrow=True):
        """p19·p39 반복 부품. 좌측 라벨(강조) + → 설명 + 회색 근거."""
        self.box(sl, a.x, a.y, a.w, a.h, kind="card",
                 line="CARD_BORDER", lw=0.75, radius=0.10)
        lw_ = min(1.30, a.w * 0.28)
        self.text(sl, a.x + 0.12, a.y, lw_, a.h, label, size=SZ_DETAIL,
                  font="FONT_TITLE", color="TEXT", bold=True, anchor="m",
                  space=1.15)
        tx = a.x + 0.12 + lw_ + 0.06
        tw = a.x + a.w - 0.12 - tx
        body = [[(("→ " if arrow else "") + desc, {})]] if desc else []
        if caption:
            body.append([(caption, {"size": 9, "color": "TEXT_SUB"})])
        if body:
            self.text(sl, tx, a.y + 0.06, tw, a.h - 0.12, body,
                      size=SZ_DETAIL, color="TEXT", anchor="m", space=1.25)
        return a

    # ── 아이콘 카드 (아이콘 + 제목 + 설명줄) ───────────────────────
    def icon_card(self, sl, a, icon, title, lines=(), tone="wash"):
        """실측 아이콘 581건(중앙값 0.44in). icon=이미지 경로 또는 글리프."""
        self.box(sl, a.x, a.y, a.w, a.h, kind="card", fill="BAND_BG",
                 line="CARD_BORDER", lw=0.75, radius=0.12)
        ix, iy = a.x + PAD, a.y + PAD
        if icon:
            if isinstance(icon, str) and icon.lower().endswith((".png", ".jpg", ".svg", ".emf")):
                sl.shapes.add_picture(icon, Inches(ix), Inches(iy),
                                      Inches(ICON), Inches(ICON))
            else:
                self.box(sl, ix, iy, ICON, ICON, kind="oval", fill="WASH")
                self.text(sl, ix, iy, ICON, ICON, str(icon), size=12,
                          color="ACCENT", align="c", anchor="m")
        tx = ix + (ICON + 0.14 if icon else 0)
        tw = a.x + a.w - PAD - tx
        ly = iy + ICON + 0.10
        room = a.y + a.h - PAD - ly
        if lines and room < 0.28:
            # 카드가 낮다 — 아이콘 오른쪽에 제목 + 설명을 함께 쌓는다
            runs = [[(title, {"size": SZ_BAND, "bold": True})]] + \
                   [[(t, {"size": SZ_DETAIL, "color": "TEXT_SUB2"})] for t in lines]
            self.text(sl, tx, a.y + PAD, tw, a.h - PAD * 2, runs,
                      font="FONT_TITLE", color="TEXT", anchor="m", space=1.30)
            return a
        self.text(sl, tx, iy, tw, ICON, title,
                  size=SZ_BAND, font="FONT_TITLE", color="TEXT", bold=True,
                  anchor="m")
        if lines:
            self.text(sl, ix, ly, a.w - PAD * 2, room,
                      [[(t, {})] for t in lines], size=SZ_DETAIL,
                      color="TEXT_SUB2", space=1.30)
        return a

    # ── 배지 / 라벨칩 ──────────────────────────────────────────────
    def badge(self, sl, a, text, tone="accent", h=BADGE_H):
        fill = {"accent": "ACCENT", "dark": "DARK", "head": "CARD_HEAD",
                "band": "BAND", "white": "WHITE"}[tone]
        col = "TEXT" if tone in ("band", "white") else "WHITE"
        sh = self.box(sl, a.x, a.y, a.w, h, kind="pill", fill=fill,
                      line="CARD_BORDER" if tone == "white" else None, lw=0.75)
        self.shape_text(sh, text, size=SZ_DETAIL, font="FONT_TITLE",
                        color=col, bold=True)
        return a.below(h)

    def chip(self, sl, a, text, tone="band", h=0.29):
        fill = {"band": "BAND", "dark": "DARK", "accent": "ACCENT"}[tone]
        col = "TEXT" if tone == "band" else "WHITE"
        self.box(sl, a.x, a.y, a.w, h, kind="rect", fill=fill)
        self.text(sl, a.x, a.y, a.w, h, text, size=9, font="FONT_TITLE",
                  color=col, align="c", anchor="m")
        return a.below(h)

    # ── 번호 원형 + 본문 ───────────────────────────────────────────
    def numbered(self, sl, a, no, title, lines=(), d=0.34):
        self.box(sl, a.x, a.y + 0.02, d, d, kind="oval", fill="ACCENT")
        self.text(sl, a.x, a.y + 0.02, d, d, str(no), size=10,
                  font="FONT_TITLE", color="WHITE", bold=True,
                  align="c", anchor="m")
        tx = a.x + d + 0.12
        self.text(sl, tx, a.y, a.x + a.w - tx, 0.30, title, size=SZ_BAND,
                  font="FONT_TITLE", color="TEXT", bold=True, anchor="m")
        if lines:
            self.text(sl, tx, a.y + 0.34, a.x + a.w - tx, a.h - 0.34,
                      [[(t, {})] for t in lines], size=SZ_DETAIL,
                      color="TEXT_SUB2", space=1.30)
        return a

    # ── 마커 소제목 (▎주요 상황) ───────────────────────────────────
    def marker(self, sl, a, text, h=0.28):
        self.box(sl, a.x, a.y + 0.04, 0.06, h - 0.08, kind="rect", fill="ACCENT")
        self.text(sl, a.x + 0.13, a.y, a.w - 0.13, h, text, size=SZ_BAND,
                  font="FONT_TITLE", color="TEXT", bold=True, anchor="m")
        return a.below(h + 0.06)

    def bullets(self, sl, a, lines, marker="▪", size=SZ_DETAIL, color="TEXT"):
        self.text(sl, a.x, a.y, a.w, a.h, [[(t, {})] for t in lines],
                  size=size, color=color, space=1.35, bullet=marker)
        return a

    # ── 화살표 ────────────────────────────────────────────────────
    def arrow(self, sl, a, d="r", tone="ACCENT", size=13):
        g = {"r": "›", "l": "‹", "d": "▼", "u": "▲", "R": "▶", "L": "◀"}[d]
        self.text(sl, a.x, a.y, a.w, a.h, g, size=size, font="FONT_TITLE",
                  color=tone, bold=True, align="c", anchor="m")
        return a

    # ── 이미지 슬롯 ───────────────────────────────────────────────
    def img(self, sl, a, path=None, caption="이미지 자리"):
        if path:
            sl.shapes.add_picture(path, Inches(a.x), Inches(a.y), Inches(a.w))
        else:
            self.box(sl, a.x, a.y, a.w, a.h, kind="card", fill="BAND_BG",
                     line="CARD_BORDER", lw=0.75, radius=0.12)
            self.text(sl, a.x, a.y, a.w, a.h, caption, size=SZ_DETAIL,
                      color="TEXT_SUB", align="c", anchor="m")
        return a

    # ── 단계 카드 행 (번호 + 제목 + 구분선 + 설명) ─────────────────
    def flow_cards(self, sl, a, steps, gap=0.20):
        """steps = [(번호, 제목, 설명), ...] — p14 하단형."""
        n = len(steps)
        cols = a.cols(n, gap=gap + 0.18)
        for k, (no, title, desc) in enumerate(steps):
            c = cols[k]
            self.box(sl, c.x, c.y, c.w, c.h, kind="card",
                     line="CARD_BORDER", lw=0.75, radius=0.12)
            head = ("%s %s" % (no, title)).strip()
            if c.h < 0.90:                      # 낮은 카드 = 구분선 없이 2줄
                runs = [[(head, {"size": SZ_BAND, "bold": True})]]
                if desc:
                    runs.append([(desc, {"size": 9, "color": "TEXT_SUB"})])
                self.text(sl, c.x + 0.12, c.y, c.w - 0.24, c.h, runs,
                          font="FONT_TITLE", color="TEXT", align="c",
                          anchor="m", space=1.25)
            else:
                hh = min(0.52, max(0.30, c.h * 0.45))
                self.text(sl, c.x + 0.14, c.y + 0.10, c.w - 0.28, hh,
                          [[(head, {})]], size=SZ_BAND, font="FONT_TITLE",
                          color="TEXT", bold=True, align="c", anchor="m", space=1.15)
                if desc:
                    ly = c.y + 0.10 + hh + 0.06
                    self.line(sl, c.x + 0.14, ly, c.w - 0.28, color="CARD_BORDER")
                    self.text(sl, c.x + 0.14, ly + 0.06, c.w - 0.28,
                              max(c.y + c.h - 0.10 - ly - 0.06, 0.16), desc,
                              size=SZ_DETAIL, color="TEXT", align="c", space=1.30)
            if k < n - 1:
                self.arrow(sl, Area(c.x + c.w, c.y + c.h / 2 - 0.16,
                                    gap + 0.18, 0.32), d="r", tone="TEXT_SUB")
        return cols

    # ── 행렬(매트릭스) : 열 헤더 + 행 라벨 + 셀 슬롯 ───────────────
    def matrix(self, sl, a, col_heads, row_labels, row_h=None, key_w=1.05,
               gap=0.03, head_h=0.44):
        """p13형. 셀 내용은 반환된 Area 격자에 직접 그린다.
           반환 = [[Area, ...행], ...]"""
        n = len(col_heads)
        cw = (a.w - key_w - gap * n) / n
        # 헤더행
        self.box(sl, a.x, a.y, key_w, head_h, kind="rect", fill="TABLE_HEAD")
        self.text(sl, a.x, a.y, key_w, head_h, "구분", size=SZ_TABLE_HEAD,
                  font="FONT_TITLE", color="WHITE", bold=True,
                  align="c", anchor="m")
        for i, ch in enumerate(col_heads):
            cx = a.x + key_w + gap + i * (cw + gap)
            self.box(sl, cx, a.y, cw, head_h, kind="rect", fill="CARD_HEAD")
            self.text(sl, cx, a.y, cw, head_h, ch, size=SZ_BAND,
                      font="FONT_TITLE", color="WHITE", bold=True,
                      align="c", anchor="m")
        m = len(row_labels)
        rest_h = a.h - head_h - gap * m
        hs = row_h or [rest_h / m] * m
        grid, y = [], a.y + head_h + gap
        for j, rl in enumerate(row_labels):
            rh = hs[j]
            self.box(sl, a.x, y, key_w, rh, kind="rect", fill="BAND")
            self.text(sl, a.x + 0.05, y, key_w - 0.10, rh, rl, size=SZ_DETAIL,
                      font="FONT_TITLE", color="TEXT", bold=True,
                      align="c", anchor="m")
            row = []
            for i in range(n):
                cx = a.x + key_w + gap + i * (cw + gap)
                self.box(sl, cx, y, cw, rh, kind="rect", line="CARD_BORDER", lw=0.75)
                row.append(Area(cx, y, cw, rh).pad(0.08))
            grid.append(row)
            y += rh + gap
        return grid

    # ── 캡션 헤더가 붙은 표 ───────────────────────────────────────
    def table_titled(self, sl, a, caption, header, rows, key_col=True):
        self.box(sl, a.x, a.y, min(a.w, 4.20), 0.30, kind="rect", fill="DARK")
        self.text(sl, a.x + 0.12, a.y, min(a.w, 4.20) - 0.24, 0.30, caption,
                  size=9, font="FONT_TITLE", color="WHITE", bold=True, anchor="m")
        return self.table(sl, header, rows, x=a.x, y=a.y + 0.34, w=a.w,
                          h=a.h - 0.34, key_col=key_col)

    def save_new_only(self, path, report=True):
        """템플릿 모드 전용 — 이번에 만든 장표만 남기고 저장한다.
           원본 장표(표지·목차·기존 본문)는 빼고, 테마·마스터·레이아웃은 그대로
           들고 나가므로 대상 파일에 그대로 붙여넣으면 서식이 유지된다."""
        lst = self.prs.slides._sldIdLst
        ids = list(lst)
        for sid in ids[:self.base_n]:
            rId = sid.get("{http://schemas.openxmlformats.org/officeDocument/"
                          "2006/relationships}id")
            self.prs.part.drop_rel(rId)
            lst.remove(sid)
        return self.save(path, report=report)

    def save(self, path, report=True):
        self.prs.save(path)
        if report and self.overflows:
            print("\n[텍스트 넘침 %d건] 자동 축소 한계(%d%%)를 넘었습니다. "
                  "문구를 줄이거나 블록을 키우세요."
                  % (len(self.overflows), int(FIT_FLOOR * 100)))
            print(" %-5s %-8s %-8s %s" % ("p", "필요h", "가용h", "문구"))
            for pg, need, have, txt in self.overflows:
                print(" %-5s %-8s %-8s %s" % (pg, need, have, txt))
        elif report:
            print("[텍스트 넘침 없음]")
        return path
