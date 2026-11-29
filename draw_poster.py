#!/usr/bin/env python3
"""Draw the 29 November 2026 world-news front page (1024x1024 PNG).

Own code, written for the make.fun news-image-20261129 entry. Every story
below was reported on 29 November 2026 (Reuters schedule, Al Jazeera, BBC,
FT, TechCrunch via the 29 Nov daily briefs). No photo is used: the poster is
drawn so every word stays legible at small size.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BG = (246, 241, 231)      # warm paper
PANEL = (255, 255, 255)
INK = (22, 22, 22)
MUTED = (90, 86, 76)
NAVY = (22, 38, 74)
RED = (179, 38, 30)
GOLD = (201, 162, 39)
RULE = (216, 210, 196)
ACCENTS = {
    "spain": (179, 38, 30),
    "gulf": (18, 90, 110),
    "myanmar": (120, 72, 20),
    "ukraine": (40, 80, 160),
    "quake": (90, 60, 120),
    "tech": (20, 110, 70),
    "japan": (190, 90, 20),
}

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap by pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def kicker(draw, x, y, text, fnt, color):
    draw.text((x, y), text, font=fnt, fill=color)
    return y + int(fnt.size * 1.5)


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# ---------- masthead ----------
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((W // 2, 14), "THE WORLD TODAY", font=font(SERIF_B, 66),
       fill=(255, 255, 255), anchor="ma")
d.text((W // 2, 92), "ONE DAY IN WORLD NEWS", font=font(SANS, 17),
       fill=GOLD, anchor="ma")
d.rectangle([0, 118, W, 122], fill=GOLD)

# ---------- date band ----------
d.rectangle([0, 122, W, 172], fill=RED)
d.text((W // 2, 131), "SUNDAY, 29 NOVEMBER 2026", font=font(SANS_B, 38),
       fill=(255, 255, 255), anchor="ma")

# ---------- lead story: Spain ----------
lx, ly, lw, lh = 24, 190, 976, 220
d.rectangle([lx, ly, lx + lw, ly + lh], fill=PANEL, outline=RULE, width=2)
d.rectangle([lx, ly, lx + lw, ly + 6], fill=RED)
tx = lx + 28
y = ly + 20
y = kicker(d, tx, y, "SPAIN  •  GENERAL ELECTION", font(SANS_B, 21), RED)
y = draw_lines(d, tx, y + 2,
               wrap(d, "Spain votes as the right eyes power",
                    font(SERIF_B, 44), 620),
               font(SERIF_B, 44), INK, 52)
y = draw_lines(d, tx, y + 8,
               wrap(d, "Polls point to a centre-right win, with the far right in line "
                       "for its first government role in half a century.",
                    font(SANS, 22), 620),
               font(SANS, 22), MUTED, 30)
# ballot-box pictogram, right side of lead panel
bx, by = 800, 250
d.rectangle([bx, by, bx + 130, by + 105], outline=NAVY, width=6)
d.rectangle([bx + 18, by - 26, bx + 112, by], fill=NAVY)
d.line([bx + 45, by - 12, bx + 60, by + 2, bx + 90, by - 22],
       fill=(255, 255, 255), width=7)
d.rectangle([bx + 28, by + 30, bx + 102, by + 44], fill=RED)
d.rectangle([bx + 28, by + 54, bx + 102, by + 68], fill=(252, 191, 73))
d.rectangle([bx + 28, by + 78, bx + 102, by + 92], fill=RED)

# ---------- 2x2 story grid ----------
grid = [
    ("THE GULF  •  STRAIT OF HORMUZ", "Tanker hits mine and burns",
     "Iran says it downed a drone; several vessels were attacked, "
     "a hijacked ship freed.",
     "gulf", "ship"),
    ("MYANMAR  •  AIRSTRIKES", "Strikes on a wedding and schools kill 60+",
     "Rescuers say many of the dead are children.",
     "myanmar", "house"),
    ("UKRAINE  •  DRONE WAR", "Russia claims 1,000 drones downed",
     "Ukraine says Russian strikes killed at least nine civilians.",
     "ukraine", "drone"),
    ("CALIFORNIA  •  EARTHQUAKE", "Magnitude 5.0 shakes Los Angeles",
     "Aftershocks follow the Manhattan Beach quake; a flight aborts "
     "landing at LAX.",
     "quake", "seismo"),
]
gx0, gy0, gw, gh, gap = 24, 426, 480, 180, 14
for i, (kick, head, summ, key, icon) in enumerate(grid):
    cx = gx0 + (i % 2) * (gw + gap)
    cy = gy0 + (i // 2) * (gh + gap)
    col = ACCENTS[key]
    d.rectangle([cx, cy, cx + gw, cy + gh], fill=PANEL, outline=RULE, width=2)
    d.rectangle([cx, cy, cx + gw, cy + 6], fill=col)
    # icon square, top-right
    ix, iy, s = cx + gw - 66, cy + 18, 48
    d.rectangle([ix, iy, ix + s, iy + s], fill=col)
    if icon == "ship":
        d.polygon([(ix + 8, iy + 30), (ix + 40, iy + 30), (ix + 34, iy + 40),
                   (ix + 14, iy + 40)], fill=(255, 255, 255))
        d.rectangle([ix + 22, iy + 12, ix + 25, iy + 30], fill=(255, 255, 255))
        d.rectangle([ix + 25, iy + 12, ix + 36, iy + 20], fill=(255, 255, 255))
        d.line([ix + 6, iy + 44, ix + 14, iy + 40, ix + 22, iy + 44,
                ix + 30, iy + 40, ix + 38, iy + 44], fill=(255, 255, 255), width=2)
    elif icon == "house":
        d.polygon([(ix + 8, iy + 26), (ix + 24, iy + 12), (ix + 40, iy + 26)],
                  fill=(255, 255, 255))
        d.rectangle([ix + 12, iy + 26, ix + 36, iy + 42], fill=(255, 255, 255))
        d.line([ix + 20, iy + 26, ix + 24, iy + 32, ix + 20, iy + 38],
               fill=col, width=2)
    elif icon == "drone":
        for px, py in [(ix + 12, iy + 12), (ix + 36, iy + 12),
                       (ix + 12, iy + 36), (ix + 36, iy + 36)]:
            d.ellipse([px - 5, py - 5, px + 5, py + 5], outline=(255, 255, 255), width=2)
        d.line([ix + 12, iy + 12, ix + 36, iy + 36], fill=(255, 255, 255), width=3)
        d.line([ix + 36, iy + 12, ix + 12, iy + 36], fill=(255, 255, 255), width=3)
        d.rectangle([ix + 20, iy + 20, ix + 28, iy + 28], fill=(255, 255, 255))
    elif icon == "seismo":
        pts = [(ix + 6, iy + 26), (ix + 12, iy + 26), (ix + 16, iy + 14),
               (ix + 20, iy + 38), (ix + 24, iy + 20), (ix + 28, iy + 30),
               (ix + 32, iy + 26), (ix + 42, iy + 26)]
        d.line(pts, fill=(255, 255, 255), width=3, joint="curve")
    tx, ty = cx + 18, cy + 16
    ty = kicker(d, tx, ty, kick, font(SANS_B, 17), col)
    ty = draw_lines(d, tx, ty + 2,
                    wrap(d, head, font(SERIF_B, 27), gw - 100),
                    font(SERIF_B, 27), INK, 33)
    draw_lines(d, tx, ty + 6,
               wrap(d, summ, font(SANS, 18), gw - 36),
               font(SANS, 18), MUTED, 24)

# ---------- lower strip: tech + Japan ----------
sy = 812
for j, (kick, head, summ, key) in enumerate([
        ("TECH", "OpenAI countersues Apple",
         "It accuses Apple of pressuring vendors.",
         "tech"),
        ("JAPAN", "Births rise for the first time",
         "Japan's first annual rise in 11 years.",
         "japan")]):
    cx = gx0 + j * (gw + gap)
    col = ACCENTS[key]
    d.rectangle([cx, sy, cx + gw, sy + 104], fill=PANEL, outline=RULE, width=2)
    d.rectangle([cx, sy, cx + gw, sy + 6], fill=col)
    tx, ty = cx + 18, sy + 16
    ty = kicker(d, tx, ty, kick, font(SANS_B, 17), col)
    ty = draw_lines(d, tx, ty + 2,
                    wrap(d, head, font(SERIF_B, 25), gw - 36),
                    font(SERIF_B, 25), INK, 31)
    draw_lines(d, tx, ty + 4,
               wrap(d, summ, font(SANS, 17), gw - 36),
               font(SANS, 17), MUTED, 22)

# ---------- footer ----------
fy = 928
d.rectangle([0, fy, W, H], fill=NAVY)
d.text((24, fy + 12), "ALSO TODAY",
       font=font(SANS_B, 19), fill=GOLD)
d.text((24, fy + 38),
       "OPEC+ leans to holding oil output steady  •  Switzerland votes on easing arms-export rules",
       font=font(SANS, 19), fill=(255, 255, 255))
d.text((24, fy + 62),
       "El Niño floods force evacuations in Peru and Ecuador",
       font=font(SANS, 19), fill=(255, 255, 255))
d.text((W - 24, fy + 62), "29 NOV 2026", font=font(SANS_B, 19),
       fill=GOLD, anchor="ra")

img.save("/home/hatch/workspace/makefun-pick1/news-image-20261129/entry.png")
print("saved")
