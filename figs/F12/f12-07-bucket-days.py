"""F12, Chapter 7, fig:f12-07-bucket-days (04-a-life-in-a-bucket.md). From the egg to the wing, in five pictures of a bucket."""

from _f12_07 import RED, larva, mosquito, oval, pail, pupa, put, w
from bhb.figlib import figure

PANELS = 5
W, H = 1.0, 1.72
SURF = 1.08


def base(c):
    c.view(0, W, 0, H)
    pail(c, W / 2, 0.03, 0.96, 1.40, water=0.75, cut=True)
    return 0.03 + 1.40 * 0.75


def eggs(c, color, y0):
    for i, (dx, dy) in enumerate(((0.035, 0.03), (0.045, 0.085), (0.03, 0.14), (0.085, 0.055), (0.085, 0.115))):
        c.polygon(oval(0.055 + dx, y0 + dy, 0.030, 0.017, 70), fill=color, color="ink", width=0.5)


@figure("f12-07-bucket-days", size=(w(1), 2.15), panels=5, cols=5, aspect="equal", share=True,
        alt="Five panels, each a bucket cut open, with water. a, day 0: dark eggs on the wall at the water line, and one tiny larva. b, day 2: small "
            "larvae hang head down from the surface. c, day 5: larger larvae. d, day 7: two pupae shaped like commas. e, day 8 to 9: an empty skin "
            "floats, and a mosquito stands beside it.")
def days(a, b, c, d, e):
    s = [base(x) for x in (a, b, c, d, e)][0]
    eggs(a, RED, s - 0.03)
    larva(a, 0.52, s, 0.20, color=RED, k=0.6)
    a.caption = "day 0"
    for x in (0.20, 0.45, 0.70):
        larva(b, x, s, 0.42, 1, color=RED, k=0.8)
    b.caption = "day 2"
    for x in (0.20, 0.57):
        larva(c, x, s, 0.86, 1, color=RED)
    c.caption = "day 5"
    for x in (0.27, 0.63):
        pupa(d, x, s, 0.62, 1, color=RED)
    d.caption = "day 7"
    pupa(e, 0.19, s, 0.36, 1, color="white", k=0.8)
    mosquito(e, put(0.60, s + 0.195, 0.62, 0), 0.9, tone=RED)
    e.caption = "day 8 to 9"
