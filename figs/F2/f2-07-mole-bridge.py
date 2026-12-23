"""F2, Chapter 7, fig:mole-bridge. The mole as the bridge from a mass you can weigh to a count you cannot see.

Three boxes: mass in grams, amount in moles, number of entities. The molar mass M links mass and moles; the
Avogadro constant links moles and number. You move left to right by dividing, and right to left by multiplying.
"""

from _f2_07 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

BOXES = [
    ("mass\n(grams)", "you weigh it", "water"),
    ("amount\n(moles)", "the chemist's count", "plastid"),
    ("number\nof entities", "too many to count", "signal"),
]

BW, BH = 2.6, 1.7
GAP = 2.4


@figure("f2-07-mole-bridge", size=(w(1), 2.5),
        alt="Three boxes in a row. The left box is mass in grams, marked you weigh it. The middle box is amount in"
            " moles, marked the chemist's count. The right box is number of entities, marked too many to count."
            " Between the mass box and the moles box, an arrow to the right is labelled divide by the molar mass M,"
            " and an arrow to the left is labelled multiply by M. Between the moles box and the number box, an arrow"
            " to the right is labelled multiply by the Avogadro constant, and an arrow to the left is labelled"
            " divide by the Avogadro constant.")
def mole_bridge(c):
    xs = []
    for i, (title, sub, col) in enumerate(BOXES):
        x0 = i * (BW + GAP)
        xs.append(x0)
        c.rounded_rect(x0, 0, x0 + BW, BH, 0.22, fill=tint(col, 0.5), color="ink", width=1.0)
        c.text((x0 + BW / 2, BH / 2 + 0.28), title.replace("\n", " "), pos="center", size="footnotesize")
        c.text((x0 + BW / 2, BH / 2 - 0.42), sub, pos="center", size="footnotesize")

    links = [("$\\div M$", "$\\times M$"), ("$\\times N_\\mathrm{A}$", "$\\div N_\\mathrm{A}$")]
    for i, (right, left) in enumerate(links):
        xa = xs[i] + BW
        xb = xs[i + 1]
        c.arrow((xa + 0.1, BH / 2 + 0.3), (xb - 0.1, BH / 2 + 0.3), width=0.9)
        c.arrow((xb - 0.1, BH / 2 - 0.3), (xa + 0.1, BH / 2 - 0.3), width=0.9)
        mid = (xa + xb) / 2
        c.text((mid, BH / 2 + 0.72), right, pos="center", size="footnotesize")
        c.text((mid, BH / 2 - 0.78), left, pos="center", size="footnotesize")
