"""A2, Chapter 9, fig:a2-09-opening-plate (index.md). One tube of blood that stands in a rack, at three times."""

from _a2_09 import BLOOD, PALE, PLASMA, clock, lead, say, tube, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
Y, TALL, WIDE = 0.42, 1.78, 0.50


@figure("a2-09-opening-plate", size=(W, H), aspect="equal",
        alt="A rack on a laboratory bench holds three tubes of the same blood, each with a clock above it. At ten o'clock the tube is red from top to bottom. At eleven "
            "o'clock a narrow band at the top is clear and yellow. The next morning the upper half is clear and yellow, a thin pale line lies below it, and the lower "
            "half is dark red.")
def plate(c):
    c.view(0, W, 0, H)
    c.segment((0.05, 0.28), (W - 0.05, 0.28), color="ink", width=1.6)
    dark = tint("energy", 0.08)
    xs = (0.72, 2.12, 3.52)
    stacks = ([(TALL, BLOOD)], [(TALL - 0.20, BLOOD), (0.20, PLASMA)], [(0.80, dark), (0.045, "white"), (TALL - 0.845, PLASMA)])
    for y in (0.62, 1.62):
        c.polygon([(0.18, y), (4.06, y), (4.06, y + 0.09), (0.18, y + 0.09)], fill=PALE, color="muted", width=0.8)
    for x in (0.18, 4.06):
        c.segment((x, 0.28), (x, 1.80), color="muted", width=2.6)
    for x, layers, words, (h, m) in zip(xs, stacks, ("10:00", "11:00", "the next morning"), ((10, 0), (11, 0), (8, 0)), strict=True):
        tube(c, x, Y, WIDE, layers)
        clock(c, x, 3.02, 0.25, h, m)
        say(c, x, 2.64, words)
    c.segment((3.27, Y + 0.80), (3.77, Y + 0.80), color="ink", width=0.5)
    c.segment((3.27, Y + 0.845), (3.77, Y + 0.845), color="ink", width=0.5)
    for y, ty, words in ((1.95, 2.10, "clear yellow"), (Y + 0.822, 1.28, "pale line"), (0.80, 0.86, "dark red")):
        lead(c, (3.68, y), (4.28, ty))
        say(c, 4.31, ty, words, pos="right")
