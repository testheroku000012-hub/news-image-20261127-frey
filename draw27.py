#!/usr/bin/env python3
"""Draw THE WORLD TODAY — Fri 27 Nov 2026 front page (1024x1024).

Fresh build for news-image-20261127. Supersampled x4 + LANCZOS.
Deterministic: no randomness, no clock, fixed fonts. Two runs
(PYTHONHASHSEED=0) must produce byte-identical entry.png.
"""
import hashlib
import os
import sys

from PIL import Image, ImageDraw, ImageFont

S = 4                      # supersampling factor
W = 1024                   # final width/height in pixels
HERE = os.path.dirname(os.path.abspath(__file__))

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (246, 241, 231)
CARD = (255, 253, 247)
INK = (27, 27, 27)
MUTED = (90, 83, 72)
CRIMSON = (142, 31, 31)
CRIMSON_DK = (110, 20, 20)
NAVY = (22, 38, 78)
PINE = (30, 77, 46)
BAND = (239, 231, 214)
AMBER = (240, 168, 50)
FLAME = (232, 106, 26)
FLAME_Y = (246, 201, 69)
CREAM = (246, 241, 231)
LINE = (27, 27, 27)

_font_cache = {}


def font(path, size):
    key = (path, size)
    if key not in _font_cache:
        _font_cache[key] = ImageFont.truetype(path, size * S)
    return _font_cache[key]


def fit(draw, path, size, text, max_w):
    """Largest font size <= size that fits text in max_w (1024-space)."""
    s = size
    while s > 6:
        f = font(path, s)
        if draw.textlength(text, font=f) <= max_w * S:
            return f
        s -= 1
    raise ValueError("cannot fit: %r in %d" % (text, max_w))


def wrap(draw, fnt, text, max_w):
    """Word-wrap text to lines fitting max_w (1024-space)."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w * S:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text(draw, x, y, s, fnt, fill, anchor="la"):
    draw.text((x * S, y * S), s, font=fnt, fill=fill, anchor=anchor)


def rect(draw, x0, y0, x1, y1, fill):
    draw.rectangle([x0 * S, y0 * S, x1 * S, y1 * S], fill=fill)


def line(draw, x0, y0, x1, y1, fill, width=1):
    draw.line([(x0 * S, y0 * S), (x1 * S, y1 * S)], fill=fill, width=width * S)


def flame_shape(draw, cx, base_y, w, h, col):
    """A flame: two stacked triangles with a curved belly."""
    pts = [
        (cx * S, (base_y - h) * S),
        ((cx + w * 0.42) * S, (base_y - h * 0.42) * S),
        ((cx + w * 0.30) * S, base_y * S),
        ((cx - w * 0.30) * S, base_y * S),
        ((cx - w * 0.42) * S, (base_y - h * 0.42) * S),
    ]
    draw.polygon(pts, fill=col)


def tanker_scene(draw, x0, y0, x1, y1):
    """Schematic tanker on waves with flames, inside (x0,y0,x1,y1)."""
    hull_y = y1 - 46
    # hull
    draw.polygon([
        (x0 * S, hull_y * S),
        ((x1 - 8) * S, hull_y * S),
        ((x1 - 34) * S, (hull_y + 30) * S),
        ((x0 + 26) * S, (hull_y + 30) * S),
    ], fill=(30, 30, 34))
    # deck containers
    cx = x0 + 34
    for i, cw in enumerate((64, 56, 48)):
        rect(draw, cx, hull_y - 34, cx + cw, hull_y - 2, (200, 62, 52) if i == 1 else (226, 226, 220))
        cx += cw + 8
    # funnel
    rect(draw, x1 - 66, hull_y - 52, x1 - 40, hull_y - 2, (27, 27, 27))
    rect(draw, x1 - 66, hull_y - 52, x1 - 40, hull_y - 42, AMBER)
    # flames above the middle container
    fx = x0 + 120
    flame_shape(draw, fx, hull_y - 34, 46, 74, FLAME)
    flame_shape(draw, fx, hull_y - 34, 24, 44, FLAME_Y)
    flame_shape(draw, fx + 74, hull_y - 34, 34, 52, FLAME)
    # rising arrow (price)
    ax0, ay0 = x1 - 96, y0 + 66
    draw.line([(ax0 * S, (ay0 + 44) * S), ((ax0 + 52) * S, ay0 * S)],
              fill=AMBER, width=5 * S)
    draw.polygon([
        ((ax0 + 52) * S, ay0 * S),
        ((ax0 + 30) * S, ay0 * S),
        ((ax0 + 52) * S, (ay0 + 22) * S),
    ], fill=AMBER)
    # waves
    for wy in (y1 - 12, y1 - 2):
        for k in range(4):
            wx = x0 + 8 + k * 78
            draw.arc([(wx * S, (wy - 8) * S), ((wx + 64) * S, (wy + 8) * S)],
                     start=180, end=360, fill=(226, 226, 220), width=3 * S)


def v_chart(draw, x0, y0, x1, y1):
    """V-shaped recovery chart with verified low/close labels.
    Open sat near 50,019 (Tue close 50,018.70); close 50,182.95
    sits above the open, so the close dot rides above the open dot."""
    pts = [(x0, y0 + 16), (x0 + (x1 - x0) * 0.42, y1 - 8), (x1 - 6, y0 + 4)]
    draw.line([(px * S, py * S) for px, py in pts], fill=(240, 168, 50),
              width=4 * S, joint="curve")
    for px, py in pts:
        draw.ellipse([(px - 5) * S, (py - 5) * S, (px + 5) * S, (py + 5) * S],
                     fill=(240, 168, 50))
    f = font(SANS_B, 13)
    text(draw, x0, y1 + 6, "LOW 48,914", f, (200, 205, 225))
    text(draw, x1 - 6, y0 - 2, "CLOSE 50,183", f, (200, 205, 225), anchor="ra")


def twin_bars(draw, x0, y0, x1, y1):
    """Two bars: 204,000 (last year) vs 77,000 (this year)."""
    bw = 52
    gap = 26
    bx = x1 - 2 * bw - gap
    h_big = y1 - y0 - 30
    h_small = int(h_big * 77000 / 204000)
    rect(draw, bx, y1 - h_big, bx + bw, y1, (120, 150, 125))
    rect(draw, bx + bw + gap, y1 - h_small, bx + 2 * bw + gap, y1, CREAM)
    f = font(SANS_B, 13)
    text(draw, bx + bw // 2, y1 - h_big - 20, "204,000", f, (200, 210, 200), anchor="ma")
    text(draw, bx + bw + gap + bw // 2, y1 - h_small - 20, "77,000", f, CREAM, anchor="ma")
    f2 = font(SANS, 11)
    text(draw, bx + bw // 2, y1 + 4, "LAST YR", f2, (170, 180, 170), anchor="ma")
    text(draw, bx + bw + gap + bw // 2, y1 + 4, "THIS YR", f2, (200, 210, 200), anchor="ma")


def brief_icon(draw, kind, x, y, col):
    """Tiny 26x26 geometric icon for a brief."""
    if kind == "ballot":
        rect(draw, x, y + 6, x + 26, y + 26, col)
        line(draw, x + 4, y + 6, x + 22, y + 6, CREAM, 2)
        rect(draw, x + 9, y, x + 17, y + 8, CREAM)
    elif kind == "flame":
        flame_shape(draw, x + 13, y + 26, 22, 24, col)
    elif kind == "rocket":
        draw.polygon([(x + 13) * S, y * S, (x + 22) * S, (y + 20) * S,
                      (x + 4) * S, (y + 20) * S], fill=col)
        rect(draw, x + 11, y + 20, x + 15, y + 26, FLAME)
    elif kind == "arrow":
        draw.line([(x * S, (y + 20) * S), ((x + 26) * S, (y + 4) * S)],
                  fill=col, width=4 * S)
        draw.polygon([((x + 26) * S, (y + 4) * S), ((x + 12) * S, (y + 4) * S),
                      ((x + 26) * S, (y + 18) * S)], fill=col)
    else:  # dot / blast
        draw.ellipse([x * S, y * S, (x + 26) * S, (y + 26) * S], fill=col)
        draw.ellipse([(x + 8) * S, (y + 8) * S, (x + 18) * S, (y + 18) * S],
                     fill=CARD)


BRIEFS = [
    ("ballot", CRIMSON, "ONE SEAT SHORT",
     "NZ coalition 65 of 130 — Luxon needs Opportunity's 7", "FRI 27 NOV"),
    ("blast", INK, "9 KILLED IN GAZA",
     "Overnight strikes hit despite the ceasefire", "THU 26 NOV"),
    ("flame", FLAME, "31 KILLED IN CAIRO",
     "Tanker fire on the Ring Road; 21 hurt", "WED 25 NOV"),
    ("flame", FLAME, "REFINERY BLAST",
     "Bangkok: 9 hurt, 3 critical; plant shut", "THU 26 NOV"),
    ("rocket", NAVY, "KIM: BIGGER ARSENAL",
     "N. Korea orders nuclear expansion — KCNA", "WED 25 NOV"),
    ("arrow", PINE, "RATE 3.25%",
     "Bank of Korea hikes; growth seen at 3.9%", "THU 26 NOV"),
]


def draw_brief(draw, bx, by, bw, bh, kind, col, title, body, date):
    rect(draw, bx, by, bx + bw, by + bh, CARD)
    rect(draw, bx, by, bx + bw, by + 4, col)
    brief_icon(draw, kind, bx + 12, by + 14, col)
    tf = fit(draw, SANS_B, 19, title, bw - 52)
    text(draw, bx + 46, by + 14, title, tf, INK)
    bf = font(SANS, 14)
    lines = wrap(draw, bf, body, bw - 24)
    yy = by + 44
    for ln in lines[:2]:
        text(draw, bx + 12, yy, ln, bf, MUTED)
        yy += 18
    df = font(SANS_B, 11)
    text(draw, bx + bw - 12, by + bh - 18, date, df, col, anchor="ra")


def build():
    img = Image.new("RGB", (W * S, W * S), PAPER)
    d = ImageDraw.Draw(img)
    M = 28

    # ---- masthead ----
    tf = fit(d, SERIF_B, 62, "THE WORLD TODAY", W - 2 * M)
    text(d, W // 2, 12, "THE WORLD TODAY", tf, INK, anchor="ma")
    line(d, M, 78, W - M, 78, INK, 2)
    df = font(SANS_B, 17)
    text(d, M, 84, "FRIDAY, 27 NOVEMBER 2026", df, INK)
    text(d, W - M, 84, "FRONT PAGE", df, INK, anchor="ra")
    line(d, M, 106, W - M, 106, INK, 3)

    # ---- hero: oil under fire ----
    hx0, hy0, hx1, hy1 = M, 114, W - M, 478
    rect(d, hx0, hy0, hx1, hy1, CRIMSON)
    rect(d, hx0, hy0, hx1, hy0 + 6, CRIMSON_DK)
    tx = hx0 + 24
    kf = font(SANS_B, 18)
    text(d, tx, hy0 + 16, "MIDDLE EAST · THU 26 NOV", kf, AMBER)
    hf = fit(d, SERIF_B, 82, "OIL UNDER FIRE", 560)
    text(d, tx, hy0 + 42, "OIL UNDER FIRE", hf, CREAM)
    gf = fit(d, SANS_B, 128, "$96.57", 560)
    text(d, tx, hy0 + 128, "$96.57", gf, CREAM)
    sf = font(SANS_B, 21)
    text(d, tx, hy0 + 258, "BRENT CRUDE — HIGHEST CLOSE SINCE 6 NOV", sf, CREAM)
    text(d, tx, hy0 + 284, "+$1.96  (+2.07%)  ON THURSDAY", sf, AMBER)
    bf = font(SANS, 17)
    yy = hy0 + 316
    for ln in ("IRAN SAYS MINES HIT 2 TANKERS IN HORMUZ",
               "JAZAN REFINERY STRUCK — 1 KILLED, OPS HALTED",
               "HOUTHIS CLAIM RAS TANURA HIT; DRONES DOWNED"):
        text(d, tx, yy, ln, bf, (232, 222, 210))
        yy += 22
    tanker_scene(d, hx0 + 600, hy0 + 30, hx1 - 22, hy1 - 34)
    sf2 = font(SANS_B, 13)
    text(d, hx1 - 22, hy1 - 26, "STRAIT OF HORMUZ", sf2, (200, 170, 160), anchor="ra")

    # ---- markets band (two lines: label row, figures row) ----
    bx0, by0, bx1, by1 = M, 488, W - M, 542
    rect(d, bx0, by0, bx1, by1, BAND)
    line(d, bx0, by0, bx1, by0, INK, 2)
    line(d, bx0, by1, bx1, by1, INK, 2)
    lf = font(SANS_B, 15)
    text(d, bx0 + 12, by0 + 8, "MARKETS · WED 25 NOV", lf, INK)
    nf = font(SANS, 14)
    text(d, bx1 - 12, by0 + 9, "US CLOSED THU — THANKSGIVING", nf, MUTED, anchor="ra")
    mf = font(SANS_B, 19)
    mid = "DOW 50,182.95  +0.33%    S&P 500 7,182.78  −0.25%    NASDAQ 23,585.80  −0.62%"
    text(d, W // 2, by0 + 29, mid, mf, INK, anchor="ma")

    # ---- lead A: Wall Street (navy) ----
    ax0, ay0, ax1, ay1 = M, 548, 506, 760
    rect(d, ax0, ay0, ax1, ay1, NAVY)
    text(d, ax0 + 18, ay0 + 12, "WALL STREET · WED 25 NOV", font(SANS_B, 15), AMBER)
    hf2 = fit(d, SERIF_B, 30, "DOW ERASES 1,100-POINT", 300)
    text(d, ax0 + 18, ay0 + 36, "DOW ERASES", hf2, CREAM)
    text(d, ax0 + 18, ay0 + 68, "1,100-POINT PLUNGE", hf2, CREAM)
    gf2 = fit(d, SANS_B, 60, "1,100", 280)
    text(d, ax0 + 18, ay0 + 108, "1,100", gf2, CREAM)
    text(d, ax0 + 18, ay0 + 172, "POINTS — ERASED IN ONE SESSION", font(SANS_B, 14), (200, 205, 225))
    text(d, ax0 + 18, ay0 + 192, "CLOSES +164.25 AT 50,182.95", font(SANS_B, 14), AMBER)
    v_chart(d, ax1 - 168, ay0 + 116, ax1 - 16, ay1 - 30)

    # ---- lead B: Britain (pine) ----
    cx0, cy0, cx1, cy1 = 518, 548, W - M, 760
    rect(d, cx0, cy0, cx1, cy1, PINE)
    text(d, cx0 + 18, cy0 + 12, "BRITAIN · THU 26 NOV", font(SANS_B, 15), (190, 220, 195))
    hf3 = fit(d, SERIF_B, 30, "UK NET MIGRATION FALLS", 300)
    text(d, cx0 + 18, cy0 + 36, "UK NET MIGRATION", hf3, CREAM)
    text(d, cx0 + 18, cy0 + 68, "FALLS TO 77,000", hf3, CREAM)
    gf3 = fit(d, SANS_B, 60, "77,000", 280)
    text(d, cx0 + 18, cy0 + 108, "77,000", gf3, CREAM)
    text(d, cx0 + 18, cy0 + 172, "LOWEST SINCE 1997 · DOWN 62%", font(SANS_B, 14), (200, 220, 200))
    text(d, cx0 + 18, cy0 + 192, "738,000 IN · 661,000 OUT · ONS", font(SANS_B, 14), (190, 220, 195))
    twin_bars(d, cx1 - 190, cy0 + 116, cx1 - 16, cy1 - 34)

    # ---- six briefs ----
    bw, bh, gap = 314, 92, 13
    for i, (kind, col, title, body, date) in enumerate(BRIEFS):
        row, col_i = divmod(i, 3)
        bx = M + col_i * (bw + gap)
        by = 770 + row * (bh + 10)
        draw_brief(d, bx, by, bw, bh, kind, col, title, body, date)

    # ---- footer: trust layer ----
    ff = font(SANS_B, 14)
    text(d, W // 2, 974, "DATE CHECK: EVERY STORY DATED  ·  SOURCES: REUTERS · AP · ONS · MORNINGSTAR · WSJ · CNN · KCNA",
         ff, INK, anchor="ma")
    ff2 = font(SANS, 13)
    text(d, W // 2, 996, "THE WORLD TODAY · FRI 27 NOV 2026 · FRONT PAGE", ff2, MUTED, anchor="ma")

    out = img.resize((W, W), Image.LANCZOS)
    path = os.path.join(HERE, "entry.png")
    out.save(path, "PNG", optimize=True)
    data = open(path, "rb").read()
    print("entry.png %d bytes sha256 %s" % (len(data), hashlib.sha256(data).hexdigest()))
    if len(data) > 1048576:
        raise SystemExit("entry.png over 1 MiB")
    print("OK: 1024x1024, under 1 MiB")


if __name__ == "__main__":
    build()
