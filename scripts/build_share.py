#!/usr/bin/env python3
"""Share cards: one link preview per weekly recap.

Link previews (iMessage, WhatsApp, Slack, X) read <meta property="og:*"> from the HTML the
server sends and never run JavaScript, so week.html?w=13 can only ever show the site-wide
og.png. This writes, for every week in data/weeks.json:

  og/week<NN>.png   1200 x 630 card: week, headline, high score, median
  w/<n>.html        a tiny page carrying that week's og tags that forwards a person to
                    week.html?w=<n>. Share https://www.nflunlocked.com/w/<n> (cleanUrls).

The Share button on the recap copies the /w/<n> link. Re-run after build_week.py:

  pip install pillow fonttools brotli
  python3 scripts/build_share.py     # redraws every card; git only sees the ones that changed
"""
import html
import io
import json
import os

from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.nflunlocked.com"
W, H = 1200, 630
PAD = 64
INK, INK2, PAPER, GRAY = "#201E1D", "#3A3736", "#F3F2F2", "#9B9797"
RED, RED_BRIGHT = "#EC3013", "#FF563C"

_TTF = None


def font(size, wght=900, wdth=100):
    """Archivo variable from fonts/ (woff2 -> ttf in memory; Pillow cannot read woff2)."""
    global _TTF
    if _TTF is None:
        f = TTFont(os.path.join(ROOT, "fonts", "archivo-var.woff2"))
        f.flavor = None
        buf = io.BytesIO()
        f.save(buf)
        _TTF = buf.getvalue()
    ft = ImageFont.truetype(io.BytesIO(_TTF), size)
    ft.set_variation_by_axes([wght, wdth])
    return ft


_CMAP = None


def clean(text):
    """Drop characters Archivo has no glyph for (team-name emoji) rather than draw boxes."""
    global _CMAP
    if _CMAP is None:
        font(10)
        _CMAP = set(TTFont(io.BytesIO(_TTF)).getBestCmap())
    return " ".join("".join(c for c in str(text) if ord(c) in _CMAP).split())


def wrap(draw, text, ft, width):
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=ft) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def headline_block(draw, text, width, max_h):
    """Largest size (newspaper scale, compressed) at which the headline fits the box."""
    text = clean(text).upper()
    for size in range(118, 40, -4):
        ft = font(size, 900, 78)
        lines = wrap(draw, text, ft, width)
        lh = int(size * 0.94)
        if lh * len(lines) <= max_h:
            return ft, lines, lh
    ft = font(40, 900, 78)
    return ft, wrap(draw, text, ft, width), 38


def card(week, wk, path):
    img = Image.new("RGB", (W, H), INK)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 10], fill=RED)

    # kicker row: red tag + filed line
    tag = f"WEEK {week['week']} · FINAL"
    tf = font(26, 800, 100)
    tw = d.textlength(tag, font=tf)
    d.rectangle([PAD, 54, PAD + tw + 32, 100], fill=RED)
    d.text((PAD + 16, 61), tag, font=tf, fill="#FFFFFF")
    d.text((PAD + tw + 56, 63), f"NFL UNLOCKED · {wk.get('season', '')} SEASON", font=font(24, 700, 100), fill=GRAY)

    # headline
    ft, lines, lh = headline_block(d, week["headline"], W - 2 * PAD, 330)
    y = 140
    for ln in lines:
        d.text((PAD, y), ln, font=ft, fill=PAPER)
        y += lh

    # stat strip
    d.rectangle([0, H - 118, W, H - 116], fill=INK2)
    stats = []
    if week.get("high"):
        stats.append(("HIGH SCORE", f"{clean(week['high'])}  {week['high_points']:.2f}"))
    if week.get("median") is not None:
        stats.append(("THE MEDIAN", f"{week['median']:.2f}"))
    x = PAD
    lab, val = font(20, 800, 100), font(36, 900, 85)
    for label, value in stats:
        d.text((x, H - 96), label, font=lab, fill=GRAY)
        d.text((x, H - 70), value, font=val, fill=RED_BRIGHT if label == "HIGH SCORE" else PAPER)
        x += max(d.textlength(value, font=val), d.textlength(label, font=lab)) + 72
    url = "NFLUNLOCKED.COM"
    uf = font(22, 800, 100)
    d.text((W - PAD - d.textlength(url, font=uf), H - 60), url, font=uf, fill=GRAY)
    img.save(path, optimize=True)


def page(week, wk):
    n = week["week"]
    title = f"Week {n}: {week['headline']}"
    desc = (wk.get("kicker") or "").strip("() ") or "The weekly recap from the NFL Unlocked league."
    img = f"{SITE}/og/week{n:02d}.png"
    dest = f"/week?w={n}"
    e = html.escape
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)} — NFL Unlocked</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#201E1D">
<link rel="canonical" href="{SITE}/week?w={n}">
<meta property="og:type" content="article">
<meta property="og:site_name" content="NFL Unlocked">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}/w/{n}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(title)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{img}">
<meta http-equiv="refresh" content="0; url={dest}">
<script>location.replace({json.dumps(dest)});</script>
</head>
<body style="background:#201E1D;color:#F3F2F2;font-family:system-ui,sans-serif;padding:24px">
<a href="{dest}" style="color:#FF563C">Week {n} recap →</a>
</body>
</html>
"""


def main():
    idx = json.load(open(os.path.join(ROOT, "data", "weeks.json"), encoding="utf-8"))
    os.makedirs(os.path.join(ROOT, "og"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "w"), exist_ok=True)
    made = 0
    for week in idx["weeks"]:
        n = week["week"]
        src = os.path.join(ROOT, "data", f"week{n}.json")
        wk = json.load(open(src, encoding="utf-8")) if os.path.exists(src) else {}
        png = os.path.join(ROOT, "og", f"week{n:02d}.png")
        before = open(png, "rb").read() if os.path.exists(png) else b""
        card(week, wk, png)
        if open(png, "rb").read() != before:
            made += 1
        out = os.path.join(ROOT, "w", f"{n}.html")
        body = page(week, wk)
        if not os.path.exists(out) or open(out, encoding="utf-8").read() != body:
            open(out, "w", encoding="utf-8").write(body)
    print(f"{len(idx['weeks'])} weeks, {made} cards changed")


if __name__ == "__main__":
    main()
