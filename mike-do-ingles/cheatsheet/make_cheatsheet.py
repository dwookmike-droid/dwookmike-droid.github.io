#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
RW 발음 재활 치트시트 (Day 1~7) — A4 2페이지 PDF 생성기
브랜드 토큰: 크림 #F7F3EA / 먹 #1E1B18 / 적갈 #8B3A2B
폰트: Noto Serif CJK KR(제목) · Noto Sans CJK KR(본문) — 둘 다 상업 사용 가능
실행: python3 make_cheatsheet.py
출력: RW_발음치트시트_Day1-7_v1.pdf
"""
from PIL import Image, ImageDraw, ImageFont

DPI = 200
W, H = 1654, 2339            # A4 @200dpi
M = 118                      # 좌우 여백(약 15mm)
CREAM = (247, 243, 234)
INK = (30, 27, 24)
ACCENT = (139, 58, 43)
MUTED = (107, 100, 90)
RULE = (214, 206, 193)
BAND = (238, 232, 219)

SANS = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"
SERIF = "/usr/share/fonts/pickle-hwp/NotoSerifCJKkr-Regular.ttf"


def f(path, size):
    return ImageFont.truetype(path, size)


def faux(d, xy, text, font, fill, bold=False, anchor=None):
    """Regular 웨이트뿐이라 제목은 1px 오프셋으로 살짝 두껍게."""
    if bold:
        x, y = xy
        d.text((x + 1, y), text, font=font, fill=fill, anchor=anchor)
        d.text((x, y + 1), text, font=font, fill=fill, anchor=anchor)
    d.text(xy, text, font=font, fill=fill, anchor=anchor)


def wrap(d, text, font, maxw):
    words = text.split(" ")
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(d, xy, text, font, fill, maxw, lh, bold=False):
    x, y = xy
    for line in wrap(d, text, font, maxw):
        faux(d, (x, y), line, font, fill, bold)
        y += lh
    return y


def header(d, page_no, total=2):
    d.rectangle([0, 0, W, 16], fill=ACCENT)
    faux(d, (M, 96), "READ & WRITE ENGLISH", f(SANS, 26), MUTED)
    faux(d, (W - M, 96), f"{page_no} / {total}", f(SANS, 26), MUTED, anchor="ra")
    d.line([M, 150, W - M, 150], fill=RULE, width=2)


def footer(d):
    d.line([M, H - 150, W - M, H - 150], fill=RULE, width=2)
    faux(d, (M, H - 116), "리드앤라이트영어 · 대전 서구 월평동 · 원장 강동욱(Mike)",
         f(SANS, 24), MUTED)
    faux(d, (W - M, H - 116), "@mike.do.ingles", f(SANS, 24), ACCENT, anchor="ra")


def section(d, y, num, title):
    d.rectangle([M, y + 8, M + 10, y + 46], fill=ACCENT)
    faux(d, (M + 30, y), f"{num}. {title}", f(SERIF, 40), INK, bold=True)
    return y + 86


# ────────────────────────────── PAGE 1 ──────────────────────────────
p1 = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(p1)
header(d, 1)

y = 196
faux(d, (M, y), "발음 재활 치트시트", f(SERIF, 78), INK, bold=True)
y += 132
y = para(d, (M, y),
         "유학까지 다녀왔는데, 한국에서 수업만 하다 보니 혀가 굳었습니다. "
         "30일 동안 매일 한 편씩 다시 깎는 기록의 1주차 교재입니다.",
         f(SANS, 30), MUTED, W - 2 * M, 46)
y += 30
d.rectangle([M, y, W - M, y + 96], fill=BAND)
faux(d, (M + 28, y + 22), "쓰는 법", f(SANS, 26), ACCENT, bold=True)
faux(d, (M + 130, y + 22),
     "하루 3분, 소리 내서. 표시된 문장만 정확히 읽어도 1주차는 끝납니다.",
     f(SANS, 28), INK)
y += 140

y = section(d, y, 1, "이번 주 7문장")
rows = [
    ("Day 1", "Wait a little while until the kettle settles down.", "kettle ≠ cattle"),
    ("Day 2", "The weather is rather lovely this Thursday.", "rather · long"),
    ("Day 3", "This Thursday I think they'll stay.", "th 혀끝"),
    ("Day 4", "A bed is not a bad place. / men · man", "e vs a"),
    ("Day 5", "I live here. I leave at nine. / sit · seat", "짧은 i vs 긴 ee"),
    ("Day 6", "It settles down. I walked into the shop.", "끝 s · ed"),
    ("Day 7", "Day 1~3 문장을 한 번에 다시 읽고 녹음 비교", "중간 점검"),
]
col_day, col_txt = M, M + 150
rowh = 99
d.line([M, y - 12, W - M, y - 12], fill=RULE, width=2)
for day, sent, tag in rows:
    faux(d, (col_day, y + 10), day, f(SANS, 28), ACCENT, bold=True)
    yy = y + 6
    for line in wrap(d, sent, f(SANS, 31), W - col_txt - M - 250):
        faux(d, (col_txt, yy), line, f(SANS, 31), INK)
        yy += 40
    faux(d, (W - M, y + 12), tag, f(SANS, 24), MUTED, anchor="ra")
    y += rowh
    d.line([M, y - 12, W - M, y - 12], fill=RULE, width=1)
y += 50

y = section(d, y, 2, "최소대립쌍 — 입 모양 하나로 뜻이 갈리는 세 쌍")
pairs = [
    ("e / a", "kettle / cattle", "bed / bad", "men / man",
     "bed는 입꼬리를 옆으로 살짝, bad는 턱을 한 칸 내리고."),
    ("짧은 i / 긴 ee", "live / leave", "sit / seat", "fill / feel",
     "live는 힘을 빼고 짧게, leave는 어깨까지 당겨서 길게."),
    ("th / s·d", "think / sink", "they / day", "this Thursday",
     "혀끝을 윗니 사이로 1mm만 내밀고 바람만. 성대가 울리면 they."),
]
for label, a, b, c, tip in pairs:
    faux(d, (M, y), label, f(SANS, 28), ACCENT, bold=True)
    faux(d, (M + 260, y), f"{a}   ·   {b}   ·   {c}", f(SERIF, 32), INK)
    y += 44
    y = para(d, (M + 260, y), tip, f(SANS, 26), MUTED, W - M - (M + 260), 36)
    y += 20
    d.line([M, y, W - M, y], fill=RULE, width=1)
    y += 28

faux(d, (M, H - 250), "이 치트시트는 @mike.do.ingles 30일 발음 재활 1주차 자료입니다. 매일 한 편씩 올립니다.",
     f(SANS, 26), MUTED)

footer(d)

# ────────────────────────────── PAGE 2 ──────────────────────────────
p2 = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(p2)
header(d, 2)

y = 200
y = section(d, y, 3, "th 세팅 30초")
steps = [
    ("①", "거울을 보고 혀끝을 윗니와 아랫니 사이로 1mm만 내민다. 많이 내밀면 'ㅆ'이 된다."),
    ("②", "그 상태로 바람만 '후-' 하고 보낸다. 목이 울리지 않으면 think, 울리면 this·they."),
    ("③", "this Thursday, think they'll — 세 단어를 붙여서 한 호흡으로. 끊으면 다시 'ㄷ'으로 돌아간다."),
]
for n, t in steps:
    faux(d, (M, y), n, f(SERIF, 34), ACCENT)
    y = para(d, (M + 56, y), t, f(SANS, 29), INK, W - M - (M + 56), 44) + 26
y += 14

y = section(d, y, 4, "하루 3분 루틴 (매일 같은 시간)")
routine = [
    ("0:00 ~ 0:40", "th 세팅 — 거울 보고 바람만 세 번"),
    ("0:40 ~ 1:40", "오늘 문장 한 줄을 세 번. 속도보다 입 모양"),
    ("1:40 ~ 2:40", "약한 음절만 따로 — rather, long, settles, had been"),
    ("2:40 ~ 3:00", "폰으로 녹음하고 한 번만 들어보기. 고칠 곳 하나만 메모"),
]
d.line([M, y - 12, W - M, y - 12], fill=RULE, width=2)
for t, what in routine:
    faux(d, (M, y + 8), t, f(SANS, 27), ACCENT, bold=True)
    faux(d, (M + 240, y + 4), what, f(SANS, 29), INK)
    y += 92
    d.line([M, y - 12, W - M, y - 12], fill=RULE, width=1)
y += 44

y = section(d, y, 5, "한국인이 가장 자주 먹는 소리")
eaten = [
    ("rather", "r + th가 겹치면 입이 귀찮아 'ra-er'로 도망간다. 천천히 r을 살린다."),
    ("long", "어두운 l을 '옹'으로 뭉개기 쉽다. 혀끝을 윗잇몸에 붙이고 끝낸다."),
    ("settles down", "문장 끝 s와 d가 사라진다. 'settle down'이 아니라 'settles down'."),
    ("walked into", "ed를 읽지 않고 넘어간다. walked의 t를 아주 짧게 남긴다."),
]
for w, tip in eaten:
    faux(d, (M, y), w, f(SERIF, 31), INK)
    y = para(d, (M + 340, y + 2), tip, f(SANS, 27), MUTED, W - M - (M + 340), 38) + 26
y += 24

y = section(d, y, 6, "30일 전체 흐름")
weeks = [
    ("1주차", "굳은 혀 깨우기", "모음 e·a, 짧은 i·긴 ee, th, 문장 끝 s·ed"),
    ("2주차", "한국어 자음 버리기", "r·l, Dark L, v·b, f·p, r+th, w"),
    ("3주차", "원어민 리듬", "내용어 강세, Flap T, 연음, 억양, can / can't, do 표현"),
    ("4주차", "긴 지문·최종 재채점", "지문 3편 쪼개 읽기, 호흡, 1.0x 쉐도잉, 60점 → 재채점"),
]
for wk, title, detail in weeks:
    faux(d, (M, y), wk, f(SANS, 27), ACCENT, bold=True)
    faux(d, (M + 130, y - 2), title, f(SERIF, 30), INK)
    y = para(d, (M + 430, y), detail, f(SANS, 26), MUTED, W - M - (M + 430), 36) + 20
y += 10

# 이번 주 체크 스트립 — CTA 위에 고정
CTA_H = 236
cta_y = H - 150 - 44 - CTA_H
box = 50
strip_y = cta_y - 34 - (44 + box + 30)
faux(d, (M, strip_y), "이번 주 체크", f(SANS, 26), ACCENT, bold=True)
faux(d, (M + 176, strip_y), "끝낸 날에 하나씩.", f(SANS, 26), MUTED)
gap = (W - 2 * M - 7 * box) // 6
for i in range(7):
    bx = M + i * (box + gap)
    d.rectangle([bx, strip_y + 44, bx + box, strip_y + 44 + box], outline=MUTED, width=2)
    faux(d, (bx + box // 2, strip_y + 44 + box + 8), f"D{i + 1}", f(SANS, 22), MUTED, anchor="ma")

# CTA 박스 — 페이지 하단에 고정
box_h = CTA_H
y = cta_y
d.rectangle([M, y, W - M, y + box_h], fill=INK)
faux(d, (M + 40, y + 30), "이 연습을 그대로 가져가는 클래스", f(SERIF, 40), CREAM, bold=True)
faux(d, (M + 40, y + 92), "「do로 살아남기」 — 주문·결제·약속·루틴을 동사 do 하나로 끝내는 실전 영어",
     f(SANS, 27), (214, 206, 193))
faux(d, (M + 40, y + 150), "수강료 0원 사전신청 · readnwrite.liveklass.com", f(SANS, 30), CREAM)
faux(d, (W - M - 40, y + 150), "@mike.do.ingles", f(SANS, 27), (216, 132, 106), anchor="ra")

footer(d)

out = "RW_발음치트시트_Day1-7_v1.pdf"
p1.save(out, "PDF", resolution=DPI, save_all=True, append_images=[p2])
print("saved", out)
