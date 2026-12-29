"""E4, Chapter 15, fig:e4-15-horse-bush (04-horses-are-a-bush.md). Twelve genera of horses as bars in time. The ranges are those of the
Florida Museum, "Fossil Horses" (flmnhfossilhorses). The dashed twigs are a sketch."""

from _e4_15 import box, line, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.6
LOW, TALL = tint("plastid", 0.45), tint("rna", 0.45)
TOP, STEP, HIGH = 3.44, 0.245, 0.15
BARS = {                       # row, first, last, low teeth?, the side of the name
    "Megahippus": (0, 15, 11, True, "right"),
    "Hypohippus": (1, 17, 11, True, "right"),
    "Orohippus": (2, 52, 45, True, "right"),
    "Hyracotherium": (3, 55, 45, True, "right"),
    "Mesohippus": (4, 37, 32, True, "under"),
    "Miohippus": (5, 32, 25, True, "in"),
    "Parahippus": (6, 24, 17, True, "left"),
    "Neohipparion": (7, 16, 5, False, "in"),
    "Merychippus": (8, 17, 11, False, "left"),
    "Dinohippus": (9, 13, 5, False, "left"),
    "Hippidion": (10, 2, 0.01, False, "left"),
    "Equus": (11, 5, 0, False, "left"),
}
TWIGS = [("Hyracotherium", 52, "Orohippus"), ("Hyracotherium", 45, "Mesohippus"), ("Mesohippus", 32, "Miohippus"), ("Miohippus", 25, "Hypohippus"), ("Hypohippus", 15, "Megahippus"),
         ("Miohippus", 25, "Parahippus"), ("Parahippus", 17, "Merychippus"), ("Merychippus", 16, "Neohipparion"), ("Merychippus", 13, "Dinohippus"), ("Dinohippus", 5, "Hippidion"), ("Dinohippus", 5, "Equus")]


def xt(t):
    return 0.18 + (56 - t) * 0.0882


def yr(row):
    return TOP - STEP * row


@figure("e4-15-horse-bush", size=(W, H), aspect="equal",
        alt="Twelve bars on a time axis from 56 million years ago to today: Hyracotherium 55 to 45, Orohippus 52 to 45, Mesohippus 37 to 32, Miohippus 32 to 25, Parahippus 24 to 17, Hypohippus 17"
            " to 11, Megahippus 15 to 11, Merychippus 17 to 11, Neohipparion 16 to 5, Dinohippus 13 to 5, Hippidion 2 to 0.01, Equus 5 to today. One colour marks low teeth, another tall teeth."
            " Dashed lines join the bars like twigs. Between 13 and 11 five bars lie one above the other. Only one reaches the right edge.")
def horse_bush(c):
    c.view(0, W, 0, H)
    base = 0.52
    c.polygon([(xt(13), base), (xt(11), base), (xt(11), TOP + 0.12), (xt(13), TOP + 0.12)], fill=tint("ink", 0.90), color=None)
    for a, t, b in TWIGS:
        ra, rb, start = BARS[a][0], BARS[b][0], BARS[b][1]
        pts = [(xt(t), yr(ra)), (xt(t), yr(rb))]
        if abs(t - start) > 0.01:
            pts.append((xt(start), yr(rb)))
        line(c, *pts, color="muted", width=0.8, dash="dashed")
    for name, (row, first, last, low, side) in BARS.items():
        y = yr(row)
        box(c, xt(first), y - HIGH / 2, xt(last), y + HIGH / 2, LOW if low else TALL, width=0.6)
        word = rf"\textit{{{name}}}"
        if side == "right":
            say(c, xt(last) + 0.05, y, word, pos="right")
        elif side == "left":
            say(c, xt({"Parahippus": 25, "Hippidion": 5}.get(name, first)) - 0.05, y, word, pos="left")
        elif side == "under":
            say(c, xt(first) - 0.05, y - 0.13, word, pos="left")
        else:
            say(c, xt((first + last) / 2), y, word)
    line(c, (xt(56), base), (xt(0) + 0.02, base), width=0.7)
    for t in (50, 40, 30, 20, 10, 0):
        line(c, (xt(t), base), (xt(t), base - 0.05), width=0.7)
        say(c, xt(t), base - 0.15, "today" if t == 0 else str(t))
    say(c, xt(28), 0.13, "million years ago")
    for y, fill, words in ((1.42, LOW, "low cheek teeth"), (1.14, TALL, "tall cheek teeth")):
        box(c, 0.35, y - HIGH / 2, 0.70, y + HIGH / 2, fill, width=0.6)
        say(c, 0.78, y, words, pos="right")
