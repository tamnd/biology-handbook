"""F9, Chapter 4, fig:f9-04-summary. The six stops of the chapter in six small pictures."""

from _f9_04 import CODE, bars, box, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

W, H = 1.7, 1.12
DARK = {19, 27, 36, 45, 48, 49, 51, 54}
SOFT = tint("accent", 0.8)


@figure("f9-04-summary", size=(w(1), 3.4), panels=6, cols=3, aspect="equal", alt="Six small pictures. One: a sheet of grey bars with one word in the margin, 1753. Two: sixty "
             "squares, eight of them dark. Three: a tree between two boxes, the Governor and the Saramaka. Four: "
             "three boxes joined by arrows, from Malayalam to Latin. Five: a label that is mostly empty, 13 of "
             "100. Six: a ballot box, 351 yes and 205 no.")
def summary(a, b, c, d, e, f):
    for q in (a, b, c, d, e, f):
        q.view(0, W, 0, H)
    # one: the word in the margin
    rect(a, 0.12, 0.06, 1.58, 1.08, color="muted")
    a.segment((0.62, 0.12), (0.62, 1.02), color="light", width=0.6)
    bars(a, 0.72, 1.48, 0.94, 5, step=0.1)
    bars(a, 0.72, 1.48, 0.36, 3, step=0.1)
    rect(a, 0.18, 0.72, 0.56, 0.88, fill=SOFT, color="accent", width=1.2)
    a.segment((0.25, 0.8), (0.49, 0.8), color="accent", width=2.0)
    words(a, 0.37, 0.3, ["1753"], color="ink")
    a.caption = "a word in the margin"
    # two: the sixty texts
    for k in range(60):
        x, y = 0.12 + 0.148 * (k % 10), 0.88 - 0.148 * (k // 10)
        rect(b, x, y, x + 0.115, y + 0.115, fill="accent" if k + 1 in DARK else "white",
             color="accent" if k + 1 in DARK else "light", width=0.7)
    b.caption = "8 of 60 texts"
    # three: the tree between two memories
    c.segment((0.85, 0.52), (0.85, 0.74), color="ink", width=2.0)
    for dx, dy, r in ((-0.14, 0.78, 0.13), (0.14, 0.78, 0.13), (0, 0.9, 0.15)):
        c.circle((0.85 + dx, dy), r, color="ink", width=0.8, fill=tint("accent", 0.6))
    c.segment((0.52, 0.52), (1.18, 0.52), color="muted", width=0.8)
    box(c, 0.4, 0.2, 0.76, 0.36, ["the", "Governor"])
    box(c, 1.3, 0.2, 0.76, 0.36, ["the", "Saramaka"])
    c.caption = "two memories"
    # four: three languages
    for k, name in enumerate(("Malayalam", "Portuguese", "Latin")):
        y = 0.96 - 0.4 * k
        box(d, 0.85, y, 0.94, 0.24, [name], color="accent" if k == 0 else "ink", fill=SOFT if k == 0 else "white")
        if k < 2:
            d.arrow((0.85, y - 0.13), (0.85, y - 0.27), color="ink", width=1.1)
    d.caption = "three languages"
    # five: the label
    rect(e, 0.16, 0.16, 1.54, 1.0, color="ink")
    words(e, 0.24, 0.84, ["plant"], pos="right")
    e.segment((0.68, 0.8), (1.4, 0.8), color="muted", width=2.2)
    for y, name in ((0.58, "place"), (0.32, "collector")):
        words(e, 0.24, y, [name], pos="right")
        e.segment((0.86, y - 0.06), (1.44, y - 0.06), color="light", width=0.8, dash="dashed")
    e.caption = "13 of 100 name a collector"
    # six: the ballot box
    rect(f, 0.45, 0.08, 1.25, 0.68, color="ink")
    f.segment((0.68, 0.68), (1.02, 0.68), color="ink", width=2.6)
    rect(f, 0.74, 0.68, 0.96, 0.98, fill=SOFT, color="accent", width=1.0)
    words(f, 0.85, 0.38, ["351 yes", "205 no"], color="ink", step=0.17)
    f.caption = "Madrid, 2024"
