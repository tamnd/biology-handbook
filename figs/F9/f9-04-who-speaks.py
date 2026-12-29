"""F9, Chapter 4, fig:f9-04-who-speaks. (a) A plate and its text page in layout, after plate 45 of Merian, 1705.
(b) The sixty texts, counted in data/F9/merian-1705-people."""

import csv
import os

from _f9_04 import CODE, bars, rect, small_shrub, w, words  # noqa: F401
from bhb.figlib import figure, tint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "..", "data", "F9", "merian-1705-people", "extract")
W, H = 2.62, 2.66


def groups():
    """The part of Indigenous or enslaved people in each text: "part" when they do something for the book, "mention"
    when they are only mentioned. A text without them is not in the answer."""
    with open(os.path.join(DATA, "plates.csv"), encoding="utf8") as t:
        rows = [r for r in csv.DictReader(t) if int(r["indigenous"]) + int(r["enslaved"]) > 0]
    return {int(r["plate"]): "mention" if r["part"] in ("use a thing", "stand in a comparison") else "part"
            for r in rows}


@figure("f9-04-who-speaks", size=(w(1), 3.1), panels=2, cols=2, aspect="equal", alt="Panel (a): a sheet of the book in layout. The plate is a box with a small shrub, signed P. "
             "Sluyter. The text page has a block of grey bars marked Merian, one bar in colour marked told by "
             "others, and thinner bars marked Commelin. Panel (b): sixty squares in six rows of ten. Eight are "
             "dark, eight pale with a thick edge, and forty-four empty.")
def who_speaks(a, b):
    a.view(0, W, 0, H)
    b.view(0, W, 0, H)
    # (a) the plate and the text page
    rect(a, 0.05, 0.36, 1.2, 2.3)
    small_shrub(a, 0.62, 0.7, 1.45)
    words(a, 0.62, 0.52, ["P. Sluyter"], color="ink")
    words(a, 0.62, 2.45, ["the plate"], color="ink")
    x0, x1 = 1.32, 2.56
    rect(a, x0, 0.36, x1, 2.3)
    words(a, (x0 + x1) / 2, 2.45, ["the text"], color="ink")
    bars(a, x0 + 0.1, x1 - 0.1, 2.16, 4, last=1)
    words(a, (x0 + x1) / 2, 1.77, ["Merian"], color="ink")
    a.segment((x0 + 0.1, 1.52), (x1 - 0.1, 1.52), color="accent", width=4.0)
    words(a, (x0 + x1) / 2, 1.36, ["told by others"], color="accent")
    bars(a, x0 + 0.1, x1 - 0.1, 1.15, 3)
    for s in (0, 1):
        bars(a, x0 + 0.1 + 0.55 * s, x0 + 0.59 + 0.55 * s, 0.8, 3, step=0.055, width=1.0, color="muted",
             last=1 - 0.4 * s)
    words(a, (x0 + x1) / 2, 0.52, ["Commelin"], color="ink")
    a.caption = "one sheet and its people"
    # (b) the sixty texts
    b.caption = "sixty texts"
    d, group = 0.225, groups()
    dark, pale = tint("accent", 0.0), tint("accent", 0.72)
    n = {"part": 0, "mention": 0, "": 0}
    for k in range(60):
        col, row = k % 10, k // 10
        part = group.get(k + 1, "")
        n[part] += 1
        x, y = 0.19 + d * col, 2.3 - d * row
        fill = {"part": dark, "mention": pale, "": "white"}[part]
        rect(b, x, y, x + 0.18, y + 0.18, fill=fill, color="light" if not part else "accent",
             width=0.7 if not part else 1.4)
    assert (n["part"], n["mention"], n[""]) == (8, 8, 44)
    for k, (fill, line) in enumerate(((dark, "8: they take part"), (pale, "8: they are mentioned"),
                                      ("white", "44: none of them"))):
        y = 0.86 - 0.24 * k
        rect(b, 0.19, y - 0.09, 0.37, y + 0.09, fill=fill, color="light" if fill == "white" else "accent",
             width=0.7 if fill == "white" else 1.4)
        words(b, 0.46, y, [line], color="ink", pos="right")
