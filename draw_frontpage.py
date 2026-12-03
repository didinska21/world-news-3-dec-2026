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


def draw_scales(draw: ImageDraw.ImageDraw, cx: int, top: int, height: int) -> None:
    beam = top + 5
    draw.line((cx, top, cx, top + height), fill=INK, width=2)
    draw.ellipse((cx - 2, top - 2, cx + 2, top + 2), fill=GOLD, outline=INK)
    draw.line((cx - 11, beam, cx + 11, beam), fill=INK, width=2)
    for pan_x in (cx - 9, cx + 9):
        draw.line((pan_x, beam, pan_x - 4, beam + 8), fill=INK)
        draw.line((pan_x, beam, pan_x + 4, beam + 8), fill=INK)
        draw.pieslice((pan_x - 5, beam + 4, pan_x + 5, beam + 12), 0, 180, fill=GOLD, outline=INK)
    draw.rectangle((cx - 7, top + height, cx + 7, top + height + 3), fill=INK)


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
        # The arched ceiling and curved desk rows make an interior chamber.
        draw.rectangle((x + 7, y + 29, right - 7, ground), fill=(178, 151, 119), outline=INK)
        draw.pieslice((x + 7, y + 4, right - 7, y + 57), 180, 360, fill=(207, 189, 156), outline=INK)
        draw.arc((x + 17, y + 9, right - 17, y + 53), 180, 360, fill=(146, 120, 88), width=1)
        for px in (19, 35, 51, 67):
            draw.rectangle((x + px - 1, y + 29, x + px + 6, y + 32), fill=(246, 237, 214), outline=INK)
            draw.rectangle((x + px, y + 32, x + px + 5, ground), fill=(237, 228, 205))
        draw.rectangle((x + 38, y + 39, x + 54, ground + 1), fill=(104, 69, 48), outline=INK)
        draw.line((x + 78, y + 15, x + 78, y + 39), fill=INK)
        draw.rectangle((x + 79, y + 16, x + 87, y + 27), fill=(245, 238, 214))
        for stripe_y in (16, 20, 24):
            draw.line((x + 79, y + stripe_y, x + 87, y + stripe_y), fill=RED)
        draw.rectangle((x + 79, y + 16, x + 82, y + 21), fill=BLUE)
        for desk_y in (31, 43, 55):
            draw.arc((x + 3, y + desk_y, right - 3, y + desk_y + 15), 0, 180, fill=INK, width=6)
            draw.arc((x + 3, y + desk_y - 1, right - 3, y + desk_y + 14), 0, 180, fill=(127, 84, 53), width=4)
        for px, py in ((16, 41), (39, 45), (66, 41), (12, 54), (36, 57), (66, 54), (40, 66)):
            draw.polygon([(x + px, y + py), (x + px + 8, y + py), (x + px + 7, y + py + 4), (x + px - 1, y + py + 4)], fill=(253, 248, 230))
            draw.line((x + px + 1, y + py + 2, x + px + 5, y + py + 2), fill=BLUE)
    elif kind == "court":
        draw.rectangle((x + 13, y + 22, right - 13, ground), fill=(158, 151, 135), outline=INK)
        draw.rectangle((x + 9, y + 13, right - 9, y + 23), fill=(224, 215, 192), outline=INK)
        draw.line((x + 12, y + 17, right - 12, y + 17), fill=(175, 164, 141))
        draw.rectangle((x + 37, y + 31, x + 52, ground), fill=(64, 65, 64), outline=INK)
        for px in (17, 29, 55, 67):
            draw.rectangle((x + px, y + 24, x + px + 6, ground), fill=(246, 238, 215), outline=INK)
        for step in range(3):
            draw.rectangle((x + 11 - step * 3, ground + step * 4, right - 11 + step * 3, ground + step * 4 + 3), fill=(226 - step * 9, 220 - step * 9, 201 - step * 9), outline=(139, 135, 123))
        draw_scales(draw, x + 65, y + 37, 27)
    elif kind == "papua":
        draw.polygon([(x + 37, ground - 15), (x + 55, ground - 15), (right - 7, bottom - 1), (x + 7, bottom - 1)], fill=(104, 108, 106))
        for dash_y, half_width in ((44, 1), (54, 2), (66, 3)):
            draw.rectangle((x + 46 - half_width, y + dash_y, x + 46 + half_width, y + dash_y + 4), fill=(239, 223, 169))
        for bx, by, bw, bh, color in ((2, 22, 20, 32, (163, 137, 111)), (23, 29, 12, 18, (196, 178, 143)), (70, 18, 20, 37, (141, 155, 147)), (58, 29, 11, 17, (194, 174, 147))):
            draw.rectangle((x + bx, y + by, x + bx + bw, y + by + bh), fill=color, outline=INK)
            draw.rectangle((x + bx, y + by, x + bx + bw, y + by + 3), fill=(111, 84, 67))
            for wy in range(by + 7, by + bh - 3, 9):
                draw.rectangle((x + bx + 4, y + wy, x + bx + 7, y + wy + 4), fill=(53, 65, 67))
        for sx, sy, radius in ((45, 26, 6), (42, 18, 7), (48, 10, 8), (53, 5, 4), (58, 26, 4), (61, 19, 5)):
            draw.ellipse((x + sx - radius, y + sy - radius + 4, x + sx + radius, y + sy + radius + 4), fill=(123, 127, 124))
        for px, py, shirt in ((26, 45, RED), (36, 49, BLUE), (48, 43, GOLD), (60, 48, RED), (20, 56, BLUE), (70, 56, GOLD), (39, 59, (83, 96, 77))):
            draw.ellipse((x + px - 2, y + py - 5, x + px + 2, y + py - 1), fill=(78, 59, 44))
            draw.rectangle((x + px - 2, y + py, x + px + 2, y + py + 5), fill=shirt)
            draw.line((x + px - 1, y + py + 5, x + px - 2, y + py + 9), fill=INK)
            draw.line((x + px + 1, y + py + 5, x + px + 2, y + py + 9), fill=INK)
    elif kind == "korea":
        draw.rectangle((x + 11, y + 21, right - 11, ground), fill=(159, 156, 145), outline=INK)
        draw.rectangle((x + 8, y + 13, right - 8, y + 22), fill=(224, 218, 200), outline=INK)
        draw.rectangle((x + 39, y + 32, x + 52, ground), fill=(56, 66, 67), outline=INK)
        for px in (16, 30, 56, 70):
            draw.rectangle((x + px, y + 23, x + px + 6, ground), fill=(243, 236, 215), outline=INK)
        for step in range(2):
            draw.rectangle((x + 8 - step * 3, ground + step * 4, right - 8 + step * 3, ground + step * 4 + 3), fill=(213, 208, 191), outline=(139, 135, 123))
        draw_scales(draw, x + 70, y + 37, 27)
        draw.ellipse((x + 10, y + 62, x + 44, y + 69), fill=(99, 64, 45), outline=INK)
        draw.line((x + 26, y + 47, x + 46, y + 62), fill=INK, width=7)
        draw.line((x + 26, y + 47, x + 46, y + 62), fill=(137, 86, 48), width=4)
        draw.polygon([(x + 13, y + 45), (x + 20, y + 35), (x + 38, y + 47), (x + 31, y + 57)], fill=(109, 65, 39), outline=INK)
        draw.line((x + 18, y + 39, x + 35, y + 51), fill=GOLD, width=2)
    else:
        draw.rectangle((x + 5, y + 5, right - 5, y + 34), fill=(199, 211, 211), outline=(135, 156, 160))
        for pin_x in range(29, 65, 7):
            draw.line((x + pin_x, y + 6, x + pin_x, y + 11), fill=GOLD, width=2)
            draw.line((x + pin_x, y + 29, x + pin_x, y + 34), fill=GOLD, width=2)
        for pin_y in range(14, 29, 6):
            draw.line((x + 22, y + pin_y, x + 27, y + pin_y), fill=GOLD, width=2)
            draw.line((x + 65, y + pin_y, x + 70, y + pin_y), fill=GOLD, width=2)
        draw.rectangle((x + 27, y + 11, x + 65, y + 29), fill=(41, 96, 80), outline=INK, width=2)
        draw.rectangle((x + 34, y + 15, x + 58, y + 25), fill=(111, 170, 99), outline=(188, 215, 145))
        for px in (19, 46, 73):
            draw.rectangle((x + px - 7, y + 40, x + px + 7, y + 58), fill=(72, 87, 97), outline=INK)
            draw.ellipse((x + px - 3, y + 35, x + px + 3, y + 42), fill=(185, 151, 116), outline=INK)
            draw.line((x + px, y + 43, x + px, y + 50), fill=(237, 229, 206), width=2)
        draw.rectangle((x + 4, ground, right - 4, y + 63), fill=(134, 91, 58), outline=INK)
        draw.rectangle((x + 7, y + 64, x + 11, y + 70), fill=(78, 57, 43))
        draw.rectangle((right - 11, y + 64, right - 7, y + 70), fill=(78, 57, 43))
        for px in (24, 51, 78):
            draw.line((x + px, ground + 1, x + px - 1, ground - 7, x + px - 5, ground - 10), fill=INK, width=1)
            draw.ellipse((x + px - 7, ground - 12, x + px - 3, ground - 9), fill=INK)
            draw.rectangle((x + px - 4, ground, x + px + 3, ground + 2), fill=INK)
            draw.rectangle((x + px - 13, ground + 4, x + px - 5, ground + 7), fill=(248, 240, 213))


LEADS = [
    ("L1", "EASTERN EUROPE", "UKRAINE — Russian strikes kill 25 across Ukraine; German embassy in Kyiv damaged", "Zelensky calls the strikes 'deliberate, brazen and vile terror'.", "BBC / Reuters", "ukraine"),
    ("L2", "NORTH AMERICA", "USA — Senate passes Epstein files bill, sends it to Trump", "Unanimous consent sends the bill to Trump.", "AP", "senate"),
    ("L3", "NORTH AMERICA", "USA — Supreme Court split on assault-weapons bans", "Justices hear a landmark gun case.", "AP", "court"),
    ("L4", "SOUTHEAST ASIA", "INDONESIA — Papua riots death toll rises to 10", "Officials say the toll has risen to 10.", "Reuters", "papua"),
    ("L5", "EAST ASIA", "SOUTH KOREA — Court upholds Kim Keon Hee term", "Her five-year term is upheld.", "Reuters", "korea"),
    ("L6", "NORTH AMERICA", "USA TECH — Nvidia's Huang faces Senate hearing", "Huang to testify in public before the Senate Banking Committee.", "WSJ", "nvidia"),
]


BRIEFS = [
    (7, "NORTH AMERICA", "Fort Hood shooter asks Supreme Court to halt firing-squad execution.", "Reuters"),
    (8, "NORTH AMERICA", "ICE hiring surge came with steep cuts to officer training, watchdog finds.", "AP"),
    (9, "NORTH AMERICA", "Afghans face deportation from US despite safety fears.", "BBC"),
    (10, "EAST ASIA", "Kim Jong Un wraps up first state visit to China, heads home.", "AP / Yonhap"),
    (11, "GLOBAL", "Asian markets rebound into a sixth day as Nvidia and the Fed loom.", "Reuters"),
    (12, "GLOBAL", "Dollar hits 21-month high; gold eases after rally.", "Reuters"),
    (13, "SOUTHEAST ASIA", "Indonesia to cut state firms from 1,000 to 70 by 2027, Prabowo says.", "Reuters"),
    (14, "SOUTHEAST ASIA", "Indonesia discovers rare earth reserves worth $200bn+.", "Reuters"),
    (15, "EAST ASIA", "Japan stays alert after China cites ‘provocations’ for air patrols.", "Reuters"),
    (16, "EAST ASIA", "Japan’s Katayama and US Treasury’s Bessent hold online meeting Thursday.", "Reuters"),
    (17, "EAST ASIA", "China’s central bank to assess AI impact, keep policy supportive.", "Reuters"),
    (18, "WESTERN EUROPE", "Scotland sets out 2027–28 budget amid £4.8bn gap warnings.", "BBC"),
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
    (31, "WESTERN EUROPE", "UK petrol prices fall 16p in November, biggest monthly drop on record.", "RAC"),
    (32, "WESTERN EUROPE", "UK confirms £1.7bn rail fleet deal; East Midlands Railway to public ownership in May.", "BBC"),
    (33, "NORTH AMERICA", "Pentagon confirms report of Chinese space-weapon demo.", "Ars Technica"),
    (34, "WESTERN EUROPE", "Two arrested in UK on suspicion of assisting Iran.", "BBC"),
    (35, "WESTERN EUROPE", "Ex-top civil servant to chair review of BBC Israel-Palestine coverage.", "BBC"),
    (36, "WESTERN EUROPE", "Institute unsure AI-assisted mathematician can claim $1m prize.", "BBC"),
    (37, "MIDDLE EAST", "Houthi missile debris injures four in Riyadh.", "Jerusalem Post / SCMP"),
    (38, "NORTH AFRICA", "Egypt launches nutrition project for 300,000 mothers and children with UNICEF.", "UNICEF"),
    (39, "MIDDLE EAST", "Oil rises for a third day as Gulf tanker attacks lift Brent near $95.53.", "Reuters"),
    (40, "CENTRAL AMERICA & CARIBBEAN", "El Salvador begins mass trial of 500 alleged gang leaders.", "Fox News"),
    (41, "SOUTH AMERICA", "Paraguay ex-first lady charged with money laundering after Ueno bank collapse.", "BBC"),
    (42, "WEST AFRICA", "Uhuru Kenyatta arrives in Ghana for African leaders’ dialogue.", "People Daily"),
    (43, "SOUTHERN AFRICA", "South Africa police probe funeral parlour fraud after 122 bodies found in Cape Town.", "BBC"),
    (44, "NORTH AFRICA", "Hundreds feared dead in boat incident off Mauritania.", "BBC"),
    (45, "MIDDLE EAST", "Middle East ransomware costs $486,000 per incident.", "Kaspersky"),
    (46, "OCEANIA", "Nathan Lyon breaks silence on Australia Test snub for NZ series.", "ABC Sport"),
    (47, "OCEANIA", "Australia: $100m boost for Indigenous home ownership.", "First Nations News"),
    (48, "OCEANIA", "New Victorian Premier Jess Wilson unveils cabinet amid flag row.", "BritBrief"),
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
        y = 84 + row * 97
        w, h = 316, 87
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
    draw.line((22, 282, 1002, 282), fill=INK, width=1)
    draw.text((22, 288), "THE DAY IN 43 BRIEFS", font=font(SERIF_BOLD, 12), fill=INK)
    draw.text((779, 291), "HEADLINE  /  SOURCE", font=font(SANS_BOLD, 7), fill=MUTED)


def draw_briefs(draw: ImageDraw.ImageDraw) -> None:
    columns = [BRIEFS[0:11], BRIEFS[11:22], BRIEFS[22:33], BRIEFS[33:43]]
    col_width = 239
    row_height = 42
    title_font = font(SANS_BOLD, 8)
    source_font = font(SANS, 6)
    source_height = sum(source_font.getmetrics())
    checked = 0
    minimum_gap = row_height
    for col_index, column in enumerate(columns):
        x = 22 + col_index * 247
        for row_index, (number, region, headline, source) in enumerate(column):
            y = 306 + row_index * row_height
            if row_index % 2 == 0:
                draw.rectangle((x - 3, y - 2, x + col_width + 2, y + row_height - 2), fill=(242, 240, 232))
            draw.text((x, y), str(number), font=font(SERIF_BOLD, 11), fill=RED)
            title_lines = wrap_words(draw, headline, title_font, 214)
            assert 1 <= len(title_lines) <= 2, f"Brief {number}: headline exceeds two lines"
            assert " ".join(title_lines) == headline, f"Brief {number}: headline was truncated"
            assert all(text_width(draw, line, title_font) <= 214 for line in title_lines), f"Brief {number}: headline too wide"
            draw_lines(draw, title_lines, x + 21, y, title_font, INK, 0)
            source_y = y + 18 if len(title_lines) == 1 else y + 27
            subline = f"{region.title()}  ·  {source}"
            assert text_width(draw, subline, source_font) <= 214, f"Brief {number}: subline too wide"
            assert source_y + source_height < y + row_height, f"Brief {number}: subline exceeds its row"
            headline_bottom = max(y + line_index * 8 + draw.textbbox((0, 0), line, font=title_font)[3] for line_index, line in enumerate(title_lines))
            assert headline_bottom < source_y, f"Brief {number}: headline overlaps subline"
            draw.text((x + 21, source_y), subline, font=source_font, fill=MUTED)
            checked += 1
            minimum_gap = min(minimum_gap, y + row_height - source_y - source_height)
        if col_index < 3:
            draw.line((x + col_width + 7, 306, x + col_width + 7, 768), fill=RULE, width=1)
    assert checked == 43
    print(f"Brief layout PASS: {checked}/43 complete headlines fit at 8px; all subline y + font height < row y + 42; minimum clearance {minimum_gap}px")


def draw_map(draw: ImageDraw.ImageDraw) -> None:
    x, y, w, h = 22, 776, 468, 120
    draw.rectangle((x, y, x + w, y + h), fill=(239, 241, 235), outline=RULE, width=1)
    draw.text((x + 12, y + 6), "SCHEMATIC WORLD / CONTINENTS", font=font(SANS_BOLD, 8), fill=INK)
    # Hand-drawn coastlines: broad African north, west bulge and tapered south;
    # Australia lies southeast of Asia, with a notched northern coast.
    ox, oy = x + 14, y + 21
    continents = [
        ("NA", 0, (73, 26), [(12, 12), (25, 6), (44, 8), (56, 3), (77, 4), (91, 10), (110, 9), (117, 16), (105, 21), (111, 27), (99, 31), (93, 39), (80, 37), (80, 45), (91, 48), (99, 52), (94, 55), (82, 51), (72, 44), (62, 37), (49, 35), (38, 29), (34, 21), (23, 18), (17, 22), (9, 20)]),
        ("SA", 2, (116, 61), [(100, 49), (110, 47), (121, 50), (132, 52), (141, 58), (135, 66), (129, 70), (126, 76), (120, 80), (117, 85), (112, 84), (111, 77), (108, 71), (106, 64), (101, 60), (97, 54)]),
        ("EU", 3, (219, 23), [(200, 24), (207, 20), (210, 13), (219, 8), (224, 10), (219, 18), (228, 17), (234, 12), (242, 14), (246, 22), (242, 29), (235, 33), (228, 32), (229, 37), (224, 35), (221, 30), (214, 31), (208, 34), (201, 32), (202, 28), (198, 27)]),
        ("AF", 6, (223, 52), [(206, 38), (214, 35), (229, 36), (238, 39), (241, 44), (248, 48), (254, 48), (248, 54), (245, 60), (240, 63), (237, 71), (231, 79), (225, 82), (221, 77), (217, 70), (217, 61), (211, 57), (203, 56), (198, 50), (199, 44)]),
        ("AS", 9, (303, 28), [(242, 14), (255, 9), (269, 10), (284, 5), (304, 6), (319, 3), (335, 7), (353, 8), (364, 13), (383, 14), (391, 20), (381, 24), (368, 22), (360, 27), (353, 29), (350, 36), (340, 37), (337, 44), (327, 48), (329, 56), (321, 55), (314, 45), (306, 42), (299, 46), (291, 57), (286, 54), (282, 43), (273, 40), (268, 45), (259, 42), (253, 35), (243, 33), (238, 29), (243, 22)]),
        ("OC", 12, (370, 71), [(346, 65), (354, 62), (363, 62), (369, 57), (375, 60), (379, 57), (383, 64), (390, 65), (395, 72), (392, 79), (384, 82), (378, 79), (369, 80), (362, 78), (352, 80), (345, 75), (343, 70)]),
    ]
    for name, palette_index, center, points in continents:
        draw.polygon([(ox + px, oy + py) for px, py in points], fill=PALETTE[palette_index], outline=INK, width=1)
        draw.text((ox + center[0], oy + center[1]), name, font=font(SANS_BOLD, 6), fill=(255, 253, 242), anchor="mm")
    # Greenland, Britain, Madagascar, Japan, Indonesia, Tasmania and New Zealand.
    for palette_index, points in [
        (0, [(131, 3), (145, 1), (154, 5), (149, 16), (139, 20), (132, 14)]),
        (3, [(197, 20), (200, 18), (201, 25), (197, 27)]),
        (6, [(250, 66), (253, 63), (254, 70), (250, 74)]),
        (9, [(355, 37), (358, 33), (359, 39), (355, 43)]),
        (9, [(323, 62), (335, 63), (340, 66), (328, 65)]),
        (9, [(342, 60), (349, 58), (355, 61), (349, 64)]),
        (12, [(386, 84), (390, 84), (389, 87)]),
        (12, [(418, 74), (421, 70), (421, 76), (417, 80)]),
        (12, [(414, 81), (418, 79), (414, 85), (410, 87)]),
    ]:
        draw.polygon([(ox + px, oy + py) for px, py in points], fill=PALETTE[palette_index], outline=INK)
    draw.text((x + 12, y + 108), "Schematic world map — continents coloured by region; see key at right.", font=font(SANS, 6), fill=MUTED)


def draw_region_key(draw: ImageDraw.ImageDraw) -> None:
    x, y, w, h = 505, 776, 497, 120
    draw.rectangle((x, y, x + w, y + h), fill=(244, 242, 234), outline=RULE, width=1)
    draw.text((x + 12, y + 6), "REGION KEY  ·  14 REGIONS", font=font(SANS_BOLD, 8), fill=INK)
    for idx, region in enumerate(REGIONS):
        col = idx // 7
        row = idx % 7
        rx = x + 13 + col * 238
        ry = y + 24 + row * 13
        draw.rectangle((rx, ry, rx + 9, ry + 9), fill=PALETTE[idx], outline=INK)
        draw.text((rx + 16, ry), region, font=font(SANS, 6), fill=INK)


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
    numbers = [int(lead[0][1:]) for lead in LEADS] + [brief[0] for brief in BRIEFS]
    assert sorted(numbers) == list(range(1, 50)), "Story numbers must appear exactly once from 1 through 49"
    assert len(REGIONS) == len(set(REGIONS)) == 14
    assert {lead[1].title() for lead in LEADS} | {brief[1].title() for brief in BRIEFS} == set(REGIONS)
    print("Story/key audit PASS: numbers 1–49 appear once; 6 leads + 43 briefs; 14 unique region-key entries cover every story")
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
