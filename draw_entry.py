#!/usr/bin/env python3
"""Draw the 6 December 2026 front page: one 1024x1024 newspaper image.

Stories dominating Sunday 6 December 2026's news cycle (several broke
late Saturday 5 December US time and were updated through 6 Dec UTC):
  1. Gunmen storm Barrick's Reko Diq mine in Pakistan; 8 killed, ~30 hostages
  2. Fort Hood shooter Nidal Hasan executed by firing squad (first since WWII)
  3. Bitcoin falls below $41,000, halved in a month on AI encryption fears
  4. Truck fire in a Fujian expressway tunnel kills 26 in China
  5. US F-16 down near the Strait of Hormuz; pilot rescued by drone boat
Footer strip: UK spy chief on Russian losses; Trump names Waltz press
secretary; Democrats seek leverage over Iran war in shutdown talks;
Chelsea beat Liverpool 3-0.

No network: everything is drawn locally with Pillow. Deterministic output:
no timestamps, no randomness — the same run always writes identical bytes.
"""

import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (18, 18, 18)
NAVY = (20, 33, 61)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
TEAL = (14, 110, 110)
GREY = (90, 88, 80)
RULE = (150, 145, 130)
BOX = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap, returns list of lines."""
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, xy, text, fnt, max_w, fill=INK, leading=1.28):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def headline(draw, xy, text, fnt, max_w, fill=INK, leading=1.04):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += int(fnt.size * leading)
    return y


def hrule(draw, x0, x1, y, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- masthead ----
d.rectangle([0, 0, W, 108], fill=NAVY)
d.text((32, 10), "THE WORLD TODAY", font=font(SERIF, 56), fill=(250, 246, 236))
d.text((32, 74), "SUNDAY  •  6 DECEMBER 2026", font=font(SANS_B, 24), fill=GOLD)
d.text((W - 32, 74), "ONE DAY, ONE PAGE", font=font(SANS_B, 24),
       fill=(250, 246, 236), anchor="ra")
hrule(d, 0, W, 108, width=4, fill=GOLD)

# ---- lead story: Pakistan mine attack, full width ----
LX, LY, LW = 32, 126, 960
d.text((LX, LY), "PAKISTAN  •  LEAD STORY", font=font(SANS_B, 20), fill=RED)
y = headline(d, (LX, LY + 30), "GUNMEN STORM PAKISTAN MINE; 8 KILLED",
             font(SERIF, 38), LW, leading=1.02)
y = para(d, (LX, y + 10),
         "Separatist gunmen blasted into Barrick's Reko Diq copper-gold mine "
         "in Balochistan, seizing about 30 workers hostage. Eight hostages "
         "were killed before troops cleared the camp.",
         font(SANS, 20), LW, leading=1.28)

# three stat boxes under the lead
SY, SH = y + 14, 84
BW, GAP = 304, 24
stats = [
    ("8 KILLED", "1 Australian, 2 South Africans, 5 Pakistanis"),
    ("~30 HOSTAGES", "seized at the Reko Diq mine camp"),
    ("1,000+ EVACUATED", "all 7 gunmen killed; site cleared"),
]
for i, (big, small) in enumerate(stats):
    x0 = LX + i * (BW + GAP)
    d.rectangle([x0, SY, x0 + BW, SY + SH], outline=INK, width=2, fill=BOX)
    d.text((x0 + 14, SY + 10), big, font=font(SERIF, 23), fill=RED)
    para(d, (x0 + 14, SY + 46), small, font(SANS, 16), BW - 28, fill=INK,
         leading=1.2)
lead_bottom = SY + SH
hrule(d, 32, W - 32, lead_bottom + 10, width=2)

# ---- middle row: Fort Hood (left) + Bitcoin (right) ----
MY = lead_bottom + 22
COLW = 464
# Fort Hood
d.text((32, MY), "UNITED STATES  •  JUSTICE", font=font(SANS_B, 20), fill=RED)
y = headline(d, (32, MY + 30), "FORT HOOD SHOOTER EXECUTED BY FIRING SQUAD",
             font(SERIF, 26), COLW, leading=1.05)
y = para(d, (32, y + 8),
         "Nidal Hasan, who killed 13 people in 2009, was shot by a "
         "14-soldier firing squad — the first US military firing squad "
         "since World War II.",
         font(SANS, 18), COLW, leading=1.3)
hood_bottom = y

# Bitcoin with falling chart
CX = 528
d.text((CX, MY), "MARKETS  •  CRYPTO", font=font(SANS_B, 20), fill=TEAL)
y2 = headline(d, (CX, MY + 30), "BITCOIN FALLS BELOW $41,000",
              font(SERIF, 26), COLW, leading=1.05)
y2 = para(d, (CX, y2 + 8),
          "Bitcoin hit $40,907, its lowest since January 2024 — halved in a "
          "month as AI encryption fears deepen.",
          font(SANS, 18), COLW, leading=1.3)
cx0, cy0, cx1, cy1 = CX, y2 + 12, CX + COLW - 8, y2 + 60
d.rectangle([cx0, cy0, cx1, cy1], outline=INK, width=2, fill=BOX)
for gy in range(cy0 + 24, cy1, 24):
    d.line([(cx0, gy), (cx1, gy)], fill=(225, 220, 205), width=1)
pts = []
n = 14
for i in range(n):
    px = cx0 + 14 + i * (cx1 - cx0 - 28) / (n - 1)
    py = cy0 + 14 + (cy1 - cy0 - 28) * (0.10 + 0.90 * (i / (n - 1)) ** 1.4)
    py += 5 * math.sin(i * 1.7)
    pts.append((px, py))
d.line(pts, fill=RED, width=5, joint="curve")
d.ellipse([pts[-1][0] - 7, pts[-1][1] - 7, pts[-1][0] + 7, pts[-1][1] + 7],
          fill=RED)
d.text((pts[-1][0] - 8, pts[-1][1] - 34), "$40,907",
       font=font(SANS_B, 19), fill=RED, anchor="ra")
btc_bottom = cy1 + 4
mid_y = max(hood_bottom, btc_bottom) + 12
hrule(d, 32, W - 32, mid_y, width=2)

# ---- bottom row: China tunnel fire (left) + F-16 (right) ----
BY = mid_y + 10
# China
d.text((32, BY), "CHINA  •  DISASTER", font=font(SANS_B, 20), fill=RED)
y = headline(d, (32, BY + 30), "TUNNEL FIRE IN CHINA KILLS 26",
             font(SERIF, 26), COLW, leading=1.05)
y = para(d, (32, y + 8),
         "A truck caught fire in the Jikeng tunnel in Fujian, trapping a bus "
         "behind it. Most of the dead were killed by thick smoke; the "
         "driver was detained.",
         font(SANS, 18), COLW, leading=1.3)
china_bottom = y

# F-16 Hormuz
d.text((CX, BY), "MIDDLE EAST  •  US-IRAN WAR", font=font(SANS_B, 20), fill=TEAL)
y2 = headline(d, (CX, BY + 30), "F-16 DOWN NEAR HORMUZ; PILOT RESCUED",
              font(SERIF, 26), COLW, leading=1.05)
y2 = para(d, (CX, y2 + 8),
          "A US F-16 went down near the Strait of Hormuz and its pilot was "
          "pulled from the sea by an uncrewed drone boat. The cause — "
          "possibly friendly fire — is under investigation.",
          font(SANS, 18), COLW, leading=1.3)
f16_bottom = y2

# ---- footer strip: four briefs ----
FY = max(china_bottom, f16_bottom) + 12
assert FY + 150 <= H, f"layout overflow: footer starts at {FY}"
d.rectangle([0, FY, W, H], fill=NAVY)
d.text((32, FY + 8), "ALSO TODAY", font=font(SANS_B, 17), fill=GOLD)
briefs = [
    "UK spy chief: 600,000+ Russian troops killed in Ukraine",
    "Trump names Mike Waltz White House press secretary",
    "Democrats seek leverage over Iran war in shutdown talks",
    "Chelsea beat Liverpool 3-0 as Caicedo shines",
]
bx = 32
for b in briefs:
    lines = wrap(d, b, font(SANS, 15), 228)
    yy = FY + 32
    for ln in lines:
        d.text((bx, yy), ln, font=font(SANS, 15), fill=(250, 246, 236))
        yy += 19
    bx += 240
d.line([(32, FY + 96), (W - 32, FY + 96)], fill=(90, 100, 130), width=1)
briefs2 = [
    "Bolton jailed 6 months over classified material",
    "Hezbollah launches political movement",
    "Cuba condemns plane dropping leaflets",
    "Greece tax site hit by cyber-attack",
]
bx = 32
for b in briefs2:
    lines = wrap(d, b, font(SANS, 15), 228)
    yy = FY + 108
    for ln in lines:
        d.text((bx, yy), ln, font=font(SANS, 15), fill=(200, 205, 220))
        yy += 19
    bx += 240
d.text((32, H - 22),
       "Stories dominating Sunday 6 December 2026  •  Sources: CNN, WSJ, CNBC, AP, The Times, Al Jazeera",
       font=font(SANS, 13), fill=(170, 175, 190))

img.save("entry.png", optimize=True)
print(f"saved entry.png {img.size[0]}x{img.size[1]}")
