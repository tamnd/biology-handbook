"""F2, Chapter 5, fig:summary. Four small panels, one for each weak force of the chapter: the hydrogen bond at about
20 kilojoules per mole, charge cut by water to about a eightieth, the van der Waals contact below 1 kilojoule per
mole, and the push of water that beads oil. A strap reads "weak alone, strong in numbers"."""

from _f2_05 import CODE, w, water_molecule
from _f2_kit import Part, lines
from bhb.figlib import figure, tint


def hydrogen_bond(c):
    left, right = (-0.35, 0.05), (0.33, 0.05)
    hs = water_molecule(c, left, r=0.11, angle=-52, charges=False)
    water_molecule(c, right, r=0.11, charges=False)
    c.segment((hs[0][0] + 0.08, 0.05), (right[0] - 0.12, 0.05), color="accent", width=1.6, dash="dotted")


def charge(c):
    for x, sign, col in ((-0.43, "+", "signal"), (0.43, "\u2212", "dna")):
        c.circle((x, 0), 0.13, fill=tint(col, 0.6), color=col, width=0.9)
        c.text((x, 0), sign)
        for y in (-0.24, 0, 0.24):
            away = -0.24 if x > 0 else 0.24
            water_molecule(c, (x + away * (1 if y == 0 else 0.6), y), r=0.055, angle=0, charges=False)


def close_fit(c):
    edge = [(-0.45, 0.05), (-0.28, -0.06), (-0.08, 0.09), (0.12, -0.07), (0.3, 0.06), (0.45, -0.02)]
    for s in (-1, 1):
        c.spline([(x, y + 0.045 * s) for x, y in edge], width=1.1)
        c.polygon([(x, y + 0.045 * s) for x, y in edge] + [(0.45, 0.32 * s), (-0.45, 0.32 * s)], color=None,
                  fill=tint("protein", 0.6))
    for k in range(9):
        x = -0.42 + 0.105 * k
        for (a, p), (b, q) in zip(edge, edge[1:]):
            if a <= x <= b:
                y = p + (q - p) * (x - a) / (b - a)
                c.segment((x, y - 0.045), (x, y + 0.045), color="accent", width=1.2, dash="dotted")


def bead(c):
    c.circle((0, 0), 0.19, fill=tint("membrane", 0.5), color="membrane", width=0.9)
    c.text((0, 0), "oil")
    for x, y, a in ((-0.42, 0.12, 200), (-0.38, -0.18, 100), (-0.1, 0.31, 60), (0.24, 0.27, 10), (0.42, -0.02, 300),
                    (0.22, -0.28, 250), (-0.12, -0.31, 150)):
        water_molecule(c, (x, y), r=0.055, angle=a, charges=False)


PANELS = [
    (r"the hydrogen\\bond", hydrogen_bond, r"about\\20 kJ/mol"),
    (r"charge\\in water", charge, r"pull cut to\\about 1/80"),
    (r"van der\\Waals", close_fit, r"below\\1 kJ/mol"),
    (r"the push\\of water", bead, r"oil gathers\\into a bead"),
]


@figure("f2-05-summary", size=(w(0.95), 2.6),
        alt="Four small panels in a row, one for each weak force. The first shows two groups sharing a hydrogen, the"
            " hydrogen bond, about 20 kilojoules per mole. The second shows two charges with water molecules between"
            " them, the pull cut to about a eightieth. The third shows two atoms just touching, a van der Waals"
            " contact below 1 kilojoule per mole. The fourth shows a round bead of oil in water, the push of water. A"
            " strap below reads weak alone, strong in numbers.")
def summary(c):
    for i, (title, picture, note) in enumerate(PANELS):
        x = i * 1.26
        c.rounded_rect(x - 0.6, -0.95, x + 0.6, 0.95, 0.07, color="muted", width=0.8, fill=tint("ink", 0.96))
        lines(c, (x, 0.7), title)
        picture(Part(c, (x, 0.05)))
        lines(c, (x, -0.68), note, color="accent")
    c.text((1.89, -1.02), "weak on their own, strong in numbers", pos="below", color="accent")
