from __future__ import annotations

from pathlib import Path
from typing import Iterable

from PIL import Image, ImageDraw, ImageFont


WIDTH = 1024
HEIGHT = 1024
BG = (248, 246, 240)
INK = (27, 31, 34)
MUTED = (91, 97, 99)
RULE = (187, 187, 178)
RED = (172, 50, 43)
BLUE = (52, 91, 113)
GOLD = (195, 143, 49)
PALETTE = [
    (47, 93, 112), (178, 70, 51), (97, 118, 67), (151, 96, 64),
    (96, 75, 116), (197, 135, 43), (65, 107, 91), (142, 73, 86),
    (80, 105, 135), (166, 106, 50), (86, 110, 72), (118, 84, 105),
    (61, 102, 117), (132, 101, 60),
]

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / "entry.png"
FONT_DIR = Path("/usr/share/fonts/truetype/dejavu")


def font(name: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(str(FONT_DIR / name), size)


SERIF = "DejaVuSerif.ttf"
SERIF_BOLD = "DejaVuSerif-Bold.ttf"
SANS = "DejaVuSans.ttf"
SANS_BOLD = "DejaVuSans-Bold.ttf"


def text_width(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont) -> float:
    return draw.textlength(text, font=fnt)


def wrap_words(draw: ImageDraw.ImageDraw, text: str, fnt: ImageFont.FreeTypeFont, width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        candidate = word if not current else current + " " + word
        if text_width(draw, candidate, fnt) <= width:
            current = candidate
            continue
        if current:
            lines.append(current)
        current = word
        if text_width(draw, current, fnt) > width:
            pieces: list[str] = []
            piece = ""
            for char in current:
                if text_width(draw, piece + char, fnt) <= width or not piece:
                    piece += char
                else:
                    pieces.append(piece)
                    piece = char
            current = piece
            lines.extend(pieces)
    if current:
        lines.append(current)
    return lines or [""]


def fit_lines(
    draw: ImageDraw.ImageDraw,
    text: str,
    width: int,
    max_lines: int,
    family: str,
    start: int,
    minimum: int,
) -> tuple[ImageFont.FreeTypeFont, list[str]]:
    size = start
    while size >= minimum:
        fnt = font(family, size)
        lines = wrap_words(draw, text, fnt, width)
        if len(lines) <= max_lines:
            return fnt, lines
        size -= 1
    fnt = font(family, minimum)
    return fnt, wrap_words(draw, text, fnt, width)[:max_lines]


def draw_lines(
    draw: ImageDraw.ImageDraw,
    lines: Iterable[str],
    x: int,
    y: int,
    fnt: ImageFont.FreeTypeFont,
    fill: tuple[int, int, int],
    spacing: int,
) -> int:
    cursor = y
    for line in lines:
        draw.text((x, cursor), line, font=fnt, fill=fill)
        cursor += fnt.size + spacing
    return cursor


def label(draw: ImageDraw.ImageDraw, text: str, xy: tuple[int, int], size: int = 8, fill=MUTED) -> None:
    draw.text(xy, text, font=font(SANS_BOLD, size), fill=fill)


def draw_scene(draw: ImageDraw.ImageDraw, box: tuple[int, int, int, int], kind: str) -> None:
    x, y, right, bottom = box
    w, h = right - x, bottom - y
    skies = {
        "ukraine": (224, 231, 231), "senate": (229, 224, 211), "court": (233, 228, 215),
        "papua": (223, 232, 220), "korea": (229, 226, 217), "nvidia": (222, 229, 235),
    }
    draw.rectangle(box, fill=skies[kind], outline=INK, width=1)
    ground = y + int(h * 0.72)
    draw.rectangle((x, ground, x + w, y + h), fill=(210, 207, 194))
    if kind == "ukraine":
        for bx, bh in [(8, 25), (30, 38), (55, 20), (74, 33)]:
            draw.rectangle((x + bx, ground - bh, x + bx + 17, ground), fill=(89, 98, 99))
            draw.rectangle((x + bx + 4, ground - bh + 7, x + bx + 7, ground - bh + 12), fill=GOLD)
        draw.polygon([(x + 68, y + 12), (x + 76, y + 21), (x + 92, y + 20), (x + 79, y + 27)], fill=RED)
        draw.line((x + 77, y + 25, x + 52, ground - 3), fill=RED, width=2)
    elif kind == "senate":
        draw.rectangle((x + 15, y + 28, x + w - 15, ground), fill=(177, 151, 119), outline=INK)
        for px in range(x + 25, x + w - 16, 17):
            draw.rectangle((px, y + 16, px + 6, ground), fill=(237, 232, 215))
        draw.rectangle((x + 27, y + 8, x + w - 27, y + 20), fill=(162, 51, 43))
        draw.rectangle((x + w // 2 - 16, ground - 25, x + w // 2 + 16, ground - 7), fill=(248, 244, 227), outline=INK)
        draw.line((x + w // 2 - 8, ground - 16, x + w // 2 + 10, ground - 16), fill=BLUE, width=2)
    elif kind == "court":
        draw.polygon([(x + 13, ground), (x + w // 2, y + 15), (x + w - 13, ground)], fill=(174, 164, 143), outline=INK)
        for px in (x + 26, x + 45, x + 64, x + 83):
            draw.rectangle((px, y + 33, px + 7, ground), fill=(239, 235, 220), outline=INK)
        draw.line((x + 22, ground + 7, x + w - 22, ground + 7), fill=RED, width=3)
    elif kind == "papua":
        draw.ellipse((x + 13, y + 11, x + 42, y + 55), fill=(53, 104, 69), outline=INK)
        draw.line((x + 28, y + 50, x + 26, ground), fill=(74, 61, 43), width=4)
        for px, py in [(x + 54, ground - 8), (x + 68, ground - 16), (x + 82, ground - 5)]:
            draw.ellipse((px, py, px + 9, py + 9), fill=RED)
            draw.line((px + 5, py + 9, px + 4, ground), fill=INK, width=2)
        draw.line((x + 50, ground - 3, x + w - 8, ground - 3), fill=INK, width=2)
    elif kind == "korea":
        draw.rectangle((x + 16, y + 31, x + w - 16, ground), fill=(186, 178, 159), outline=INK)
        draw.polygon([(x + 8, y + 32), (x + w // 2, y + 12), (x + w - 8, y + 32)], fill=(162, 153, 137), outline=INK)
        for px in (x + 27, x + 48, x + 69):
            draw.rectangle((px, y + 40, px + 7, ground - 5), fill=(241, 235, 218), outline=INK)
        draw.line((x + 10, ground + 7, x + w - 10, ground + 7), fill=BLUE, width=3)
    else:
        draw.rectangle((x + 12, y + 23, x + w - 12, ground), fill=(46, 76, 87), outline=INK)
        for px in (x + 23, x + 42, x + 61, x + 80):
            draw.rectangle((px, y + 34, px + 8, ground - 8), fill=(97, 190, 168))
        draw.ellipse((x + 24, y + 7, x + 67, y + 34), fill=(62, 157, 131), outline=INK)
        draw.line((x + 70, y + 22, x + 90, y + 12), fill=RED, width=2)
        draw.ellipse((x + 87, y + 9, x + 95, y + 17), fill=RED)


LEADS = [
    ("L1", "EASTERN EUROPE", "UKRAINE — Russian strikes kill 25 across Ukraine; German embassy in Kyiv damaged", "25 killed; Kyiv embassy damaged.", "BBC / Reuters", "ukraine"),
    ("L2", "NORTH AMERICA", "USA — Senate passes Epstein files bill, sends it to Trump", "Unanimous consent sends the bill to Trump.", "AP", "senate"),
    ("L3", "NORTH AMERICA", "USA — Supreme Court split on assault-weapons bans", "Justices hear a landmark gun case.", "AP", "court"),
    ("L4", "SOUTHEAST ASIA", "INDONESIA — Papua riots death toll rises to 10", "Officials say the toll has risen to 10.", "Reuters", "papua"),
    ("L5", "EAST ASIA", "SOUTH KOREA — Court upholds Kim Keon Hee term", "Her five-year term is upheld.", "Reuters", "korea"),
    ("L6", "NORTH AMERICA", "USA TECH — Nvidia's Huang faces Senate hearing", "Top lawyer contradicts his testimony.", "AP", "nvidia"),
]


BRIEFS = [
    (7, "NORTH AMERICA", "Fort Hood shooter asks Supreme Court to halt firing-squad execution.", "Reuters"),
    (8, "NORTH AMERICA", "ICE hiring surge came with steep cuts to officer training, watchdog finds.", "AP"),
    (9, "NORTH AMERICA", "Afghans face deportation from US despite safety fears.", "BBC"),
    (10, "GLOBAL", "November was a record-hot month, ‘crazy’ above normal.", "AP"),
    (11, "GLOBAL", "Asian markets rebound into a sixth day as Nvidia and the Fed loom.", "Reuters"),
    (12, "GLOBAL", "Dollar hits 21-month high; gold eases after rally.", "Reuters"),
    (13, "SOUTHEAST ASIA", "Indonesia to cut state firms from 1,000 to 70 by 2027, Prabowo says.", "Reuters"),
    (14, "SOUTHEAST ASIA", "Indonesia discovers rare earth reserves worth $200bn+.", "Reuters"),
    (15, "EAST ASIA", "Japan stays alert after China cites ‘provocations’ for air patrols.", "Reuters"),
    (16, "EAST ASIA", "Japan’s Katayama and US Treasury’s Bessent hold online meeting Thursday.", "Reuters"),
    (17, "EAST ASIA", "China’s central bank to assess AI impact, keep policy supportive.", "Reuters"),
    (18, "WESTERN EUROPE", "Google ordered to stop new AI data centre in Belgium after building without a permit.", "3 Dec reports"),
    (19, "EAST ASIA", "South Korea: China unlikely to have accepted N. Korea as a nuclear state.", "Reuters / Yonhap"),
    (20, "SOUTH ASIA", "Bangladesh ex-PM Hasina defers planned return.", "Reuters"),
    (21, "SOUTHEAST ASIA", "Myanmar ruler courted abroad as air force levels hospitals.", "Reuters investigation"),
    (22, "SOUTH ASIA", "Walmart names Rohit Bhagat as Flipkart CEO.", "Bloomberg / Reuters"),
    (23, "GLOBAL", "Asia LNG imports set for 2026 drop as Iran conflict bites.", "Reuters"),
    (24, "EASTERN EUROPE", "Rubio warns Ukraine war risks spreading, at NATO in Brussels.", "BBC"),
    (25, "EASTERN EUROPE", "Poland urges NATO to shoot down Russian missiles over Ukraine.", "AP"),
    (26, "WESTERN EUROPE", "EU force boards suspected Russian shadow-fleet ship in Arabian Sea.", "BBC"),
    (27, "WESTERN EUROPE", "UK to sanction ‘Russia’s answer’ to Starlink.", "BBC"),
    (28, "WESTERN EUROPE", "Duke and Duchess of Sussex denied extra UK police protection.", "BBC"),
    (29, "WESTERN EUROPE", "UK AI minister: open second bank account in case of cyber shutdown.", "BBC"),
    (30, "WESTERN EUROPE", "Hospitals, schools and power plants to be banned from paying hacker ransoms.", "BBC"),
    (31, "WESTERN EUROPE", "UK petrol prices fall 16p in November, biggest monthly drop on record.", "BBC"),
    (32, "WESTERN EUROPE", "UK confirms £1.7bn rail fleet deal; East Midlands Railway to public ownership in May.", "BBC"),
    (33, "NORTH AMERICA", "Pentagon confirms report of Chinese space-weapon demo.", "Ars Technica"),
    (34, "WESTERN EUROPE", "Two arrested in UK on suspicion of assisting Iran.", "BBC"),
    (35, "WESTERN EUROPE", "Ex-top civil servant to chair review of BBC Israel-Palestine coverage.", "BBC"),
    (36, "WESTERN EUROPE", "Institute unsure AI-assisted mathematician can claim $1m prize.", "BBC"),
    (37, "MIDDLE EAST", "Houthi missile debris injures four in Riyadh.", "Jerusalem Post / SCMP"),
    (38, "NORTH AFRICA", "UAE quits Sudan mediation Quad; UN warns of famine.", "3 Dec reports"),
    (39, "MIDDLE EAST", "Oil near $95 as Hormuz tensions and US blockade continue.", "Reuters"),
    (40, "CENTRAL AMERICA & CARIBBEAN", "El Salvador begins mass trial of 500 alleged gang leaders.", "Fox News"),
    (41, "SOUTH AMERICA", "Paraguay ex-first lady charged with money laundering after Ueno bank collapse.", "BBC"),
    (42, "WEST AFRICA", "Uhuru Kenyatta arrives in Ghana for African leaders’ dialogue.", "People Daily"),
    (43, "SOUTHERN AFRICA", "South Africa police probe funeral parlour fraud after 122 bodies found in Cape Town.", "BBC"),
    (44, "NORTH AFRICA", "Hundreds feared dead in boat incident off Mauritania.", "BBC"),
    (45, "MIDDLE EAST", "Middle East ransomware costs $486,000 per incident.", "Kaspersky"),
    (46, "OCEANIA", "Nathan Lyon breaks silence on Australia Test snub for NZ series.", "3 Dec reports"),
    (47, "OCEANIA", "Australia: $100m boost for Indigenous home ownership.", "First Nations News"),
    (48, "OCEANIA", "New Victorian Premier Jess Wilson unveils cabinet amid flag row.", "3 Dec reports"),
    (49, "WESTERN EUROPE", "Twenty-six rare turtles seized at Dutch airport, 10% of species’ population.", "Mongabay"),
]


REGIONS = [
    "North America", "Central America & Caribbean", "South America", "Western Europe",
    "Eastern Europe", "Middle East", "North Africa", "West Africa", "Southern Africa",
    "East Asia", "Southeast Asia", "South Asia", "Oceania", "Global",
]


def draw_masthead(draw: ImageDraw.ImageDraw) -> None:
    draw.text((22, 9), "THE WORLD IN ONE DAY", font=font(SERIF_BOLD, 30), fill=INK)
    draw.text((710, 17), "THURSDAY 3 DECEMBER 2026", font=font(SERIF_BOLD, 13), fill=RED)
    draw.text((22, 51), "WORLD NEWS FRONT PAGE  ·  6 LEADS  ·  43 BRIEFS  ·  49 STORIES  ·  14 REGIONS", font=font(SANS_BOLD, 8), fill=MUTED)
    draw.line((22, 72, 1002, 72), fill=INK, width=2)


def draw_leads(draw: ImageDraw.ImageDraw) -> None:
    for index, (code, region, headline, summary, source, scene) in enumerate(LEADS):
        col = index % 3
        row = index // 3
        x = 22 + col * 327
        y = 84 + row * 101
        w, h = 316, 91
        draw.rectangle((x, y, x + w, y + h), fill=(244, 242, 234), outline=RULE, width=1)
        draw_scene(draw, (x + 7, y + 7, x + 99, y + h - 7), scene)
        label(draw, f"{code}  LEAD  ·  {region}", (x + 108, y + 7), 6, RED)
        title_font, title_lines = fit_lines(draw, headline, 195, 2, SANS_BOLD, 11, 7)
        draw_lines(draw, title_lines, x + 108, y + 18, title_font, INK, 0)
        summary_font, summary_lines = fit_lines(draw, summary, 195, 2, SANS, 8, 6)
        summary_y = y + 18 + len(title_lines) * (title_font.size + 0) + 3
        draw_lines(draw, summary_lines, x + 108, summary_y, summary_font, MUTED, 1)
        source_y = y + h - 14
        draw.text((x + 108, source_y), source, font=font(SANS_BOLD, 6), fill=RED)
    draw.line((22, 290, 1002, 290), fill=INK, width=1)
    draw.text((22, 296), "THE DAY IN 43 BRIEFS", font=font(SERIF_BOLD, 12), fill=INK)
    draw.text((779, 299), "HEADLINE  /  SOURCE", font=font(SANS_BOLD, 7), fill=MUTED)


def draw_briefs(draw: ImageDraw.ImageDraw) -> None:
    columns = [BRIEFS[0:11], BRIEFS[11:22], BRIEFS[22:33], BRIEFS[33:43]]
    col_width = 239
    row_height = 34
    for col_index, column in enumerate(columns):
        x = 22 + col_index * 247
        for row_index, (number, region, headline, source) in enumerate(column):
            y = 316 + row_index * row_height
            if row_index % 2 == 0:
                draw.rectangle((x - 3, y - 2, x + col_width + 2, y + row_height - 2), fill=(242, 240, 232))
            draw.text((x, y), str(number), font=font(SERIF_BOLD, 11), fill=RED)
            title_font, title_lines = fit_lines(draw, headline, 214, 2, SANS_BOLD, 8, 7)
            draw_lines(draw, title_lines, x + 21, y, title_font, INK, 0)
            source_y = y + 19 if len(title_lines) == 1 else y + 27
            draw.text((x + 21, source_y), f"{region.title()}  ·  {source}", font=font(SANS, 6), fill=MUTED)
        if col_index < 3:
            draw.line((x + col_width + 7, 316, x + col_width + 7, 691), fill=RULE, width=1)


def draw_map(draw: ImageDraw.ImageDraw) -> None:
    x, y, w, h = 22, 716, 468, 180
    draw.rectangle((x, y, x + w, y + h), fill=(239, 241, 235), outline=RULE, width=1)
    draw.text((x + 12, y + 8), "SCHEMATIC WORLD / REGION SIGNALS", font=font(SANS_BOLD, 8), fill=INK)
    ox, oy = x + 8, y + 27
    land = (205, 211, 197)
    # A deliberately schematic map: continent-like silhouettes, not geographic data.
    draw.polygon([(ox + 20, oy + 30), (ox + 55, oy + 14), (ox + 108, oy + 17), (ox + 145, oy + 37), (ox + 132, oy + 61), (ox + 92, oy + 57), (ox + 72, oy + 82), (ox + 40, oy + 70)], fill=land, outline=INK)
    draw.polygon([(ox + 144, oy + 79), (ox + 175, oy + 90), (ox + 188, oy + 119), (ox + 170, oy + 150), (ox + 145, oy + 128), (ox + 151, oy + 102)], fill=land, outline=INK)
    draw.polygon([(ox + 205, oy + 40), (ox + 249, oy + 25), (ox + 286, oy + 30), (ox + 303, oy + 49), (ox + 279, oy + 64), (ox + 235, oy + 60), (ox + 214, oy + 75)], fill=land, outline=INK)
    draw.polygon([(ox + 267, oy + 67), (ox + 310, oy + 76), (ox + 344, oy + 92), (ox + 326, oy + 108), (ox + 285, oy + 104), (ox + 266, oy + 91)], fill=land, outline=INK)
    draw.polygon([(ox + 345, oy + 92), (ox + 378, oy + 103), (ox + 399, oy + 128), (ox + 381, oy + 148), (ox + 352, oy + 136), (ox + 334, oy + 115)], fill=land, outline=INK)
    draw.ellipse((ox + 395, oy + 143, ox + 446, oy + 158), fill=land, outline=INK)
    for lx, ly, text, color in [
        (42, 60, "NA", PALETTE[0]), (165, 147, "SA", PALETTE[2]), (247, 48, "EU", PALETTE[3]),
        (298, 85, "AS", PALETTE[9]), (372, 131, "NAf", PALETTE[6]), (422, 154, "OC", PALETTE[12]),
    ]:
        draw.ellipse((x + lx - 4, y + ly - 4, x + lx + 4, y + ly + 4), fill=color, outline=INK)
        draw.text((x + lx + 7, y + ly - 5), text, font=font(SANS_BOLD, 6), fill=INK)
    draw.text((x + 12, y + h - 18), "Map is a visual index; see the region key at right.", font=font(SANS, 6), fill=MUTED)


def draw_region_key(draw: ImageDraw.ImageDraw) -> None:
    x, y, w, h = 505, 716, 497, 180
    draw.rectangle((x, y, x + w, y + h), fill=(244, 242, 234), outline=RULE, width=1)
    draw.text((x + 12, y + 8), "REGION KEY  ·  14 REGIONS", font=font(SANS_BOLD, 8), fill=INK)
    for idx, region in enumerate(REGIONS):
        col = idx // 7
        row = idx % 7
        rx = x + 13 + col * 238
        ry = y + 29 + row * 20
        draw.rectangle((rx, ry + 2, rx + 10, ry + 12), fill=PALETTE[idx], outline=INK)
        key_font, key_lines = fit_lines(draw, region, 215, 1, SANS, 7, 6)
        draw.text((rx + 16, ry), key_lines[0], font=key_font, fill=INK)


def draw_utc_strip(draw: ImageDraw.ImageDraw) -> None:
    draw.text((22, 904), "UTC STRIP  ·  SIX EDITORIAL READING SLOTS  ·  NOT EVENT TIMESTAMPS", font=font(SANS_BOLD, 7), fill=RED)
    slots = [
        ("00–04", "EAST ASIA"), ("04–08", "OCEANIA"), ("08–12", "EUROPE"),
        ("12–16", "AFRICA"), ("16–20", "AMERICAS"), ("20–24", "GLOBAL"),
    ]
    for idx, (hours, region) in enumerate(slots):
        x = 22 + idx * 163
        draw.rectangle((x, 919, x + 157, 947), fill=(235, 237, 230), outline=RULE, width=1)
        draw.text((x + 7, 924), f"{hours}  READING SLOT", font=font(SANS_BOLD, 6), fill=INK)
        draw.text((x + 7, 936), region, font=font(SANS, 6), fill=MUTED)


def render() -> None:
    image = Image.new("RGB", (WIDTH, HEIGHT), BG)
    draw = ImageDraw.Draw(image)
    draw_masthead(draw)
    draw_leads(draw)
    draw_briefs(draw)
    draw_map(draw)
    draw_region_key(draw)
    draw_utc_strip(draw)
    footer = "Date-checked: every story below was first reported Thursday 3 December 2026 (Reuters / AP / BBC and the outlets named). 49 stories, 14 regions."
    draw.text((22, 968), footer, font=font(SANS, 7), fill=INK)
    image.save(OUTPUT, format="PNG", optimize=False, compress_level=9)
    print(f"Rendered {OUTPUT} ({OUTPUT.stat().st_size} bytes): 49 stories, 14 regions")


if __name__ == "__main__":
    render()
