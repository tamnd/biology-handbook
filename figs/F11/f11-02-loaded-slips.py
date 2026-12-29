"""F11, Chapter 2, fig:loaded-slips. The mean chance of three groups in the lottery for a scarce medicine in Pennsylvania in
2020, with the weights and in a lot without weights [@white2022]."""

from _f11_02 import CODE, box, mid, tint, w, words  # noqa: F401
from bhb.figlib import figure

GROUPS = [(("great hardship", "in the district"), "41 people", 57, 48), (("essential", "workers"), "19 people", 60, 47),
          (("near the end", "of life"), "8 people", 26, 42)]
X0, UNIT = 1.5, 3.6 / 70


@figure("f11-02-loaded-slips", size=(w(1), 3.3), aspect="equal",
        alt="Bars for three groups of patients, with the chance to get the medicine in percent, on a scale from 0 to 70. "
            "Great hardship in the district, 41 people: 57 with the weights, 48 without. Essential workers, 19 people: "
            "60 with the weights, 47 without. Near the end of life, 8 people: 26 with the weights, 42 without.")
def loaded_slips(c):
    for v in range(10, 71, 10):
        c.segment((X0 + v * UNIT, 0.45), (X0 + v * UNIT, 2.88), color=tint("muted", 0.6), width=0.5)
    for k, (name, people, with_, without) in enumerate(GROUPS):
        y = 2.72 - 0.79 * k
        words(c, 0.0, y - 0.06, (*name, people))
        box(c, X0, y - 0.28, X0 + with_ * UNIT, y, fill=tint("series1", 0.6))
        box(c, X0, y - 0.56, X0 + without * UNIT, y - 0.28, fill=tint("muted", 0.65))
        mid(c, X0 + with_ * UNIT - 0.15, y - 0.14, str(with_))
        mid(c, X0 + without * UNIT - 0.15, y - 0.42, str(without))
    c.segment((X0, 0.45), (X0, 2.88), color="ink", width=1.0)
    c.segment((X0, 0.45), (X0 + 70 * UNIT, 0.45), color="ink", width=1.0)
    for v in range(0, 71, 10):
        mid(c, X0 + v * UNIT, 0.33, str(v))
    mid(c, X0 + 35 * UNIT, 0.12, "chance to get the medicine, in percent")
    for x, col, k, name in ((1.5, "series1", 0.6, "with the weights"), (3.2, "muted", 0.65, "a lot without weights")):
        box(c, x, 3.03, x + 0.2, 3.19, fill=tint(col, k), width=0.8)
        words(c, x + 0.24, 3.11, name)
