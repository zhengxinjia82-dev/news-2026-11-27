#!/usr/bin/env python3
"""Render the Friday 27 November 2026 front page: 33 dated stories, 9 regions,
15 fields. Light paper, serif masthead, UTC timeline, 3 leads + 10 illustrated
features + 20 briefs, dot-map with 13 pins, DATE CHECK box. All art code-drawn.
Deterministic: same bytes on every run (no time, no randomness)."""
import json, math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
CARD = (255, 253, 246)
INK = (17, 17, 17)
GREY = (85, 85, 85)
RED = (185, 28, 28)
LINE = (201, 194, 174)
NAVY = (30, 58, 95)
BADGE = {"CONFIRMED": (21, 128, 61), "REPORTED": (29, 78, 216),
         "CLAIM": (180, 83, 9), "OFFICIAL": (107, 114, 128)}
FD = "/usr/share/fonts/truetype/dejavu/"

def f_serif_b(sz): return ImageFont.truetype(FD + "DejaVuSerif-Bold.ttf", sz)
def f_serif(sz): return ImageFont.truetype(FD + "DejaVuSerif.ttf", sz)
def f_sans(sz): return ImageFont.truetype(FD + "DejaVuSans.ttf", sz)
def f_sans_b(sz): return ImageFont.truetype(FD + "DejaVuSans-Bold.ttf", sz)

def wrap(text, font, max_w):
    """Greedy wrap on spaces; returns list of lines, each <= max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if font.getlength(t) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def fit(text, font, max_w, max_lines, what):
    lines = wrap(text, font, max_w)
    if len(lines) > max_lines:
        raise SystemExit("OVERFLOW %s: %r -> %d lines (max %d)" % (what, text, len(lines), max_lines))
    return lines

def chip(d, x, y, text, fill, sz=10, h=14):
    f = f_sans_b(sz)
    w = int(f.getlength(text)) + 10
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=fill)
    d.text((x + 5, y + 2), text, font=f, fill=(255, 255, 255))
    return w

def banner_strip(d, x, y, w, h, text, sz):
    """Data banner: dark strip with white bold text, centred."""
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    f = f_sans_b(sz)
    tw = f.getlength(text)
    d.text((x + (w - tw) / 2, y + (h - sz) / 2 - 1), text, font=f, fill=(255, 255, 255))

# ---------------------------------------------------------------- art scenes
def art_parliament(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 245))
    cx, cy, r0 = x + w / 2, y + h - 6, h * 0.62
    for ring, n, col in ((0, 9, (185, 28, 28)), (1, 7, (29, 78, 216)), (2, 5, (107, 114, 128))):
        r = r0 - ring * h * 0.20
        for i in range(n):
            a = math.pi * (0.15 + 0.7 * i / max(1, n - 1))
            px, py = cx + r * math.cos(a), cy - r * math.sin(a)
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=col)
    d.rectangle([x + w / 2 - 14, y + h - 16, x + w / 2 + 14, y + h - 4], fill=(120, 90, 40))

def art_shield(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 238, 245))
    cx, cy, s = x + w / 2, y + h / 2, min(w, h) * 0.42
    pts = [(cx, cy - s), (cx + s * 0.85, cy - s * 0.55), (cx + s * 0.85, cy + s * 0.1),
           (cx, cy + s), (cx - s * 0.85, cy + s * 0.1), (cx - s * 0.85, cy - s * 0.55)]
    d.polygon(pts, outline=NAVY, width=3)
    d.line([(cx - s * 0.4, cy), (cx - s * 0.1, cy + s * 0.35), (cx + s * 0.45, cy - s * 0.35)],
           fill=(21, 128, 61), width=3)

def art_rocket(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(22, 35, 61))
    for sx, sy in ((0.12, 0.2), (0.85, 0.15), (0.7, 0.4), (0.3, 0.55), (0.55, 0.75), (0.92, 0.6)):
        d.ellipse([x + w * sx - 1, y + h * sy - 1, x + w * sx + 1, y + h * sy + 1], fill=(255, 255, 255))
    cx, cy = x + w * 0.5, y + h * 0.42
    bw, bh = w * 0.09, h * 0.34
    d.polygon([(cx, cy - bh), (cx + bw, cy - bh * 0.4), (cx - bw, cy - bh * 0.4)], fill=(185, 28, 28))
    d.rectangle([cx - bw, cy - bh * 0.4, cx + bw, cy + bh * 0.5], fill=(240, 240, 240))
    d.ellipse([cx - bw * 0.4, cy - bh * 0.1, cx + bw * 0.4, cy + bh * 0.3], outline=NAVY, width=2)
    d.polygon([(cx - bw, cy + bh * 0.5), (cx - bw * 1.7, cy + bh * 0.75), (cx - bw * 0.4, cy + bh * 0.5)], fill=(185, 28, 28))
    d.polygon([(cx + bw, cy + bh * 0.5), (cx + bw * 1.7, cy + bh * 0.75), (cx + bw * 0.4, cy + bh * 0.5)], fill=(185, 28, 28))
    d.polygon([(cx - bw * 0.5, cy + bh * 0.5), (cx, cy + bh * 0.95), (cx + bw * 0.5, cy + bh * 0.5)], fill=(245, 158, 11))

def art_chart(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 246, 238))
    n, bw = 4, w * 0.13
    for i in range(n):
        bh = h * (0.25 + 0.18 * i)
        bx = x + w * 0.12 + i * w * 0.2
        d.rectangle([bx, y + h - bh - 4, bx + bw, y + h - 4], fill=(21, 128, 61) if i < 3 else (185, 28, 28))
    d.line([(x + w * 0.08, y + h * 0.3), (x + w * 0.9, y + h * 0.12)], fill=(185, 28, 28), width=2)

def art_car(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 242, 247))
    ry = y + h * 0.72
    d.rectangle([x, ry, x + w, ry + h * 0.14], fill=(60, 60, 60))
    for i in range(6):
        d.line([(x + w * (0.05 + i * 0.17), ry + h * 0.07), (x + w * (0.13 + i * 0.17), ry + h * 0.07)],
               fill=(255, 255, 255), width=2)
    cx, cy = x + w * 0.5, ry - h * 0.28
    d.rounded_rectangle([cx - w * 0.32, cy, cx + w * 0.32, cy + h * 0.3], radius=4, fill=(185, 28, 28))
    d.polygon([(cx - w * 0.18, cy), (cx - w * 0.1, cy - h * 0.22), (cx + w * 0.14, cy - h * 0.22),
               (cx + w * 0.2, cy)], fill=(30, 58, 95))
    for wx in (cx - w * 0.2, cx + w * 0.2):
        d.ellipse([wx - h * 0.09, cy + h * 0.26, wx + h * 0.09, cy + h * 0.44], fill=(17, 17, 17))

def art_flame(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(253, 232, 216))
    cx, cy = x + w * 0.5, y + h * 0.55
    s = min(w, h) * 0.42
    d.polygon([(cx, cy - s), (cx + s * 0.7, cy - s * 0.1), (cx + s * 0.45, cy + s * 0.55),
               (cx - s * 0.45, cy + s * 0.55), (cx - s * 0.7, cy - s * 0.1)],
              fill=(234, 88, 12))
    d.polygon([(cx, cy - s * 0.45), (cx + s * 0.35, cy), (cx, cy + s * 0.4), (cx - s * 0.35, cy)],
              fill=(245, 158, 11))
    for sx, sy in ((0.2, 0.25), (0.8, 0.2), (0.65, 0.45)):
        d.ellipse([x + w * sx - 2, y + h * sy - 2, x + w * sx + 2, y + h * sy + 2], fill=(150, 150, 150))

def art_coins(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(253, 246, 227))
    for i, (cxr, n) in enumerate(((0.28, 3), (0.5, 4), (0.72, 2))):
        cx = x + w * cxr
        for j in range(n):
            cy = y + h - 4 - j * h * 0.16
            d.ellipse([cx - w * 0.09, cy - h * 0.08, cx + w * 0.09, cy + h * 0.08], fill=(245, 158, 11),
                      outline=(180, 120, 20))
    d.text((x + w * 0.5 - 4, y + h * 0.08), "$", font=f_sans_b(max(10, int(h * 0.3))), fill=(180, 120, 20))

def art_flag(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(30, 58, 138))
    cx, cy, r = x + w / 2, y + h / 2, min(w, h) * 0.36
    for i in range(12):
        a = 2 * math.pi * i / 12 - math.pi / 2
        sx, sy = cx + r * math.cos(a), cy + r * math.sin(a)
        d.ellipse([sx - 2, sy - 2, sx + 2, sy + 2], fill=(250, 204, 21))

def art_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 242, 247))
    cx, cy = x + w * 0.5, y + h * 0.58
    d.polygon([(cx - w * 0.2, cy - h * 0.35), (cx + w * 0.2, cy - h * 0.35),
               (cx + w * 0.12, cy - h * 0.05), (cx - w * 0.12, cy - h * 0.05)], fill=(255, 255, 255),
              outline=(100, 100, 100))
    d.line([(cx - w * 0.1, cy - h * 0.35), (cx - w * 0.02, cy - h * 0.2), (cx + w * 0.12, cy - h * 0.42)],
           fill=(21, 128, 61), width=2)
    d.rectangle([cx - w * 0.28, cy - h * 0.02, cx + w * 0.28, cy + h * 0.32], fill=(120, 120, 120))
    d.rectangle([cx - w * 0.16, cy + h * 0.08, cx + w * 0.16, cy + h * 0.12], fill=(17, 17, 17))

def art_trophy(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(253, 246, 227))
    cx, cy = x + w * 0.5, y + h * 0.4
    s = min(w, h) * 0.3
    d.polygon([(cx - s, cy - s), (cx + s, cy - s), (cx + s * 0.6, cy + s * 0.4), (cx - s * 0.6, cy + s * 0.4)],
              fill=(245, 158, 11))
    d.arc([cx - s * 1.5, cy - s * 1.1, cx - s * 0.6, cy + s * 0.3], 90, 270, fill=(245, 158, 11), width=3)
    d.arc([cx + s * 0.6, cy - s * 1.1, cx + s * 1.5, cy + s * 0.3], -90, 90, fill=(245, 158, 11), width=3)
    d.rectangle([cx - s * 0.12, cy + s * 0.4, cx + s * 0.12, cy + s * 0.9], fill=(245, 158, 11))
    d.rectangle([cx - s * 0.5, cy + s * 0.9, cx + s * 0.5, cy + s * 1.1], fill=(245, 158, 11))

def art_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(15, 42, 30))
    for i in range(4):
        d.line([(x + w * (0.1 + i * 0.2), y + h * 0.1), (x + w * (0.1 + i * 0.2), y + h * 0.9)],
               fill=(34, 197, 94), width=1)
    cx, cy, s = x + w / 2, y + h / 2, min(w, h) * 0.28
    d.rectangle([cx - s, cy - s, cx + s, cy + s], fill=(245, 158, 11), outline=(255, 255, 255))
    d.rectangle([cx - s * 0.4, cy - s * 0.4, cx + s * 0.4, cy + s * 0.4], outline=(15, 42, 30), width=2)

def art_dove(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 244, 248))
    cx, cy = x + w * 0.45, y + h * 0.5
    d.ellipse([cx - w * 0.28, cy - h * 0.18, cx + w * 0.28, cy + h * 0.18], fill=(255, 255, 255),
              outline=(180, 180, 180))
    d.ellipse([cx + w * 0.22, cy - h * 0.3, cx + w * 0.38, cy - h * 0.05], fill=(255, 255, 255),
              outline=(180, 180, 180))
    d.polygon([(cx + w * 0.36, cy - h * 0.2), (cx + w * 0.48, cy - h * 0.14), (cx + w * 0.36, cy - h * 0.1)],
              fill=(245, 158, 11))
    d.arc([cx - w * 0.2, cy - h * 0.45, cx + w * 0.15, cy + h * 0.1], 200, 340, fill=(200, 200, 200), width=2)
    d.line([(x + w * 0.7, y + h * 0.75), (x + w * 0.9, y + h * 0.6)], fill=(21, 128, 61), width=2)
    for lx, ly in ((0.74, 0.72), (0.8, 0.68), (0.86, 0.64)):
        d.ellipse([x + w * lx - 2, y + h * ly - 2, x + w * lx + 2, y + h * ly + 2], fill=(21, 128, 61))

ART = {"parliament": art_parliament, "shield": art_shield, "rocket": art_rocket,
       "chart": art_chart, "car": art_car, "flame": art_flame, "coins": art_coins,
       "flag": art_flag, "ballot": art_ballot, "trophy": art_trophy,
       "chip": art_chip, "dove": art_dove}

def draw_art(d, x, y, w, h, art, banner):
    bh = 22 if h > 60 else 12
    ART[art](d, x, y, w, h - bh)
    banner_strip(d, x, y + h - bh, w, bh, banner, 15 if h > 60 else 10)

# ---------------------------------------------------------------- world map
LAND = [(-168, -55, 25, 71), (-105, -83, 8, 25), (-58, -20, 60, 83),
        (-80, -34, -20, 11), (-72, -55, -56, -20), (-11, 40, 36, 70),
        (5, 30, 55, 71), (-6, 2, 50, 59), (-18, 51, -15, 35),
        (12, 35, -35, -15), (40, 180, 5, 77), (95, 141, -11, 5),
        (129, 146, 30, 46), (113, 154, -25, -10), (113, 150, -40, -25),
        (166, 178, -47, -34)]
HOLES = [(-95, -78, 52, 62)]  # Hudson Bay
MAP_COLS, MAP_ROWS = 62, 26
PIN_OFF = {4: (14, 12), 7: (12, 10), 9: (10, -10), 10: (-12, 10)}

def land_at(lon, lat):
    if any(a <= lon <= b and c <= lat <= e for a, b, c, e in HOLES):
        return False
    return any(a <= lon <= b and c <= lat <= e for a, b, c, e in LAND)

def draw_map(d, x0, y0, w, h, stories):
    px, py = w / MAP_COLS, h / MAP_ROWS
    for r in range(MAP_ROWS):
        lat = 90 - (r + 0.5) * 150 / MAP_ROWS
        for c in range(MAP_COLS):
            lon = -180 + (c + 0.5) * 360 / MAP_COLS
            if land_at(lon, lat):
                cx, cy = x0 + c * px + px / 2, y0 + r * py + py / 2
                d.ellipse([cx - 1.5, cy - 1.5, cx + 1.5, cy + 1.5], fill=(148, 138, 116))
    for s in stories:
        mx = x0 + (s["lon"] + 180) / 360 * w
        my = y0 + (90 - s["lat"]) / 150 * h
        ox, oy = PIN_OFF.get(s["n"], (0, 0))
        tx, ty = mx + ox, my + oy
        if ox or oy:
            d.line([(mx, my), (tx, ty)], fill=RED, width=1)
        d.ellipse([tx - 7, ty - 7, tx + 7, ty + 7], fill=RED, outline=(255, 255, 255), width=1)
        f = f_sans_b(9)
        t = str(s["n"])
        d.text((tx - f.getlength(t) / 2, ty - 5), t, font=f, fill=(255, 255, 255))

# ---------------------------------------------------------------- page
def main():
    with open("stories.json", encoding="utf-8") as fh:
        st = json.load(fh)
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    total = len(st["headlines"]) + len(st["secondary"]) + len(st["briefs"])
    regions = len({s["geo"] for s in st["headlines"] + st["secondary"] + st["briefs"]})
    fields = len({s["field"] for s in st["headlines"] + st["secondary"] + st["briefs"]})
    assert total == 33 and regions == 9 and fields == 15, (total, regions, fields)

    # kicker
    d.text((24, 10), "THE WORLD'S NEWS IN ONE DAY", font=f_sans_b(13), fill=RED)
    kick = "33 STORIES · 9 REGIONS · 15 FIELDS · ALL FROM THIS FRIDAY"
    d.text((1000 - f_sans_b(13).getlength(kick), 10), kick, font=f_sans_b(13), fill=RED)
    d.line([(24, 32), (1000, 32)], fill=INK, width=2)
    # masthead
    d.text((24, 38), st["date_label"], font=f_serif_b(58), fill=INK)
    d.line([(24, 104), (1000, 104)], fill=INK, width=2)
    d.line([(24, 107), (1000, 107)], fill=INK, width=1)
    d.text((24, 112), st["subtitle"], font=f_serif(15), fill=GREY)
    # timeline
    d.text((24, 136), st["timeline_label"], font=f_sans_b(11), fill=INK)
    ax0, ax1, ay = 220, 1000, 162
    d.line([(ax0, ay), (ax1, ay)], fill=NAVY, width=2)
    for i, ev in enumerate(st["timeline"]):
        hh, mm = map(int, ev["time"].split(":"))
        ex = ax0 + (hh * 60 + mm) / 360 * (ax1 - ax0)
        d.ellipse([ex - 4, ay - 4, ex + 4, ay + 4], fill=RED, outline=(255, 255, 255), width=1)
        above = (i % 2 == 0)
        lab = ev["label"]
        lf = f_sans_b(10)
        lw = lf.getlength(lab)
        lx = min(max(ex - lw / 2, ax0), 1000 - lw)
        tf = f_sans_b(10)
        tw = tf.getlength(ev["time"])
        tx = min(max(ex - tw / 2, ax0), 1000 - tw)
        if above:
            d.text((tx, 134), ev["time"], font=tf, fill=RED)
            d.text((lx, 146), lab, font=lf, fill=INK)
        else:
            d.text((lx, 168), lab, font=lf, fill=INK)
            d.text((tx, 180), ev["time"], font=tf, fill=RED)
    d.line([(24, 192), (1000, 192)], fill=LINE, width=1)

    # headlines
    for i, s in enumerate(st["headlines"]):
        x = 24 + i * 332
        draw_art(d, x, 196, 312, 108, s["art"], s["banner"])
        d.ellipse([x, 312, x + 16, 328], fill=RED)
        nf = f_sans_b(10)
        nt = str(s["n"])
        d.text((x + 8 - nf.getlength(nt) / 2, 314), nt, font=nf, fill=(255, 255, 255))
        d.text((x + 22, 314), "%s · %s" % (s["place"], s["field"]), font=f_sans_b(11), fill=RED)
        title = fit(s["title"], f_serif_b(21), 312, 3, "H%d title" % s["n"])
        yy = 334
        for ln in title:
            d.text((x, yy), ln, font=f_serif_b(21), fill=INK)
            yy += 25
        body = fit(s["body"], f_sans(12), 312, 2, "H%d body" % s["n"])
        yy = 412
        for ln in body:
            d.text((x, yy), ln, font=f_sans(12), fill=INK)
            yy += 16
        bw = chip(d, x, 444, s["badge"], BADGE[s["badge"]], sz=10, h=13)
        d.text((x + bw + 6, 446), "· %s" % s["source"], font=f_sans(10), fill=GREY)
    # numbers
    d.text((24, 460), "THE DAY IN NUMBERS", font=f_sans_b(12), fill=INK)
    for i, nb in enumerate(st["numbers"]):
        x = 24 + i * 163
        d.text((x, 476), nb["num"], font=f_serif_b(24), fill=RED)
        d.text((x, 500), nb["cap"], font=f_sans(10), fill=GREY)
    d.line([(24, 510), (1000, 510)], fill=LINE, width=1)

    # secondary
    for i, s in enumerate(st["secondary"]):
        col, row = i % 5, i // 5
        x = 24 + col * 197
        y = 518 + row * 108
        draw_art(d, x, y, 187, 30, s["art"], s["banner"])
        d.ellipse([x, y + 34, x + 12, y + 46], fill=RED)
        nf = f_sans_b(8)
        nt = str(s["n"])
        d.text((x + 6 - nf.getlength(nt) / 2, y + 35), nt, font=nf, fill=(255, 255, 255))
        d.text((x + 16, y + 35), "%s · %s" % (s["place"], s["field"]), font=f_sans_b(9), fill=RED)
        title = fit(s["title"], f_sans_b(12), 187, 2, "S%d title" % s["n"])
        yy = y + 46
        for ln in title:
            d.text((x, yy), ln, font=f_sans_b(12), fill=INK)
            yy += 14
        body = fit(s["body"], f_sans(11), 187, 1, "S%d body" % s["n"])
        d.text((x, y + 78), body[0], font=f_sans(11), fill=INK)
        bw = chip(d, x, y + 90, s["badge"], BADGE[s["badge"]], sz=8, h=11)
        d.text((x + bw + 4, y + 91), "· %s" % s["source"], font=f_sans(8), fill=GREY)
    d.line([(24, 734), (1000, 734)], fill=LINE, width=1)

    # bottom band
    d.text((24, 742), "WHERE IT HAPPENED", font=f_sans_b(12), fill=INK)
    draw_map(d, 24, 758, 292, 100, st["headlines"] + st["secondary"])
    d.text((24, 866), "Pins 1–13 locate the illustrated lead & feature stories.",
           font=f_sans(10), fill=GREY)
    # DATE CHECK
    d.rectangle([24, 880, 316, 994], outline=RED, width=2)
    d.text((32, 886), "DATE CHECK — LEFT OUT AS OLDER NEWS", font=f_sans_b(11), fill=RED)
    yy = 902
    for txt, when in st["date_check"]:
        d.text((32, yy), "✕ " + txt, font=f_sans(10), fill=INK)
        wf = f_sans(10)
        d.text((308 - wf.getlength(when), yy), when, font=wf, fill=GREY)
        yy += 11
    ny = fit(st["not_yet"], f_sans(10), 276, 2, "not_yet")
    for ln in ny:
        d.text((32, yy), ln, font=f_sans(10), fill=RED)
        yy += 12
    # briefs
    d.text((332, 742), "ALSO ON FRIDAY 27 NOVEMBER", font=f_sans_b(12), fill=INK)
    for i, b in enumerate(st["briefs"]):
        col, row = i % 2, i // 2
        x = 332 + col * 338
        y = 762 + row * 15
        txt = "%d. %s" % (b["n"], b["text"])
        fit(txt, f_sans(11), 330, 1, "B%d" % b["n"])
        d.text((x, y), txt, font=f_sans(11), fill=INK)
    # how sure + region counts
    d.text((332, 920), "HOW SURE — CONFIRMED 2+ outlets · OFFICIAL on record ·",
           font=f_sans(10), fill=GREY)
    d.text((332, 932), "REPORTED one outlet · CLAIM one side's word.",
           font=f_sans(10), fill=GREY)
    counts = {}
    for s in st["headlines"] + st["secondary"] + st["briefs"]:
        counts[s["geo"]] = counts.get(s["geo"], 0) + 1
    order = ["E. Asia", "S. Asia", "SE Asia", "Middle East", "Europe", "Africa",
             "N. America", "S. America", "Oceania"]
    d.text((332, 952), "  ·  ".join("%s %d" % (g.upper(), counts[g]) for g in order[:5]),
           font=f_sans_b(10), fill=INK)
    d.text((332, 964), "  ·  ".join("%s %d" % (g.upper(), counts[g]) for g in order[5:]),
           font=f_sans_b(10), fill=INK)
    # footer
    d.text((24, 1002), st["pledge"], font=f_sans(10), fill=GREY)
    d.text((24, 1014), st["sources"], font=f_sans(10), fill=GREY)
    img.save("entry.png", optimize=True)
    print("saved entry.png")

if __name__ == "__main__":
    main()
