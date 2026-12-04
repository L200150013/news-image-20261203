#!/usr/bin/env python3
"""Render the v2 front page for news-image-20261203 with Pillow.

Draws a 1024x1024 newspaper front page: header, three hero cards, a
fifteen-story medium grid, and a 71-story also list in three columns.
Everything is flat vector-style shapes and DejaVu text, so the PNG stays
small and every line stays sharp. Run: python3 render.py (writes entry.png
beside this file).
"""

import math
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 20

BG = (12, 20, 36)
PANEL = (22, 35, 60)
PANEL2 = (27, 44, 74)
GOLD = (242, 183, 5)
WHITE = (255, 255, 255)
GREY = (185, 196, 214)
DECK = (199, 210, 228)
RULE = (242, 183, 5)

FONT_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
FONT_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# Field colours, one per beat.
FIELD_COLOR = {
    "war": (231, 76, 60), "diplomacy": (91, 141, 239), "politics": (155, 89, 182),
    "law": (243, 156, 18), "economy": (39, 174, 96), "markets": (241, 196, 15),
    "business": (26, 188, 156), "tech": (52, 152, 219), "space": (142, 68, 173),
    "science": (46, 204, 113), "sports": (230, 126, 34), "culture": (253, 121, 168),
    "migration": (0, 184, 169), "energy": (253, 203, 110), "cyber": (108, 92, 231),
    "disaster": (214, 48, 49), "environment": (0, 184, 148), "health": (232, 67, 147),
    "human rights": (9, 132, 227), "transport": (99, 110, 114),
}

# Region colours for the dots in the also list.
REGION_COLOR = {
    "North America": (74, 144, 217), "Latin America": (230, 126, 34),
    "Europe": (155, 89, 182), "Middle East": (231, 76, 60),
    "Africa": (241, 196, 15), "South Asia": (232, 67, 147),
    "East Asia": (0, 184, 148), "Southeast Asia": (0, 206, 201),
    "Oceania": (108, 92, 231), "Central Asia": (162, 155, 254),
    "Caribbean": (253, 121, 168), "Global": (255, 255, 255),
}

# (kicker, headline, deck, band colour)
HEROES = [
    ("UKRAINE  |  WAR",
     "Russian strikes kill 25 across Ukraine; German embassy in Kyiv damaged",
     "Moscow's barrage hits Kyiv and other cities; Berlin says its embassy took damage.",
     (179, 39, 30)),
    ("SAUDI ARABIA  |  RIYADH",
     "Loud boom heard in Riyadh; smoke seen over the city centre",
     "A Reuters reporter hears the blast and sees smoke near a building in the Olaya area.",
     (217, 123, 6)),
    ("UNITED STATES  |  LAW",
     "Senate passes Epstein files bill II unanimously; Trump must decide",
     "The bill lets states and victims sue for more Justice Department records.",
     (14, 124, 123)),
]

# (kicker, headline, field) — fifteen medium stories.
MEDIUM = [
    ("MIDDLE EAST  |  WAR", "NYT: Iran hit 15 US-escorted ships in Hormuz; US lost 69 drones since Feb", "war"),
    ("NORTH AMERICA  |  ECONOMY", "Trump: US should cut rates; he spoke with Fed Chair Warsh", "economy"),
    ("SOUTHEAST ASIA  |  POLITICS", "Papua unrest: 17 killed in Jayapura and Paniai", "politics"),
    ("AFRICA  |  HEALTH", "DRC begins first Ebola vaccine trial as deaths pass 6,000", "health"),
    ("CARIBBEAN  |  WAR", "Salvadoran troops help retake key sites in Haiti's Carrefour", "war"),
    ("EAST ASIA  |  DIPLOMACY", "Kim Jong Un in Beijing: Xi pledges closer ties on first state visit since 1982", "diplomacy"),
    ("NORTH AMERICA  |  MARKETS", "Bitcoin stuck below $60,000 after record $6.2bn November ETF exodus", "markets"),
    ("NORTH AMERICA  |  TECH", "Nvidia chief back on Capitol Hill as top lawyer is grilled over chips in China", "tech"),
    ("MIDDLE EAST  |  POLITICS", "Israel demolishes six settler outposts in rare West Bank crackdown", "politics"),
    ("AFRICA  |  MIGRATION", "At least 224 migrants dead off Mauritania; Senegal asks TikTok to pull boat videos", "migration"),
    ("EUROPE  |  DIPLOMACY", "Rubio warns Ukraine war could spill over with 'unimaginable' dangers", "diplomacy"),
    ("OCEANIA  |  POLITICS", "Bougainville: PNG rejects independence bid; president vows to press on", "politics"),
    ("EUROPE  |  SPORT", "Chess: Gukesh halts slide with Game 7 draw; Sindarov leads 4.5-2.5", "sports"),
    ("NORTH AMERICA  |  BUSINESS", "Tributes pour in for Warren Buffett, 96, who died on Tuesday", "business"),
    ("NORTH AMERICA  |  SCIENCE", "Colossal unveils two more dire wolf pups, Baer and Ghost; pack grows to five", "science"),
]

# (one-line story, region) — the also list, in ledger order.
ALSO = [
    ("Trump clears Syria to receive US military aid", "Middle East"),
    ("UAE quits Sudan peace group as war diplomacy falters", "Africa"),
    ("Nobel Peace Prize body chief denied a new term", "Europe"),
    ("Hezbollah supporters protest in Beirut, 2nd night", "Middle East"),
    ("Mexico opposition lawmakers camp in electoral body", "Latin America"),
    ("Germany plans a 6.7bn euro space defence package", "Europe"),
    ("Russia: Ukraine used Albanian coast in Libya attacks", "Europe"),
    ("US judge approves Epstein estate's $35m settlement", "North America"),
    ("US court lets Fort Hood shooter's execution proceed", "North America"),
    ("Lula likely to keep Vieira as foreign minister", "Latin America"),
    ("Gambia's Barrow vows term limits if re-elected", "Africa"),
    ("Floods sweep Tijuana as Pacific storms hit Mexico", "Latin America"),
    ("Paraguay ex-first lady charged over bank collapse", "Latin America"),
    ("Ukraine pleads for air defences; 60 Patriots await OK", "Europe"),
    ("US threatens to cut UN food agency funding", "North America"),
    ("Slovakia evacuates Roma settlement after deadly fire", "Europe"),
    ("Eisenkot's path to oust Netanyahu narrows", "Middle East"),
    ("Latvia tightens Russia border, will not shut it", "Europe"),
    ("US Treasury moves to block UBL's UAE branches", "North America"),
    ("Russian drone kills orchestra member; opera halts", "Europe"),
    ("Chile fines French runners $50,000 over geoglyph", "Latin America"),
    ("Pentagon confirms China tested a space weapon", "East Asia"),
    ("India's Lok Sabha passes delimitation, quota bills", "South Asia"),
    ("India-New Zealand Test ends in a draw; series 0-0", "South Asia"),
    ("Tata Sons approves 11,500cr Air India infusion", "South Asia"),
    ("Sensex falls 852 points to 83,630", "South Asia"),
    ("Brent crude tops $96 on Hormuz shipping fears", "Global"),
    ("Oxford names 'slopaganda' its Word of the Year", "Global"),
    ("US Supreme Court split over assault-rifle bans", "North America"),
    ("S. Africa probes funeral fraud after 122 bodies found", "Africa"),
    ("US weighs a new Arctic strategy", "North America"),
    ("Kenya's Ruto launches commercial oil extraction", "Africa"),
    ("India's 700 MW Rawatbhata reactor goes critical", "South Asia"),
    ("India GDP grows 7.9% in the second quarter", "South Asia"),
    ("NASA grows fruit and veg in space-like chambers", "Global"),
    ("Four Indian women boxers reach World Cup finals", "South Asia"),
    ("South Africa beat Bangladesh by six wickets", "Africa"),
    ("EVA Air resumes Taipei-New Delhi direct flights", "East Asia"),
    ("Lebanon hardens stance on Hezbollah", "Middle East"),
    ("Jagannath Nayak named new DRDO chief", "South Asia"),
    ("Tata Steel scraps 28,000cr APL Apollo deal", "South Asia"),
    ("Two more AAP MLAs quit and join the BJP", "South Asia"),
    ("Estonia closes its border with Russia indefinitely", "Europe"),
    ("LA warned of life-threatening flash floods", "North America"),
    ("Canada hit by suspected AI-enabled cyberattacks", "North America"),
    ("UK summons Chinese envoy over stun-baton threat", "Europe"),
    ("Yen breaks 160 per dollar", "East Asia"),
    ("Dutch PM calls US ASML tightening 'extremely unwise'", "Europe"),
    ("Trump urges Congress to pass $1.5trn defence budget", "North America"),
    ("Michael Caine dies at 93", "Europe"),
    ("Magnitude 5.5 quake off West Sumatra; no tsunami", "Southeast Asia"),
    ("UNESCO lists Thailand's Chud Thai dress as heritage", "Southeast Asia"),
    ("Duterte's ICC trial opens", "Southeast Asia"),
    ("Pacific albacore catch limit set at 56,096 tonnes", "Oceania"),
    ("Record El Nino pushes global temperatures higher", "Global"),
    ("Central Asia smog chokes Tashkent and Bishkek", "Central Asia"),
    ("Central Asia trade hits $10.9bn in nine months", "Central Asia"),
    ("Council of Europe urges France to show restraint", "Europe"),
    ("Kazakhstan proposes freight strategy with China", "Central Asia"),
    ("Gaza floods: boy drowns, thousands displaced", "Middle East"),
    ("Iran tanker explodes after hitting a sea mine", "Middle East"),
    ("Huang: AI chips likely smuggled into China", "North America"),
    ("Bolivian ex-army chief guilty of 2024 uprising", "Latin America"),
    ("Nepal confirms thousands more flood deaths", "South Asia"),
    ("Botswana probes deaths of 40+ elephants", "Africa"),
    ("Turkiye in talks with US to lift CAATSA, fix F-35", "Europe"),
    ("Bangladesh's Hasina postpones planned return", "South Asia"),
    ("Germany summons Russian ambassador", "Europe"),
    ("Russia strikes two cargo vessels off Odesa", "Europe"),
    ("Doncic's 45-pt triple-double lifts Lakers 129-123", "North America"),
    ("Premier League: Newcastle 2-1 Man Utd; Liverpool 2-1", "Europe"),
]


def wrap(draw, text, fnt, width, max_lines=None):
    """Greedy word wrap; returns a list of lines within width."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    if max_lines is not None and len(lines) > max_lines:
        lines = lines[:max_lines]
        # Cut the last line at a word boundary, then mark it.
        last = lines[-1].split()
        while len(last) > 1 and draw.textlength(" ".join(last) + " ...", font=fnt) > width:
            last.pop()
        lines[-1] = " ".join(last) + " ..."
    return lines


def fit_one_line(draw, text, fnt, width):
    """Shorten text with an ellipsis until it fits one line, cutting at a
    word boundary so the tail never ends mid-word."""
    if draw.textlength(text, font=fnt) <= width:
        return text
    words = text.split()
    while len(words) > 1 and draw.textlength(" ".join(words) + "...", font=fnt) > width:
        words.pop()
    return " ".join(words) + "..."


def starburst(d, cx, cy, r, colour):
    """Twelve spokes around a centre dot: an explosion pictogram."""
    d.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=colour)
    for i in range(12):
        a = math.radians(i * 30)
        x1, y1 = cx + 13 * math.cos(a), cy + 13 * math.sin(a)
        x2, y2 = cx + r * math.cos(a), cy + r * math.sin(a)
        d.line([x1, y1, x2, y2], fill=colour, width=4)


def skyline(d, x0, y0, x1, y1, colour):
    """City towers with two smoke puffs above them."""
    d.ellipse([x0 + 118, y0 + 4, x0 + 138, y0 + 24], outline=colour, width=3)
    d.ellipse([x0 + 142, y0 + 12, x0 + 158, y0 + 28], outline=colour, width=3)
    base = y1 - 4
    for bx, bw, bh in [(0, 34, 26), (40, 26, 40), (72, 34, 30), (112, 26, 46),
                       (144, 34, 34), (184, 26, 42), (216, 34, 28)]:
        d.rectangle([x0 + bx, base - bh, x0 + bx + bw, base], fill=colour)


def document(d, x0, y0, colour):
    """A sheet of paper with three lines and a red seal."""
    d.rounded_rectangle([x0 + 118, y0 + 6, x0 + 178, y0 + 54], radius=4, fill=colour)
    for i, yy in enumerate([18, 28, 38]):
        d.line([x0 + 128, y0 + yy, x0 + 168, y0 + yy], fill=BG, width=3)
    d.ellipse([x0 + 158, y0 + 38, x0 + 174, y0 + 54], fill=(214, 48, 49))


def draw():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    f_kicker = font(FONT_SANS_B, 15)
    f_title = font(FONT_SERIF_B, 44)
    f_sub = font(FONT_SANS, 13)
    f_section = font(FONT_SANS_B, 14)
    f_hero_kick = font(FONT_SANS_B, 11)
    f_hero_head = font(FONT_SANS_B, 17)
    f_hero_deck = font(FONT_SANS, 12)
    f_med_kick = font(FONT_SANS_B, 9)
    f_med_head = font(FONT_SANS_B, 12)
    f_also = font(FONT_SANS, 11)
    f_foot = font(FONT_SANS, 10)

    # ---- header ----
    d.text((W // 2, 16), "THE WORLD IN ONE DAY", font=f_kicker,
           fill=GOLD, anchor="ma")
    d.text((W // 2, 38), "THURSDAY 3 DECEMBER 2026", font=f_title,
           fill=WHITE, anchor="ma")
    d.text((W // 2, 90),
           "89 stories  ·  11 regions  ·  20 fields — war, votes, markets, sport, science and more",
           font=f_sub, fill=GREY, anchor="ma")
    d.line([MARGIN, 112, W - MARGIN, 112], fill=RULE, width=2)

    # ---- hero cards ----
    hy, hh, hw, hgap = 122, 208, 320, 12
    for i, (kick, head, deck, band) in enumerate(HEROES):
        x0 = MARGIN + i * (hw + hgap)
        d.rounded_rectangle([x0, hy, x0 + hw, hy + hh], radius=8, fill=PANEL)
        d.rounded_rectangle([x0, hy, x0 + hw, hy + 62], radius=8, fill=band)
        d.rectangle([x0, hy + 40, x0 + hw, hy + 62], fill=band)
        if i == 0:
            starburst(d, x0 + 44, hy + 31, 26, WHITE)
        elif i == 1:
            skyline(d, x0 + 36, hy + 6, x0 + hw - 36, hy + 58, WHITE)
        else:
            document(d, x0 + 40, hy + 4, WHITE)
        d.text((x0 + 14, hy + 72), kick, font=f_hero_kick, fill=band)
        lines = wrap(d, head, f_hero_head, hw - 28, max_lines=3)
        yy = hy + 92
        for ln in lines:
            d.text((x0 + 14, yy), ln, font=f_hero_head, fill=WHITE)
            yy += 21
        dlines = wrap(d, deck, f_hero_deck, hw - 28, max_lines=2)
        yy = hy + hh - 14 - len(dlines) * 15
        for ln in dlines:
            d.text((x0 + 14, yy), ln, font=f_hero_deck, fill=DECK)
            yy += 15

    # ---- medium grid: fifteen stories, five across ----
    my = 342
    d.text((MARGIN, my), "THE DAY IN FIFTEEN", font=f_section, fill=GOLD)
    d.line([MARGIN, my + 20, W - MARGIN, my + 20], fill=(58, 74, 110), width=1)
    gy, gh, gw, gxgap, gygap = 368, 84, 187, 12, 10
    for idx, (kick, head, field) in enumerate(MEDIUM):
        r, c = divmod(idx, 5)
        x0 = MARGIN + c * (gw + gxgap)
        y0 = gy + r * (gh + gygap)
        d.rounded_rectangle([x0, y0, x0 + gw, y0 + gh], radius=6, fill=PANEL2)
        d.rectangle([x0 + 6, y0, x0 + gw - 6, y0 + 4], fill=FIELD_COLOR[field])
        kk = fit_one_line(d, kick, f_med_kick, gw - 16)
        d.text((x0 + 8, y0 + 10), kk, font=f_med_kick,
               fill=FIELD_COLOR[field])
        lines = wrap(d, head, f_med_head, gw - 16, max_lines=4)
        yy = y0 + 26
        for ln in lines:
            d.text((x0 + 8, yy), ln, font=f_med_head, fill=WHITE)
            yy += 15

    # ---- also list: 71 more stories, three columns ----
    ay = 648
    d.text((MARGIN, ay), "ALSO TODAY  —  71 MORE STORIES", font=f_section,
           fill=GOLD)
    d.line([MARGIN, ay + 20, W - MARGIN, ay + 20], fill=(58, 74, 110), width=1)
    cols = [ALSO[i * 24:(i + 1) * 24] for i in range(3)]
    col_w, col_gap, row_h = 318, 14, 13
    for ci, col in enumerate(cols):
        x0 = MARGIN + ci * (col_w + col_gap)
        for ri, (text, region) in enumerate(col):
            yy = 674 + ri * row_h
            d.ellipse([x0, yy + 4, x0 + 6, yy + 10],
                      fill=REGION_COLOR[region])
            shown = fit_one_line(d, text, f_also, col_w - 14)
            d.text((x0 + 12, yy), shown, font=f_also, fill=(214, 222, 235))

    # ---- footer ----
    d.text((W // 2, 996),
           "Every story verified from a named source  ·  Reuters, AP, BBC, AFP, NYT, Anadolu, Times of Central Asia, PINA, Chess.com  ·  Reported 1–3 Dec 2026",
           font=f_foot, fill=GREY, anchor="ma")
    return img


if __name__ == "__main__":
    out = draw()
    out.save("entry.png", optimize=True)
    print("wrote entry.png", out.size)
