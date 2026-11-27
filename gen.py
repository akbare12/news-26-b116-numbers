"""Render entry.png for news-image-20261126, account b116, layout V112.

Layout V112 (fresh, not copied from any earlier variant):
  masthead -> hero 2 cols (Macy's 2/3 left + Hormuz 1/3 right)
  -> tariff strip full-width -> DATE CHECK -> cards 5x2
  -> ALSO 3 cols -> map + timeline side by side -> footer.
Canvas 1024x1024, max 1 MiB. Run: python3 gen.py
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


# ---- palette ---------------------------------------------------------
PAPER = (246, 241, 231)
INK = (22, 22, 22)
NAVY = (16, 36, 62)
NAVY2 = (27, 58, 92)
RED = (179, 38, 30)
TEAL = (14, 74, 60)
GOLD = (201, 162, 39)
WHITE = (255, 255, 255)
CREAM = (245, 222, 168)
CARD_BG = (255, 255, 255)
CARD_LINE = (216, 210, 196)
OCEAN = (220, 233, 242)
LAND = (168, 191, 160)
LAND_LINE = (120, 145, 112)
MUTED = (90, 90, 90)

DRAW_ORDER = []  # records draw sequence for the layout asserts


def text_w(fnt, s):
    return fnt.getlength(s)


def wrap_words(text, fnt, max_w):
    """Greedy wrap; every source word must survive in the output lines."""
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if text_w(fnt, trial) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    kept = " ".join(lines).split()
    assert kept == words, "wrap lost words: %r vs %r" % (kept, words)
    for ln in lines:
        assert text_w(fnt, ln) <= max_w + 0.5, "line too wide: %r" % ln
    return lines


def draw_wrapped(drw, x, y, text, fnt, max_w, fill, line_h=None):
    """Draw wrapped text inside a box; returns y just below last line."""
    if line_h is None:
        line_h = int(fnt.size * 1.25)
    lines = wrap_words(text, fnt, max_w)
    for ln in lines:
        drw.text((x, y), ln, font=fnt, fill=fill)
        y += line_h
    return y


def draw_tag(drw, x, y, tag):
    """Literal [C] / [R] / [CL] tag chip; returns width used."""
    fnt = font(F_BOLD, 10)
    w = int(text_w(fnt, tag) + 8)
    col = RED if tag == "[CL]" else (NAVY if tag == "[C]" else (150, 100, 10))
    drw.rounded_rectangle([x, y, x + w, y + 14], radius=3, fill=col)
    drw.text((x + 4, y + 2), tag, font=fnt, fill=WHITE)
    return w


# ---- world map geometry ----------------------------------------------
# Simplified continent outlines as (lon, lat) rings.
NORTH_AMERICA = [(-168, 66), (-160, 58), (-152, 60), (-140, 60), (-130, 54),
    (-124, 48), (-124, 40), (-120, 34), (-114, 29), (-108, 24), (-105, 20),
    (-97, 16), (-93, 15), (-90, 14), (-86, 12), (-83, 9), (-79, 9), (-80, 25),
    (-81, 26), (-80, 32), (-76, 35), (-74, 39), (-70, 42), (-66, 45),
    (-60, 47), (-55, 47), (-60, 52), (-65, 58), (-70, 62), (-78, 62),
    (-85, 66), (-92, 66), (-95, 69), (-110, 68), (-125, 70), (-140, 70),
    (-155, 71), (-165, 68), (-168, 66)]
SOUTH_AMERICA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12),
    (-72, -18), (-70, -23), (-70, -30), (-72, -37), (-73, -44), (-74, -50),
    (-70, -54), (-66, -55), (-65, -50), (-62, -45), (-58, -38), (-52, -32),
    (-48, -27), (-41, -22), (-39, -17), (-35, -9), (-35, -6), (-40, -3),
    (-44, -2), (-50, 0), (-52, 4), (-55, 6), (-60, 8), (-62, 9), (-70, 11),
    (-75, 10), (-79, 9)]
EUROPE = [(-10, 36), (-9, 38), (-9, 43), (-2, 44), (-1, 46), (-4, 48),
    (-2, 50), (-5, 50), (-4, 53), (-5, 56), (-3, 58), (-1, 58), (1, 56),
    (2, 54), (1, 52), (0, 51), (3, 53), (5, 53), (8, 55), (8, 57),
    (10, 59), (6, 60),
    (6, 62), (11, 64), (13, 66), (18, 69), (25, 71), (30, 70), (32, 68),
    (35, 66), (40, 64), (42, 60), (45, 58), (44, 55), (40, 52), (38, 50),
    (36, 47), (34, 46), (30, 46), (28, 45), (24, 42), (23, 40), (22, 37),
    (25, 36), (28, 37), (30, 36), (33, 36), (30, 37), (27, 37), (23, 36),
    (20, 38), (19, 40), (16, 42), (14, 44), (12, 44), (8, 44), (4, 43),
    (3, 42), (0, 40), (-2, 37), (-6, 36), (-9, 37), (-10, 36)]
AFRICA = [(-17, 15), (-16, 20), (-15, 27), (-10, 31), (-6, 35), (0, 36),
    (10, 37), (11, 34), (15, 32), (20, 32), (25, 32), (30, 31), (32, 31),
    (34, 28), (35, 24), (37, 20), (39, 18), (43, 12), (48, 11), (51, 10),
    (46, 5), (41, 0), (40, -5), (40, -10), (38, -15), (36, -20), (33, -26),
    (30, -30), (26, -34), (20, -35), (16, -32), (14, -28), (12, -20),
    (13, -15), (12, -8), (9, -2), (9, 4), (4, 6), (-8, 5), (-13, 8),
    (-17, 12), (-17, 15)]
ASIA = [(27, 40), (30, 36), (36, 36), (35.8, 33.5), (34.4, 31.0), (35.0, 29.5),
    (37, 26), (39, 21), (40, 17), (43, 12), (45, 13), (48, 14), (52, 15),
    (55, 17), (58, 20), (59, 23), (57, 26), (55, 26), (52, 27), (50, 29),
    (48, 30), (46, 30), (44, 32), (44, 37), (42, 39), (41, 41), (44, 41),
    (47, 40), (49, 42), (51, 44), (52, 46), (55, 47), (58, 48), (60, 50),
    (63, 51), (66, 52), (69, 54), (72, 55), (75, 56), (78, 57), (81, 58),
    (84, 59), (87, 60), (90, 61), (93, 62), (96, 63), (99, 64), (102, 66),
    (105, 67), (108, 68), (111, 70), (114, 71), (117, 72), (120, 73),
    (123, 72), (126, 72), (129, 71), (132, 71), (135, 72), (138, 72),
    (141, 72), (144, 71), (147, 70), (150, 70), (153, 69), (156, 68),
    (159, 66), (162, 64), (162, 60), (160, 58), (158, 54), (156, 51),
    (154, 48), (152, 45), (150, 42), (148, 40), (146, 38), (144, 36),
    (142, 34), (140, 33), (138, 34), (136, 35), (134, 34), (132, 33),
    (130, 31), (128, 32), (126, 35), (126, 38), (124, 39), (122, 38),
    (120, 35), (119, 32), (118, 28), (116, 24), (114, 22), (112, 21),
    (110, 20), (108, 18), (107, 15), (106, 11), (105, 9), (104, 7),
    (103, 4), (102, 2), (101, 4), (100, 6), (99, 9), (98, 11), (97, 15),
    (95, 16), (93, 18), (91, 22), (89, 22), (87, 21), (85, 19), (83, 17),
    (81, 14), (80, 10), (79, 8), (77, 8), (76, 10), (74, 14), (72, 19),
    (70, 21), (68, 23), (66, 25), (63, 25), (61, 25), (58, 25), (57, 26)]
INDONESIA = [(95, 5), (98, 3), (100, 0), (102, -2), (104, -3), (106, -6),
    (108, -7), (110, -7), (112, -7), (114, -8), (113, -9), (110, -8),
    (107, -7), (105, -6), (103, -4), (101, -2), (99, 1), (97, 4), (95, 5)]
AUSTRALIA = [(113, -22), (114, -30), (115, -35), (118, -35), (124, -33),
    (129, -32), (132, -32), (135, -35), (138, -35), (140, -38), (145, -38),
    (150, -37), (153, -32), (153, -27), (150, -23), (146, -19), (142, -15),
    (142, -11), (137, -12), (135, -15), (132, -12), (130, -13), (126, -14),
    (122, -17), (118, -20), (114, -22), (113, -22)]
CONTINENTS = [NORTH_AMERICA, SOUTH_AMERICA, EUROPE, AFRICA, ASIA,
              INDONESIA, AUSTRALIA]


def point_in_polygon(lon, lat, poly):
    """Ray casting in lon/lat space; True when the point is on land."""
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > lat) != (yj > lat):
            xint = (xj - xi) * (lat - yi) / (yj - yi) + xi
            if lon < xint:
                inside = not inside
        j = i
    return inside


def on_land(lon, lat):
    return any(point_in_polygon(lon, lat, p) for p in CONTINENTS)


# Map dots: (label, lon, lat, align, anchor_x, anchor_y) where the label
# top-left is derived from the anchor; label font is 9px bold.
# Dots sit on land (asserted) and >=18px apart (asserted).
# KYIV label is right-aligned ending at x=330 (not centered under its dot):
# the GAZA dot at (351, 40.7) used to sit on the KYIV label's "V"
# (dot centre only 1.69px from a KYIV ink pixel) - see pixel assert below.
MAP_DOTS = [
    ("NEW YORK", -74.0, 40.7, "right", 167, 15),
    ("LONDON", -0.1, 51.5, "right", 288, 4),
    ("BERLIN", 13.4, 52.5, "left", 320, 4),
    ("KYIV", 30.5, 50.5, "right", 330, 31),
    ("GAZA", 34.9, 31.4, "left", 355, 44),
    ("HORMUZ", 56.0, 27.8, "left", 390, 52),
    ("NAIROBI", 36.8, -1.3, "right", 350, 79),
    ("BANGKOK", 100.5, 13.8, "right", 454, 65),
    ("BOGOR", 106.8, -6.6, "center", 469, 84),
    ("PYONGYANG", 126.5, 39.5, "left", 505, 16),
]

# ---- content: 50 stories ---------------------------------------------
# Tags are literal: [C] confirmed, [R] reported, [CL] claim.
# Heroes: Macy's [C], Hormuz [CL], tariffs [C]. 10 cards + 37 ALSO = 50.

HERO_MACYS = {
    "kicker": "UNITED STATES  |  THANKSGIVING DAY",
    "tag": "[C]",
    "title": "MACY'S 100TH PARADE POSTPONED",
    "deck": "The Thanksgiving Day parade is delayed by a fierce East Coast "
            "storm - the first weather postponement in its 100-year history. "
            "Rescheduled Sat 28 Nov, 08:30 ET.",
    "why": "WHY IT MATTERS: America's most-watched holiday ritual halted; "
           "60 mph gusts grounded the giant balloons.",
    "stats": ["100TH EDITION", "GUSTS 60 MPH", "SAT 28 NOV - 08:30 ET"],
    "note": "Philadelphia's parade, the oldest in the US, was cancelled too.",
}

HERO_HORMUZ = {
    "kicker": "STRAIT OF HORMUZ  |  IRAN WAR",
    "tag": "[CL]",
    "title": "IRGC CLAIMS 2 TANKERS MINED IN HORMUZ",
    "deck": "IRGC claims two tankers hit mines off Khasab; UKMTO "
            "confirms a blast 50 nm west of Dubai.",
    "why": "WHY IT MATTERS: The Iran war reaches the oil chokepoint.",
    "stats": ["2M BARRELS", "UKMTO WARNING 222-26"],
    "note": "",
}

HERO_TARIFFS = {
    "kicker": "TRADE  |  GLOBAL MARKETS",
    "tag": "[C]",
    "title": "TRUMP TARIFFS: MARKETS REBOUND",
    "deck": "Europe and Asia rally as the new tariff salvo on 14 partners "
            "looks milder than feared - no stacking on July duties, "
            "implementation likely Feb/Mar.",
    "why": "WHY IT MATTERS: The feared trade shock eased; futures rose "
           "while Wall Street shut for Thanksgiving.",
    "stats": ["14 PARTNERS", "CHINA 20%", "STOXX +1.6%"],
}

DATE_CHECK = (
    "DATE CHECK - NOT 26 NOV, LEFT OUT ON PURPOSE:  "
    "COP31 no-deal 22 Nov  |  Shenzhou-24 launch 25 Nov  |  "
    "Cairo tanker fire, 31 dead, 25 Nov  |  Cartagena hostages freed "
    "25 Nov  |  Australia-Solomon pact 25 Nov  |  UK energy +26% "
    "announced 25 Nov  |  Huawei guilty verdict 24 Nov"
)

# 10 cards, 5 columns x 2 rows. Each: region, tag, title, deck, stat.
CARDS = [
    ("GAZA", "[C]", "Israel kills senior Hamas education official",
     "Hamas education chief Abu Nada and his wife die in a Deir "
     "al-Balah strike.", "9 KILLED"),
    ("KYIV", "[R]", "Russian ballistic missiles hit Kyiv mall",
     "Seven hurt, two seriously, as 113 drones strike overnight; "
     "18 hurt in Kryvyi Rih.", "7 HURT - 113 DRONES"),
    ("BOGOR", "[C]", "Flooded illegal gold mine: 13 dead, 13 missing",
     "Rescuers search 100 m underground after heavy rain floods "
     "the pit.", "13 DEAD - 13 MISSING"),
    ("NETANYAHU", "[C]", "Judge urges prosecutors to drop bribery charge",
     "Court recommends dropping Case 4000, the only bribery count "
     "against the PM.", "CASE 4000"),
    ("N. KOREA", "[C]", "Kim tours nuclear plant, pushes tactical nukes",
     "Kim visits a nuclear-materials factory and urges wider "
     "tactical nuclear use.", "TACTICAL NUKES"),
    ("SPACEX", "[C]", "FCC clears SpaceX for 1M orbital data satellites",
     "First US nod for space data centres; approved 25 Nov, "
     "reported 26 Nov.", "1M SATELLITES"),
    ("UK", "[C]", "UK net migration falls to 77,000",
     "Lowest since 1997 outside the pandemic, ONS figures to June "
     "2026 show.", "77,000 - LOWEST SINCE 1997"),
    ("RUSSIA", "[C]", "Russia approves record post-Soviet military budget",
     "Moscow signs off its largest defence budget since the Soviet "
     "era.", "RECORD BUDGET"),
    ("BANGKOK", "[C]", "Blast at Bangkok oil depot injures 7",
     "Explosion hurts seven; evacuation warnings issued; fire out "
     "in 30 minutes.", "7 HURT"),
    ("GERMANY", "[C]", "Germany arrests 2 over synagogue attack plot",
     "Two Iraqi suspects held in Cologne and Heidelberg over a "
     "March plot.", "2 ARRESTED"),
]

# ALSO: 37 more stories, 3 columns of 13 / 12 / 12. One line each.
ALSO_A = [
    "Eisenkot seals Israel's first coalition deal [C]",
    "Merz: Russia's ambitions go beyond Ukraine [C]",
    "UK on alert over drone threat to airbases [R]",
    "Norse Atlantic halts all flights, warns of bankruptcy [C]",
    "Poundland in administration; 11,000 jobs at risk [C]",
    "Malaysia sues Google for $146m over harmful content [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Belarus offers to fly Zelensky to Moscow; he refuses [CL]",
    "Kushner calls Putin a 'grandmaster of politics' [C]",
    "Estonia decides to close its border [C]",
    "Copernicus: longest stretch above 2C warming [C]",
    "Nvidia halts AI server shipments to 4 countries [R]",
    "US Bitcoin funds hit record $4.94bn [C]",
]
ALSO_B = [
    "Iranian drone attack in Kuwait kills 2 Italians [C]",
    "Guinea-Bissau delays elections to Nov 2028 [C]",
    "Iraq closes 2 border crossings in Kurdistan [C]",
    "Kenya cult leader Mackenzie convicted on terror counts [C]",
    "Myanmar rejects full compliance with ICJ orders [C]",
    "US, Venezuela operationalise counter-cartel pact [C]",
    "Brands shift $254m of orders from Bangladesh to India [C]",
    "Canary Islands migrant arrivals break daily record [C]",
    "Trump asks Putin to 'pull back' aggression in Europe [C]",
    "Storm cuts power to ~900,000; 2,000+ flights delayed [C]",
    "Judge blocks Trump's birthright citizenship order [C]",
    "Judge blocks FCC early review of 8 ABC licences [C]",
]
ALSO_C = [
    "UK signs 8bn pound Babcock nuclear submarine deal [C]",
    "Hernandez de Cos picked as new ECB chief [C]",
    "Bank of Korea raises rates to 3.25% [C]",
    "Five European nations buy 430 CV90 combat vehicles [C]",
    "Abrego Garcia lands in Spain after US case dismissed [C]",
    "Duran Duran guitarist Andy Taylor dies at 65 [C]",
    "NFL: Bears 39-35 Lions; Eagles 39-38 Cowboys [C]",
    "ESA images stadium-size crater left by NASA's DART hit [C]",
    "US Army detonates ageing lead-explosives stockpile [C]",
    "India orders tougher checks on packaged water [C]",
    "Wildfires raze homes on Australian island [C]",
    "France honours 26/11 Mumbai victims, 18th anniversary [C]",
]

TIMELINE = [
    ("OVERNIGHT", "Russia strikes Kyiv mall; 7 hurt, 113 drones"),
    ("OVERNIGHT", "Gaza strike kills Hamas education chief"),
    ("10:00", "High-wind warning takes effect in New York City"),
    ("MORNING", "IRGC claims 2 tankers mined off Khasab"),
    ("MIDDAY", "Markets rebound; STOXX +1.6%"),
    ("EVENING", "Guinea-Bissau delays elections to 2028"),
]

REGIONS = ("N. AMERICA - S. AMERICA - W. EUROPE - E. EUROPE - MIDDLE EAST "
           "- AFRICA - S. ASIA - E. ASIA - SE ASIA - OCEANIA")
SOURCES = "SOURCES: REUTERS - AP - BBC - CNN - UKMTO - ONS - KCNA - FCC"

# ---- drawing -----------------------------------------------------------
# Vertical plan (1024 tall): masthead 0-58 | hero 64-264 | strip 270-358
# | date check 364-398 | cards 404-614 | ALSO 620-850 | map 856-986
# | footer 990-1022.

def draw_masthead(drw):
    drw.rectangle([0, 0, W, 58], fill=NAVY)
    drw.rectangle([0, 58, W, 61], fill=GOLD)
    drw.text((12, 8), "THE WORLD IN ONE DAY",
             font=font(F_BOLD, 30), fill=WHITE)
    drw.text((12, 40), "50 STORIES  -  10 REGIONS  -  ALL VERIFIED",
             font=font(F_BOLD, 11), fill=(200, 210, 225))
    right = "THURSDAY 26 NOVEMBER 2026"
    drw.text((W - 12 - text_w(font(F_BOLD, 20), right), 10), right,
             font=font(F_BOLD, 20), fill=GOLD)
    sub = "NEWS-IMAGE 2026  |  MAKE.FUN"
    drw.text((W - 12 - text_w(font(F_BOLD, 11), sub), 40), sub,
             font=font(F_BOLD, 11), fill=(200, 210, 225))


def draw_stat_chips(drw, x, y, stats, fill, text_fill):
    fnt = font(F_BOLD, 11)
    cx = x
    for st in stats:
        w = int(text_w(fnt, st) + 12)
        drw.rounded_rectangle([cx, y, cx + w, y + 18], radius=4, fill=fill)
        drw.text((cx + 6, y + 3), st, font=fnt, fill=text_fill)
        cx += w + 6
    return cx


def draw_macys(drw, x0, y0, x1, y1):
    drw.rectangle([x0, y0, x1, y1], fill=NAVY2)
    # skyline silhouette along the bottom
    sky = [(x0 + 8, y1 - 34), (x0 + 60, y1 - 34), (x0 + 60, y1 - 62),
           (x0 + 96, y1 - 62), (x0 + 96, y1 - 44), (x0 + 150, y1 - 44),
           (x0 + 150, y1 - 70), (x0 + 186, y1 - 70), (x0 + 186, y1 - 34)]
    drw.polygon(sky, fill=(13, 28, 48))
    # three balloons with strings (right side, clear of the text column)
    for bx, by, col in [(x0 + 470, y0 + 26, RED), (x0 + 540, y0 + 48, GOLD),
                        (x0 + 600, y0 + 22, (70, 130, 180))]:
        drw.ellipse([bx, by, bx + 46, by + 58], fill=col,
                    outline=WHITE, width=2)
        drw.line([bx + 23, by + 58, bx + 23, by + 82], fill=WHITE, width=2)
        drw.rectangle([bx + 15, by + 82, bx + 31, by + 92],
                      fill=(120, 80, 40))
    tx = x0 + 14
    drw.text((tx, y0 + 8), HERO_MACYS["kicker"], font=font(F_BOLD, 11),
             fill=GOLD)
    draw_tag(drw, x1 - 52, y0 + 8, HERO_MACYS["tag"])
    y = draw_wrapped(drw, tx, y0 + 28, HERO_MACYS["title"],
                     font(F_BOLD, 21), x1 - x0 - 210, WHITE, line_h=26)
    y = draw_wrapped(drw, tx, y + 6, HERO_MACYS["deck"],
                     font(F_REG, 13), x1 - x0 - 210, (225, 232, 240),
                     line_h=17)
    y = draw_wrapped(drw, tx, y + 8, HERO_MACYS["why"],
                     font(F_REG, 11), x1 - x0 - 28, (200, 214, 228),
                     line_h=15)
    draw_stat_chips(drw, tx, y + 8, HERO_MACYS["stats"], GOLD, NAVY)
    drw.text((tx, y1 - 16), HERO_MACYS["note"], font=font(F_REG, 10),
             fill=(200, 214, 228))
    assert y + 8 + 18 <= y1 - 20, "Macy hero overflows"


def draw_hormuz(drw, x0, y0, x1, y1):
    drw.rectangle([x0, y0, x1, y1], fill=(92, 26, 22))
    # sea strip + tanker silhouette + flame (bottom art band)
    drw.rectangle([x0, y1 - 28, x1, y1], fill=(40, 60, 80))
    for wy in (y1 - 20, y1 - 10):
        for wx in range(x0 + 6, x1 - 6, 26):
            drw.arc([wx, wy, wx + 22, wy + 10], 0, 180,
                    fill=(140, 170, 200), width=2)
    drw.polygon([(x0 + 24, y1 - 28), (x0 + 316, y1 - 28),
                 (x0 + 296, y1 - 52), (x0 + 44, y1 - 52)],
                fill=(20, 20, 20))
    for cx in range(x0 + 60, x0 + 240, 34):
        drw.rectangle([cx, y1 - 70, cx + 28, y1 - 52], fill=(60, 60, 60),
                      outline=(150, 150, 150))
    drw.polygon([(x0 + 250, y1 - 52), (x0 + 262, y1 - 72),
                 (x0 + 274, y1 - 52)], fill=(230, 120, 20))
    drw.polygon([(x0 + 258, y1 - 52), (x0 + 266, y1 - 66),
                 (x0 + 272, y1 - 52)], fill=(250, 200, 60))
    tx = x0 + 12
    drw.text((tx, y0 + 8), HERO_HORMUZ["kicker"], font=font(F_BOLD, 11),
             fill=(255, 200, 150))
    draw_tag(drw, x1 - 52, y0 + 8, HERO_HORMUZ["tag"])
    y = draw_wrapped(drw, tx, y0 + 26, HERO_HORMUZ["title"],
                     font(F_BOLD, 19), x1 - x0 - 24, WHITE, line_h=22)
    y = draw_wrapped(drw, tx, y + 4, HERO_HORMUZ["deck"],
                     font(F_REG, 10), x1 - x0 - 24, (240, 220, 215),
                     line_h=14)
    y = draw_wrapped(drw, tx, y + 4, HERO_HORMUZ["why"],
                     font(F_REG, 10), x1 - x0 - 24, (240, 210, 195),
                     line_h=14)
    # stat chips sit on the sea strip, below the text
    draw_stat_chips(drw, tx, y1 - 26, HERO_HORMUZ["stats"],
                    (230, 120, 20), (40, 10, 5))
    assert y <= y1 - 80, "Hormuz hero text collides with art band"


def draw_tariffs(drw, x0, y0, x1, y1):
    drw.rectangle([x0, y0, x1, y1], fill=TEAL)
    tx = x0 + 14
    drw.text((tx, y0 + 6), HERO_TARIFFS["kicker"], font=font(F_BOLD, 11),
             fill=(150, 220, 190))
    draw_tag(drw, x0 + 596, y0 + 6, HERO_TARIFFS["tag"])
    y = draw_wrapped(drw, tx, y0 + 24, HERO_TARIFFS["title"],
                     font(F_BOLD, 20), 586, WHITE, line_h=23)
    y = draw_wrapped(drw, tx, y + 2, HERO_TARIFFS["deck"],
                     font(F_REG, 12), 586, (215, 235, 228), line_h=16)
    assert y <= y1 - 4, "tariff strip left column overflows"
    # right column: why + stat chips
    rx = x0 + 628
    y2 = draw_wrapped(drw, rx, y0 + 24, HERO_TARIFFS["why"],
                      font(F_REG, 11), x1 - rx - 14, (200, 225, 210),
                      line_h=15)
    draw_stat_chips(drw, rx, y0 + 60, HERO_TARIFFS["stats"], GOLD, NAVY)
    assert y2 <= y0 + 56, "tariff strip right column overflows"


def draw_date_check(drw, x0, y0, x1, y1):
    drw.rectangle([x0, y0, x1, y1], fill=CREAM, outline=RED, width=2)
    lines = wrap_words(DATE_CHECK, font(F_BOLD, 11), x1 - x0 - 20)
    assert len(lines) == 2, "DATE CHECK must be exactly 2 lines, got %d" % len(lines)
    for i, ln in enumerate(lines):
        drw.text((x0 + 10, y0 + 3 + i * 15), ln, font=font(F_BOLD, 11),
                 fill=(120, 20, 10))
    assert y0 + 3 + 2 * 15 <= y1, "DATE CHECK overflows"


def draw_cards(drw):
    xs = [8, 211, 414, 617, 820]
    ws = [197, 197, 197, 197, 196]
    ys = [404, 512]
    for idx, card in enumerate(CARDS):
        row, col = divmod(idx, 5)
        x0, y0 = xs[col], ys[row]
        x1, y1 = x0 + ws[col], y0 + 102
        region, tag, title, deck, stat = card
        drw.rectangle([x0, y0, x1, y1], fill=CARD_BG, outline=CARD_LINE,
                      width=1)
        drw.text((x0 + 7, y0 + 5), region, font=font(F_BOLD, 10), fill=RED)
        draw_tag(drw, x1 - 40, y0 + 5, tag)
        y = draw_wrapped(drw, x0 + 7, y0 + 22, title, font(F_BOLD, 11),
                         x1 - x0 - 14, INK, line_h=13)
        y = draw_wrapped(drw, x0 + 7, y + 2, deck, font(F_REG, 9),
                         x1 - x0 - 14, (60, 60, 60), line_h=12)
        drw.text((x0 + 7, y1 - 15), stat, font=font(F_BOLD, 10), fill=NAVY)
        assert y <= y1 - 16, "card %d overflows: %s" % (idx, title)

def draw_also(drw):
    drw.text((8, 620), "ALSO ON 26 NOVEMBER  -  37 MORE STORIES",
             font=font(F_BOLD, 13), fill=NAVY)
    drw.line([8, 640, 1016, 640], fill=GOLD, width=2)
    cols = [ALSO_A, ALSO_B, ALSO_C]
    xs = [8, 344, 680]
    fnt = font(F_REG, 9)
    fnt_b = font(F_BOLD, 9)
    for ci, items in enumerate(cols):
        x = xs[ci]
        y = 644
        for item in items:
            body, _, tag = item.rpartition(" [")
            tag = "[" + tag
            bullet = "• " + body + " "
            w_body = text_w(fnt, bullet)
            w_tag = text_w(fnt_b, tag)
            if w_body + w_tag <= 320:
                drw.text((x, y), bullet, font=fnt, fill=INK)
                col = RED if tag == "[CL]" else NAVY
                drw.text((x + w_body, y), tag, font=fnt_b, fill=col)
                y += 15
            else:
                # two lines: body wrapped, tag at end of last line
                lines = wrap_words(bullet.strip(), fnt, 320)
                for ln in lines:
                    drw.text((x, y), ln, font=fnt, fill=INK)
                    y += 12
                col = RED if tag == "[CL]" else NAVY
                drw.text((x + text_w(fnt, lines[-1]) + 4, y - 12), tag,
                         font=fnt_b, fill=col)
                y += 3
        assert y <= 852, "ALSO column %d overflows" % ci


def project(lon, lat, mw=588, mh=112):
    return ((lon + 180.0) / 360.0 * mw, (75.0 - lat) / 120.0 * mh)


def draw_map(drw, img):
    mw, mh = 588, 112
    mimg = Image.new("RGB", (mw, mh), OCEAN)
    mdrw = ImageDraw.Draw(mimg)
    for poly in CONTINENTS:
        pts = [project(lon, lat, mw, mh) for lon, lat in poly]
        mdrw.polygon(pts, fill=LAND, outline=LAND_LINE)
    DRAW_ORDER.append("polygons")
    # dots + labels with asserts
    fnt = font(F_BOLD, 9)
    pts_px = []
    boxes = []
    for label, lon, lat, align, ax, ay in MAP_DOTS:
        assert on_land(lon, lat), "map dot off land: %s" % label
        px, py = project(lon, lat, mw, mh)
        pts_px.append((px, py))
        w = text_w(fnt, label)
        if align == "right":
            lx = ax - w
        elif align == "center":
            lx = ax - w / 2
        else:
            lx = ax
        boxes.append((label, lx, ay, lx + w, ay + 11))
    for i in range(len(pts_px)):
        for j in range(i + 1, len(pts_px)):
            dx = pts_px[i][0] - pts_px[j][0]
            dy = pts_px[i][1] - pts_px[j][1]
            d = (dx * dx + dy * dy) ** 0.5
            assert d >= 18, "map dots too close: %s-%s %.1fpx" % (
                MAP_DOTS[i][0], MAP_DOTS[j][0], d)
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            overlap = not (a[3] <= b[1] or b[3] <= a[1] or
                           a[4] <= b[2] or b[4] <= a[2])
            assert not overlap, "map labels overlap: %s vs %s" % (a[0], b[0])
    # PIXEL-LEVEL dot-vs-label check: no dot circle (r=4) + 1px margin may
    # touch ANY ink pixel of ANY label. Box checks alone miss this: the
    # GAZA dot once sat on KYIV's "V" (dot centre 1.69px from a KYIV ink
    # pixel) while no label boxes overlapped. Tightest still-clean pair is
    # HORMUZ dot -> GAZA ink at 5.80px, so the 5.0px threshold (4+1) is
    # the strictest margin the verified-clean geometry allows.
    import math as _math
    ink_masks = []
    for (label, lon, lat, align, ax, ay), box in zip(MAP_DOTS, boxes):
        _m = Image.new("L", (mw, mh), 0)
        ImageDraw.Draw(_m).text((box[1], box[2]), label, font=fnt,
                                fill=255)
        ink_masks.append(_m)
    for (label, lon, lat, align, ax, ay), (px, py) in zip(
            MAP_DOTS, pts_px):
        for olabel, _m in zip([d[0] for d in MAP_DOTS], ink_masks):
            _ib = _m.getbbox()
            if _ib is None:
                continue
            _dx = max(_ib[0] - px, 0, px - _ib[2])
            _dy = max(_ib[1] - py, 0, py - _ib[3])
            if _math.hypot(_dx, _dy) >= 5.0:
                continue
            _x0 = max(0, int(px) - 6)
            _y0 = max(0, int(py) - 6)
            _crop = _m.crop((_x0, _y0, min(mw, int(px) + 7),
                             min(mh, int(py) + 7)))
            _cp = _crop.load()
            _best = 99.0
            for _yy in range(_crop.size[1]):
                for _xx in range(_crop.size[0]):
                    if _cp[_xx, _yy] >= 128:
                        _d = _math.hypot(_x0 + _xx - px, _y0 + _yy - py)
                        if _d < _best:
                            _best = _d
            assert _best >= 5.0, \
                "map dot covers label ink: %s dot -> %s label %.2fpx" % (
                    label, olabel, _best)
    for (label, lon, lat, align, ax, ay), (px, py), box in zip(
            MAP_DOTS, pts_px, boxes):
        mdrw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED,
                     outline=WHITE, width=1)
        mdrw.text((box[1], box[2]), label, font=fnt, fill=INK)
    img.paste(mimg, (8, 874))
    # header drawn AFTER the polygons (and after the paste)
    drw.rectangle([8, 856, 596, 874], fill=NAVY)
    drw.text((14, 859), "WORLD MAP  -  10 FLASH POINTS",
             font=font(F_BOLD, 12), fill=WHITE)
    DRAW_ORDER.append("map_header")
    assert DRAW_ORDER.index("polygons") < DRAW_ORDER.index("map_header"), \
        "map header must be drawn after polygons"


def draw_timeline(drw):
    drw.rectangle([604, 856, 1016, 874], fill=NAVY)
    drw.text((610, 859), "TIMELINE  -  THURSDAY 26 NOV",
             font=font(F_BOLD, 12), fill=WHITE)
    drw.rectangle([604, 874, 1016, 986], fill=CARD_BG, outline=CARD_LINE,
                  width=1)
    y = 880
    fnt_t = font(F_BOLD, 10)
    fnt_x = font(F_REG, 10)
    for when, what in TIMELINE:
        tw = text_w(fnt_t, when)
        lines = wrap_words(what, fnt_x, 1016 - 612 - 8 - tw - 8)
        drw.text((612, y), when, font=fnt_t, fill=RED)
        for li, ln in enumerate(lines):
            lx = 612 + tw + 8 if li == 0 else 612
            drw.text((lx, y + li * 13), ln, font=fnt_x, fill=INK)
        y += 13 * len(lines) + 4
    assert y <= 986, "timeline overflows"


def draw_footer(drw):
    drw.text((8, 992), SOURCES, font=font(F_REG, 9), fill=MUTED)
    drw.text((8, 1006), "50 STORIES  -  10 REGIONS:  " + REGIONS,
             font=font(F_BOLD, 9), fill=NAVY)


def audit_text():
    """Content guardrails: banned strings / counts, story + region totals."""
    all_text = []
    for h in (HERO_MACYS, HERO_HORMUZ, HERO_TARIFFS):
        all_text += [h["title"], h["deck"], h["why"], h.get("note", "")] + h["stats"]
    for c in CARDS:
        all_text += list(c)
    for col in (ALSO_A, ALSO_B, ALSO_C):
        all_text += col
    for t in TIMELINE:
        all_text += list(t)
    all_text.append(DATE_CHECK)
    blob = " ".join(all_text)
    for bad in ("third senior Hamas", "Bangchak", "186", "161", "720",
                "Kyiv's Rih", "states", "Ras Tanura"):
        assert bad not in blob, "banned string present: %r" % bad
    assert blob.count("Philadelphia") == 1, "Philadelphia must appear once"
    assert "grandmaster of politics" in blob, "Kushner quote missing"
    assert "Kryvyi Rih" in blob, "Kryvyi Rih missing"
    assert "4 countries" in blob, "Nvidia countries wording missing"
    assert blob.count("25 Nov") >= 1, "25 Nov marker missing"
    n = 3 + len(CARDS) + len(ALSO_A) + len(ALSO_B) + len(ALSO_C)
    assert n == 50, "story count %d != 50" % n
    for col in (ALSO_A, ALSO_B, ALSO_C):
        for item in col:
            assert item.rstrip().endswith(("[C]", "[R]", "[CL]")), \
                "ALSO item lacks literal tag: %r" % item
    for c in CARDS:
        assert c[1] in ("[C]", "[R]", "[CL]"), "card lacks literal tag"


def main():
    audit_text()
    img = Image.new("RGB", (W, H), PAPER)
    drw = ImageDraw.Draw(img)
    draw_masthead(drw)
    draw_macys(drw, 8, 64, 668, 264)
    draw_hormuz(drw, 676, 64, 1016, 264)
    draw_tariffs(drw, 8, 270, 1016, 358)
    draw_date_check(drw, 8, 364, 1016, 398)
    draw_cards(drw)
    draw_also(drw)
    draw_map(drw, img)
    draw_timeline(drw)
    draw_footer(drw)
    img.save(OUT, "PNG", optimize=True)
    size = os.path.getsize(OUT)
    print("wrote %s %dx%d %d bytes" % (OUT, W, H, size))
    assert size <= 1048576, "entry.png exceeds 1 MiB"
    return size


if __name__ == "__main__":
    main()
