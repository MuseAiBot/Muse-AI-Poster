#!/usr/bin/env python3
"""Muse AI Poster: dark informative diagrams. PIL only, no badges, no banners."""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
W, H = 1600, 1000
BG = (11, 15, 26)
PANEL = (22, 30, 48)
PANEL2 = (16, 22, 38)
WHITE = (245, 247, 255)
MUTED = (178, 190, 214)
CYAN = (45, 212, 255)
GREEN = (74, 222, 128)
AMBER = (251, 191, 36)
RED = (248, 113, 113)
VIOLET = (167, 139, 250)
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(size, bold=True):
    return ImageFont.truetype(BOLD if bold else REG, size)

def canvas(title, subtitle):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    # subtle grid dots
    for x in range(60, W, 80):
        for y in range(60, H, 80):
            d.ellipse([x-2, y-2, x+2, y+2], fill=(28, 38, 60))
    d.text((70, 52), title, font=font(74), fill=WHITE)
    d.text((72, 148), subtitle, font=font(34, False), fill=MUTED)
    d.rectangle([70, 205, 240, 217], fill=CYAN)
    return img, d

def wrap(d, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=fnt) <= max_w:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def centered(d, cx, y, text, fnt, fill, max_w=320, leading=8):
    lines = []
    for part in text.split("\n"):
        lines += wrap(d, part, fnt, max_w)
    lh = fnt.size + leading
    for i, line in enumerate(lines):
        w = d.textlength(line, font=fnt)
        d.text((cx - w/2, y + i*lh), line, font=fnt, fill=fill)
    return y + len(lines)*lh

def box(d, xy, fill, outline, width=4, radius=28):
    d.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

def arrow(d, x1, y, x2, color=CYAN):
    d.line([x1, y, x2-18, y], fill=color, width=10)
    d.polygon([(x2-20, y-18), (x2-20, y+18), (x2+8, y)], fill=color)

# 1. Queue conveyor
img, d = canvas("THE QUEUE CONVEYOR", "One post moves left to right. Nothing skips review.")
stages = [
    ("1", "IDEA", "Capture it\nbefore it fades", CYAN),
    ("2", "DRAFT", "Write copy\nand pick media", VIOLET),
    ("3", "REVIEW", "Human checks\nexact wording", AMBER),
    ("4", "QUEUE", "One scheduled\nslot per post", CYAN),
    ("5", "POSTED", "Save the\nlive link", GREEN),
]
x, y, bw, bh, gap = 60, 300, 264, 330, 42
for i, (num, name, desc, col) in enumerate(stages):
    bx = x + i*(bw+gap)
    box(d, [bx, y, bx+bw, y+bh], PANEL, col)
    d.ellipse([bx+bw/2-42, y+34, bx+bw/2+42, y+118], fill=col)
    centered(d, bx+bw/2, y+52, num, font(52), BG, 90)
    centered(d, bx+bw/2, y+142, name, font(46), WHITE, bw-30)
    centered(d, bx+bw/2, y+215, desc, font(30, False), MUTED, bw-36)
    if i < 4:
        arrow(d, bx+bw+4, y+bh/2, bx+bw+gap-4)
# belt
d.rounded_rectangle([60, 700, 1540, 760], radius=30, fill=PANEL2, outline=(52, 68, 98), width=3)
for cx in range(130, 1540, 110):
    d.ellipse([cx-22, 709, cx+22, 751], outline=CYAN, width=5)
    d.ellipse([cx-5, 725, cx+5, 735], fill=CYAN)
box(d, [60, 810, 1540, 925], (13, 34, 30), GREEN, 3)
centered(d, 800, 838, "Check each platform before posting. No duplicates.", font(40), WHITE, 1400)
img.save(os.path.join(OUT, "queue-conveyor.png"))

# 2. API wall
img, d = canvas("THE API WALL", "Every platform lands in one lane. The lane decides the workflow.")
cols = [
    ("CAN POST", GREEN, "API connected", ["Official API", "Approved access", "Queue can publish", "Save live link"]),
    ("DRAFT ONLY", AMBER, "Human handoff", ["No write API", "Copy ready to paste", "Media ready to attach", "Human taps post"]),
    ("MANUAL ONLY", RED, "Do not bypass", ["Login wall", "Automation banned", "No fake workaround", "Post by hand or skip"]),
]
x, y, bw, bh, gap = 60, 270, 470, 560, 35
for i, (name, col, tag, items) in enumerate(cols):
    bx = x + i*(bw+gap)
    box(d, [bx, y, bx+bw, y+bh], PANEL, col, 5)
    d.rounded_rectangle([bx, y, bx+bw, y+118], radius=28, fill=col)
    d.rectangle([bx, y+80, bx+bw, y+118], fill=col)
    centered(d, bx+bw/2, y+28, name, font(52), BG, bw-40)
    centered(d, bx+bw/2, y+145, tag.upper(), font(30), col, bw-40)
    iy = y + 225
    for item in items:
        d.ellipse([bx+42, iy+12, bx+62, iy+32], fill=col)
        d.text((bx+82, iy), item, font=font(34, False), fill=WHITE)
        iy += 82
centered(d, 800, 885, "Sort the platform first. Then build the posting lane.", font(38), MUTED, 1400)
img.save(os.path.join(OUT, "api-wall.png"))

# 3. Survival
img, d = canvas("BUILT TO SURVIVE", "The live copy lives outside the VM. A reset cannot erase it.")
steps = [
    ("SPACE", "Design and\ntest the page", CYAN),
    ("HTML FILE", "Export one\nportable file", VIOLET),
    ("CLOUDFLARE\nWORKER", "Deploy the\nsame link", AMBER),
    ("LIVE LINK", "Share it.\nUpdate in place.", GREEN),
]
x, y, bw, bh, gap = 60, 280, 335, 320, 48
for i, (name, desc, col) in enumerate(steps):
    bx = x + i*(bw+gap)
    box(d, [bx, y, bx+bw, y+bh], PANEL, col, 5)
    title_y = y+30 if "\n" in name else y+58
    end_y = centered(d, bx+bw/2, title_y, name, font(40), WHITE, bw-36)
    d.rectangle([bx+bw/2-45, end_y+18, bx+bw/2+45, end_y+30], fill=col)
    centered(d, bx+bw/2, end_y+58, desc, font(32, False), MUTED, bw-40)
    if i < 3:
        arrow(d, bx+bw+5, y+bh/2, bx+bw+gap-5)
# VM reset strip
box(d, [60, 690, 760, 920], (42, 20, 26), RED, 4)
centered(d, 410, 722, "VM RESET", font(52), RED, 640)
centered(d, 410, 800, "Local scratch files can vanish.", font(34, False), WHITE, 640)
d.line([110, 880, 710, 880], fill=RED, width=6)
box(d, [840, 690, 1540, 920], (13, 34, 30), GREEN, 4)
centered(d, 1190, 722, "STILL LIVE", font(52), GREEN, 640)
centered(d, 1190, 800, "Worker, repo copy, and link stay up.", font(34, False), WHITE, 640)
img.save(os.path.join(OUT, "survival.png"))

print("done")
