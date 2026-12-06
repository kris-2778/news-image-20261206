#!/usr/bin/env python3
"""Render the Dec 6 2026 world-news image for make.fun.

Competition: news-image-20261206 — "Sum up 6 December's world news in one image".
One 1024x1024 PNG, deterministic (no randomness, no timestamps, no network).
Layout: masthead, ticker, numbers strip, timeline, 3 hero cards, 10 secondary
cards, world map + ALSO column, LEFT OUT footer, legend. All 13 scenes are
flat-vector illustrations drawn with Pillow primitives, each strictly inside
its own scene rectangle.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W = 1024
H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

# ---------------------------------------------------------------- colours
INK = (24, 26, 31)
PAPER = (247, 244, 236)
WHITE = (255, 255, 255)
CRIMSON = (185, 43, 39)
CRIMSON_DK = (158, 32, 28)
GOLD = (201, 162, 39)
STRIP = (20, 28, 38)
TIMELINE_BG = (233, 229, 217)
ALSO_BG = (24, 26, 31)
MAP_BG = (242, 239, 230)
OCEAN = (198, 214, 228)
LAND = (216, 201, 171)
GREEN = (30, 122, 52)
AMBER = (150, 108, 0)
BLUE = (30, 78, 140)
GREY = (58, 58, 58)
LGREY = (107, 114, 128)
BORDER = (207, 201, 187)
LEFT_OUT_BG = (246, 227, 222)
TICKER_BG = (253, 253, 251)
NUM_DESC = (185, 192, 201)
SEPARATOR = (42, 53, 66)
ALSO_REST = (190, 192, 198)

STATUS_BG = {
    "CONFIRMED": GREEN,
    "REPORTED": AMBER,
    "CLAIM": CRIMSON,
    "OFFICIAL": BLUE,
}

# ---------------------------------------------------------------- fonts
NOTO_BLACK = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Black.ttf"
NOTO_BOLD = "/usr/share/fonts/truetype/noto/NotoSerifDisplay-Bold.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, int(round(size)))


def text_w(draw, text, fnt):
    return draw.textlength(text, font=fnt)


def fit_font(draw, path, start, text, max_w, floor=6):
    """Largest font size <= start whose text fits max_w."""
    size = start
    while size > floor and text_w(draw, text, font(path, size)) > max_w:
        size -= 0.5
    return font(path, size)


def wrap_text(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines (may exceed any limit)."""
    lines = []
    cur = ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_wrap(draw, text, path, start, max_w, max_lines, floor):
    """Shrink font until the wrapped text fits in max_lines; return (font, lines)."""
    size = start
    while True:
        fnt = font(path, size)
        lines = wrap_text(draw, text, fnt, max_w)
        if len(lines) <= max_lines or size <= floor:
            return fnt, lines
        size -= 0.5


def draw_lines(draw, x, y, lines, fnt, fill, lh):
    for i, line in enumerate(lines):
        draw.text((x, y + i * lh), line, font=fnt, fill=fill)


def pill(draw, right_x, y, h, text, fnt, bg, fg=WHITE, pad=7):
    """Right-aligned rounded status pill; returns its left x."""
    tw = text_w(draw, text, fnt)
    pw = int(tw + pad * 2)
    x0 = right_x - pw
    draw.rounded_rectangle([x0, y, right_x, y + h], radius=h // 2, fill=bg)
    draw.text(((x0 + right_x) / 2, y + h / 2), text, font=fnt, fill=fg,
              anchor="mm")
    return x0


def badge(draw, cx, cy, r, num, fnt):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=CRIMSON,
                 outline=WHITE, width=2)
    draw.text((cx, cy), str(num), font=fnt, fill=WHITE, anchor="mm")


def banner(draw, right_x, y, h, text, fnt, pad=8):
    """Right-aligned crimson banner with centred white text."""
    tw = text_w(draw, text, fnt)
    bw = int(tw + pad * 2)
    x0 = right_x - bw
    draw.rectangle([x0, y, right_x, y + h], fill=CRIMSON)
    draw.text(((x0 + right_x) / 2, y + h / 2), text, font=fnt, fill=WHITE,
              anchor="mm")
    return x0


def mixed_width(draw, segments):
    """segments: list of (text, font). Total width."""
    return sum(text_w(draw, t, f) for t, f in segments)


def draw_mixed(draw, x, y, segments):
    """Draw (text, font, fill) segments left to right from x."""
    cx = x
    for text, fnt, fill in segments:
        draw.text((cx, y), text, font=fnt, fill=fill)
        cx += text_w(draw, text, fnt)
    return cx


def wrap_mixed(draw, segments, max_w):
    """Wrap (word, font, fill) tokens greedily into lines of segments."""
    lines = []
    cur = []
    cur_w = 0.0
    for word, fnt, fill in segments:
        ww = text_w(draw, word, fnt)
        if cur and cur_w + ww > max_w:
            lines.append(cur)
            cur = []
            cur_w = 0.0
        cur.append((word, fnt, fill))
        cur_w += ww
    if cur:
        lines.append(cur)
    return lines

# ---------------------------------------------------------------- content
MASTHEAD_TITLE = "Sunday 6 December 2026"
MASTHEAD_META = [
    "37 STORIES · 8 REGIONS",
    "EVERY STORY DATED SUN 6 DEC",
    "TIMES UTC",
]
TICKER = ("Hamas chief killed in Gaza strike · Schumer to retire in 2028 · "
          "Barrick halts Reko Diq mine · Meta bars 1.5m teen accounts · "
          "Norris seals F1 title")

NUMBERS = [
    ("1,536,000", "under-16 accounts barred, Meta"),
    ("72.53%", "of Gambia results reported"),
    ("1,693", "rescued at Reko Diq mine"),
    ("127", "Russian drones at Ukraine"),
    ("$45,154", "bitcoin, up 4.88% Sunday"),
    ("823", "Channel arrivals, Sat record"),
]

TIMELINE = [
    ("~03:00", "Gaza strike kills Hamas chief"),
    ("06:08", "Meta teen-account report"),
    ("08:32", "Reuters: Hamas chief killed"),
    ("10:09", "Schumer retirement reported"),
    ("13:00", "Abu Dhabi GP lights out"),
]

# tag / cat / headline / summary / why / sources / status
HEROES = [
    {
        "num": 1, "tag": "6 KILLED", "cat": "GAZA · CONFLICT",
        "headline": "Israel kills Hamas military chief in Gaza strike",
        "summary": ("An overnight strike on a Gaza City apartment killed "
                    "Nafez Sbeih, head of Hamas' armed wing, and five "
                    "others, incl. two children."),
        "why": ("Netanyahu ordered the strike with his defence minister; "
                "Hamas has not confirmed it. Gaza's toll is 74,000+."),
        "sources": "REUTERS · XINHUA", "status": "CONFIRMED",
    },
    {
        "num": 2, "tag": "IT'S TIME", "cat": "USA · POLITICS",
        "headline": "Schumer to retire in 2028: 'pass the torch'",
        "summary": ("Sen. Chuck Schumer, 76, told the New York Times he "
                    "will not seek re-election in 2028, ending a career "
                    "begun in 1974."),
        "why": ("He leaves as Democrats retake a 56–44 Senate majority; "
                "his seat and the leadership race now open up."),
        "sources": "NYT · REUTERS · AP", "status": "CONFIRMED",
    },
    {
        "num": 3, "tag": "9 KILLED", "cat": "PAKISTAN · BALOCHISTAN",
        "headline": "Barrick halts Reko Diq mine after hostage massacre",
        "summary": ("Barrick suspended all work after militants killed 9 "
                    "— 1 Australian, 2 South Africans, 6 Pakistanis — "
                    "and seized 23 hostages; 19 freed."),
        "why": ("1,693 people were rescued; all 7 attackers killed. "
                "The BLF claimed the attack."),
        "sources": "AP · CNN · REUTERS", "status": "CONFIRMED",
    },
]

# tag / cat / headline / summary / sources / status
# (summaries trimmed by the builder to fit the card's two-line budget;
#  every number, name and place is kept — full wording lives in brief.md)
SECONDS = [
    {
        "num": 4, "tag": "BARROW 39.84%", "cat": "THE GAMBIA · ELECTION",
        "headline": "Barrow leads the count, no winner yet",
        "summary": ("Barrow leads 242,217 (39.84%) vs Darboe 208,438; "
                    "IEC alone can declare."),
        "sources": "ALKAMBA TIMES · REUTERS", "status": "REPORTED",
    },
    {
        "num": 5, "tag": "127 DRONES", "cat": "UKRAINE · WAR",
        "headline": "127 drones overnight, 24 hurt in Zaporizhzhia",
        "summary": ("127 drones overnight, 117 downed; 24 hurt in "
                    "Zaporizhzhia, incl. 4 children."),
        "sources": "UKRAINE AIR FORCE · UNITED24", "status": "CONFIRMED",
    },
    {
        "num": 6, "tag": "1,536,000", "cat": "AUSTRALIA · TECH",
        "headline": "Meta bars 1.5m under-16 accounts",
        "summary": ("Meta barred 1,536,000 under-16s: 1m+ Instagram, "
                    "477,000 Facebook."),
        "sources": "REUTERS · META", "status": "OFFICIAL",
    },
    {
        "num": 7, "tag": "22 KILLED", "cat": "AUSTRALIA · NSW",
        "headline": "Shark kills surfer, 22, on NSW south coast",
        "summary": ("Phillip Davies, 22, killed in a suspected great "
                    "white attack; beaches closed."),
        "sources": "NSW POLICE · REUTERS", "status": "CONFIRMED",
    },
    {
        "num": 8, "tag": "MIDNIGHT DEADLINE", "cat": "ISRAEL · POLITICS",
        "headline": "Eisenkot has until midnight to form a government",
        "summary": ("Eisenkot must claim a government by midnight — or "
                    "seek a 14-day extension."),
        "sources": "AP · REUTERS · CNN", "status": "CONFIRMED",
    },
    {
        "num": 9, "tag": "23/5 TRADING", "cat": "USA · MARKETS",
        "headline": "Wall Street goes 23/5 from tonight",
        "summary": ("US exchanges go 23/5 tonight; Nasdaq weekly hours "
                    "rise from 80 to 115."),
        "sources": "NPR · BARRON'S", "status": "OFFICIAL",
    },
    {
        "num": 10, "tag": "NORRIS CHAMPION", "cat": "ABU DHABI · F1",
        "headline": "Norris seals first F1 title in Abu Dhabi finale",
        "summary": ("Verstappen won, Piastri 2nd — but Norris's 3rd "
                    "sealed the title, 423–421."),
        "sources": "SKY SPORTS · AP · PITPASS", "status": "CONFIRMED",
    },
    {
        "num": 11, "tag": "MINE STRIKE CLAIM", "cat": "HORMUZ · SHIPPING",
        "headline": "Tanker 'hits mine' east of Hormuz, IRGC says",
        "summary": ("A tanker that had switched off tracking hit a mine "
                    "and caught fire, IRGC says."),
        "sources": "IRNA · CENTCOM", "status": "CLAIM",
    },
    {
        "num": 12, "tag": "3 INJURED", "cat": "CHINA · FUJIAN",
        "headline": "Tunnel-fire injured stabilising; probe ordered",
        "summary": ("Three badly hurt survivors stabilising; State "
                    "Council to oversee the probe."),
        "sources": "XINHUA", "status": "CONFIRMED",
    },
    {
        "num": 13, "tag": "$45,154", "cat": "MARKETS · CRYPTO",
        "headline": "Bitcoin steadies near $45,000 after crash",
        "summary": ("Bitcoin near $45,154 (+4.88%) after Friday's plunge "
                    "below $42,000."),
        "sources": "MOTLEY FOOL · COINGLASS", "status": "CONFIRMED",
    },
]

# num / lead / rest — rests trimmed by the builder to fit one column line;
# full wording lives in brief.md
ALSO = [
    (14, "Channel crossings hit record day", "— 823 arrivals (Home Office)"),
    (15, "Gaza winter aid", "— 114k tents, 9,700 trucks (COGAT)"),
    (16, "Houthi drone(s) over Riyadh", "— intercepted Sun; count disputed (SPA)"),
    (17, "Beirut protests, day 6", "— vs Hezbollah referral (The Times)"),
    (18, "ICC to resume Duterte trial", "— Mon, witness 'P-1400' (Philstar)"),
    (19, "Congress wins big in Ladakh", "— 5 of 8 councils (Hindustan Times)"),
    (20, "Modi posts '2026 Wrapped'", "— 7.9% growth, EU pact (PMO)"),
    (21, "KL Rahul named ODI vice-captain", "— Gill captains (CareerIndia)"),
    (22, "Storm warning for Ubatuba", "— orange alert, São Paulo (INMET)"),
    (23, "Texas plant 'spewing carcinogens'", "— tests at Port Neches (NYT)"),
    (24, "El Niño weakens warming defence", "— drought, fires (NYT)"),
    (25, "Stockholm's over-55s bar", "— lines out the door (NYT)"),
    (26, "US–China AI race", "— 'nervous spectators' (NYT)"),
    (27, "Sympathy in China for Huang", "— after grilling (NYT)"),
    (28, "Greens rethink after defeat", "— 'stinging defeat' (NYT)"),
    (29, "NY rape-law reform blocked", "— Democrats stalled it (NYT)"),
    (30, "Gambia's marble vote at risk", "— system may be axed (NYT)"),
    (31, "US funding runs out Fri 11 Dec", "— shutdown 12 Dec (Tracker)"),
    (32, "Abu Dhabi Ukraine talks stall", "— Moscow firm (Nexus Europa)"),
    (33, "Russia: 1,336 drones downed", "— [CLAIM] ~600 at Moscow (Def. Min.)"),
    (34, "Kerch bridge hit again", "— road span down (Aksyonov)"),
    (35, "Trump Media margin call", "— $200m loan in crash (Reuters)"),
    (36, "Premier League under way", "— Everton–Fulham 1–1; derby 16:00 GMT"),
    (37, "IDF: two Hamas commanders killed", "— Tue strikes, 3 remains found"),
]

LEFT_OUT_ITEMS = [
    "Hasan executed by firing squad 5 Dec",
    "F-16 downed 4 Dec, first reported 5 Dec",
    "Bitcoin below $42,000, 4–5 Dec",
    "Fujian tunnel fire first reported 5 Dec",
    "Hadjar's maiden F1 pole, 5 Dec",
    "IRGC tanker claim, 5 Dec",
    "Papua toll 62, 4 Dec",
    "Chelsea 3–0 Liverpool, 5 Dec",
]

LEGEND = ("Every story happened or was first reported on Sun 6 Dec 2026. "
          "Scenes are drawn. CONFIRMED: 2+ outlets · REPORTED: one outlet "
          "or local count · CLAIM: one side, unverified · DATA: market "
          "prices · Sources as labelled")

MAP_TALLY = [
    "Middle East 8 · Europe 7 · Asia 7 · N. America 6 · Global 4",
    "Oceania 2 · Africa 2 · S. America 1",
]
MAP_NOTE = "1, 8, 10, 11 in the Middle East · 13 is worldwide"

# pin positions, normalised within the ocean rectangle
PINS = [
    (1, 0.47, 0.44), (2, 0.12, 0.32), (3, 0.70, 0.30),
    (4, 0.40, 0.46), (5, 0.46, 0.13), (6, 0.84, 0.60),
    (7, 0.92, 0.68), (8, 0.52, 0.31), (9, 0.19, 0.24),
    (10, 0.62, 0.45), (11, 0.58, 0.29), (12, 0.85, 0.32),
    (13, 0.28, 0.62),
]

# simplified continents, normalised within the ocean rectangle
CONTINENTS = [
    [(0.02, 0.08), (0.08, 0.02), (0.18, 0.03), (0.27, 0.08),
     (0.30, 0.14), (0.24, 0.20), (0.20, 0.28), (0.14, 0.38),
     (0.09, 0.42), (0.05, 0.30), (0.02, 0.18)],
    [(0.21, 0.48), (0.28, 0.46), (0.33, 0.52), (0.32, 0.62),
     (0.28, 0.75), (0.25, 0.90), (0.22, 0.82), (0.19, 0.66),
     (0.18, 0.55)],
    [(0.43, 0.03), (0.50, 0.01), (0.55, 0.05), (0.54, 0.12),
     (0.50, 0.17), (0.45, 0.15), (0.42, 0.08)],
    [(0.41, 0.30), (0.48, 0.28), (0.54, 0.33), (0.56, 0.42),
     (0.53, 0.55), (0.48, 0.70), (0.44, 0.66), (0.41, 0.52),
     (0.39, 0.40)],
    [(0.55, 0.06), (0.65, 0.02), (0.75, 0.04), (0.86, 0.09),
     (0.89, 0.16), (0.87, 0.28), (0.84, 0.34), (0.78, 0.34),
     (0.72, 0.36), (0.66, 0.34), (0.64, 0.42), (0.60, 0.45),
     (0.58, 0.36), (0.56, 0.28), (0.54, 0.14)],
    [(0.79, 0.63), (0.86, 0.60), (0.92, 0.65), (0.91, 0.73),
     (0.85, 0.78), (0.80, 0.73)],
    [(0.05, 0.95), (0.95, 0.95), (0.98, 1.00), (0.02, 1.00)],
]

# ---------------------------------------------------------------- scenes
# Every scene is drawn on its own canvas of exactly the scene size, so no
# stroke can ever leak into a neighbouring card. All coordinates are fixed.


def _canvas(w, h, bg):
    img = Image.new("RGB", (w, h), bg)
    return img, ImageDraw.Draw(img)


def _ambulance(d, x, y, s=1.0):
    """Small white ambulance, top-left at (x, y), ~52x16 at s=1."""
    w, h = int(52 * s), int(16 * s)
    d.rectangle([x, y, x + w, y + h], fill=WHITE, outline=(180, 30, 30),
                width=1)
    d.rectangle([x + int(4 * s), y + int(3 * s), x + int(20 * s),
                 y + int(9 * s)], fill=(200, 220, 235))
    cx, cy = x + int(36 * s), y + int(8 * s)
    r = int(4 * s)
    d.rectangle([cx - r, cy - 1, cx + r, cy + 1], fill=CRIMSON)
    d.rectangle([cx - 1, cy - r, cx + 1, cy + r], fill=CRIMSON)
    for wx in (x + int(10 * s), x + int(42 * s)):
        d.ellipse([wx - int(4 * s), y + h - int(3 * s),
                   wx + int(4 * s), y + h + int(3 * s)], fill=INK)


def scene_gaza(w, h):
    """Gaza City tower at night, one floor blown open, ambulances below."""
    img, d = _canvas(w, h, (16, 22, 38))
    for sx, sy in [(20, 12), (60, 8), (120, 16), (170, 10), (230, 14),
                   (280, 9), (305, 20), (95, 22), (255, 26), (150, 6)]:
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 220, 200))
    # searchlight beams
    d.polygon([(30, h), (70, h), (150, 18)], fill=(58, 58, 66))
    d.polygon([(296, h), (256, h), (190, 14)], fill=(58, 58, 66))
    # left tower, windows lit
    d.rectangle([28, 34, 92, 96], fill=(30, 34, 48))
    for wy in range(40, 92, 12):
        for wx in (36, 52, 68, 82):
            col = (232, 190, 90) if (wx + wy) % 24 == 0 else (52, 58, 74)
            d.rectangle([wx, wy, wx + 6, wy + 7], fill=col)
    # right tower with a blown-open floor
    d.rectangle([182, 20, 252, 96], fill=(34, 38, 54))
    for wy in range(26, 92, 12):
        for wx in (190, 206, 222, 238):
            col = (232, 190, 90) if (wx * wy) % 5 == 0 else (54, 60, 76)
            d.rectangle([wx, wy, wx + 6, wy + 7], fill=col)
    d.rectangle([186, 44, 248, 60], fill=(232, 120, 40))
    d.polygon([(186, 44), (206, 52), (196, 60), (214, 56), (228, 60),
               (240, 50), (248, 58), (248, 44)], fill=(24, 20, 18))
    d.polygon([(200, 60), (214, 74), (228, 60), (240, 72), (248, 62)],
              fill=(120, 70, 40))
    # smoke
    for cx, cy, rx, ry in [(216, 12, 26, 8), (196, 6, 18, 6),
                           (240, 8, 20, 6)]:
        d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=(88, 88, 96))
    # street + ambulances
    d.rectangle([0, 96, w, h], fill=(44, 40, 36))
    d.rectangle([0, 96, w, 99], fill=(90, 84, 70))
    _ambulance(d, 36, 104)
    _ambulance(d, 165, 104)
    return img


def scene_capitol(w, h):
    """US Capitol dome at dusk, a lit torch passed hand to hand."""
    img, d = _canvas(w, h, (58, 52, 96))
    d.rectangle([0, 40, w, 82], fill=(190, 110, 70))
    d.rectangle([0, 82, w, h], fill=(48, 42, 54))
    # dome
    d.rectangle([138, 58, 188, 98], fill=(40, 38, 52))
    d.pieslice([132, 26, 194, 66], 180, 360, fill=(40, 38, 52))
    d.rectangle([158, 16, 168, 28], fill=(40, 38, 52))
    d.ellipse([160, 12, 166, 18], fill=GOLD)
    for cx in (146, 158, 170, 182):
        d.rectangle([cx - 2, 62, cx + 2, 96], fill=(88, 82, 100))
    d.rectangle([126, 96, 200, 100], fill=(40, 38, 52))
    # steps
    for i, (x0, x1, y) in enumerate([(112, 214, 100), (102, 224, 106),
                                     (92, 234, 112), (82, 244, 118)]):
        d.rectangle([x0, y, x1, y + 5], fill=(70, 64, 78))
    # walking silhouette down the steps, left
    d.ellipse([56, 76, 66, 86], fill=INK)
    d.polygon([(54, 88), (68, 88), (70, 112), (52, 112)], fill=INK)
    d.polygon([(56, 112), (60, 112), (58, 124), (54, 124)], fill=INK)
    d.polygon([(64, 112), (68, 112), (70, 124), (66, 124)], fill=INK)
    # torch passed between two hands, right
    d.polygon([(258, 66), (272, 66), (268, 92), (262, 92)], fill=(120, 84, 40))
    d.polygon([(258, 66), (266, 44), (272, 66)], fill=(240, 170, 40))
    d.polygon([(262, 52), (266, 38), (270, 52)], fill=(250, 210, 90))
    d.rounded_rectangle([236, 74, 258, 84], radius=4, fill=(198, 150, 110))
    d.rounded_rectangle([272, 74, 294, 84], radius=4, fill=(170, 128, 92))
    return img


def scene_mine(w, h):
    """Desert copper mine at dusk, halted haul trucks, one floodlight."""
    img, d = _canvas(w, h, (70, 60, 80))
    d.rectangle([0, 44, w, 88], fill=(220, 150, 90))
    d.ellipse([286, 12, 306, 32], fill=(245, 200, 120))
    # bare mountains
    d.polygon([(0, 88), (60, 44), (120, 88)], fill=(90, 70, 60))
    d.polygon([(80, 88), (160, 36), (240, 88)], fill=(70, 54, 48))
    d.polygon([(200, 88), (270, 52), (326, 88)], fill=(96, 76, 64))
    # sand ground
    d.rectangle([0, 88, w, h], fill=(200, 170, 120))
    # fence
    for fx in range(8, w, 36):
        d.rectangle([fx, 92, fx + 3, 106], fill=(90, 70, 50))
    d.line([(0, 96), (w, 96)], fill=(90, 70, 50), width=1)
    d.line([(0, 102), (w, 102)], fill=(90, 70, 50), width=1)
    # halted haul trucks
    for tx in (30, 150):
        d.rectangle([tx, 106, tx + 66, 120], fill=(52, 48, 44))
        d.rectangle([tx + 48, 98, tx + 66, 108], fill=(70, 64, 58))
        d.rectangle([tx + 52, 100, tx + 62, 106], fill=(160, 200, 220))
        for wx in (tx + 12, tx + 30, tx + 54):
            d.ellipse([wx - 6, 116, wx + 6, 128], fill=INK)
            d.ellipse([wx - 2, 120, wx + 2, 124], fill=(120, 120, 120))
    # floodlight over an empty worksite
    d.rectangle([292, 60, 296, 108], fill=(40, 40, 40))
    d.polygon([(292, 60), (310, 60), (300, 72)], fill=(60, 60, 60))
    d.polygon([(296, 68), (318, 108), (274, 108)], fill=(240, 230, 180))
    return img


def scene_drums(w, h):
    """Marble voting drums, glass marbles, a hand dropping one in."""
    img, d = _canvas(w, h, (232, 226, 210))
    d.rectangle([0, 52, w, h], fill=(196, 178, 150))
    d.rectangle([0, 52, w, 56], fill=(150, 132, 104))
    # three drums
    for i, (x, col) in enumerate([(14, (240, 235, 220)),
                                  (76, (225, 225, 215)),
                                  (138, (240, 235, 220))]):
        d.rectangle([x, 18, x + 44, 54], fill=col, outline=(120, 110, 96))
        d.ellipse([x, 12, x + 44, 24], fill=(250, 248, 240),
                  outline=(120, 110, 96))
        d.ellipse([x + 16, 14, x + 28, 22], fill=(60, 60, 60))
    # glass marbles in a pile
    for cx, cy, col in [(168, 58, (40, 110, 200)), (178, 54, (200, 60, 60)),
                        (188, 58, (40, 160, 80)), (173, 48, (220, 170, 40)),
                        (183, 44, (140, 80, 180))]:
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=col,
                  outline=WHITE, width=1)
        d.ellipse([cx - 3, cy - 3, cx, cy], fill=WHITE)
    # hand dropping a marble from top right
    d.rounded_rectangle([150, 0, 162, 22], radius=5, fill=(198, 150, 110))
    d.ellipse([146, 18, 166, 34], fill=(198, 150, 110))
    d.ellipse([158, 34, 168, 44], fill=(40, 110, 200), outline=WHITE)
    return img


def scene_drones(w, h):
    """Night sky over a city, drone dots, air-defence streaks."""
    img, d = _canvas(w, h, (12, 16, 30))
    for sx, sy in [(12, 8), (48, 5), (90, 10), (140, 6), (175, 12),
                   (30, 18), (110, 4), (160, 20)]:
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 220, 200))
    # defence streaks
    d.line([(20, 44), (70, 8)], fill=(240, 200, 90), width=2)
    d.line([(120, 46), (160, 12)], fill=(240, 200, 90), width=2)
    d.line([(80, 48), (96, 22)], fill=(200, 220, 240), width=1)
    # drones
    for cx, cy in [(52, 20), (84, 12), (132, 26), (168, 16), (100, 30)]:
        d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 90, 80))
        d.ellipse([cx - 1, cy - 1, cx + 1, cy + 1], fill=WHITE)
    # skyline
    for x, bh, ww in [(0, 22, 26), (28, 32, 20), (50, 18, 24),
                      (76, 28, 18), (96, 16, 26), (124, 30, 20),
                      (146, 20, 24), (172, 26, 22)]:
        d.rectangle([x, h - bh, x + ww, h], fill=(24, 26, 34))
        for wy in range(h - bh + 4, h - 4, 8):
            d.rectangle([x + 4, wy, x + 8, wy + 4], fill=(232, 190, 90))
    return img


def scene_phone(w, h):
    """Phone with a barred lock and a clean no-entry mark, crossed-out
    profile icons. No small lettering anywhere in the scene."""
    img, d = _canvas(w, h, (226, 228, 232))
    # crossed-out profiles, right
    for cx, cy in [(160, 20), (168, 48)]:
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=(120, 130, 150),
                  outline=CRIMSON, width=2)
        d.ellipse([cx - 4, cy - 6, cx + 4, cy + 2], fill=(70, 80, 100))
        d.pieslice([cx - 7, cy + 1, cx + 7, cy + 12], 180, 360,
                   fill=(70, 80, 100))
        d.line([(cx - 9, cy - 9), (cx + 9, cy + 9)], fill=CRIMSON, width=2)
        d.line([(cx + 9, cy - 9), (cx - 9, cy + 9)], fill=CRIMSON, width=2)
    # phone
    d.rounded_rectangle([58, 4, 130, 62], radius=8, fill=(30, 32, 40))
    d.rounded_rectangle([64, 10, 124, 56], radius=4, fill=(190, 215, 235))
    # lock
    d.arc([84, 14, 104, 30], 180, 360, fill=GOLD, width=3)
    d.rounded_rectangle([80, 26, 108, 40], radius=3, fill=GOLD)
    d.ellipse([92, 30, 96, 34], fill=(30, 32, 40))
    # crisp geometric no-entry mark below the lock (circle + slash only)
    d.ellipse([88, 42, 100, 54], outline=CRIMSON, width=2)
    d.line([(90, 52), (98, 44)], fill=CRIMSON, width=2)
    return img


def scene_beach(w, h):
    """Beach, surfboard, shark fin, closed-beach sign."""
    img, d = _canvas(w, h, (190, 220, 235))
    d.rectangle([0, 26, w, 44], fill=(60, 130, 180))
    d.rectangle([0, 44, w, h], fill=(232, 210, 160))
    d.line([(0, 26), (w, 26)], fill=WHITE, width=1)
    d.line([(0, 44), (w, 44)], fill=(200, 180, 130), width=1)
    # shark fin in the water
    d.polygon([(40, 40), (52, 26), (58, 40)], fill=(40, 60, 80))
    d.polygon([(120, 40), (128, 30), (134, 40)], fill=(52, 74, 96))
    # surfboard on the sand
    d.ellipse([60, 50, 110, 60], fill=(250, 250, 245), outline=CRIMSON,
              width=2)
    d.line([(85, 50), (85, 60)], fill=CRIMSON, width=2)
    # closed-beach sign
    d.rectangle([168, 30, 171, 62], fill=(90, 70, 50))
    d.rectangle([152, 12, 188, 32], fill=WHITE, outline=CRIMSON, width=2)
    d.ellipse([160, 16, 180, 28], fill=None, outline=CRIMSON, width=2)
    d.line([(162, 26), (178, 18)], fill=CRIMSON, width=2)
    return img


def scene_knesset(w, h):
    """Knesset at night, a clock near midnight, seat tally 47 vs 61."""
    img, d = _canvas(w, h, (16, 20, 36))
    for sx, sy in [(10, 6), (40, 10), (90, 5), (130, 8), (170, 6)]:
        d.ellipse([sx, sy, sx + 2, sy + 2], fill=(220, 220, 200))
    # building
    d.rectangle([8, 26, 118, 58], fill=(44, 46, 62))
    d.rectangle([8, 22, 118, 28], fill=(52, 54, 72))
    for cx in (22, 40, 58, 76, 94, 110):
        d.rectangle([cx - 2, 30, cx + 2, 58], fill=(80, 82, 100))
    d.rectangle([8, 58, 118, 62], fill=(52, 54, 72))
    # clock near midnight
    d.ellipse([134, 12, 182, 60], fill=(245, 242, 230), outline=GOLD,
              width=2)
    d.line([(158, 36), (158, 18)], fill=INK, width=2)
    d.line([(158, 36), (152, 20)], fill=INK, width=2)
    d.ellipse([156, 34, 160, 38], fill=INK)
    # seat tally bars
    fnt = font(SANS_BOLD, 8)
    d.text((134, 62), "47 / 61", font=fnt, fill=WHITE, anchor="la")
    return img


def scene_trading(w, h):
    """Trading screen with candlesticks and a big 23/5."""
    img, d = _canvas(w, h, (226, 228, 232))
    d.rounded_rectangle([14, 6, 180, 60], radius=6, fill=(24, 26, 34))
    d.rectangle([20, 12, 174, 54], fill=(16, 24, 36))
    # candlesticks
    sticks = [(26, 40, 30, 46, (40, 180, 90)), (36, 34, 40, 44, (220, 70, 60)),
              (46, 38, 50, 48, (40, 180, 90)), (56, 30, 60, 40, (40, 180, 90)),
              (66, 36, 70, 46, (220, 70, 60)), (76, 28, 80, 38, (40, 180, 90))]
    for x0, y0, x1, y1, col in sticks:
        d.line([( (x0 + x1) // 2, y0 - 4), ((x0 + x1) // 2, y1 + 4)],
               fill=col, width=1)
        d.rectangle([x0, y0, x1, y1], fill=col)
    fnt = font(SANS_BOLD, 18)
    d.text((150, 26), "23/5", font=fnt, fill=(240, 200, 90), anchor="mm")
    fnt2 = font(SANS, 7)
    d.text((150, 44), "HOURS A DAY", font=fnt2, fill=WHITE, anchor="mm")
    return img


def scene_f1(w, h):
    """F1 cars racing at Yas Marina under lights, chequered flag."""
    img, d = _canvas(w, h, (14, 18, 34))
    # floodlights
    for fx in (30, 160):
        d.rectangle([fx, 6, fx + 2, 26], fill=(120, 120, 120))
        d.ellipse([fx - 4, 2, fx + 6, 10], fill=(250, 240, 200))
    d.polygon([(28, 8), (60, 30), (4, 30)], fill=(70, 70, 60))
    d.polygon([(158, 8), (186, 30), (134, 30)], fill=(70, 70, 60))
    # track
    d.rectangle([0, 38, w, 60], fill=(52, 54, 62))
    for dx in range(0, w, 18):
        d.line([(dx, 49), (dx + 9, 49)], fill=WHITE, width=2)
    # three cars
    for cx, cy, col in [(52, 42, (200, 40, 40)), (96, 44, (240, 130, 40)),
                        (140, 41, (40, 110, 220))]:
        d.rounded_rectangle([cx - 14, cy - 4, cx + 14, cy + 4], radius=3,
                            fill=col)
        d.rectangle([cx - 4, cy - 7, cx + 6, cy - 4], fill=INK)
        for wx in (cx - 10, cx + 10):
            d.ellipse([wx - 3, cy + 2, wx + 3, cy + 8], fill=INK)
    # chequered flag
    d.rectangle([176, 8, 178, 30], fill=(200, 200, 200))
    for r in range(2):
        for c in range(3):
            col = INK if (r + c) % 2 == 0 else WHITE
            d.rectangle([178 + c * 5, 8 + r * 5, 183 + c * 5, 13 + r * 5],
                        fill=col)
    return img


def scene_tanker(w, h):
    """Tanker in a strait, a mine in the water, smoke plume."""
    img, d = _canvas(w, h, (200, 220, 232))
    d.rectangle([0, 34, w, h], fill=(52, 110, 160))
    d.rectangle([0, 34, w, 38], fill=(120, 170, 200))
    # tanker
    d.polygon([(16, 44), (150, 44), (162, 52), (150, 56), (16, 56)],
              fill=(40, 44, 52))
    d.rectangle([16, 54, 158, 58], fill=(160, 50, 40))
    d.rectangle([128, 28, 148, 44], fill=(240, 240, 235))
    for cx, col in [(30, (200, 60, 50)), (52, (60, 120, 180)),
                    (74, (220, 180, 60)), (96, (80, 160, 90))]:
        d.rectangle([cx, 34, cx + 18, 44], fill=col)
    # smoke plume
    for cx, cy, r in [(120, 22, 9), (112, 14, 7), (128, 12, 6)]:
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 120, 126))
    # mine in the water
    mx, my = 176, 52
    for ang in range(0, 360, 45):
        import math as _m
        x2 = mx + int(11 * _m.cos(_m.radians(ang)))
        y2 = my + int(11 * _m.sin(_m.radians(ang)))
        d.line([(mx, my), (x2, y2)], fill=INK, width=2)
    d.ellipse([mx - 7, my - 7, mx + 7, my + 7], fill=INK)
    d.ellipse([mx - 3, my - 4, mx, my - 1], fill=(120, 120, 120))
    return img


def scene_tunnel(w, h):
    """Tunnel mouth after the fire: calm inspection under lamplight,
    stretcher with a medical cross, one ambulance, helmeted inspectors.
    No flames — the Dec 6 story is recovery and the probe, not the fire."""
    img, d = _canvas(w, h, (96, 110, 80))
    # hillside
    d.polygon([(0, h), (0, 26), (60, 6), (130, 4), (194, 22), (194, h)],
              fill=(70, 84, 60))
    # tunnel mouth
    d.pieslice([66, 6, 128, 44], 180, 360, fill=(20, 18, 16))
    d.rectangle([66, 24, 128, 44], fill=(20, 18, 16))
    d.rectangle([66, 6, 128, 44], outline=(150, 140, 120), width=2)
    # soft lamplight inside the mouth (no flames)
    d.ellipse([88, 14, 106, 32], fill=(64, 58, 44))
    d.ellipse([93, 18, 101, 26], fill=(250, 230, 170))
    d.polygon([(90, 26), (104, 26), (112, 44), (82, 44)],
              fill=(72, 66, 50))
    # road
    d.rectangle([0, 44, w, h], fill=(110, 110, 108))
    for dx in range(4, w, 16):
        d.line([(dx, 64), (dx + 8, 64)], fill=(220, 220, 210), width=1)
    # ambulance, left
    _ambulance(d, 8, 48, s=0.62)
    # stretcher with a medical cross, centre-left (clear of the badge,
    # which covers scene x >= 124)
    d.rectangle([50, 52, 94, 58], fill=WHITE)
    d.line([(46, 58), (98, 58)], fill=(60, 60, 60), width=2)
    d.line([(46, 62), (98, 62)], fill=(60, 60, 60), width=2)
    d.rectangle([70, 54, 74, 56], fill=CRIMSON)
    d.rectangle([71, 52, 73, 58], fill=CRIMSON)
    d.line([(52, 58), (52, 64)], fill=(60, 60, 60), width=2)
    d.line([(92, 58), (92, 64)], fill=(60, 60, 60), width=2)
    # inspectors with helmets, centre-right
    for cx in (102, 113):
        d.ellipse([cx - 3, 46, cx + 3, 52], fill=(250, 210, 90))
        d.polygon([(cx - 4, 52), (cx + 4, 52), (cx + 3, 62), (cx - 3, 62)],
                  fill=(240, 240, 235))
    # medical sign post
    d.rectangle([176, 46, 178, 64], fill=(90, 70, 50))
    d.rectangle([168, 36, 186, 46], fill=WHITE, outline=CRIMSON, width=1)
    d.rectangle([175, 38, 179, 44], fill=CRIMSON)
    d.rectangle([172, 40, 182, 42], fill=CRIMSON)
    return img


def scene_bitcoin(w, h):
    """Gold bitcoin coin on a chart line recovering upward."""
    img, d = _canvas(w, h, (20, 28, 44))
    # chart line recovering upward
    pts = [(8, 56), (34, 50), (58, 54), (84, 44), (110, 40), (136, 28),
           (162, 24), (186, 12)]
    d.line(pts, fill=(60, 200, 110), width=2)
    for px, py in pts[::2]:
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=(60, 200, 110))
    # small coin behind
    d.ellipse([118, 30, 148, 60], fill=(170, 130, 30),
              outline=(120, 90, 20), width=1)
    # big coin
    d.ellipse([28, 8, 92, 64], fill=(240, 180, 40), outline=(160, 110, 20),
              width=2)
    d.ellipse([34, 14, 86, 58], fill=None, outline=(200, 150, 30), width=1)
    fnt = font(SERIF_BOLD, 30)
    d.text((60, 36), "B", font=fnt, fill=(120, 80, 10), anchor="mm")
    return img


SCENES = {
    1: scene_gaza, 2: scene_capitol, 3: scene_mine, 4: scene_drums,
    5: scene_drones, 6: scene_phone, 7: scene_beach, 8: scene_knesset,
    9: scene_trading, 10: scene_f1, 11: scene_tanker, 12: scene_tunnel,
    13: scene_bitcoin,
}

# ---------------------------------------------------------------- layout
WARNINGS = []


def fit_wrap_checked(draw, text, path, start, max_w, max_lines, floor, label):
    fnt, lines = fit_wrap(draw, text, path, start, max_w, max_lines, floor)
    if len(lines) > max_lines:
        WARNINGS.append("%s still %d lines at size %s" % (label, len(lines),
                                                          fnt.size))
    return fnt, lines


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ------------------------------------------------------
    d.rectangle([0, 0, W, 104], fill=INK)
    d.text((16, 12), "THE WORLD IN ONE DAY", font=font(SANS_BOLD, 13),
           fill=GOLD)
    title_fnt = fit_font(d, NOTO_BLACK, 58, MASTHEAD_TITLE, 760)
    d.text((14, 32), MASTHEAD_TITLE, font=title_fnt, fill=WHITE)
    meta_fnt = font(SANS_BOLD, 12)
    for i, line in enumerate(MASTHEAD_META):
        d.text((W - 16, 14 + i * 20), line, font=meta_fnt, fill=WHITE,
               anchor="ra")

    # ---- ticker --------------------------------------------------------
    d.rectangle([0, 104, W, 126], fill=TICKER_BG)
    tick_fnt = fit_font(d, SANS_BOLD, 14, TICKER, 992)
    d.text((W // 2, 115), TICKER, font=tick_fnt, fill=INK, anchor="mm")

    # ---- numbers strip -------------------------------------------------
    # justify the six figures with equal gaps so the columns read evenly;
    # shorten the span just enough that the last column's description
    # still fits inside the right edge
    d.rectangle([0, 126, W, 186], fill=STRIP)
    lab_fnt = font(SANS_BOLD, 12)
    d.text((14, 138), "THE DAY IN", font=lab_fnt, fill=CRIMSON)
    d.text((14, 156), "NUMBERS", font=lab_fnt, fill=CRIMSON)
    num_fonts = [fit_font(d, SANS_BOLD, 30, num, 140) for num, _ in NUMBERS]
    num_widths = [text_w(d, num, nf) for (num, _), nf in zip(NUMBERS,
                                                            num_fonts)]
    desc_fnt = font(SANS, 10)
    last_lines = wrap_text(d, NUMBERS[-1][1], desc_fnt, 140)
    last_extra = max(0.0, text_w(d, last_lines[0], desc_fnt)
                     - num_widths[-1])
    x0, x1 = 112, W - 8 - last_extra
    gap = (x1 - x0 - sum(num_widths)) / (len(NUMBERS) - 1)
    xs = []
    cx = x0
    for wdt in num_widths:
        xs.append(cx)
        cx += wdt + gap
    print("numbers: widths %s, gap %.1f px, last-desc extra %.1f px"
          % ([round(w, 1) for w in num_widths], gap, last_extra))
    for i, (num, desc) in enumerate(NUMBERS):
        d.text((xs[i], 136), num, font=num_fonts[i], fill=WHITE)
        if i:
            sx = int((xs[i - 1] + num_widths[i - 1] + xs[i]) / 2)
            d.line([(sx, 134), (sx, 178)], fill=SEPARATOR, width=1)
    for i, (num, desc) in enumerate(NUMBERS):
        dlines = wrap_text(d, desc, desc_fnt, 140)
        if len(dlines) == 1:
            draw_lines(d, xs[i], 168, dlines, desc_fnt, NUM_DESC, 11)
        else:
            draw_lines(d, xs[i], 163, dlines[:2], desc_fnt, NUM_DESC, 11)

    # ---- timeline ------------------------------------------------------
    d.rectangle([0, 186, W, 204], fill=TIMELINE_BG)
    segs = []
    for i, (t, ev) in enumerate(TIMELINE):
        if i:
            segs.append((" · ", font(SANS, 11), GREY))
        segs.append((t, font(SANS_BOLD, 11), INK))
        segs.append((" " + ev, font(SANS, 11), GREY))
    total = mixed_width(d, [(t, f) for t, f, _ in segs])
    draw_mixed(d, (W - total) / 2, 192, segs)

    # ---- hero cards ----------------------------------------------------
    for idx, hero in enumerate(HEROES):
        x = 8 + idx * 340
        y0 = 210
        cw, ch = 328, 264
        d.rectangle([x, y0, x + cw, y0 + ch], fill=WHITE, outline=BORDER)
        scene = SCENES[hero["num"]](cw - 2, 128)
        img.paste(scene, (x + 1, y0 + 1))
        badge(d, x + 18, y0 + 18, 13, hero["num"], font(SANS_BOLD, 13))
        banner(d, x + cw - 1, y0 + 107, 21, hero["tag"],
               font(SANS_BOLD, 12))
        d.text((x + 10, y0 + 136), hero["cat"], font=font(SANS_BOLD, 11),
               fill=CRIMSON)
        tf, tlines = fit_wrap_checked(d, hero["headline"], SERIF_BOLD, 18,
                                      cw - 20, 2, 16,
                                      "hero %d title" % hero["num"])
        draw_lines(d, x + 10, y0 + 152, tlines, tf, INK, 21)
        sf, slines = fit_wrap_checked(d, hero["summary"], SANS, 11, cw - 20,
                                      2, 9, "hero %d summary" % hero["num"])
        draw_lines(d, x + 10, y0 + 196, slines, sf, GREY, sf.size + 2)
        # WHY IT MATTERS, mixed bold label + regular text, max 2 lines
        why_lines = None
        for size in (10, 9.5, 9):
            bf, rf = font(SANS_BOLD, size), font(SANS, size)
            toks = [("WHY IT MATTERS ", bf, CRIMSON)]
            words = hero["why"].split(" ")
            for j, wd in enumerate(words):
                toks.append((wd + (" " if j < len(words) - 1 else ""),
                             rf, GREY))
            why_lines = wrap_mixed(d, toks, cw - 20)
            if len(why_lines) <= 2:
                break
        if len(why_lines) > 2:
            WARNINGS.append("hero %d why still %d lines"
                            % (hero["num"], len(why_lines)))
        for li, line in enumerate(why_lines[:2]):
            draw_mixed(d, x + 10, y0 + 222 + li * 12,
                       [(t, f, c) for t, f, c in line])
        d.text((x + 10, y0 + 250), hero["sources"], font=font(SANS, 9),
               fill=LGREY)
        pill(d, x + cw - 10, y0 + 248, 13, hero["status"],
             font(SANS_BOLD, 9), STATUS_BG[hero["status"]])

    # ---- secondary cards ----------------------------------------------
    for idx, card in enumerate(SECONDS):
        col, row = idx % 5, idx // 5
        x = 8 + col * 204
        y0 = 478 + row * 160
        cw, ch = 196, 154
        d.rectangle([x, y0, x + cw, y0 + ch], fill=WHITE, outline=BORDER)
        scene = SCENES[card["num"]](cw - 2, 66)
        img.paste(scene, (x + 1, y0 + 1))
        badge(d, x + 15, y0 + 15, 11, card["num"], font(SANS_BOLD, 11))
        banner(d, x + cw - 1, y0 + 50, 16, card["tag"],
               font(SANS_BOLD, 10), pad=6)
        d.text((x + 8, y0 + 71), card["cat"], font=font(SANS_BOLD, 9),
               fill=CRIMSON)
        tf, tlines = fit_wrap_checked(d, card["headline"], SERIF_BOLD, 13,
                                      cw - 20, 2, 11,
                                      "card %d title" % card["num"])
        draw_lines(d, x + 8, y0 + 83, tlines, tf, INK, tf.size + 3)
        sf, slines = fit_wrap_checked(d, card["summary"], SANS, 9, cw - 20,
                                      2, 8, "card %d summary" % card["num"])
        draw_lines(d, x + 8, y0 + 114, slines, sf, GREY, sf.size + 2)
        # sources (shrunk if needed) + status pill, never overlapping
        pf = font(SANS_BOLD, 8)
        pw = text_w(d, card["status"], pf) + 14
        pill_left = x + cw - 8 - pw
        src_size = 8.0
        src_fnt = font(SANS, src_size)
        while (text_w(d, card["sources"], src_fnt) > pill_left - x - 8 - 4
               and src_size > 7):
            src_size -= 0.5
            src_fnt = font(SANS, src_size)
        d.text((x + 8, y0 + 138), card["sources"], font=src_fnt, fill=LGREY)
        pill(d, x + cw - 8, y0 + 136, 12, card["status"], pf,
             STATUS_BG[card["status"]])

    # ---- map -----------------------------------------------------------
    mx, my, mw, mh = 8, 798, 322, 156
    d.rectangle([mx, my, mx + mw, my + mh], fill=MAP_BG, outline=BORDER)
    d.text((mx + 10, my + 8), "WHERE IT HAPPENED", font=font(SANS_BOLD, 11),
           fill=INK)
    ox, oy, ow, oh = mx + 10, my + 26, mw - 20, mh - 62
    d.rectangle([ox, oy, ox + ow, oy + oh], fill=OCEAN)
    for poly in CONTINENTS:
        pts = [(ox + px * ow, oy + py * oh) for px, py in poly]
        d.polygon(pts, fill=LAND)
    pin_xy = []
    for num, nx, ny in PINS:
        px, py = ox + nx * ow, oy + ny * oh
        pin_xy.append((num, px, py))
    min_dist = 999.0
    for i in range(len(pin_xy)):
        for j in range(i + 1, len(pin_xy)):
            dist = ((pin_xy[i][1] - pin_xy[j][1]) ** 2 +
                    (pin_xy[i][2] - pin_xy[j][2]) ** 2) ** 0.5
            min_dist = min(min_dist, dist)
    print("map: min pin-centre distance %.1f px (need >= 16)" % min_dist)
    if min_dist < 16:
        WARNINGS.append("pins too close: %.1f px" % min_dist)
    pin_fnt = font(SANS_BOLD, 7)
    for num, px, py in pin_xy:
        d.ellipse([px - 6, py - 6, px + 6, py + 6], fill=CRIMSON,
                  outline=WHITE, width=2)
        d.text((px, py), str(num), font=pin_fnt, fill=WHITE, anchor="mm")
    tally_fnt = font(SANS, 9)
    d.text((mx + 10, my + mh - 34), MAP_TALLY[0], font=tally_fnt, fill=GREY)
    d.text((mx + 10, my + mh - 23), MAP_TALLY[1], font=tally_fnt, fill=GREY)
    d.text((mx + 10, my + mh - 12), MAP_NOTE, font=font(SANS, 8), fill=LGREY)

    # ---- ALSO column ---------------------------------------------------
    ax, ay, aw, ah = 338, 798, 678, 156
    d.rectangle([ax, ay, ax + aw, ay + ah], fill=ALSO_BG)
    d.text((ax + 12, ay + 8), "ALSO ON SUNDAY 6 DECEMBER",
           font=font(SANS_BOLD, 12), fill=WHITE)
    pill(d, ax + aw - 12, ay + 7, 18, "24 MORE", font(SANS_BOLD, 10),
         CRIMSON)
    col_w = aw // 2 - 26
    for i, (num, lead, rest) in enumerate(ALSO):
        col = i // 12
        row = i % 12
        lx = ax + 12 if col == 0 else ax + aw // 2 + 8
        ly = ay + 30 + row * 10
        size = 10
        while size > 8:
            bf, rf = font(SANS_BOLD, size), font(SANS, size)
            segs = [(str(num) + " ", bf, GOLD),
                    (lead + " ", bf, WHITE),
                    (rest, rf, ALSO_REST)]
            if mixed_width(d, [(t, f) for t, f, _ in segs]) <= col_w:
                break
            size -= 0.5
        bf, rf = font(SANS_BOLD, size), font(SANS, size)
        draw_mixed(d, lx, ly, [(str(num) + " ", bf, GOLD),
                               (lead + " ", bf, WHITE),
                               (rest, rf, ALSO_REST)])

    # ---- footer --------------------------------------------------------
    d.rectangle([0, 958, W, 980], fill=LEFT_OUT_BG)
    d.line([(0, 958), (W, 958)], fill=CRIMSON, width=1)
    d.line([(0, 979), (W, 979)], fill=CRIMSON, width=1)
    # LEFT OUT: largest size that still fits the most items in one line
    best = None
    for size in (11, 10, 9):
        bf, rf = font(SANS_BOLD, size), font(SANS, size)
        prefix = "LEFT OUT, NOT 6 DEC: "
        total = text_w(d, prefix, bf)
        count = 0
        for item in LEFT_OUT_ITEMS:
            add = text_w(d, (" · " if count else "") + item, rf)
            if total + add <= W - 24:
                total += add
                count += 1
            else:
                break
        if best is None or count > best[0]:
            best = (count, size)
    count, size = best
    bf, rf = font(SANS_BOLD, size), font(SANS, size)
    prefix = "LEFT OUT, NOT 6 DEC: "
    d.text((12, 965), prefix, font=bf, fill=CRIMSON)
    px = 12 + text_w(d, prefix, bf)
    d.text((px, 965), " · ".join(LEFT_OUT_ITEMS[:count]), font=rf,
           fill=GREY)
    print("footer: LEFT OUT size %s, %d of %d items fit"
          % (size, count, len(LEFT_OUT_ITEMS)))
    # legend
    leg_fnt = fit_font(d, SANS, 10, LEGEND, W - 24)
    lw = text_w(d, LEGEND, leg_fnt)
    d.text(((W - lw) / 2, 986), LEGEND, font=leg_fnt, fill=LGREY)

    for warn in WARNINGS:
        print("WARNING:", warn)
    return img


def main():
    img = render()
    img.save(OUT, optimize=True)
    print(OUT)


if __name__ == "__main__":
    main()
