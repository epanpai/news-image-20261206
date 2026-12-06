#!/usr/bin/env python3
"""Draw the front page summing up the world news of Sunday 6 December 2026.

One 1024x1024 PNG, drawn from scratch with Pillow + DejaVu fonts.
Run: python3 gen_image.py  ->  writes assets/entry.png

Stories verified 6 Dec 2026 ~07:30 WIB from live news search:
- Fort Hood: Nidal Hasan, 56, executed by firing squad on Saturday;
  pronounced dead 1:17 p.m. local; 14-soldier squad; 2009 rampage
  killed 13; Supreme Court denied final appeal; Trump: "act of justice".
- Hormuz: US F-16 down near Strait of Hormuz on Friday; pilot ejected
  off Oman, rescued by an uncrewed drone boat; cause under investigation,
  US officials say a missile likely downed it; Iran claims friendly fire.
- Pakistan: militants stormed the Reko Diq mine; 8 hostages killed,
  among them Australian and South African nationals; all attackers killed.
- China: lorry fire in a Fujian expressway tunnel kills 26.
- Washington: Trump names UN ambassador Mike Waltz as White House press
  secretary, effective 1 January.
Ticker: Brentford 1-1 Man City; Hadjar maiden F1 pole in Abu Dhabi;
Hezbollah protests day 5 in Beirut; Bolton jailed 6 months; UK spy
chief: 600,000+ Russian troops killed in Ukraine; Saudi coalition
strikes Houthis as they threaten Riyadh.
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (26, 26, 26)
RED = (178, 34, 34)
BLUE = (28, 68, 128)
GREY = (110, 108, 100)
LIGHT = (232, 226, 210)
DARKBAND = (24, 24, 24)

FDIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FDIR, name), size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text, font=SANS_B(17), fill=color)
    return y + 24


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- outer frame ----
d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)
d.rectangle([18, 18, W - 19, H - 19], outline=INK, width=1)

# ---- masthead ----
d.text((W // 2, 34), "THE WORLD IN ONE DAY",
       font=SERIF_B(62), fill=INK, anchor="ma")
d.text((W // 2, 108), "SUNDAY, 6 DECEMBER 2026  \u2022  THE DAY'S WORLD NEWS IN ONE IMAGE",
       font=SANS_B(17), fill=GREY, anchor="ma")
rule(d, 40, 140, W - 40, 3)
rule(d, 40, 146, W - 40, 1)

# ---- LEAD: FORT HOOD ----
y = 164
kicker(d, 40, y, "FORT HOOD, TEXAS  \u2022  JUSTICE, 17 YEARS ON")
d.text((40, 192), "FIRING SQUAD", font=SERIF_B(64), fill=INK)
y = para(d, 40, 268,
         "Fort Hood gunman executed, 17 years after killing 13",
         SERIF(22), 580, 28)
y = para(d, 40, y + 8,
     "Nidal Hasan, 56, was pronounced dead at 1:17 p.m. on Saturday "
     "after a 14-soldier firing squad carried out the sentence for "
     "the 2009 rampage that killed 13.",
     SERIF(20), 580, 26)
para(d, 40, y + 6,
     "The Supreme Court denied his final appeal.",
     SERIF(20), 580, 26)

# numbers card, right of lead
gx, gy = 650, 168
d.rounded_rectangle([gx, gy, gx + 250, gy + 268], radius=8,
                    fill=(255, 255, 255), outline=INK, width=3)
d.text((gx + 125, gy + 16), "13 KILLED", font=SERIF_B(26),
       fill=RED, anchor="ma")
d.text((gx + 125, gy + 52), "IN THE 2009 ATTACK", font=SANS_B(15),
       fill=INK, anchor="ma")
d.line([(gx + 20, gy + 88), (gx + 230, gy + 88)], fill=GREY, width=1)
d.text((gx + 125, gy + 100), "1:17 PM", font=SERIF_B(26),
       fill=BLUE, anchor="ma")
d.text((gx + 125, gy + 136), "PRONOUNCED DEAD", font=SANS_B(15),
       fill=INK, anchor="ma")
d.line([(gx + 20, gy + 172), (gx + 230, gy + 172)], fill=GREY, width=1)
d.text((gx + 125, gy + 184), "14 SOLDIERS", font=SERIF_B(26),
       fill=INK, anchor="ma")
d.text((gx + 125, gy + 220), "IN THE FIRING SQUAD", font=SANS_B(15),
       fill=GREY, anchor="ma")
rule(d, 40, 452, W - 40, 2)

# ---- HORMUZ panel ----
y = 470
kicker(d, 40, y, "STRAIT OF HORMUZ  \u2022  IRAN WAR")
d.text((40, 498), "F-16 DOWN IN THE GULF", font=SERIF_B(44), fill=INK)
para(d, 40, 552,
     "A US F-16 went down near the Strait of Hormuz on Friday; the "
     "pilot ejected off Oman and was pulled from the water by an "
     "uncrewed drone boat. The cause is under investigation: US "
     "officials say a missile likely downed it.",
     SERIF(20), 620, 27)
# jet + sea + drone-boat graphic, right
mx, my = 700, 468
# jet silhouette (side view, nose right)
d.polygon([(mx + 15, my + 42), (mx + 195, my + 48), (mx + 212, my + 52),
           (mx + 195, my + 56), (mx + 15, my + 62)], fill=INK)
d.polygon([(mx + 120, my + 18), (mx + 150, my + 48), (mx + 120, my + 50)],
          fill=INK)
d.polygon([(mx + 120, my + 86), (mx + 150, my + 56), (mx + 120, my + 54)],
          fill=INK)
d.polygon([(mx + 25, my + 24), (mx + 46, my + 45), (mx + 25, my + 48)],
          fill=INK)
d.text((mx + 120, my + 92), "F-16", font=SANS_B(18), fill=INK, anchor="ma")
# sea
for i, yy in enumerate((my + 122, my + 134, my + 146)):
    d.line([(mx, yy), (mx + 240, yy)], fill=BLUE, width=3)
# drone boat
d.polygon([(mx + 70, my + 126), (mx + 170, my + 126), (mx + 158, my + 144),
           (mx + 82, my + 144)], fill=RED)
d.rectangle([mx + 108, my + 114, mx + 132, my + 126], fill=INK)
rule(d, 40, 660, W - 40, 2)

# ---- three columns ----
col_w = 296
col_x = [40, 364, 688]
heads = [
    ("PAKISTAN", "MINE SIEGE\nENDS IN BLOOD",
     "Militants stormed the Reko Diq copper mine; 8 hostages were "
     "killed, among them Australian and South African nationals. "
     "All the attackers were killed."),
    ("CHINA  \u2022  FUJIAN", "TUNNEL FIRE\nKILLS 26",
     "A lorry caught fire inside an expressway tunnel in eastern "
     "China, killing 26 people, state media reports."),
    ("WASHINGTON", "WALTZ TO\nTHE PODIUM",
     "Trump names UN ambassador Mike Waltz as his new White House "
     "press secretary, effective 1 January."),
]
y = 672
for cx, (kick, head, body) in zip(col_x, heads):
    kicker(d, cx, y, kick)
    hy = y + 26
    for ln in head.split("\n"):
        d.text((cx, hy), ln, font=SERIF_B(30), fill=INK)
        hy += 34
    para(d, cx, hy + 4, body, SERIF(17), col_w, 22)
for cx in col_x[1:]:
    d.line([(cx - 14, 672), (cx - 14, 872)], fill=GREY, width=1)
rule(d, 40, 890, W - 40, 2)

# ---- ticker band ----
d.rectangle([40, 906, W - 40, 984], fill=DARKBAND)
d.text((56, 914), "THE WIRE", font=SANS_B(18), fill=(255, 210, 90))
ticker = ("BRENTFORD 1\u20131 MAN CITY: Thiago's 88th-minute leveller  \u2022  "
          "F1: Hadjar takes maiden pole in Abu Dhabi  \u2022  HEZBOLLAH "
          "protests enter day 5 in Beirut  \u2022  BOLTON jailed 6 months  "
          "\u2022  UK SPY CHIEF: 600,000+ Russian troops killed in Ukraine")
ty = 938
for line in wrap(d, ticker, SANS(15), W - 112):
    d.text((56, ty), line, font=SANS(15), fill=(240, 238, 230))
    ty += 19

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets",
                   "entry.png")
os.makedirs(os.path.dirname(out), exist_ok=True)
img.save(out, "PNG")
print("wrote", out, os.path.getsize(out), "bytes")
