"""F2, Chapter 8, fig:summary. The chapter in one picture: conservation of mass, the balanced equation and the mole
road, and carbon from the air building the wood."""

from _f2_08 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

COLOR = {"C": tint("ink", 0.5), "O": tint("energy", 0.32), "H": "white"}
RAD = {"C": 0.26, "O": 0.26, "H": 0.17}


def atom(c, p, el):
    c.circle(p, RAD[el], color="ink", width=0.8, fill=COLOR[el])


def atom_row(c, x0, y, kinds):
    for i, el in enumerate(kinds):
        atom(c, (x0 + i * 0.62, y), el)


@figure("f2-08-summary", size=(w(0.95), 2.4), panels=3,
        alt="Three panels. The first, conservation of mass, shows a reaction arrow with the same atoms counted on"
            " both sides. The second, the balanced equation and the mole road, shows a mass turned into moles, crossed"
            " on a ratio, and turned back into a mass. The third, carbon into wood, shows carbon dioxide from the air"
            " building up a bar of wood that is about half carbon.")
def summary(a, b, c):
    # panel 1: conservation of mass, same atoms on both sides
    kinds = ["C", "O", "O", "H", "H"]
    atom_row(a, 0.0, 1.0, kinds)
    a.arrow((2.95, 1.0), (3.75, 1.0), width=1.0)
    atom_row(a, 4.0, 1.0, kinds)
    a.label((3.35, 0.3), "=", pos="center", size="normalsize")
    a.caption = "conservation of mass"

    # panel 2: the balanced equation and the mole road
    b.label((2.0, 2.4), r"a\,\mathrm{A} + b\,\mathrm{B} \to \ldots", pos="center")
    for i, lab in enumerate(["g", "mol", "mol", "g"]):
        x = i * 1.35
        y = 0.0 if i in (1, 2) else 1.1
        b.rounded_rect(x, y, x + 0.9, y + 0.7, 0.1, color="ink", width=0.9, fill=tint("water", 0.35))
        b.text((x + 0.45, y + 0.35), lab, pos="center", size="footnotesize")
    b.arrow((0.45, 1.05), (0.45, 0.75), width=0.9)          # g -> mol
    b.arrow((1.3, 0.35), (1.8, 0.35), width=0.9)            # mol -> mol
    b.arrow((4.05 - 0.45, 0.75), (4.05 - 0.45, 1.05), width=0.9)  # mol -> g
    b.caption = "balanced equation, mole road"

    # panel 3: carbon into wood
    c.arrow((0.0, 2.0), (1.3, 2.0), color="muted", width=1.0)
    c.label((0.0, 2.3), r"\mathrm{CO_2}", pos="right", color="muted", size="footnotesize")
    bx, by, bw, H = 1.6, 0.0, 1.1, 3.2
    for name, frac, col in [("C", 0.5, tint("ink", 0.5)), ("O", 0.44, tint("energy", 0.4)),
                            ("H", 0.06, tint("water", 0.45))]:
        h = frac * H
        c.polygon([(bx, by), (bx + bw, by), (bx + bw, by + h), (bx, by + h)], fill=col, color="ink", width=0.8)
        c.text((bx + bw / 2, by + h / 2), name, pos="center", size="scriptsize")
        by += h
    c.text((bx + bw / 2, by + 0.15), "wood", pos="above", size="footnotesize")
    c.caption = "carbon into wood"
