#!/usr/bin/env python3
"""Renderer for 'THE PLANET ON FRIDAY' — news-image-20261127 front page.
Draws a 1024x1024 broadsheet front page with PIL and writes entry.png
next to this file. Deterministic: fixed geometry, no randomness, no
timestamps inside the image. All stories verified as reported on
Friday 27 November 2026 (Reuters unless noted)."""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = H = 1024
PAPER = (248, 244, 233)
INK = (25, 25, 25)
GREY = (92, 88, 80)
RED = (165, 35, 26)
RULE = (40, 40, 40)
PANEL_BG = (252, 250, 244)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, font):
    return draw.textlength(s, font=font)


def wrap(draw, s, font, max_w):
    words, lines, cur = s.split(), [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if text_w(draw, trial, font) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def fit_line(draw, s, font, max_w):
    if text_w(draw, s, font) <= max_w:
        return s
    while s and text_w(draw, s + "…", font) > max_w:
        s = s[:-1]
    return s.rstrip() + "…"


def draw_lines(draw, x, y, lines, font, fill, lh, max_lines=None):
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        draw.text((x, y), ln, font=font, fill=fill)
        y += lh
    return y


# ---------------------------------------------------------------- stories
# (region_key, headline, one-line summary) — all reported Fri 27 Nov 2026.
REGIONS = [
    ("AMERICAS", (32, 80, 122)),
    ("EUROPE", (91, 58, 142)),
    ("MIDDLE EAST", (176, 106, 18)),
    ("AFRICA", (30, 122, 70)),
    ("SOUTH ASIA", (165, 35, 26)),
    ("EAST & SE ASIA", (15, 118, 110)),
    ("OCEANIA", (122, 74, 30)),
]
RCOL = dict(REGIONS)

GRID = [
    # AMERICAS
    ("AMERICAS", "Thanksgiving Storm Darkens the East Coast",
     "Nearly 1M lose power; Macy's parade postponed, a first in 100 years"),
    ("AMERICAS", "Wall Street Futures Surge After Holiday",
     "Nasdaq 100 futures jump 2.47% as AI jitters ease"),
    ("AMERICAS", "Cautious Shoppers Gear Up for Black Friday",
     "Holiday sales seen topping $1 trillion, most of it inflation"),
    ("AMERICAS", "Bills Edge Chiefs 13-10 at the Gun",
     "Tyler Bass hits a 57-yard field goal as time expires, in the rain"),
    ("AMERICAS", "Eni Nears $51bn Argentina LNG Go-Ahead",
     "Final decision on the Vaca Muerta gas project expected Monday"),
    ("AMERICAS", "Bradesco Chief to Be Brazil Finance Minister",
     "Luiz Carlos Trabuco agrees to join Lula's cabinet — Reuters"),
    # EUROPE
    ("EUROPE", "Zelenskiy: 'Friend' Talk Akin to Praising Hitler",
     "Kyiv's leader rebukes Trump over his warm words for Putin"),
    ("EUROPE", "Russian Sabotage in Europe Up 16% — IISS",
     "Think tank warns the attacks grow more skilled and complex"),
    ("EUROPE", "European Stocks Extend Their Recovery",
     "STOXX 600 climbs 0.9% as technology and miners lead the way"),
    ("EUROPE", "Euro Zone Inflation Fears Sharply Rise",
     "Consumers now expect 3.5% inflation in the year ahead — ECB"),
    ("EUROPE", "French Economy Shrinks More Than Expected",
     "GDP contracts 0.2% in the third quarter, final data show"),
    # MIDDLE EAST
    ("MIDDLE EAST", "Iran Warns Seoul Over Gulf Naval Plans",
     "Tehran says foreign warships raise, not lower, tensions"),
    ("MIDDLE EAST", "Erdogan Seals Mecca Defence Pact Ratification",
     "Turkey completes approval of deal with Saudi Arabia, Pakistan"),
    ("MIDDLE EAST", "Iraq: Oil Sold Outside SOMO Is Smuggling",
     "Baghdad says $100bn was lost to illicit Kurdistan exports"),
    # AFRICA
    ("AFRICA", "Famine Risk in 13 Areas of Sudan — UN",
     "North Darfur and South Kordofan face catastrophe into January"),
    ("AFRICA", "Rand Strengthens on Precious-Metals Rally",
     "South Africa's currency firms about 1% as gold rebounds"),
    ("AFRICA", "Kenya Airways Seeks $1.5bn Investor Raise",
     "Debt-laden carrier also warns 2026 profit will fall 25%"),
    # SOUTH ASIA
    ("SOUTH ASIA", "India Voter-Data Flaw Fixed After Reuters Alert",
     "Election website bug exposed personal details of some voters"),
    ("SOUTH ASIA", "164 Rescued From Delhi Cyber-Fraud Racket",
     "Indonesians and Malaysians were held and forced to scam"),
    ("SOUTH ASIA", "India-US Trade Deal Nears Completion",
     "Minister Goyal: the pathway to avert higher tariffs takes shape"),
    ("SOUTH ASIA", "Rupee Rally: RBI Breaks One-Way Bets",
     "Central bank lets the currency rise as foreign inflows return"),
    ("SOUTH ASIA", "India Pushes 41 GW of Stalled Green Power",
     "States urged to sign contracts for buyer-less clean energy"),
    ("SOUTH ASIA", "Generic HIV-Prevention Drug Nears India OK",
     "Hetero close to approval for a copy of Gilead's lenacapavir"),
    # EAST & SE ASIA
    ("EAST & SE ASIA", "CPTPP Opens Door to UAE, Indonesia, Philippines",
     "Pacific trade bloc agrees to start accession talks in Hanoi"),
    ("EAST & SE ASIA", "China Tests New Taiwan Landing Tactics",
     "Civilian ships form a floating bridge in Fujian coastal drills"),
    ("EAST & SE ASIA", "Taiwan Campaigns on Final Day",
     "Local polls come Saturday; 26 Chinese aircraft tracked Friday"),
    ("EAST & SE ASIA", "Seoul Repatriates Six North Koreans",
     "Their fishing boat drifted south; a seventh chose to stay"),
    ("EAST & SE ASIA", "Ex-Guangxi Chief Gets Death Sentence, Reprieved",
     "Lan Tianli convicted of bribery, state agency Xinhua reports"),
    ("EAST & SE ASIA", "Three Held Over Jakarta Share Manipulation",
     "Police probe alleged rigging of Dian Swastatika Sentosa stock"),
    # OCEANIA
    ("OCEANIA", "Australia Sanctions Two Over Antisemitic Attacks",
     "Canberra blames Iran's Revolutionary Guards for the plots"),
    ("OCEANIA", "Mushroom Murderer Files High Court Appeal",
     "Erin Patterson bids to overturn her triple-murder verdict"),
    ("OCEANIA", "Poll: Conservatives Set to Win Victoria",
     "Coalition leads Labor 57.5-42.5 before Saturday's state vote"),
    ("OCEANIA", "Storms and Flood Watch Sweep the East",
     "Severe weather warnings across Victoria, NSW and Tasmania"),
]

HEROES = [
    {
        "kicker": "HUNGER EMERGENCY · UN WARNING",
        "headline": "Famine Stalks 16 Hunger Hotspots, UN Warns",
        "summary": ("FAO and WFP say hunger will worsen sharply over the "
                    "next six months. Sudan, South Sudan, Somalia, northern "
                    "Nigeria and Yemen face the gravest threat."),
        "visual": "bowl",
    },
    {
        "kicker": "ENERGY · STRAIT OF HORMUZ",
        "headline": "Brent Near Month's High as Tanker Attacks Bite",
        "summary": ("Brent crude held at $96.19 a barrel after attacks on "
                    "tankers in Hormuz and on Saudi energy sites stoked "
                    "fears over Gulf oil exports."),
        "visual": "tanker",
    },
    {
        "kicker": "DIPLOMACY · UKRAINE WAR",
        "headline": "Trump Opens G20 Door to Putin, Urges Pullback",
        "summary": ("The US president says Putin can attend December's "
                    "Florida summit, and urges Moscow to end its aggression "
                    "across Europe for a quick deal."),
        "visual": "g20",
    },
]


# ---------------------------------------------------------------- visuals
def draw_bowl(d, x, y, w, h):
    """Sun disc, wheat stalks and a bowl — famine hero visual (fits h=92)."""
    cx = x + w // 2
    d.ellipse([cx - 21, y, cx + 21, y + 42], fill=(226, 164, 60))
    # wheat stalks rising behind the bowl rim
    for dx in (-30, -10, 10, 30):
        sx = cx + dx
        top = y + 34 - abs(dx) // 3
        d.line([sx, y + 56, sx + dx // 4, top], fill=(150, 110, 30), width=3)
        for k in range(3):
            gy = top + 2 + k * 9
            gx = sx + dx // 4
            d.ellipse([gx - 8, gy, gx - 1, gy + 6], fill=(196, 140, 40))
            d.ellipse([gx + 1, gy, gx + 8, gy + 6], fill=(196, 140, 40))
    # bowl: narrower, deeper half-bowl with rim and foot
    d.pieslice([cx - 54, y + 50, cx + 54, y + 50 + 40], 0, 180,
               fill=(90, 90, 96))
    d.rectangle([cx - 54, y + 50, cx + 54, y + 55], fill=(64, 64, 70))
    d.rectangle([cx - 20, y + 86, cx + 20, y + 90], fill=(64, 64, 70))


def draw_tanker(d, x, y, w, h):
    """Tanker silhouette on waves with a price tag — oil hero visual."""
    hull_y = y + 50
    d.polygon([(x + 8, hull_y), (x + w - 8, hull_y), (x + w - 30, hull_y + 22),
               (x + 30, hull_y + 22)], fill=(38, 44, 54))
    d.rectangle([x + 30, hull_y - 12, x + w - 60, hull_y], fill=(70, 78, 92))
    d.rectangle([x + w - 58, hull_y - 26, x + w - 40, hull_y], fill=(52, 58, 70))
    for i in range(4):
        d.rectangle([x + 44 + i * 34, hull_y - 9, x + 66 + i * 34, hull_y - 3],
                    fill=(150, 60, 40))
    for k in range(2):
        wy = y + 80 + k * 8
        pts = [(x + 6 + t * 8, wy + (3 if (t + k) % 2 else -3))
               for t in range((w - 12) // 8 + 1)]
        d.line(pts, fill=(32, 80, 122), width=2)
    tag = F(SANS_B, 25)
    d.text((x + w - 118, y + 2), "$96.19", font=tag, fill=RED)


def draw_g20(d, x, y, w, h):
    """Two flags over a G20 roundel — diplomacy hero visual (fits h=92)."""
    cx = x + w // 2
    d.ellipse([cx - 33, y + 26, cx + 33, y + 92], outline=INK, width=3)
    f = F(SERIF_B, 23)
    tw = text_w(d, "G20", f)
    d.text((cx - tw / 2, y + 47), "G20", font=f, fill=INK)
    # left flag: stars-and-stripes suggestion
    d.line([x + 34, y + 8, x + 34, y + 76], fill=INK, width=3)
    d.rectangle([x + 34, y + 8, x + 92, y + 42], fill=(178, 34, 52))
    d.rectangle([x + 34, y + 8, x + 58, y + 25], fill=(32, 80, 122))
    for r in range(3):
        d.rectangle([x + 34, y + 31 + r * 5, x + 92, y + 34 + r * 5],
                    fill=PAPER)
    # right flag: blue-yellow (Ukraine)
    d.line([x + w - 34, y + 8, x + w - 34, y + 76], fill=INK, width=3)
    d.rectangle([x + w - 92, y + 8, x + w - 34, y + 25], fill=(38, 96, 170))
    d.rectangle([x + w - 92, y + 25, x + w - 34, y + 42], fill=(240, 200, 40))


VISUALS = {"bowl": draw_bowl, "tanker": draw_tanker, "g20": draw_g20}


# ---------------------------------------------------------------- layout
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 28  # page margin

    # top strip
    f_small = F(SANS, 10)
    d.text((M, 13), "EST. 2026 · THE DAILY WORLD EDITION", font=f_small,
           fill=GREY)
    right = "No. 27 · PRICE: ONE IMAGE"
    d.text((W - M - text_w(d, right, f_small), 13), right, font=f_small,
           fill=GREY)
    d.line([M, 30, W - M, 30], fill=RULE, width=1)

    # masthead
    title = "THE PLANET ON FRIDAY"
    f_title = F(SERIF_B, 54)
    tw = text_w(d, title, f_title)
    d.text(((W - tw) / 2, 36), title, font=f_title, fill=INK)
    d.line([M, 100, W - M, 100], fill=RULE, width=4)
    d.line([M, 107, W - M, 107], fill=RULE, width=1)

    # dateline bar
    f_date = F(SERIF_B, 17)
    date_s = "Friday 27 November 2026"
    tw = text_w(d, date_s, f_date)
    d.text(((W - tw) / 2, 114), date_s, font=f_date, fill=RED)
    f_sub = F(SANS, 10.5)
    left = "36 STORIES · 7 REGIONS · ONE PAGE"
    d.text((M, 118), left, font=f_sub, fill=GREY)
    right = "ALL REPORTED FRIDAY 27 NOV 2026"
    d.text((W - M - text_w(d, right, f_sub), 118), right, font=f_sub,
           fill=GREY)
    d.line([M, 136, W - M, 136], fill=RULE, width=1)

    # hero row
    hy, hh = 144, 240
    gap = 12
    hw = (W - 2 * M - 2 * gap) // 3
    f_kick = F(SANS_B, 10.5)
    f_hero_h = F(SERIF_B, 18)
    f_hero_s = F(SANS, 11)
    for i, hero in enumerate(HEROES):
        x = M + i * (hw + gap)
        d.rectangle([x, hy, x + hw, hy + hh], fill=PANEL_BG,
                    outline=(200, 194, 178), width=1)
        VISUALS[hero["visual"]](d, x + 14, hy + 8, hw - 28, 92)
        yy = hy + 108
        d.text((x + 12, yy), hero["kicker"], font=f_kick, fill=RED)
        yy += 16
        yy = draw_lines(d, x + 12, yy, wrap(d, hero["headline"], f_hero_h,
                                            hw - 24), f_hero_h, INK, 21.5, 3)
        yy += 3
        yy = draw_lines(d, x + 12, yy, wrap(d, hero["summary"], f_hero_s,
                                            hw - 24), f_hero_s, (60, 58, 52),
                        13.5, 4)
        d.text((x + 12, hy + hh - 17), "REUTERS · FRI 27 NOV 2026",
               font=F(SANS, 8.5), fill=GREY)
    d.line([M, hy + hh + 8, W - M, hy + hh + 8], fill=RULE, width=1)

    # region legend strip
    ly = hy + hh + 15
    lx = M
    f_leg = F(SANS_B, 10)
    d.text((lx, ly), "INSIDE:", font=f_leg, fill=INK)
    lx += text_w(d, "INSIDE: ", f_leg)
    for name, col in REGIONS:
        d.ellipse([lx, ly + 2, lx + 9, ly + 11], fill=col)
        lx += 13
        d.text((lx, ly), name, font=f_leg, fill=(70, 66, 60))
        lx += text_w(d, name, f_leg) + 14

    # story grid — three columns of 11, regions grouped in reading order
    cols = [GRID[0:11], GRID[11:22], GRID[22:33]]
    gy = ly + 24
    col_w = hw
    row_h = 51
    f_chip = F(SANS_B, 8.5)
    f_gh = F(SANS_B, 11.5)
    f_gs = F(SANS, 9.5)
    for ci, col_items in enumerate(cols):
        x = M + ci * (col_w + gap)
        y = gy
        for ri, (region, head, summ) in enumerate(col_items):
            d.rectangle([x, y + 4, x + 3, y + row_h - 9], fill=RCOL[region])
            tx = x + 10
            d.text((tx, y), region, font=f_chip, fill=RCOL[region])
            hl = wrap(d, head, f_gh, col_w - 12)
            yy = draw_lines(d, tx, y + 11, hl, f_gh, INK, 13, 2)
            d.text((tx, yy + 2), fit_line(d, summ, f_gs, col_w - 12),
                   font=f_gs, fill=(70, 66, 60))
            y += row_h
            if ri < len(col_items) - 1:
                d.line([x, y - 2, x + col_w, y - 2],
                       fill=(216, 210, 196), width=1)

    # footer
    d.line([M, 990, W - M, 990], fill=RULE, width=2)
    foot = ("Sources: Reuters · AP · Australian Bureau of Meteorology — "
            "every story reported on Friday 27 November 2026")
    f_foot = F(SANS, 10)
    tw = text_w(d, foot, f_foot)
    d.text(((W - tw) / 2, 998), foot, font=f_foot, fill=GREY)

    img.save(OUT, format="PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
