#!/usr/bin/env python3
"""Render the 6 December 2026 world-news front page as a 1024x1024 PNG.

Everything is drawn from fixed data in this file: no network, no clock,
no randomness, so the output bytes are identical on every run.
"""

from PIL import Image, ImageDraw, ImageFont

CANVAS = (1024, 1024)
PAPER = (250, 246, 236)
INK = (24, 22, 18)
RUST = (146, 32, 22)
SLATE = (64, 68, 74)
HAIRLINE = (170, 162, 148)
PANEL = (238, 231, 216)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

OUT_PATH = "entry.png"


def load(path, size):
    return ImageFont.truetype(path, size)


LEAD = {
    "tag": "PAKISTAN",
    "head": "Gunmen storm Pakistan mine; 8 killed",
    "body": (
        "BLF fighters attacked the Reko Diq mine run by Barrick. "
        "About 30 people were taken hostage, more than 1,000 "
        "evacuated, and 7 attackers were killed."
    ),
}

GRID = [
    {
        "tag": "UNITED STATES",
        "head": "Fort Hood shooter executed by firing squad",
        "body": (
            "Nidal Hasan was executed on Saturday, the first US "
            "military firing squad since the Second World War."
        ),
    },
    {
        "tag": "MARKETS",
        "head": "Bitcoin falls below $41,000",
        "body": (
            "Bitcoin touched a low of $40,907, its lowest since "
            "January 2024, down about 50% in a month on fears "
            "over AI and quantum encryption."
        ),
    },
    {
        "tag": "CHINA",
        "head": "Tunnel fire in China kills 26",
        "body": (
            "A truck caught fire in the Jikeng tunnel in Fujian. "
            "Most of the victims were bus passengers trapped "
            "by smoke."
        ),
    },
    {
        "tag": "GULF",
        "head": "F-16 down near Hormuz; pilot rescued",
        "body": (
            "The pilot was rescued by a US drone boat. The cause, "
            "possibly friendly fire, is under investigation."
        ),
    },
]

BRIEFS = [
    "UK spy chief: 600,000+ Russian troops killed in Ukraine",
    "Trump names Mike Waltz press secretary",
    "Democrats seek leverage on Iran war in shutdown talks",
    "Chelsea beat Liverpool 3-0",
    "Bolton jailed 6 months",
    "Hezbollah launches political movement",
    "Cuba condemns leaflet plane",
    "Greek tax site hit by cyberattack",
]


def split_lines(canvas, text, font, width):
    """Greedy word wrap; returns a list of lines that fit `width`."""
    words = text.split()
    rows = []
    current = ""
    for word in words:
        trial = word if not current else current + " " + word
        if canvas.textlength(trial, font=font) <= width:
            current = trial
        else:
            if current:
                rows.append(current)
            current = word
    if current:
        rows.append(current)
    return rows


def rule(canvas, x0, y, x1, colour=INK, thick=1):
    canvas.line([(x0, y), (x1, y)], fill=colour, width=thick)


def paint_masthead(canvas):
    """Nameplate, dateline and the double rule under it."""
    title_font = load(SERIF_B, 88)
    date_font = load(SANS, 21)
    canvas.text((512, 60), "THE WORLD", font=title_font, fill=INK, anchor="ma")
    canvas.text(
        (512, 146),
        "SUNDAY 6 DECEMBER 2026  \u00b7  FIVE STORIES THAT SHAPED THE DAY",
        font=date_font,
        fill=SLATE,
        anchor="ma",
    )
    rule(canvas, 44, 182, 980, INK, 4)
    rule(canvas, 44, 190, 980, INK, 1)
    return 210


def paint_lead(canvas, y):
    """Full-width lead story with a red kicker and a big headline."""
    kick = load(SANS_B, 20)
    head = load(SERIF_B, 42)
    body = load(SERIF, 23)
    canvas.text((44, y), LEAD["tag"], font=kick, fill=RUST, anchor="la")
    y += 30
    for line in split_lines(canvas, LEAD["head"], head, 936):
        canvas.text((44, y), line, font=head, fill=INK, anchor="la")
        y += 50
    y += 6
    for line in split_lines(canvas, LEAD["body"], body, 936):
        canvas.text((44, y), line, font=body, fill=INK, anchor="la")
        y += 29
    rule(canvas, 44, y + 8, 980, HAIRLINE, 1)
    return y + 22


def paint_cell(canvas, story, x, y, w):
    """One of the four smaller stories inside the 2x2 grid."""
    kick = load(SANS_B, 16)
    head = load(SERIF_B, 27)
    body = load(SERIF, 19)
    canvas.text((x, y), story["tag"], font=kick, fill=RUST, anchor="la")
    y += 24
    for line in split_lines(canvas, story["head"], head, w):
        canvas.text((x, y), line, font=head, fill=INK, anchor="la")
        y += 32
    y += 4
    for line in split_lines(canvas, story["body"], body, w):
        canvas.text((x, y), line, font=body, fill=INK, anchor="la")
        y += 24
    return y


def paint_briefs(canvas, y):
    """Shaded 'ALSO TODAY' panel: eight one-line briefs in two columns."""
    label = load(SANS_B, 20)
    brief = load(SANS, 17)
    top = y
    bottom = y + 225
    canvas.rectangle([44, top, 980, bottom], fill=PANEL, outline=HAIRLINE)
    canvas.text((64, top + 14), "ALSO TODAY", font=label, fill=RUST, anchor="la")
    rule(canvas, 64, top + 48, 960, HAIRLINE, 1)
    left_x, right_x = 64, 512
    row_y = top + 60
    for i, item in enumerate(BRIEFS):
        col_x = left_x if i < 4 else right_x
        item_y = row_y + (i % 4) * 44
        lines = split_lines(canvas, "\u2022  " + item, brief, 428)
        for ln in lines[:2]:
            canvas.text((col_x, item_y), ln, font=brief, fill=INK, anchor="la")
            item_y += 21
    return bottom + 18


def paint_footer(canvas, y):
    rule(canvas, 44, y, 980, INK, 2)
    foot = load(SANS, 16)
    canvas.text(
        (512, y + 10),
        "THE WORLD \u00b7 Sunday 6 December 2026 \u00b7 News drawn from the day's reporting",
        font=foot,
        fill=SLATE,
        anchor="ma",
    )


def compose_front_page():
    sheet = Image.new("RGB", CANVAS, PAPER)
    canvas = ImageDraw.Draw(sheet)
    y = paint_masthead(canvas)
    y = paint_lead(canvas, y)
    # 2x2 grid: two columns, two rows, vertical divider between columns.
    col_w = 452
    row_a = paint_cell(canvas, GRID[0], 44, y, col_w)
    row_b = paint_cell(canvas, GRID[1], 528, y, col_w)
    grid_y = max(row_a, row_b) + 14
    rule(canvas, 44, grid_y, 980, HAIRLINE, 1)
    canvas.line([(512, y), (512, grid_y)], fill=HAIRLINE, width=1)
    grid_y += 12
    row_c = paint_cell(canvas, GRID[2], 44, grid_y, col_w)
    row_d = paint_cell(canvas, GRID[3], 528, grid_y, col_w)
    grid_y = max(row_c, row_d) + 16
    canvas.line([(512, grid_y - 20), (512, grid_y)], fill=HAIRLINE, width=1)
    y = paint_briefs(canvas, grid_y)
    paint_footer(canvas, y)
    sheet.save(OUT_PATH, "PNG", optimize=True)


if __name__ == "__main__":
    compose_front_page()
    print("wrote", OUT_PATH)
