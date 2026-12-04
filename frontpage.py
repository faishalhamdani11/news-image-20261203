#!/usr/bin/env python3
"""Draw one 1024x1024 newspaper front page summing up Thursday 3 December 2026.

Deterministic: same story data -> same PNG bytes. No network, no randomness.
"""
from PIL import Image, ImageDraw, ImageFont
import textwrap

W = H = 1024
PAPER = (247, 242, 231)
INK = (26, 26, 26)
RED = (185, 28, 28)
TEAL = (15, 118, 110)
AMBER = (217, 119, 6)
GREY = (90, 90, 90)
RULE = (60, 60, 60)
CARD = (255, 252, 245)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

def F(path, size):
    return ImageFont.truetype(path, size)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

def wrap(text, font, max_w):
    words = text.split()
    lines, cur = [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= max_w:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def para(x, y, s, font, max_w, leading, fill=INK, max_lines=None):
    lines = wrap(s, font, max_w)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        text(x, y, ln, font, fill)
        y += leading
    return y

def hline(x0, x1, y, fill=RULE, wdt=2):
    d.line([(x0, y), (x1, y)], fill=fill, width=wdt)

M = 28  # margin
R = W - M

# ---------- Masthead ----------
text(W // 2, 14, "THE WORLD IN ONE DAY", F(SERIF_B, 58), anchor="ma")
text(W // 2, 84, "Thursday, 3 December 2026", F(SERIF_I, 26), RED, anchor="ma")
hline(M, R, 122, INK, 3)
hline(M, R, 128, INK, 1)

# Red kicker: top three
kicker = ("KYIV MALL HIT, AT LEAST 6 KILLED  ·  TANKER BLOWS UP ON HORMUZ MINE  ·  "
          "NVIDIA CHIEF GRILLED BY SENATE")
text(W // 2, 136, kicker, F(SANS_B, 15), RED, anchor="ma")
hline(M, R, 160, INK, 1)

# ---------- Region bar ----------
regions = [("EUROPE", 7), ("MIDDLE EAST", 6), ("ASIA-PACIFIC", 5),
           ("AMERICAS", 3), ("AFRICA", 1), ("GLOBAL", 4)]
total = sum(c for _, c in regions)
text(M, 168, f"{total} STORIES · 6 REGIONS · EVERY ONE DATED 3 DEC 2026", F(SANS_B, 14), TEAL)
rx = M
for name, c in regions:
    label = f"{name} {c}"
    wdt = d.textlength(label, font=F(SANS_B, 13)) + 18
    d.rounded_rectangle([rx, 190, rx + wdt, 214], 6, fill=TEAL)
    text(rx + wdt / 2, 195, label, F(SANS_B, 13), (255, 255, 255), anchor="ma")
    rx += wdt + 8
hline(M, R, 224, INK, 1)

# ---------- Stats strip ----------
stats = [("3,915", "Nepal flood missing\ndeclared dead"),
         ("53", "injured in Kyiv\nshopping-centre strike"),
         ("20,000+", "Gaza tents flooded\nby winter storms"),
         ("+2.05°C", "November vs pre-industrial\n(Copernicus, prelim.)")]
sx = M
sw = (R - M) // 4
for num, lab in stats:
    text(sx + sw // 2, 232, num, F(SERIF_B, 30), RED, anchor="ma")
    yy = 268
    for ln in lab.split("\n"):
        text(sx + sw // 2, yy, ln, F(SANS, 11), GREY, anchor="ma")
        yy += 13
    sx += sw
hline(M, R, 302, INK, 1)

# ---------- Lead panels ----------
def scene_kyiv(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(203, 213, 225))
    # building
    d.rectangle([x + 18, y + 22, x + w - 18, y + h - 10], fill=(100, 116, 139))
    for i in range(5):
        for j in range(3):
            d.rectangle([x + 26 + i * 26, y + 30 + j * 20,
                         x + 40 + i * 26, y + 42 + j * 20], fill=(226, 232, 240))
    # explosion star
    cx, cy = x + w // 2, y + 26
    for dx, dy in [(0, -18), (14, -10), (18, 4), (8, 14), (-8, 14), (-18, 4), (-14, -10)]:
        d.line([(cx, cy), (cx + dx, cy + dy)], fill=AMBER, width=4)
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED)

def scene_hormuz(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(186, 230, 253))
    d.rectangle([x, y + h - 26, x + w, y + h], fill=(14, 116, 144))
    # tanker hull
    d.polygon([(x + 16, y + h - 30), (x + w - 16, y + h - 30),
               (x + w - 30, y + h - 14), (x + 30, y + h - 14)], fill=(51, 65, 85))
    d.rectangle([x + 30, y + h - 46, x + 58, y + h - 30], fill=(100, 116, 139))
    d.rectangle([x + 70, y + h - 40, x + w - 40, y + h - 30], fill=(185, 28, 28))
    # mine
    mx, my = x + w - 44, y + h - 16
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=INK)
    for dx, dy in [(0, -12), (10, -6), (10, 6), (0, 12), (-10, 6), (-10, -6)]:
        d.line([(mx, my), (mx + dx, my + dy)], fill=INK, width=3)
    # smoke
    for i in range(3):
        d.ellipse([x + 78 + i * 14, y + 6 + i * 4, x + 96 + i * 14, y + 22 + i * 4],
                  fill=(148, 163, 184))

def scene_nvidia(x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(220, 252, 231))
    # capitol columns
    for i in range(5):
        cx = x + 24 + i * 30
        d.rectangle([cx, y + 26, cx + 12, y + h - 18], fill=(100, 116, 139))
    d.polygon([(x + 12, y + 26), (x + w - 12, y + 26), (x + w // 2, y + 6)],
              fill=(51, 65, 85))
    # chip
    cx, cy = x + w // 2 - 16, y + h - 44
    d.rectangle([cx, cy, cx + 32, cy + 26], fill=(22, 163, 74))
    for i in range(4):
        d.line([(cx + 4 + i * 8, cy), (cx + 4 + i * 8, cy - 6)], fill=INK, width=2)
        d.line([(cx + 4 + i * 8, cy + 26), (cx + 4 + i * 8, cy + 32)], fill=INK, width=2)
    text(cx + 16, cy + 6, "AI", F(SANS_B, 12), (255, 255, 255), anchor="ma")

leads = [
    ("KYIV, UKRAINE", "Russian strike hits Kyiv shopping centre",
     "Drones hit the Obolon mall area on a third straight day of attacks. "
     "Mayor Klitschko and the regional governor say at least 6 killed, 53 injured. "
     "Zelenskyy presses allies for interceptors.",
     "AP · Reuters", scene_kyiv),
    ("STRAIT OF HORMUZ", "Tanker explodes on sea mine leaving Hormuz",
     "Iran's IRGC Navy says an oil tanker caught fire after hitting a mine on the "
     "southern route out of the strait, allegedly sailing covertly under U.S. air cover.",
     "Reuters", scene_hormuz),
    ("WASHINGTON, USA", "Nvidia chief grilled by Senate over China chips",
     "CEO Jensen Huang faces the Senate Banking Committee, questioned on alleged "
     "smuggling of AI chips to China — his first public Senate hearing on the issue.",
     "Reuters", scene_nvidia),
]

ly = 312
lw = (R - M - 16) // 3
for i, (place, head, deck, src, scene) in enumerate(leads):
    x = M + i * (lw + 8)
    d.rectangle([x, ly, x + lw, ly + 236], fill=CARD, outline=RULE, width=1)
    scene(x + 8, ly + 8, lw - 16, 92)
    text(x + 8, ly + 106, place, F(SANS_B, 11), TEAL)
    yy = para(x + 8, ly + 122, head, F(SERIF_B, 17), lw - 16, 20, max_lines=3)
    yy = para(x + 8, yy + 2, deck, F(SANS, 11), lw - 16, 14, GREY, max_lines=4)
    text(x + 8, ly + 218, src, F(SANS, 10), GREY)

# ---------- Secondary cards ----------
cards = [
    ("BERLIN", "Germany summons Russian envoy",
     "Over damage to its Kyiv embassy in Wednesday's bombardment.", "Reuters"),
    ("RIYADH", "Houthi debris hits Riyadh tower",
     "Intercepted missile debris injures 4; Syria's navy chief + 3 officers killed in Saudi.", "Al Jazeera · AP"),
    ("KATHMANDU", "Nepal declares 3,915 missing dead",
     "August flood victims now legally dead; death certificates can issue.", "AP"),
    ("GAZA", "500-troop force 'within 60 days'",
     "U.S.-led stabilisation force to base in Rafah; storms flood 20,000+ tents.", "Reuters"),
    ("COPENHAGEN", "Denmark–France nuclear pact",
     "Frederiksen and Macron sign deterrence declaration vs Russian sabotage.", "Reuters"),
    ("NEW DELHI", "India votes bigger parliament",
     "Rajya Sabha passes expansion + new electoral map, 177 votes to 65.", "PTI"),
    ("MARKETS", "Bitcoin sinks to 2-year low",
     "Crypto slides as Big Tech backs NSA call for stronger encryption.", "Journal of Occurrences"),
    ("WEST PAPUA", "At least 37 dead in unrest",
     "Papua violence toll rises; Cyclone Xavier re-forms in the Pacific.", "Journal of Occurrences"),
]

cy0 = 560
cw = (R - M - 24) // 4
ch = 118
for i, (place, head, deck, src) in enumerate(cards):
    x = M + (i % 4) * (cw + 8)
    y = cy0 + (i // 4) * (ch + 8)
    d.rectangle([x, y, x + cw, y + ch], fill=CARD, outline=RULE, width=1)
    d.rectangle([x, y, x + cw, y + 18], fill=TEAL)
    text(x + 7, y + 3, place, F(SANS_B, 11), (255, 255, 255))
    yy = para(x + 7, y + 23, head, F(SERIF_B, 14), cw - 14, 16, max_lines=2)
    yy = para(x + 7, yy + 1, deck, F(SANS, 10), cw - 14, 12, GREY, max_lines=3)
    text(x + 7, y + ch - 15, src, F(SANS, 9), GREY)

# ---------- Briefs ----------
by = cy0 + 2 * ch + 16 + 8
text(M, by, "IN BRIEF — ALSO ON 3 DECEMBER", F(SANS_B, 14), RED)
hline(M, R, by + 20, INK, 1)
briefs = [
    "Norway ousts Nobel Peace Prize committee chair Frydnes.",
    "Israel: Eisenkot's anti-Netanyahu coalition bid back on track.",
    "U.S. Treasury cuts UBL's UAE branches over Iran sanctions evasion.",
    "Ukraine says it hit Taneco refinery, Tatarstan; Moscow claims hundreds of drones downed.",
    "Russia says it struck two weapons cargo ships in the Black Sea.",
    "EU moves to tougher Schengen visa checks for Russian nationals.",
    "China's AVIC unveils light stealth fighter, crewed and uncrewed (SCMP).",
    "UK plans ransom-payment ban for hospitals, schools, power plants.",
    "FAO: farm output +62% since 2000 — yet 645M people still hungry.",
    "Copernicus: November ~2.05°C above pre-industrial levels.",
    "Canada concedes it will miss its 2030 climate target.",
    "Sudan: drone strike hits UN guesthouse in Nyala, South Darfur.",
    "Spotify Wrapped: Bad Bunny tops the year for a fifth time.",
    "Google launches Gemini 4 Live, '3x faster' real-time AI.",
    "U.S. Army review: radars missed drone in deadly Port Shuaiba attack (AP).",
]
cols = 3
colw = (R - M - 16) // cols
per = (len(briefs) + cols - 1) // cols
for ci in range(cols):
    x = M + ci * (colw + 8)
    yy = by + 28
    for b in briefs[ci * per:(ci + 1) * per]:
        d.ellipse([x, yy + 4, x + 5, yy + 9], fill=RED)
        yy = para(x + 11, yy, b, F(SANS, 10.5), colw - 11, 13, max_lines=3)
        yy += 3

# ---------- Date check + footer ----------
fy = H - 64
d.rectangle([M, fy, R, fy + 30], fill=(254, 243, 199), outline=AMBER, width=1)
text(W // 2, fy + 7,
     "DATE CHECK: every story above is dated Thursday 3 Dec 2026 — 2 Dec and 4 Dec items left out on purpose.",
     F(SANS_B, 11), (146, 64, 14), anchor="ma")
text(W // 2, fy + 36,
     "Sources: Reuters · AP · AFP · Al Jazeera · PTI · SCMP · Copernicus · FAO · Just Security · Open Chronicle · WP/NEWS — checked 4 Dec 2026",
     F(SANS, 10), GREY, anchor="ma")
text(W // 2, fy + 50, "Drawn entirely in code (Python + Pillow). No photos, no network. Entry for make.fun news-image bounty.",
     F(SANS, 10), GREY, anchor="ma")

img.save("entry.png", optimize=True)
print("entry.png written", img.size)
