#!/usr/bin/env python3
"""Build entry.png for make.fun news-image-20261127.

Front page of THE WORLD TODAY, Friday 27 November 2026.
Draws with Pillow at build time; deterministic (no randomness, no time,
no network). Run: PYTHONHASHSEED=0 python3 build.py
Writes entry.png (1024x1024) next to this file.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (246, 241, 231)
INK = (20, 20, 20)
MUTED = (90, 84, 72)
RED = (179, 32, 44)
NAVY = (28, 47, 74)
NAVY_DARK = (18, 32, 54)
SKY = (214, 226, 238)
GOLD = (212, 160, 40)
RULE = (60, 55, 48)
PANEL = (238, 232, 219)
MAP_BG = (226, 234, 240)
LAND = (196, 205, 178)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SERIF_B = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_w, fill=INK, lh=None, max_lines=None):
    lines = wrap(draw, text, fnt, max_w)
    if max_lines is not None:
        lines = lines[:max_lines]
    if lh is None:
        lh = int(fnt.size * 1.28)
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += lh
    return y


def text_h(fnt, lines=1, lh=None):
    if lh is None:
        lh = int(fnt.size * 1.28)
    return lh * lines


def rule(draw, x0, x1, y, width=2, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


def draw_skyline(draw, x, y, w, h):
    """Night skyline with a lightning bolt over a power grid."""
    draw.rectangle([x, y, x + w, y + h], fill=NAVY_DARK)
    # stars
    stars = [(18, 14), (52, 8), (96, 20), (150, 10), (205, 22), (262, 12),
             (330, 18), (400, 8), (470, 16), (540, 10), (585, 20), (120, 30),
             (300, 28), (500, 30), (610, 8)]
    for sx, sy in stars:
        if sx < w:
            draw.ellipse([x + sx - 1, y + sy - 1, x + sx + 1, y + sy + 1],
                         fill=(240, 240, 220))
    # moon
    draw.ellipse([x + w - 52, y + 10, x + w - 22, y + 40], fill=(238, 230, 190))
    # buildings (x offsets relative, heights)
    buildings = [(0, 46, 52, 62), (56, 30, 46, 78), (106, 52, 58, 56),
                 (168, 24, 40, 84), (212, 44, 62, 64), (278, 34, 48, 74),
                 (330, 56, 54, 52), (388, 28, 44, 80), (436, 48, 58, 60),
                 (498, 36, 46, 72), (548, 54, 56, 56), (608, 40, 14, 68)]
    base = y + h
    for bx, top, bw, bh in buildings:
        if bx + bw > w:
            bw = w - bx
        if bw <= 0:
            continue
        draw.rectangle([x + bx, base - bh, x + bx + bw, base],
                       fill=(10, 18, 32))
        # lit windows
        for wy in range(base - bh + 8, base - 6, 12):
            for wx in range(x + bx + 6, x + bx + bw - 4, 12):
                if (wx * 7 + wy * 13) % 5 < 2:
                    draw.rectangle([wx, wy, wx + 4, wy + 5], fill=GOLD)
    # transmission tower silhouette on the right
    tx, ty = x + w - 92, base
    draw.line([(tx, ty), (tx + 14, ty - 62)], fill=(10, 18, 32), width=3)
    draw.line([(tx + 28, ty), (tx + 14, ty - 62)], fill=(10, 18, 32), width=3)
    draw.line([(tx - 6, ty - 44), (tx + 34, ty - 44)], fill=(10, 18, 32), width=3)
    draw.line([(tx - 2, ty - 54), (tx + 30, ty - 54)], fill=(10, 18, 32), width=3)
    # lightning bolt
    bolt = [(x + 250, y + 6), (x + 224, y + 46), (x + 240, y + 46),
            (x + 214, y + 84), (x + 252, y + 36), (x + 236, y + 36),
            (x + 262, y + 6)]
    draw.polygon(bolt, fill=(255, 214, 64), outline=(230, 170, 20))
    # caption strip
    draw.rectangle([x, base - 20, x + w, base], fill=(0, 0, 0, 0))
    cap = font(SANS_B, 13)
    draw.text((x + 10, base - 19),
              "KYIV: THE GRID UNDER FIRE  |  PHOTO ILLUSTRATION",
              font=cap, fill=(235, 235, 225))


def draw_map(draw, x, y, w, h):
    """Schematic world map with the day's seven cities."""
    draw.rectangle([x, y, x + w, y + h], fill=MAP_BG)
    # very schematic continents (polygons in panel coords)
    continents = [
        # North America
        [(18, 34), (52, 18), (96, 16), (128, 30), (118, 58), (96, 78),
         (66, 84), (38, 66), (22, 52)],
        # South America
        [(84, 108), (108, 104), (122, 126), (112, 164), (96, 178),
         (84, 150), (76, 124)],
        # Europe
        [(168, 26), (196, 14), (224, 20), (232, 38), (214, 52), (192, 54),
         (176, 44)],
        # Africa
        [(172, 78), (206, 68), (232, 78), (238, 108), (224, 148),
         (202, 158), (186, 128), (172, 104)],
        # Asia
        [(238, 18), (300, 8), (322, 22), (316, 52), (292, 66), (262, 58),
         (244, 40)],
        # Australia
        [(282, 148), (312, 144), (322, 158), (300, 168), (282, 160)],
    ]
    for poly in continents:
        draw.polygon([(x + px, y + py) for px, py in poly], fill=LAND,
                     outline=(150, 160, 140))
    # graticule
    for gx in range(0, w, 44):
        draw.line([(x + gx, y), (x + gx, y + h)], fill=(200, 210, 220), width=1)
    for gy in range(0, h, 44):
        draw.line([(x, y + gy), (x + w, y + gy)], fill=(200, 210, 220), width=1)
    # cities: name, lon, lat, label dx, dy, anchor
    cities = [
        ("Kyiv", 30.5, 50.4, 6, -16),
        ("New York", -74.0, 40.7, 10, -16),
        ("Brussels", 4.4, 50.8, -66, -18),
        ("Belgrade", 20.5, 44.8, 8, 10),
        ("Hong Kong", 114.2, 22.3, -78, 8),
        ("Cairo", 31.2, 30.0, 8, 4),
        ("Pittsburgh", -80.0, 40.4, -8, 16),
    ]
    lab_f = font(SANS_B, 13)
    for name, lon, lat, dx, dy in cities:
        px = x + int((lon + 125.0) / 260.0 * (w - 8)) + 4
        py = y + int((66.0 - lat) / 52.0 * (h - 8)) + 4
        draw.ellipse([px - 6, py - 6, px + 6, py + 6], fill=RED,
                     outline=(255, 255, 255), width=2)
        lx, ly = px + dx, py + dy
        # halo then text
        for ox, oy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            draw.text((lx + ox, ly + oy), name, font=lab_f, fill=(255, 255, 255))
        draw.text((lx, ly), name, font=lab_f, fill=INK)


def draw_storm_icon(draw, x, y, s=64):
    """Cloud with rain and a lightning bolt."""
    draw.ellipse([x + 6, y + 8, x + 34, y + 34], fill=(120, 128, 138))
    draw.ellipse([x + 24, y + 2, x + 52, y + 30], fill=(120, 128, 138))
    draw.ellipse([x + 40, y + 10, x + 60, y + 34], fill=(96, 104, 116))
    draw.rectangle([x + 6, y + 24, x + 60, y + 36], fill=(96, 104, 116))
    bolt = [(x + 34, y + 34), (x + 24, y + 52), (x + 32, y + 52),
            (x + 26, y + 64), (x + 42, y + 40), (x + 34, y + 40),
            (x + 44, y + 34)]
    draw.polygon(bolt, fill=(255, 214, 64), outline=(230, 170, 20))
    for rx in (10, 22, 48, 56):
        draw.line([(x + rx, y + 44), (x + rx - 3, y + 56)],
                  fill=(70, 110, 160), width=2)


def draw_eu_icon(draw, x, y, s=64):
    """Circle of twelve gold stars on navy."""
    draw.rectangle([x, y, x + s, y + s], fill=NAVY)
    import math
    cx, cy, r = x + s / 2, y + s / 2, 20
    for i in range(12):
        a = -math.pi / 2 + i * math.pi / 6
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        draw.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=GOLD)
    draw.text((x + 18, y + 24), "EU", font=font(SANS_B, 18), fill=(255, 255, 255))


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 26
    X1 = W - M  # 998

    # ---- Masthead ----
    rule(d, M, X1, 28, width=3)
    title_f = font(SERIF_B, 56)
    title = "THE WORLD TODAY"
    tw = d.textlength(title, font=title_f)
    d.text(((W - tw) / 2, 34), title, font=title_f, fill=INK)
    # date strip
    strip_y = 106
    small_f = font(SANS, 13)
    d.text((M, strip_y + 4), "EST. 13 NOV 2026", font=small_f, fill=MUTED)
    right_txt = "ONE DAY  •  ONE PAGE"
    d.text((X1 - d.textlength(right_txt, font=small_f), strip_y + 4),
           right_txt, font=small_f, fill=MUTED)
    pill_f = font(SANS_B, 21)
    pill_txt = "FRIDAY  27  NOVEMBER  2026"
    pw = d.textlength(pill_txt, font=pill_f) + 36
    px = (W - pw) / 2
    d.rounded_rectangle([px, strip_y - 2, px + pw, strip_y + 30],
                        radius=15, fill=INK)
    d.text((px + 18, strip_y + 2), pill_txt, font=pill_f, fill=(255, 255, 255))
    rule(d, M, X1, 140, width=3)
    rule(d, M, X1, 144, width=1)

    # ---- Hero (left) + Map (right) ----
    hero_x, hero_w = M, 622
    map_x, map_w = 660, 338
    block_y, block_h = 154, 320
    # hero art
    draw_skyline(d, hero_x, block_y, hero_w, 88)
    hy = block_y + 96
    kick_f = font(SANS_B, 15)
    d.text((hero_x, hy), "UKRAINE  •  KYIV  •  THURSDAY 26 NOVEMBER",
           font=kick_f, fill=RED)
    hy += 21
    head_f = font(SERIF_B, 36)
    head = ("Zelenskyy warns Russia is readying a new "
            "massive strike on the power grid")
    hy = draw_wrapped(d, hero_x, hy, head, head_f, hero_w, fill=INK, lh=42,
                      max_lines=2)
    hy += 4
    body_f = font(SERIF, 18)
    body = ('President Volodymyr Zelenskyy said Russia is "completing '
            'preparations for a new massive strike" on Ukraine\u2019s energy '
            'grid. Overnight, ballistic missiles and 113 drones struck; '
            'crews are restoring power in six regions. Ukraine sends 7 '
            'diesel generators to Dnipropetrovsk region on Friday.')
    hy = draw_wrapped(d, hero_x, hy, body, body_f, hero_w, lh=22)
    assert hy <= block_y + block_h + 4, f"hero overflow {hy}"

    # map panel
    mx, my = map_x, block_y
    d.rectangle([mx, my, mx + map_w, my + block_h], outline=RULE, width=2)
    d.rectangle([mx, my, mx + map_w, my + 30], fill=NAVY)
    d.text((mx + 10, my + 6), "WHERE THE DAY HAPPENED",
           font=font(SANS_B, 14), fill=(255, 255, 255))
    draw_map(d, mx + 4, my + 34, map_w - 8, 216)
    cap_y = my + 256
    cap_f = font(SERIF, 14)
    draw_wrapped(d, mx + 10, cap_y,
                 "Seven cities, seven stories: Kyiv, New York, Brussels, "
                 "Belgrade, Hong Kong, Cairo and Pittsburgh.",
                 cap_f, map_w - 20, lh=18, max_lines=2)

    # ---- Leads ----
    lead_y = 490
    lead_h = 164
    rule(d, M, X1, lead_y - 8, width=2)
    col_w = 474
    # Lead 2: storm
    lx = M
    d.text((lx, lead_y), "UNITED STATES  •  THURSDAY 26 NOVEMBER",
           font=kick_f, fill=RED)
    draw_storm_icon(d, lx + col_w - 66, lead_y - 2)
    ly = lead_y + 22
    lh_f = font(SERIF_B, 26)
    ly = draw_wrapped(d, lx, ly, "Thanksgiving storm lashes the East Coast",
                      lh_f, col_w - 76, lh=30, max_lines=2)
    ly += 3
    lb_f = font(SERIF, 16)
    ly = draw_wrapped(
        d, lx, ly,
        "Gusts to 70 mph cut power to hundreds of thousands. 417 flights "
        "were cancelled, about 1,800 delayed. The 100th Macy\u2019s parade in "
        "New York was postponed \u2014 the first weather reschedule ever. "
        "56 mph at LaGuardia.",
        lb_f, col_w, lh=20, max_lines=4)
    assert ly <= lead_y + lead_h + 4, f"lead2 overflow {ly}"
    # Lead 3: EU
    lx = 512
    d.text((lx, lead_y), "EUROPE  •  BRUSSELS  •  THU 26 NOV",
           font=kick_f, fill=RED)
    draw_eu_icon(d, lx + col_w - 66, lead_y - 2)
    ly = lead_y + 22
    ly = draw_wrapped(d, lx, ly, "EU split over \u20ac45B loan for Ukraine",
                      lh_f, col_w - 76, lh=31, max_lines=2)
    ly += 3
    ly = draw_wrapped(
        d, lx, ly,
        "Leaders failed to agree a \u20ac45B loan \u2014 \u20ac25B military, "
        "\u20ac20B civilian \u2014 on top of an earlier \u20ac90B. Hungary, "
        "Slovakia and Czechia seek opt-outs; Bulgaria backs the civilian "
        "part only. Next summit 17\u201318 Dec.",
        lb_f, col_w, lh=20, max_lines=4)
    assert ly <= lead_y + lead_h + 4, f"lead3 overflow {ly}"

    # ---- Small stories: 3 x 2 ----
    smalls = [
        ("PRISONER SWAP  •  EXPECTED",
         "Largest swap yet \u201cvery soon\u201d",
         "Kushner: Russia and Ukraine will hold the largest prisoner swap "
         "of the war \u201cvery soon, before the holidays\u201d. Thousands "
         "to return."),
        ("SPORT  •  PITTSBURGH",
         "Steelers release Aaron Rodgers",
         "Benched Tuesday, released Wednesday after criticising his coach. "
         "Rudolph starts Friday v 8\u20132 Denver. 10 starts, "
         "2,241 yds, 16 TD."),
        ("HONG KONG  •  THURSDAY 26 NOV",
         "One year after the Wang Fuk fire",
         "A year after the Wang Fuk Court fire killed 168, residents lay "
         "flowers at Tai Po. No official memorial. Grants: HK$630M."),
        ("SERBIA  •  THURSDAY 26 NOV",
         "Serbia votes for president 27 Dec",
         "Speaker Cupic calls an early presidential vote. Vucic resigned "
         "27 Sep; Student List won 25 Oct: 53.01%, 140/250."),
        ("EGYPT  •  WEDNESDAY 25 NOV",
         "Giza tanker fire: 31 dead",
         "A fuel tanker overturned on the Ring Road at Al-Warraq; a car "
         "hit it at about 70 mph. 31 killed, 21 injured; 27 vehicles "
         "destroyed."),
        ("BLACK FRIDAY  •  FRIDAY 27 NOV",
         "Shoppers buy basics as well as gifts",
         "Shoppers buy essentials as well as gifts. Salesforce: November "
         "discounts 8% bigger than last year; $82.5B online 1\u201322 "
         "Nov."),
    ]
    sy = 666
    box_w, box_h = 316, 108
    gap_x, gap_y = 12, 10
    sk_f = font(SANS_B, 12)
    sh_f = font(SERIF_B, 17)
    sb_f = font(SERIF, 14)
    for i, (kick, head, body) in enumerate(smalls):
        bx = M + (i % 3) * (box_w + gap_x)
        by = sy + (i // 3) * (box_h + gap_y)
        rule(d, bx, bx + box_w, by, width=2, fill=RED)
        d.text((bx, by + 6), kick, font=sk_f, fill=RED)
        yy = by + 24
        yy = draw_wrapped(d, bx, yy, head, sh_f, box_w, lh=20, max_lines=1)
        n_body = len(wrap(d, body, sb_f, box_w))
        assert n_body <= 3, f"small {i} body needs {n_body} lines: {body!r}"
        yy = draw_wrapped(d, bx, yy + 2, body, sb_f, box_w, lh=16, max_lines=3)
        assert yy <= by + box_h + 2, f"small {i} overflow {yy}"

    # ---- Also on ----
    ay = 900
    rule(d, M, X1, ay, width=2)
    ay += 8
    d.text((M, ay), "ALSO ON", font=font(SANS_B, 14), fill=RED)
    also = [
        "1. US proposes tariffs of up to 35% on Vietnam goods; Hanoi seeks "
        "a deal to cut it to 20%.",
        "2. EU leaders pick Pablo Hernandez de Cos as next ECB president; "
        "he takes over from Lagarde in February.",
        "3. US approves a possible $621.9M F-16 support sale for Ukraine, "
        "paid for by four European allies.",
    ]
    af = font(SERIF, 14)
    for i, item in enumerate(also):
        ax = M + 84 + i * 300
        draw_wrapped(d, ax, ay, item, af, 288, lh=17, max_lines=3)

    # ---- Footer ----
    fy = 966
    rule(d, M, X1, fy, width=2)
    ff = font(SANS, 11)
    draw_wrapped(
        d, M, fy + 6,
        "DATE CHECK \u2014 Hero Thu 26 Nov  •  Storm Thu 26 Nov  •  EU Thu 26 Nov  •  "
        "Swap expected, reported Thu 26 Nov  •  Rodgers Tue 25\u2013Wed 26 Nov  •  "
        "Hong Kong Thu 26 Nov  •  Serbia Thu 26 Nov  •  Giza Wed 25 Nov  •  "
        "Black Friday Fri 27 Nov  •  Also On Thu 25\u201326 Nov",
        ff, X1 - M, fill=MUTED, lh=13, max_lines=2)
    draw_wrapped(
        d, M, fy + 34,
        "SOURCES \u2014 AP  •  Reuters  •  Helsinki Times  •  Anadolu  •  SI / theScore / NBC Sports  •  "
        "Salesforce / Adobe  •  USTR  •  US State Department.",
        ff, X1 - M, fill=MUTED, lh=14, max_lines=1)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
