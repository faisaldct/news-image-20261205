#!/usr/bin/env python3
"""Draw the news-image-20261205 entry: a one-page newspaper front page
summing up world news of Saturday 5 December 2026.

Deterministic: no randomness, no timestamps, no network. Run:
    python3 draw_news.py
Writes entry.png (1024x1024, PNG) next to this script.
"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (250, 245, 236)
INK = (18, 18, 18)
NAVY = (20, 38, 63)
RED = (178, 34, 34)
GOLD = (233, 180, 30)
GOLD_DARK = (190, 140, 10)
GRAY = (96, 92, 84)
RULE = (178, 168, 150)
SKY = (208, 229, 241)
SEA = (126, 178, 213)
PANEL = (235, 240, 244)

FONT_DIR = "/usr/share/fonts/truetype/noto"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_BLACK = lambda s: font("NotoSerifDisplay-Black.ttf", s)
SERIF_BOLD = lambda s: font("NotoSerif-Bold.ttf", s)
SANS_BLACK = lambda s: font("NotoSansDisplay-Black.ttf", s)
SANS_BOLD = lambda s: font("NotoSans-Bold.ttf", s)
SANS_MED = lambda s: font("NotoSans-Medium.ttf", s)
SANS_REG = lambda s: font("NotoSans-Regular.ttf", s)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines."""
    lines, cur = [], ""
    for word in text.split(" "):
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


def draw_centered(draw, cx, y, text, fnt, fill):
    draw.text((cx, y), text, font=fnt, fill=fill, anchor="ma")


def draw_tracked(draw, x, y, text, fnt, fill, tracking=4):
    """Draw text with extra letter spacing, left aligned."""
    cx = x
    for ch in text:
        draw.text((cx, y), ch, font=fnt, fill=fill)
        cx += draw.textlength(ch, font=fnt) + tracking
    return cx


# ---------------------------------------------------------------- icons
def icon_burst(d, x, y, s):
    """Explosion burst (Kyiv strike) inside a s x s box at (x, y)."""
    d.rectangle([x, y, x + s, y + s], fill=(251, 235, 232))
    cx, cy = x + s // 2, y + s // 2
    # radiating spikes
    import math
    for k in range(12):
        a = math.radians(k * 30)
        a2 = math.radians(k * 30 + 12)
        r1, r2 = 46, 20
        p1 = (cx + r1 * math.cos(a), cy + r1 * math.sin(a))
        p2 = (cx + r2 * math.cos(a2), cy + r2 * math.sin(a2))
        a3 = math.radians(k * 30 + 30)
        p3 = (cx + r1 * math.cos(a3), cy + r1 * math.sin(a3))
        d.polygon([p1, p2, p3], fill=(232, 126, 20))
    d.ellipse([cx - 18, cy - 18, cx + 18, cy + 18], fill=RED)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=GOLD)


def icon_atom(d, x, y, s):
    """Atom symbol (Sarov nuclear lab) inside a s x s box at (x, y)."""
    d.rectangle([x, y, x + s, y + s], fill=(223, 233, 240))
    cx, cy = x + s // 2, y + s // 2
    # three orbit ellipses
    d.ellipse([cx - 40, cy - 14, cx + 40, cy + 14], outline=NAVY, width=3)
    d.ellipse([cx - 14, cy - 40, cx + 14, cy + 40], outline=(36, 90, 140), width=3)
    d.ellipse([cx - 34, cy - 34, cx + 34, cy + 34], outline=GOLD_DARK, width=3)
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=RED)


def icon_court(d, x, y, s):
    """Courthouse (Bolton sentencing) inside a s x s box at (x, y)."""
    d.rectangle([x, y, x + s, y + s], fill=(235, 240, 244))
    cx = x + s // 2
    # pediment
    d.polygon([(cx - 38, y + 22), (cx + 38, y + 22), (cx, y + 4)], fill=NAVY)
    # columns
    for i in (-1, 0, 1):
        px = cx + i * 24
        d.rectangle([px - 5, y + 28, px + 5, y + 78], fill=NAVY)
    # base
    d.rectangle([cx - 42, y + 78, cx + 42, y + 88], fill=NAVY)
    d.rectangle([cx - 46, y + 88, cx + 46, y + 94], fill=GOLD_DARK)


def icon_flame(d, x, y, s):
    """Flame (Papua riots) inside a s x s box at (x, y)."""
    d.rectangle([x, y, x + s, y + s], fill=(251, 235, 232))
    cx = x + s // 2
    # outer flame: teardrop polygon
    outer = [(cx, y + 10), (cx + 26, y + 44), (cx + 30, y + 66),
             (cx + 16, y + 92), (cx - 16, y + 92), (cx - 30, y + 66),
             (cx - 26, y + 44)]
    d.polygon(outer, fill=(232, 126, 20))
    inner = [(cx, y + 40), (cx + 13, y + 60), (cx + 15, y + 74),
             (cx + 8, y + 86), (cx - 8, y + 86), (cx - 15, y + 74),
             (cx - 13, y + 60)]
    d.polygon(inner, fill=GOLD)


def draw_jet_scene(d, x0, y0, x1, y1):
    """F-16 going down over the strait, drone boat below, inside the box."""
    d.rectangle([x0, y0, x1, y1], fill=SKY)
    # sun with a soft halo ring
    d.ellipse([x0 + 12, y0 + 10, x0 + 58, y0 + 56], outline=(240, 205, 90), width=3)
    d.ellipse([x0 + 18, y0 + 16, x0 + 52, y0 + 50], fill=GOLD)
    # smoke trail from the jet (descending, left to right), fading out
    for i, (sx, sy, sr) in enumerate(((x0 + 40, y0 + 96, 10), (x0 + 78, y0 + 112, 13),
                                      (x0 + 116, y0 + 128, 16), (x0 + 152, y0 + 142, 19))):
        shade = 150 + i * 14
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(shade, shade, shade))
    # jet: nose right, diving down-right; fuselage + wings + tail
    nose = (x1 - 34, y0 + 168)
    tail = (x0 + 168, y0 + 128)
    # fuselage
    d.polygon([nose, (x0 + 196, y0 + 138), tail, (x0 + 178, y0 + 152),
               (x0 + 214, y0 + 158), nose], fill=(70, 80, 95))
    # canopy
    d.polygon([(x1 - 96, y0 + 148), (x1 - 66, y0 + 156), (x1 - 88, y0 + 164),
               (x1 - 104, y0 + 158)], fill=(120, 180, 220))
    # main wing (swept back, below fuselage)
    d.polygon([(x0 + 210, y0 + 150), (x0 + 252, y0 + 196), (x0 + 226, y0 + 198),
               (x0 + 196, y0 + 162)], fill=(52, 62, 78))
    # tail fin
    d.polygon([(x0 + 176, y0 + 134), (x0 + 158, y0 + 96), (x0 + 172, y0 + 96),
               (x0 + 190, y0 + 132)], fill=(52, 62, 78))
    # sea
    sea_y = y0 + 216
    d.rectangle([x0, sea_y, x1, y1], fill=SEA)
    # horizon highlight where sky meets sea
    d.line([x0, sea_y, x1, sea_y], fill=(190, 220, 238), width=2)
    # waves
    for wy in (sea_y + 26, sea_y + 52, sea_y + 78):
        for wx in range(x0 + 8, x1 - 20, 52):
            d.arc([wx, wy, wx + 36, wy + 14], start=180, end=360, fill=(255, 255, 255), width=3)
    # drone boat on the sea (left-center)
    bx0, by0 = x0 + 96, sea_y + 30
    d.polygon([(bx0, by0), (bx0 + 96, by0), (bx0 + 82, by0 + 22), (bx0 + 14, by0 + 22)], fill=(30, 42, 58))
    d.rectangle([bx0 + 34, by0 - 16, bx0 + 62, by0], fill=(240, 240, 235))
    d.line([bx0 + 48, by0 - 16, bx0 + 48, by0 - 34], fill=(30, 42, 58), width=3)
    d.ellipse([bx0 + 44, by0 - 40, bx0 + 52, by0 - 32], fill=RED)
    # caption chip for the boat: a dark bar so the label reads over the waves
    label = "DRONE BOAT"
    lf = SANS_BOLD(14)
    lw = d.textlength(label, font=lf)
    cx0, cy0 = bx0 + 2, by0 + 28
    d.rectangle([cx0 - 4, cy0 - 3, cx0 + lw + 6, cy0 + 19], fill=(30, 42, 58))
    d.text((cx0, cy0), label, font=lf, fill=(255, 255, 255))
    # PILOT SAFE badge
    bx, by, br = x1 - 60, y0 + 62, 46
    d.ellipse([bx - br, by - br, bx + br, by + br], fill=GOLD, outline=(255, 255, 255), width=4)
    draw_centered(d, bx, by - 26, "PILOT", SANS_BLACK(21), INK)
    draw_centered(d, bx, by + 2, "SAFE", SANS_BLACK(21), INK)


# ---------------------------------------------------------------- page
def build():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # outer frame
    d.rectangle([14, 14, W - 14, H - 14], outline=INK, width=3)
    d.rectangle([22, 22, W - 22, H - 22], outline=RULE, width=1)

    # ---- masthead ----
    d.rectangle([28, 28, W - 28, 162], fill=NAVY)
    draw_centered(d, W // 2, 44, "THE WORLD IN ONE DAY", SERIF_BLACK(54), (255, 255, 255))
    draw_centered(d, W // 2, 108, "SATURDAY  ·  5 DECEMBER 2026", SANS_BOLD(30), GOLD)
    d.line([48, 152, W - 48, 152], fill=(255, 255, 255), width=1)

    # ---- lead story ----
    lx, lw = 40, 590
    ly = 184
    draw_tracked(d, lx, ly, "WAR  •  STRAIT OF HORMUZ", SANS_BLACK(23), RED, tracking=3)
    headline = "F-16 DOWN IN THE STRAIT OF HORMUZ"
    hf = SERIF_BLACK(53)
    lines = wrap(d, headline, hf, lw)
    hy = ly + 38
    for line in lines:
        d.text((lx, hy), line, font=hf, fill=INK)
        hy += 62
    deck = "Pilot rescued by drone boat — cause under investigation."
    df = SANS_REG(26)
    dy = hy + 6
    for line in wrap(d, deck, df, lw):
        d.text((lx, dy), line, font=df, fill=(48, 48, 48))
        dy += 33
    deck2 = "Pentagon treats it as a likely shoot-down, the Post reports."
    for line in wrap(d, deck2, df, lw):
        d.text((lx, dy), line, font=df, fill=(48, 48, 48))
        dy += 33

    # lead illustration (right column)
    draw_jet_scene(d, 652, 184, 984, 500)
    # caption under the illustration, right-aligned to the picture box
    cap = "Illustration: an F-16 over the Strait of Hormuz."
    cw = d.textlength(cap, font=SANS_REG(13))
    d.text((984 - cw, 504), cap, font=SANS_REG(13), fill=GRAY)

    # rule under lead
    d.line([40, 522, 984, 522], fill=INK, width=3)
    d.line([40, 528, 984, 528], fill=RULE, width=1)

    # ---- secondary grid 2x2 ----
    stories = [
        ("RUSSIAN MISSILES HIT KYIV AGAIN",
         "2 killed, 11 wounded in Friday evening attack.", icon_burst),
        ("BLAST AT RUSSIA'S SECRET NUKE LAB",
         "5 dead at Sarov; officials say no radiation leak.", icon_atom),
        ("BOLTON JAILED FOR 6 MONTHS",
         "Ex-Trump aide kept classified files; $2.25M fine.", icon_court),
        ("PAPUA RIOTS LEAVE 62 DEAD",
         "69 hurt, 11,000 displaced in Indonesia's east.", icon_flame),
    ]
    cell_w, cell_h = 462, 128
    origins = [(40, 544), (522, 544), (40, 688), (522, 688)]
    tf = SANS_BOLD(25)
    for (title, deck2, icon), (ox, oy) in zip(stories, origins):
        icon(d, ox, oy + 4, 104)
        tx = ox + 120
        tw = cell_w - 120
        tlines = wrap(d, title, tf, tw)[:2]
        ty = oy + 2
        for line in tlines:
            d.text((tx, ty), line, font=tf, fill=INK)
            ty += 31
        dlines = wrap(d, deck2, SANS_REG(20), tw)[:2]
        for line in dlines:
            d.text((tx, ty + 2), line, font=SANS_REG(20), fill=GRAY)
            ty += 24

    # rule above also-today
    d.line([40, 832, 984, 832], fill=INK, width=2)

    # ---- also today strip ----
    draw_tracked(d, 40, 848, "ALSO TODAY", SANS_BLACK(22), RED, tracking=3)
    items = [
        "Bitcoin drops below $50,000 — worst week since 2022.",
        "Trump asks Congress for a $1.5 trillion defense budget.",
        "Nvidia CEO grilled by the Senate over China ties.",
        "China-linked hackers used AI to breach US agencies.",
    ]
    col_w = 226
    itf = SANS_REG(19)
    for i, item in enumerate(items):
        ox = 40 + i * (col_w + 10)
        iy = 884
        for line in wrap(d, item, itf, col_w):
            d.text((ox, iy), line, font=itf, fill=(48, 48, 48))
            iy += 25

    # ---- footer ----
    d.line([40, 972, 984, 972], fill=RULE, width=1)
    draw_centered(d, W // 2, 980, "5 DECEMBER 2026  •  WORLD NEWS IN ONE IMAGE",
                  SANS_BOLD(17), GRAY)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
