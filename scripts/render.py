#!/usr/bin/env python3
"""Render: useless alarm clock vs impossibly sleepy orange cat. No text."""
import math, os
from PIL import Image, ImageDraw

S = 2
W = H = 1024 * S
INK = (40, 34, 52)
def sc(v): return v * S
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def pts(p): return [(sc(x), sc(y)) for x, y in p]

img = Image.new("RGB", (W, H), (30, 36, 72))
d = ImageDraw.Draw(img, "RGBA")

# night room wall + floor
for y in range(0, 800, 4):
    t = y / 800
    d.rectangle(box(0, y, 1024, y + 4),
                fill=(int(30 + 22 * t), int(36 + 24 * t), int(72 + 34 * t)))
d.rectangle(box(0, 800, 1024, 1024), fill=(74, 54, 84))
# window with moon + stars (top right, quiet)
d.rounded_rectangle(box(742, 52, 962, 272), radius=sc(18), fill=(18, 24, 58),
                    outline=(120, 110, 160), width=sc(8))
d.line([sc(852), sc(52), sc(852), sc(272)], fill=(120, 110, 160), width=sc(7))
d.ellipse(box(884, 84, 940, 140), fill=(252, 232, 160))
d.ellipse(box(864, 74, 922, 132), fill=(18, 24, 58))
for (x, y) in [(782, 96), (816, 150), (776, 206), (906, 196), (800, 240)]:
    for a in (0, 90):
        d.line([sc(x - 9 * math.cos(math.radians(a))), sc(y - 9 * math.sin(math.radians(a))),
                sc(x + 9 * math.cos(math.radians(a))), sc(y + 9 * math.sin(math.radians(a)))],
               fill=(255, 244, 190), width=sc(5))

CAT = (244, 158, 74); CAT_D = (214, 118, 48); CREAM = (255, 238, 214); PINK = (248, 150, 160)

# --- bed: mattress, blanket, huge pillow ---
d.rounded_rectangle(box(330, 742, 1004, 900), radius=sc(36), fill=(96, 140, 196),
                    outline=INK, width=sc(8))
d.rounded_rectangle(box(330, 742, 1004, 806), radius=sc(32), fill=(126, 172, 224))
for x in range(400, 990, 92):  # blanket stars pattern (dots)
    d.ellipse(box(x, 836, x + 22, 858), fill=(160, 200, 240))
d.rounded_rectangle(box(560, 560, 990, 782), radius=sc(70), fill=(250, 244, 232),
                    outline=INK, width=sc(8))
d.rounded_rectangle(box(588, 588, 962, 754), radius=sc(56), outline=(224, 210, 188), width=sc(6))

# --- CAT: enormous, curled, blissfully asleep on pillow ---
# tail draped over pillow edge
d.line(pts([(620, 720), (540, 790), (548, 872)]), fill=CAT, width=sc(56), joint="curve")
for p in [(620, 720), (540, 790), (548, 872)]:
    d.ellipse(box(p[0] - 28, p[1] - 28, p[0] + 28, p[1] + 28), fill=CAT)
for (x, y) in [(566, 762), (542, 826)]:
    d.line([sc(x - 20), sc(y - 8), sc(x + 18), sc(y + 14)], fill=CAT_D, width=sc(11))
d.ellipse(box(512, 848, 584, 902), fill=CAT, outline=INK, width=sc(6))
# body loaf
d.ellipse(box(540, 470, 986, 800), fill=CAT, outline=INK, width=sc(8))
d.ellipse(box(640, 640, 920, 792), fill=CREAM)  # belly
for (x, y, a) in [(610, 540, 40), (900, 530, -40), (950, 640, -70)]:
    d.line([sc(x), sc(y), sc(x + 46 * math.cos(math.radians(a))),
            sc(y + 46 * math.sin(math.radians(a)))], fill=CAT_D, width=sc(13))
# tucked front paws under chin
d.ellipse(box(664, 726, 786, 792), fill=CAT, outline=INK, width=sc(6))
d.ellipse(box(780, 726, 902, 792), fill=CAT, outline=INK, width=sc(6))
for cx in (725, 841):
    for dx in (-22, 22):
        d.line([sc(cx + dx), sc(744), sc(cx + dx), sc(772)], fill=CAT_D, width=sc(7))
# head resting sideways, cheek squished on pillow
d.polygon(pts([(612, 520), (622, 392), (716, 466)]), fill=CAT, outline=INK)
d.polygon(pts([(638, 492), (644, 424), (694, 466)]), fill=PINK)
# far ear flopped DOWN over eye like an earmuff/blindfold (the gag)
d.ellipse(box(560, 440, 986, 748), fill=CAT, outline=INK, width=sc(8))
for dx in (-52, 0, 52):
    d.line([sc(773 + dx), sc(462), sc(773 + dx), sc(516)], fill=CAT_D, width=sc(12))
d.ellipse(box(668, 600, 878, 728), fill=CREAM)  # muzzle
# closed blissful eyes (happy arcs)
d.arc(box(628, 540, 716, 606), start=15, end=165, fill=INK, width=sc(12))
d.arc(box(830, 540, 918, 606), start=15, end=165, fill=INK, width=sc(12))
# flopped ear covering top of head sideways
flop = [(846, 470), (958, 420), (990, 512), (902, 560), (838, 534)]
d.polygon(pts(flop), fill=CAT_D, outline=INK)
d.line(pts(flop + [flop[0]]), fill=INK, width=sc(7), joint="curve")
d.polygon(pts([(884, 486), (946, 458), (958, 508), (902, 532)]), fill=PINK)
# nose + content smile + drool bubble
d.polygon(pts([(750, 626), (796, 626), (773, 652)]), fill=PINK, outline=INK)
d.arc(box(706, 636, 773, 700), start=20, end=130, fill=INK, width=sc(9))
d.arc(box(773, 636, 840, 700), start=50, end=160, fill=INK, width=sc(9))
d.ellipse(box(806, 676, 872, 742), fill=(170, 220, 250, 170), outline=(120, 180, 230), width=sc(5))
d.ellipse(box(822, 688, 846, 712), fill=(255, 255, 255, 200))
for (x0, y0, x1, y1) in [(664, 640, 566, 624), (664, 664, 572, 672),
                          (882, 640, 958, 622), (882, 664, 952, 674)]:
    d.line([sc(x0), sc(y0), sc(x1), sc(y1)], fill=(255, 255, 255), width=sc(6))
d.ellipse(box(596, 610, 668, 652), fill=(248, 150, 160, 130))
d.ellipse(box(878, 610, 950, 652), fill=(248, 150, 160, 130))
# sleep bubbles rising (no letters)
for (x, y, r) in [(640, 392, 20), (596, 330, 28), (548, 256, 38)]:
    d.ellipse(box(x - r, y - r, x + r, y + r), fill=(190, 225, 255, 90),
              outline=(190, 225, 255, 190), width=sc(5))
    d.ellipse(box(x - r // 2, y - r // 2, x - r // 6, y - r // 6), fill=(255, 255, 255, 180))

# --- ALARM CLOCK: small, frantic, throwing everything at it ---
# nightstand
d.rounded_rectangle(box(56, 756, 420, 800), radius=sc(14), fill=(120, 82, 58),
                    outline=INK, width=sc(7))
d.rectangle(box(84, 800, 124, 964), fill=(96, 64, 46), outline=INK, width=sc(5))
d.rectangle(box(352, 800, 392, 964), fill=(96, 64, 46), outline=INK, width=sc(5))
# legs mid-jump, one kicking toward cat
d.line(pts([(196, 700), (160, 772)]), fill=INK, width=sc(20), joint="curve")
d.ellipse(box(112, 758, 196, 798), fill=(214, 60, 70), outline=INK, width=sc(6))
d.line(pts([(292, 696), (404, 650)]), fill=INK, width=sc(20), joint="curve")
d.ellipse(box(392, 612, 478, 656), fill=(214, 60, 70), outline=INK, width=sc(6))
for a in range(0, 360, 60):  # kick impact star (hits nothing)
    d.line([sc(492), sc(634), sc(492 + 26 * math.cos(math.radians(a))),
            sc(634 + 26 * math.sin(math.radians(a)))], fill=(255, 214, 84), width=sc(8))
# body: classic twin-bell clock, tilted with effort
body = Image.new("RGBA", (sc(420), sc(460)), (0, 0, 0, 0))
b = ImageDraw.Draw(body)
def bb(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
# bells
b.ellipse(bb(38, 30, 168, 140), fill=(250, 196, 66, 255), outline=INK + (255,), width=sc(7))
b.ellipse(bb(252, 30, 382, 140), fill=(250, 196, 66, 255), outline=INK + (255,), width=sc(7))
b.line([sc(120), sc(120), sc(160), sc(180)], fill=INK + (255,), width=sc(14))
b.line([sc(300), sc(120), sc(260), sc(180)], fill=INK + (255,), width=sc(14))
# hammer blur between bells
for dx in (-34, 0, 34):
    b.line([sc(210 + dx), sc(150), sc(210 + dx * 2), sc(84)], fill=(200, 205, 220, 160), width=sc(10))
b.ellipse(bb(192, 62, 228, 98), fill=(214, 60, 70, 255), outline=INK + (255,), width=sc(5))
# case + face
b.ellipse(bb(56, 130, 364, 438), fill=(214, 60, 70, 255), outline=INK + (255,), width=sc(8))
b.ellipse(bb(86, 160, 334, 408), fill=(255, 248, 230, 255), outline=INK + (255,), width=sc(6))
for a in range(0, 360, 30):  # hour ticks
    r1, r2 = 104, 118
    b.line([sc(210 + r1 * math.cos(math.radians(a))), sc(284 + r1 * math.sin(math.radians(a))),
            sc(210 + r2 * math.cos(math.radians(a))), sc(284 + r2 * math.sin(math.radians(a)))],
           fill=INK + (255,), width=sc(7))
# hands pointing up = alarm time, spinning
b.line([sc(210), sc(284), sc(210), sc(196)], fill=INK + (255,), width=sc(13))
b.line([sc(210), sc(284), sc(272), sc(232)], fill=(214, 60, 70, 255), width=sc(10))
b.ellipse(bb(196, 270, 224, 298), fill=INK + (255,))
# strained face: squeezed eyes + shouting mouth ON the dial
b.line([sc(130), sc(244), sc(176), sc(266)], fill=INK + (255,), width=sc(11))
b.line([sc(130), sc(288), sc(176), sc(266)], fill=INK + (255,), width=sc(11))
b.line([sc(290), sc(244), sc(244), sc(266)], fill=INK + (255,), width=sc(11))
b.line([sc(290), sc(288), sc(244), sc(266)], fill=INK + (255,), width=sc(11))
b.ellipse(bb(178, 316, 242, 386), fill=(120, 40, 52, 255), outline=INK + (255,), width=sc(6))
b.ellipse(bb(192, 348, 228, 380), fill=(248, 130, 150, 255))
b.ellipse(bb(104, 300, 152, 330), fill=(248, 120, 120, 160))
b.ellipse(bb(268, 300, 316, 330), fill=(248, 120, 120, 160))
body = body.rotate(-9, resample=Image.BICUBIC, expand=True)
img.paste(body, (sc(36), sc(286)), body)
d = ImageDraw.Draw(img, "RGBA")
# ringing motion arcs around bells
for (cx, cy) in [(128, 356), (356, 330)]:
    for r in (86, 118):
        d.arc(box(cx - r, cy - r, cx + r, cy + r), start=150, end=300,
              fill=(255, 214, 84, 220), width=sc(9))
# sweat drops flying off clock
for (x, y) in [(66, 470), (420, 440), (392, 540)]:
    d.polygon(pts([(x, y - 34), (x - 18, y + 12), (x + 18, y + 12)]),
              fill=(140, 205, 250), outline=INK)
    d.ellipse(box(x - 19, y, x + 19, y + 34), fill=(140, 205, 250), outline=INK, width=sc(4))
# arm 1: megaphone aimed at cat
d.line(pts([(356, 560), (446, 520)]), fill=INK, width=sc(20), joint="curve")
d.polygon(pts([(446, 492), (446, 556), (548, 592), (548, 456)]),
          fill=(250, 196, 66), outline=INK)
d.line(pts([(446, 492), (446, 556), (548, 592), (548, 456), (446, 492)]),
       fill=INK, width=sc(7), joint="curve")
d.ellipse(box(528, 452, 568, 596), fill=(214, 60, 70), outline=INK, width=sc(6))
d.ellipse(box(420, 500, 472, 548), fill=(255, 248, 230), outline=INK, width=sc(6))  # hand
# sound waves from megaphone -> cat (bounce off!)
for r in (40, 76, 112):
    d.arc(box(552 - r, 524 - r, 552 + r, 524 + r), start=-55, end=55,
          fill=(255, 170, 80, 255), width=sc(15))
# arm 2: banging a frying pan with a spoon
d.line(pts([(120, 580), (66, 668)]), fill=INK, width=sc(20), joint="curve")
d.ellipse(box(6, 648, 168, 736), fill=(70, 76, 96), outline=INK, width=sc(7))
d.ellipse(box(26, 662, 148, 722), fill=(104, 112, 136))
d.line([sc(150), sc(716), sc(216), sc(764)], fill=INK, width=sc(16))
d.line(pts([(206, 588), (128, 664)]), fill=(190, 140, 90), width=sc(13), joint="curve")
d.ellipse(box(104, 646, 156, 692), fill=(210, 214, 226), outline=INK, width=sc(5))
for a in range(0, 360, 72):
    d.line([sc(96), sc(640), sc(96 + 30 * math.cos(math.radians(a))),
            sc(640 + 30 * math.sin(math.radians(a)))], fill=(255, 214, 84), width=sc(8))
# feather tickling toward cat nose (from clock's other side, on a stick)
d.line(pts([(430, 716), (660, 700)]), fill=(190, 140, 90), width=sc(9), joint="curve")
feather = Image.new("RGBA", (sc(150), sc(70)), (0, 0, 0, 0))
fd = ImageDraw.Draw(feather)
fd.ellipse([sc(6), sc(14), sc(144), sc(56)], fill=(170, 220, 250, 255), outline=INK + (255,), width=sc(5))
for x in range(30, 140, 22):
    fd.line([sc(x), sc(35), sc(x + 16), sc(18)], fill=(110, 170, 220, 255), width=sc(5))
feather = feather.rotate(16, resample=Image.BICUBIC, expand=True)
img.paste(feather, (sc(648), sc(664)), feather)
d = ImageDraw.Draw(img, "RGBA")

out = os.path.join(os.path.dirname(__file__), "..", "assets", "entry.png")
img.resize((1024, 1024), Image.LANCZOS).save(out, optimize=True)
print("wrote", out, os.path.getsize(out))
