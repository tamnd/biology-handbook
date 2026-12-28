"""F12, Chapter 15, fig:f12-15-four-ages (section 5). One person at four ages with the same row of cards. Which cards are in use is an invented example."""

from _f12_15 import DARK, GREY, PALE, RED, SHADE, bust, head, say, w
from bhb.figlib import figure

W, H = w(1), 2.46
AGES = [("5", "milk teeth", 0.56, dict(hair="short", hue=DARK), (0, 1, 4, 5)),
        ("15", "fast growth", 0.70, dict(hair="long", hue=DARK), (1, 2, 5, 6)),
        ("50", "first grey hair", 0.70, dict(hair="long", hue=GREY, lines=True), (2, 4, 7, 9)),
        ("80", "white hair", 0.70, dict(hair="bun", hue=PALE, lines=True, glasses=True), (3, 4, 8, 9))]


@figure("f12-15-four-ages", size=(W, H), aspect="equal",
        alt="The same woman at 5, 15, 50 and 80 years: a child, a teenager with long dark hair, a woman with grey in the hair, and an old woman with white hair and glasses. Under each head lies "
            "the same row of ten cards. Other cards of the row are filled at each age.")
def ages(c):
    c.view(0, W, 0, H)
    for i, (age, words, s, kw, on) in enumerate(AGES):
        x = 0.66 + 1.32 * i
        head(c, x, H - 0.13, age)
        bust(c, x, 1.62 if s > 0.65 else 1.50, s, shirt=SHADE, brow=2.0, **kw)
        for j in range(10):
            u, v = x - 0.36 + 0.18 * (j % 5), 0.66 - 0.21 * (j // 5)
            lit = j in on
            c.polygon([(u - 0.06, v - 0.085), (u + 0.06, v - 0.085), (u + 0.06, v + 0.085), (u - 0.06, v + 0.085)], fill=RED if lit else "white", color="ink" if lit else "muted", width=0.8)
            if lit:
                c.circle((u, v), 0.02, fill="ink", color=None)
        say(c, x, 0.16, words)
        if i:
            c.segment((x - 0.66, 0.08), (x - 0.66, H - 0.08), color="light", width=0.8)
