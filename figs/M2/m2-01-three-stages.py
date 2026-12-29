"""M2, Chapter 1, fig:m2-01-three-stages. From a slice of bread to carbon dioxide, with carbon 3 of a glucose followed."""

from _m2_01 import bread, carbon, carbons, card, hexagon, inch, turn
from _m2_map import hexa, square
from bhb.figlib import figure

ROWS = [0.0, -1.2, -2.4]


def gas(c, x, y, n, hot=False):
    """A carbon dioxide with its carbon."""
    for s in (-1, 1):
        c.circle((x + s * 0.17, y), 0.075, n=24, fill="white", color="muted", width=0.9)
        c.segment((x + s * 0.09, y), (x + s * 0.1, y), width=0.9)
    carbon(c, (x, y), n, hot)


@figure(
    "m2-01-three-stages",
    size=(5.35, 3.55),
    alt=(
        "Three rows. Row 1: a slice of bread, a chain of six-sided rings called starch, and one ring called glucose. Row 2: the"
        " six carbons of glucose in a row, numbered 1 to 6; they part into two chains of three, 1 2 3 and 6 5 4, both called"
        " pyruvate; then carbons 3 and 4 leave, each as carbon dioxide, and 1 2 and 6 5 stay, each on coenzyme A, called"
        " acetyl-CoA. Row 3: two carbons enter a ring that turns clockwise, and two carbon dioxides leave it; full squares"
        " called NADH go to oxygen, and water is made. Carbon 3 is a full disc in each row."
    ))
def stages(c):
    inch(c)
    for k, y in enumerate(ROWS):
        card(c, -0.3, y - 0.55, 4.95, y + 0.55)
        c.text((-0.17, y + 0.41), r"\textbf{" + str(k + 1) + "}")
    y = ROWS[0]
    bread(c, 0.42, y + 0.04, 1.05)
    c.arrow((0.86, y), (1.28, y), width=1.2)
    for k in range(6):
        hexagon(c, (1.55 + 0.29 * k, y + 0.05), 0.12)
        if k:
            c.segment((1.55 + 0.29 * k - 0.17, y + 0.05), (1.55 + 0.29 * k - 0.12, y + 0.05), width=1.0)
    c.text((2.28, y - 0.32), "starch")
    c.arrow((3.3, y), (3.72, y), width=1.2)
    hexagon(c, (4.2, y + 0.05), 0.17)
    c.text((4.2, y - 0.32), "glucose")

    y = ROWS[1]
    carbons(c, 0.05, y + 0.05, (1, 2, 3, 4, 5, 6))
    c.text((0.65, y - 0.35), "glucose")
    c.arrow((1.45, y + 0.05), (1.78, y + 0.05), width=1.2)
    carbons(c, 1.95, y + 0.25, (1, 2, 3))
    carbons(c, 1.95, y - 0.08, (6, 5, 4))
    c.text((2.19, y - 0.37), "pyruvate")
    c.arrow((2.62, y + 0.05), (2.95, y + 0.05), width=1.2)
    for dy, pair in ((0.25, (1, 2)), (-0.08, (6, 5))):
        carbons(c, 3.1, y + dy, pair)
        c.segment((3.34, y + dy), (3.5, y + dy), width=1.1, layer=2)
        hexa(c, (3.58, y + dy), word=None)
    c.text((3.34, y - 0.37), "acetyl-CoA")
    c.text((3.88, y + 0.08), "+")
    gas(c, 4.4, y + 0.25, 3, True)
    gas(c, 4.4, y - 0.08, 4)
    c.label((4.4, y - 0.37), r"2\,\mathrm{CO_2}", pos="center")

    y = ROWS[2]
    carbons(c, 0.12, y, (1, 2))
    c.text((0.3, y - 0.36), "acetyl")
    c.arrow((0.55, y), (0.95, y), width=1.2)
    for a in (170, 50, 290):
        turn(c, 1.36, y, 0.34, a, a - 105, color="ink", width=1.4)
    c.arrow((1.75, y - 0.12), (2.1, y - 0.2), width=1.2)
    c.label((2.13, y - 0.24), r"2\,\mathrm{CO_2}", pos="right")
    c.arrow((1.75, y + 0.12), (2.1, y + 0.2), width=1.2)
    for k in range(3):
        square(c, (2.24 + 0.17 * k, y + 0.24), r=0.06, word=None)
    c.label((2.68, y + 0.24), r"\mathrm{NADH}", pos="right")
    c.arrow((3.25, y + 0.24), (3.65, y + 0.1), width=1.2)
    c.label((3.62, y - 0.18), r"\mathrm{O_2}", pos="left")
    c.arrow((3.66, y - 0.14), (3.8, y - 0.04), width=1.2)
    c.arrow((3.98, y + 0.03), (4.3, y + 0.03), width=1.2)
    c.circle((3.88, y + 0.03), 0.05, n=16, fill="ink", width=0.5)
    c.label((4.32, y + 0.03), r"\mathrm{H_2O}", pos="right")
