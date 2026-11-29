#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news poster (1024x1024 PNG).

Original newspaper-style poster: a navy masthead naming the day, then
four story cards in a 2x2 grid, each with its own small geometric
illustration drawn from scratch with Pillow. Every story was verified
against Reuters' reporting of Saturday, 28 November 2026.

Run: python3 draw_poster.py   (writes entry.png beside this file)
"""
import textwrap

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 241, 227)
INK = (20, 20, 26)
NAVY = (20, 33, 61)
NAVY_LIGHT = (38, 58, 94)
RULE = (180, 168, 140)
MUTED = (90, 86, 76)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning lines that fit inside width pixels."""
    lines, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            if line:
                lines.append(line)
            line = word
    if line:
        lines.append(line)
    return lines


def draw_ship(d, x0, y0, x1, y1):
    """A bulk carrier on the sea, struck at the stern: story 1."""
    sea_y = y0 + 108
    d.rectangle([x0, sea_y, x1, y1], fill=(58, 110, 158))
    for wx in range(x0 + 8, x1 - 8, 34):
        d.arc([wx, sea_y + 12, wx + 26, sea_y + 30], 0, 180,
              fill=(214, 232, 244), width=3)
    d.polygon([(x0 + 30, sea_y - 6), (x0 + 150, sea_y - 6),
               (x0 + 132, sea_y + 26), (x0 + 48, sea_y + 26)],
              fill=(46, 52, 64))
    d.rectangle([x0 + 48, sea_y - 34, x0 + 92, sea_y - 6],
                fill=(196, 74, 52))
    d.rectangle([x0 + 96, sea_y - 34, x0 + 136, sea_y - 6],
                fill=(232, 178, 62))
    d.rectangle([x0 + 140, sea_y - 52, x0 + 168, sea_y - 6],
                fill=(236, 236, 230))
    for wy in (sea_y - 46, sea_y - 34, sea_y - 22):
        d.rectangle([x0 + 145, wy, x0 + 163, wy + 6], fill=(38, 58, 94))
    d.line([x0 + 168, sea_y - 52, x0 + 178, sea_y - 66],
           fill=(46, 52, 64), width=3)
    cx, cy = x0 + 196, sea_y - 30
    for ang in range(0, 360, 45):
        import math
        r1, r2 = 8, 26
        a = math.radians(ang)
        d.line([cx + r1 * math.cos(a), cy + r1 * math.sin(a),
                cx + r2 * math.cos(a), cy + r2 * math.sin(a)],
               fill=(232, 178, 62), width=5)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=(232, 178, 62))
    d.text((x0 + 210, y0 + 6), "GULF OF OMAN", font=font(SANS_B, 15),
           fill=(255, 255, 255))


def draw_school(d, x0, y0, x1, y1):
    """A village schoolhouse against hills, in mourning grey: story 2."""
    d.polygon([(x0, y1), (x0 + 60, y0 + 30), (x0 + 150, y0 + 30),
               (x0 + 210, y1)], fill=(96, 110, 128))
    d.polygon([(x0, y1), (x0 + 70, y0 + 70), (x0 + 160, y0 + 70),
               (x0 + 230, y1)], fill=(126, 138, 152))
    d.rectangle([x0 + 66, y0 + 78, x0 + 164, y1 - 6], fill=(238, 232, 214))
    d.polygon([(x0 + 52, y0 + 82), (x0 + 115, y0 + 34),
               (x0 + 178, y0 + 82)], fill=(122, 54, 48))
    d.rectangle([x0 + 104, y0 + 108, x0 + 126, y1 - 6], fill=(94, 68, 52))
    d.rectangle([x0 + 76, y0 + 92, x0 + 94, y0 + 112], fill=(38, 58, 94))
    d.rectangle([x0 + 136, y0 + 92, x0 + 154, y0 + 112], fill=(38, 58, 94))
    d.line([x0 + 210, y0 + 16, x0 + 210, y0 + 52], fill=(60, 60, 66),
           width=3)
    d.polygon([(x0 + 210, y0 + 16), (x0 + 234, y0 + 24),
               (x0 + 210, y0 + 32)], fill=(122, 54, 48))
    d.text((x0 + 8, y0 + 6), "MAGWAY, MYANMAR", font=font(SANS_B, 15),
           fill=(255, 255, 255))


def draw_ballot(d, x0, y0, x1, y1):
    """A ballot box with a marked ballot paper: story 3."""
    d.rectangle([x0 + 52, y0 + 66, x0 + 178, y1 - 6], fill=(46, 110, 82))
    d.rectangle([x0 + 40, y0 + 52, x0 + 190, y0 + 70], fill=(34, 84, 62))
    d.rectangle([x0 + 100, y0 + 58, x0 + 130, y0 + 64], fill=(247, 241, 227))
    d.polygon([(x0 + 108, y0 + 6), (x0 + 152, y0 + 6),
               (x0 + 144, y0 + 52), (x0 + 100, y0 + 52)],
              fill=(255, 255, 255))
    d.line([x0 + 112, y0 + 30, x0 + 122, y0 + 42, x0 + 142, y0 + 16],
           fill=(46, 110, 82), width=4)
    d.text((x0 + 8, y0 + 6), "TAIPEI", font=font(SANS_B, 15),
           fill=(255, 255, 255))


def draw_bank(d, x0, y0, x1, y1):
    """A bank front with a falling chart line: story 4."""
    d.rectangle([x0 + 30, y0 + 44, x0 + 130, y1 - 6], fill=(236, 232, 222))
    d.polygon([(x0 + 20, y0 + 48), (x0 + 80, y0 + 14),
               (x0 + 140, y0 + 48)], fill=(122, 54, 48))
    for cx in (x0 + 42, x0 + 68, x0 + 94, x0 + 120):
        d.rectangle([cx - 5, y0 + 54, cx + 5, y1 - 22], fill=(90, 86, 76))
    d.rectangle([x0 + 30, y1 - 22, x0 + 130, y1 - 6], fill=(90, 86, 76))
    pts = [(x0 + 158, y0 + 26), (x0 + 182, y0 + 44), (x0 + 206, y0 + 38),
           (x0 + 228, y0 + 78), (x0 + 246, y0 + 108)]
    d.line(pts, fill=(196, 74, 52), width=5, joint="curve")
    d.polygon([(x0 + 246, y0 + 108), (x0 + 232, y0 + 100),
               (x0 + 240, y0 + 118)], fill=(196, 74, 52))
    d.text((x0 + 158, y0 + 118), "- $5.9B", font=font(SANS_B, 18),
           fill=(196, 74, 52))
    d.text((x0 + 8, y0 + 6), "INDIANA, USA", font=font(SANS_B, 15),
           fill=(255, 255, 255))


STORIES = [
    {
        "num": "1", "color": (38, 58, 94), "accent": (58, 110, 158),
        "kicker": "MIDDLE EAST  •  GULF OF OMAN",
        "headline": "US disables ship in Iran blockade run",
        "body": "US aircraft struck the stern of the Palau-flagged "
                "Pacific Archer after it left Bandar Abbas. "
                "Propulsion disabled; crew unharmed.",
        "draw": draw_ship,
    },
    {
        "num": "2", "color": (122, 54, 48), "accent": (96, 110, 128),
        "kicker": "ASIA  •  MYANMAR",
        "headline": "School airstrike kills at least 30",
        "body": "A military airstrike hit a school and monastery in "
                "Sinbaungwe, Magway, during a ceremony, the opposition "
                "says. Reuters could not verify the toll.",
        "draw": draw_school,
    },
    {
        "num": "3", "color": (46, 110, 82), "accent": (34, 84, 62),
        "kicker": "ASIA  •  TAIWAN",
        "headline": "Ruling party gains in Taiwan local vote",
        "body": "The DPP won at least nine of Taiwan's 22 cities and "
                "counties, up from five, retaking Taichung. The KMT "
                "held on to the capital, Taipei.",
        "draw": draw_ballot,
    },
    {
        "num": "4", "color": (196, 74, 52), "accent": (150, 52, 38),
        "kicker": "UNITED STATES  •  BANKING",
        "headline": "Biggest US bank failure in two years",
        "body": "Regulators shut Indiana-based United Fidelity Bank, "
                "with $5.9 billion in assets. First Citizens agreed "
                "to buy its loans and most deposits.",
        "draw": draw_bank,
    },
]


def draw_card(d, story, x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(255, 255, 255),
                outline=(200, 190, 168), width=2)
    d.rectangle([x0, y0, x0 + w, y0 + 8], fill=story["color"])
    d.ellipse([x0 + 16, y0 + 24, x0 + 52, y0 + 60],
              fill=story["color"])
    d.text((x0 + 34, y0 + 28), story["num"], font=font(SANS_B, 24),
           fill=(255, 255, 255), anchor="mt")
    d.text((x0 + 64, y0 + 30), story["kicker"], font=font(SANS_B, 15),
           fill=story["color"])
    head = wrap(d, story["headline"], font(SERIF_B, 27), w - 32)
    y = y0 + 68
    for line in head[:2]:
        d.text((x0 + 16, y), line, font=font(SERIF_B, 27), fill=INK)
        y += 33
    body = wrap(d, story["body"], font(SANS, 18), w - 32)
    y += 6
    for line in body[:3]:
        d.text((x0 + 16, y), line, font=font(SANS, 18), fill=(52, 50, 46))
        y += 24
    pic_y0 = y0 + h - 158
    d.rectangle([x0 + 16, pic_y0, x0 + w - 16, y0 + h - 16],
                fill=story["accent"])
    story["draw"](d, x0 + 16, pic_y0, x0 + w - 16, y0 + h - 16)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.rectangle([0, 148, W, 154], fill=(232, 178, 62))
    d.text((W // 2, 26), "THE WORLD IN ONE DAY",
           font=font(SERIF_B, 58), fill=(247, 241, 227), anchor="mt")
    d.text((W // 2, 100), "Saturday, 28 November 2026",
           font=font(SERIF_B, 30), fill=(232, 178, 62), anchor="mt")
    d.text((W // 2, 168),
           "Four stories from Reuters' World News Summary  •  28 November 2026",
           font=font(SANS, 19), fill=MUTED, anchor="mt")
    margin, gap = 24, 16
    cw = (W - 2 * margin - gap) // 2
    ch = 372
    top = 200
    for i, story in enumerate(STORIES):
        x0 = margin + (i % 2) * (cw + gap)
        y0 = top + (i // 2) * (ch + gap)
        draw_card(d, story, x0, y0, cw, ch)
    d.line([margin, 972, W - margin, 972], fill=RULE, width=2)
    d.text((W // 2, 982),
           "Sources: Reuters, 28 November 2026  •  Drawn from scratch, no photographs",
           font=font(SANS, 16), fill=MUTED, anchor="mt")
    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
