#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""mike.do.ingles 링크 허브 자산 생성 — og 1200×630, 파비콘 32/180, 아바타 자리표시자 512."""
from PIL import Image, ImageDraw, ImageFont

SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"
CREAM = (247, 243, 234)
INK = (30, 27, 24)
ACCENT = (139, 58, 43)
MUTED = (207, 199, 184)


def f(p, s):
    return ImageFont.truetype(p, s)


def faux(d, xy, t, font, fill, bold=False, anchor=None):
    if bold:
        x, y = xy
        d.text((x + 2, y), t, font=font, fill=fill, anchor=anchor)
        d.text((x, y + 2), t, font=font, fill=fill, anchor=anchor)
    d.text(xy, t, font=font, fill=fill, anchor=anchor)


# ── OG 1200×630 ──
og = Image.new("RGB", (1200, 630), INK)
d = ImageDraw.Draw(og)
d.rectangle([0, 0, 1200, 12], fill=ACCENT)
d.rectangle([80, 96, 90, 156], fill=ACCENT)
faux(d, (112, 92), "READ & WRITE ENGLISH", f(SANS, 26), MUTED)
faux(d, (80, 200), "유학 다녀온 영어 원장이", f(SERIF, 62), CREAM)
faux(d, (80, 288), "발음을 다시 깎는 30일", f(SERIF, 62), CREAM, bold=True)
faux(d, (80, 400), "매일 한 편의 릴스 · 무료 특강 「do로 살아남기」", f(SANS, 30), MUTED)
faux(d, (80, 500), "리드앤라이트영어 · 대전 서구 월평동", f(SANS, 26), MUTED)
faux(d, (1120, 500), "@mike.do.ingles", f(SANS, 28), (216, 132, 106), anchor="ra")
og.save("assets/og-1200x630.png", optimize=True)

# ── 파비콘 / 애플터치 ──
def icon(size, path):
    im = Image.new("RGB", (size, size), ACCENT)
    dd = ImageDraw.Draw(im)
    tx = "RW"
    font = f(SANS, int(size * 0.46))
    faux(dd, (size / 2, size / 2 - size * 0.02), tx, font, CREAM, bold=True, anchor="mm")
    im.save(path, optimize=True)


icon(32, "assets/favicon-32x32.png")
icon(180, "assets/apple-touch-icon.png")

# ── 아바타 자리표시자 512 (실제 사진으로 교체) ──
av = Image.new("RGB", (512, 512), (38, 34, 30))
d = ImageDraw.Draw(av)
d.ellipse([96, 96, 416, 416], outline=ACCENT, width=6)
faux(d, (256, 250), "M", f(SERIF, 190), CREAM, bold=True, anchor="mm")
faux(d, (256, 400), "사진 교체", f(SANS, 30), MUTED, anchor="mm")
av.save("assets/avatar-placeholder.png", optimize=True)
print("assets done")
