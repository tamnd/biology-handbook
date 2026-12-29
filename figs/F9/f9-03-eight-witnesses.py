"""F9, Chapter 3, fig:f9-03-eight-witnesses. The five papers of 1677, from Dobell 1932, pages 173 to 177."""

from _f9_03 import CODE, box, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

ROWS = [("18 May", ["Haan", "Cordes"], 10000, "10,000"), ("2 June", ["Gordon"], 20000, "20,000"),
        ("13 August", ["Hodenpijl"], 30000, "30,000"),
        ("21 August", ["Boogert", "Poitevin", "van der Burch"], 45000, "45,000"), ("30 August", ["Petrie"], None, "")]
assert sum(len(r[1]) for r in ROWS) == 8
BOX, X0, BAR0, UNIT = 2.62, 2.35, 10.85, 3.5 / 45000


@figure("f9-03-eight-witnesses", size=(w(1), 2.75), aspect="equal",
        alt="Five rows with a date, names in equal boxes and a bar. 18 May, Haan and Cordes, 10,000. 2 June, "
            "Gordon, 20,000. 13 August, Hodenpijl, 30,000. 21 August, Boogert, Poitevin and van der Burch, "
            "45,000. 30 August, Petrie, no bar, but in red: vinegar, no motion.")
def witnesses(c):
    c.view(0, 15.87, 0, 8.25)
    words(c, 13.1, 7.8, ["animals in one millet seed"])
    for k, (day, names, n, label) in enumerate(ROWS):
        y = 6.75 - 1.45 * k
        words(c, 1.2, y, [day], color="ink")
        for i, name in enumerate(names):
            box(c, X0 + BOX / 2 + i * (BOX + 0.14), y, BOX, 0.95, [name], color="ink", width=1.1)
        if n:
            rect(c, BAR0, y - 0.3, BAR0 + UNIT * n, y + 0.3, fill=tint("ink", 0.55), width=0.8)
            words(c, BAR0 + UNIT * n + 0.72, y, [label], color="ink")
        else:
            words(c, 12.6, y, ["vinegar: no motion"], color="accent")
    c.segment((BAR0, 0.35), (BAR0, 7.35), color="ink", width=1.0)
