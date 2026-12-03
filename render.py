#!/usr/bin/env python3
"""Render THE WORLD TODAY front page for Thursday 3 December 2026.

Hand-drawn with Pillow (local render only). The scored entrypoint is main.py,
which only copies the pre-rendered entry.png, so the scorer's slim image needs
no third-party package. Deterministic: no randomness, no timestamps in the art.
"""
import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (253, 253, 248)
INK = (17, 17, 17)
NAVY = (20, 38, 74)
RED = (176, 30, 36)
GREY = (90, 90, 86)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    """Draw wrapped paragraph; returns y after the last line."""
    for line in wrap(draw, text, fnt, max_w):
        draw.text((x, y), line, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, y, x1, width=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=width)


def kicker(draw, x, y, text, size=18, color=RED):
    fnt = font(SANS_B, size)
    draw.text((x, y), text, font=fnt, fill=color)
    return y + size + 6


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([12, 12, W - 13, H - 13], outline=INK, width=3)

    # ---- Masthead ----
    mast = font(SERIF_B, 84)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=mast)
    d.text(((W - tw) / 2, 28), title, font=mast, fill=INK)
    rule(d, 28, 124, W - 28, 2)
    dl = font(SANS_B, 19)
    d.text((28, 132), "THURSDAY 3 DECEMBER 2026", font=dl, fill=INK)
    right = "WORLD EDITION"
    d.text((W - 28 - d.textlength(right, font=dl), 132), right, font=dl, fill=INK)
    rule(d, 28, 160, W - 28, 5)

    # ---- Lead art band: night-blue sky, globe, red sun, skyline ----
    d.rectangle([28, 170, W - 28, 330], fill=NAVY)
    cx, cy, r = 200, 250, 64
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(235, 235, 220), width=3)
    for k in (-2, -1, 0, 1, 2):
        d.ellipse([cx - r + abs(k) * 15, cy - r, cx + r - abs(k) * 15, cy + r],
                  outline=(150, 165, 200), width=1)
    d.line([(cx - r, cy), (cx + r, cy)], fill=(150, 165, 200), width=1)
    d.line([(cx, cy - r), (cx, cy + r)], fill=(150, 165, 200), width=1)
    d.ellipse([cx + 6, cy - 20, cx + 30, cy + 4], fill=(235, 235, 220))
    d.ellipse([cx - 34, cy + 12, cx - 12, cy + 34], fill=(235, 235, 220))
    # red sun over a low skyline
    d.ellipse([700, 185, 780, 265], fill=RED)
    base = 330
    skyline = [(430, base), (430, 285), (470, 285), (470, 262), (510, 262),
               (510, 292), (560, 292), (560, 272), (600, 272), (600, 300),
               (650, 300), (650, 282), (700, 282), (700, 306), (760, 306),
               (760, 288), (810, 288), (810, 312), (870, 312), (870, 292),
               (920, 292), (920, 306), (996, 306), (996, base)]
    d.polygon(skyline, fill=(10, 20, 42))

    # ---- Lead headline ----
    y = kicker(d, 28, 340, "THE LEAD  ·  CHINA")
    head = font(SERIF_B, 56)
    d.text((28, y), "KIM IN BEIJING", font=head, fill=INK)
    y += 66
    y = para(d, 28, y,
             "Xi Jinping pledges \u201csteadfast support\u201d and tighter ties as the North Korean "
             "leader makes his first state visit in fifteen years.",
             font(SERIF, 23), W - 56, 28)
    y += 4
    y = para(d, 28, y,
             "The two leaders met in the Great Hall of the People and agreed to deepen economic "
             "and diplomatic cooperation, putting Beijing back at the centre of peninsula diplomacy.",
             font(SERIF, 19), W - 56, 26)
    y += 8
    rule(d, 28, y, W - 28, 2)

    # ---- Two columns ----
    col_y = y + 14
    mid = W // 2
    d.line([(mid, col_y), (mid, col_y + 158)], fill=GREY, width=1)

    lx = 28
    ly = kicker(d, lx, col_y, "INDIA  ·  PARLIAMENT")
    hl = font(SERIF_B, 27)
    ly = para(d, lx, ly, "House to grow to 850 seats", hl, mid - lx - 24, 32)
    ly += 4
    para(d, lx, ly,
         "The Lok Sabha passes the Delimitation Bill 363\u2013166, with a 33% women's quota. "
         "The opposition calls the plan \u201cvote theft\u201d.",
         font(SERIF, 17), mid - lx - 24, 22)

    rx = mid + 24
    ry = kicker(d, rx, col_y, "UNITED STATES  ·  WASHINGTON")
    ry = para(d, rx, ry, "Senate opens Epstein suits", hl, W - 28 - rx, 32)
    ry += 4
    para(d, rx, ry,
         "The Senate passes a bill letting states and victims sue over the Epstein files "
         "and sends it to President Trump.",
         font(SERIF, 17), W - 28 - rx, 22)

    y = col_y + 172
    rule(d, 28, y, W - 28, 2)

    # ---- Bottom band: three briefs ----
    top = y + 14
    bw = (W - 56 - 2 * 20) // 3
    briefs = [
        ("WEATHER  ·  CALIFORNIA",
         "Storm slams the south",
         "Extreme rainfall brings flash floods and mudslides to Southern California as a "
         "powerful winter storm reaches the coast."),
        ("AFRICA  ·  MAURITANIA",
         "Migrant boat sinks",
         "Scores are feared dead after a boat carrying migrants capsizes off the coast; "
         "rescue crews search for survivors."),
        ("DEFENCE  ·  SPACE",
         "China tested space weapon",
         "The Pentagon says China tested a space weapon in October, in the latest warning "
         "over the race for the high ground."),
    ]
    bx = 28
    for kick, head_text, text in briefs:
        by = kicker(d, bx, top, kick)
        by = para(d, bx, by, head_text, font(SERIF_B, 21), bw, 25)
        by += 2
        para(d, bx, by, text, font(SERIF, 15), bw, 20)
        bx += bw + 20
        if bx < W - 28:
            d.line([(bx - 10, top), (bx - 10, top + 148)], fill=GREY, width=1)

    y = top + 162
    rule(d, 28, y, W - 28, 2)
    y += 10
    tick = font(SANS, 16)
    ticker = ("ALSO:  India\u2013NZ Test drawn  ·  \u201cSlopaganda\u201d is Oxford's Word of the Year  ·  "
              "Estonia shuts its Russia border")
    d.text((28, y), ticker, font=tick, fill=GREY)
    y += 26
    rule(d, 28, y, W - 28, 2)
    y += 10
    foot = font(SANS, 15)
    d.text((28, y), "Compiled from the day's wires — AP · AFP · Reuters", font=foot, fill=GREY)

    img.save(OUT, "PNG")
    print("wrote", OUT, img.size)


if __name__ == "__main__":
    main()
