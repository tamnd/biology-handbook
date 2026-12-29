"""M2, Chapter 12, fig:m2-12-chapter-map. The part of the map, and six stops."""

from _m2_12 import bilayer, card, chem, inch, lines, row
from _m2_map import metabolic_map
from bhb.figlib import figure, tint

W, H, DX, DY = 1.13, 1.3, 1.26, 1.52


def two(c, x, y):
    row(c, x - 0.41, y, "00", step=0.155)
    c.label((x - 0.09, y), "+", pos="center")
    row(c, x + 0.07, y, "00-", step=0.155)


def machine(c, x, y):
    for s, col in ((-1, "protein"), (1, "muted")):
        pts = [(x, y - 0.02), (x + s * 0.4, y - 0.26), (x + s * 0.48, y - 0.1), (x + s * 0.12, y + 0.1), (x + s * 0.3, y + 0.32), (x + s * 0.12, y + 0.36), (x, y + 0.16)]
        c.spline(pts, closed=True, fill=tint(col, 0.7), color=col, width=1.0)


def door(c, x, y):
    c.segment((x, y + 0.36), (x, y + 0.1), width=2.2)
    c.segment((x, y - 0.32), (x, y - 0.1), width=2.2)
    c.segment((x, y - 0.1), (x, y + 0.1), width=3.4, color="accent")
    c.arrow((x - 0.44, y), (x - 0.07, y), width=1.2)
    c.arrow((x + 0.1, y + 0.2), (x + 0.44, y + 0.2), width=1.2, dash="densely dashed")


def wall(c, x, y):
    bilayer(c, x - 0.4, x + 0.4, y, high=0.36, step=0.114)


def road(c, x, y):
    chem(c, (x - 0.38, y), "C2")
    c.arrow((x - 0.24, y), (x - 0.1, y), width=1.1)
    chem(c, (x + 0.03, y), "C30")
    c.arrow((x + 0.17, y), (x + 0.28, y), width=1.1)
    chem(c, (x + 0.41, y), "C27")


def brake(c, x, y):
    c.arrow((x - 0.44, y - 0.1), (x + 0.44, y - 0.1), width=1.4)
    c.path([(x + 0.4, y + 0.02), (x + 0.32, y + 0.27), (x, y + 0.27), (x, y + 0.02)], color="accent", width=1.3)
    c.segment((x - 0.09, y + 0.0), (x + 0.09, y + 0.0), color="accent", width=2.0)


STOPS = [("1", "a borrowed|carbon", two), ("2", "one machine,|many jobs", machine), ("3", "never both|ways", door),
         ("4", "a membrane|lipid", wall), ("5", "a long road", road), ("6", "a brake", brake)]


@figure(
    "m2-12-chapter-map",
    size=(5.3, 3.05),
    alt=(
        "At the left the small map of metabolism, where the lines from acetyl-CoA to fatty acids, to fat and to cholesterol are"
        " in colour. At the right six numbered boxes joined by arrows. 1, a borrowed carbon: two discs plus three, the last"
        " one open. 2, one machine, many jobs: a shape of two halves. 3, never both ways: a closed door in a wall. 4, a"
        " membrane lipid: a double layer. 5, a long road: C2, C30, C27. 6, a brake: an arrow with a line that stops it."
    ))
def chapter_map(c):
    inch(c)
    card(c, -2.02, -DY - H / 2, -0.7, H / 2)
    metabolic_map(c, lit=12, at=(-1.99, -DY / 2 - 0.25), width=1.26, tone="accent")
    lines(c, (-1.36, 0.36), "this chapter|on the map")
    for k, (n, words, icon) in enumerate(STOPS):
        x, y = DX * (k % 3), -DY * (k // 3)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
        icon(c, x, y + 0.1)
        lines(c, (x, y - H / 2 + 0.23), words)
        if k % 3 < 2:
            c.arrow((x + W / 2 + 0.01, y), (x + DX - W / 2 - 0.01, y), color="muted", width=1.2)
    y = -H / 2 - 0.11
    c.path([(2 * DX, -H / 2 - 0.02), (2 * DX, y), (0, y), (0, -DY + H / 2 + 0.02)], color="muted", width=1.2, arrow="->")
