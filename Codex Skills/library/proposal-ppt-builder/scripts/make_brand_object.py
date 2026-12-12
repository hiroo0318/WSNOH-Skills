# -*- coding: utf-8 -*-
"""아이젠 브랜드 오브젝트 생성 — 민트 그라데이션 구체 + 궤도링 (배경 투명 PNG)
색만 바꾸면 다른 사업 BI로도 재생성 가능하다."""
from PIL import Image, ImageDraw, ImageFilter
import math, os, sys

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i]-a[i])*t) for i in range(3))

def draw_sphere(canvas, cx, cy, r, c1, c2, highlight, shade):
    px = canvas.load()
    x0, x1 = max(0, int(cx-r-2)), min(canvas.size[0], int(cx+r+2))
    y0, y1 = max(0, int(cy-r-2)), min(canvas.size[1], int(cy+r+2))
    hlx, hly = cx - r*0.38, cy - r*0.42
    for y in range(y0, y1):
        for x in range(x0, x1):
            dx, dy = x-cx, y-cy
            dist = math.hypot(dx, dy)
            if dist <= r:
                base = lerp(c1, c2, (x-cx+r)/(2*r))
                hstr = max(0, 1 - math.hypot(x-hlx, y-hly)/(r*1.25))
                col = lerp(base, highlight, hstr*0.5)
                sdir = max(0, (dx*0.6+dy*0.8)/(r*1.4))
                col = lerp(col, shade, (dist/r)*sdir*0.4)
                a = 255 if dist <= r-1.5 else int(255*max(0, r-dist)/1.5)
                px[x, y] = (col[0], col[1], col[2], a)

def draw_ring(canvas, cx, cy, rx, ry, thickness, color, alpha=140):
    ov = Image.new("RGBA", canvas.size, (0,0,0,0))
    ImageDraw.Draw(ov).ellipse([cx-rx, cy-ry, cx+rx, cy+ry],
                               outline=color+(alpha,), width=thickness)
    canvas.alpha_composite(ov)

# ── 아이젠 팔레트 (mySUNI 민트 계승) ─────────────────────────────
MINT1, MINT2 = (0,191,174), (46,183,188)          # #00BFAE / #2EB7BC
MINT_LIGHT, MINT_SHADE = (180,240,235), (5,90,85)
CORAL, CORAL_LIGHT, CORAL_SHADE = (255,102,77), (255,200,190), (150,40,20)

out = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))

# 대형 오브젝트 — 표지 / 클로징
SIZE = 1400
c = Image.new("RGBA", (SIZE, SIZE), (0,0,0,0))
cx, cy = SIZE*0.52, SIZE*0.54
draw_ring(c, cx, cy, SIZE*0.40, SIZE*0.18, 10, (102,193,191), 90)
draw_sphere(c, cx+SIZE*0.30, cy-SIZE*0.27, SIZE*0.10, CORAL, CORAL_SHADE, CORAL_LIGHT, CORAL_SHADE)
draw_sphere(c, cx-SIZE*0.33, cy+SIZE*0.22, SIZE*0.065, MINT1, MINT2, MINT_LIGHT, MINT_SHADE)
draw_sphere(c, cx, cy, SIZE*0.33, MINT1, MINT2, MINT_LIGHT, MINT_SHADE)
draw_ring(c, cx, cy+SIZE*0.02, SIZE*0.42, SIZE*0.10, 7, (255,255,255), 60)
c.filter(ImageFilter.GaussianBlur(0.5)).save(os.path.join(out, "brand_object.png"))

# 반복용 단순 버전 — 목차 / 간지
SIZE = 800
c = Image.new("RGBA", (SIZE, SIZE), (0,0,0,0))
cx, cy = SIZE*0.5, SIZE*0.52
draw_ring(c, cx, cy+SIZE*0.01, SIZE*0.42, SIZE*0.10, 6, (102,193,191), 150)  # 민트 링 — 화이트/다크 배경 모두에서 보인다
draw_sphere(c, cx, cy, SIZE*0.33, MINT1, MINT2, MINT_LIGHT, MINT_SHADE)
c.filter(ImageFilter.GaussianBlur(0.4)).save(os.path.join(out, "icon_mint_solo.png"))
print("generated ->", out)
