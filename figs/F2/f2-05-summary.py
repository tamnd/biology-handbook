"""F2, Chapter 5, fig:summary. Four small panels, one for each weak force of the chapter: the hydrogen bond at about
20 kilojoules per mole, charge cut by water to about a eightieth, the van der Waals contact below 1 kilojoule per
mole, and the push of water that beads oil. A strap reads "weak alone, strong in numbers"."""

from _f2_05 import CODE, w, water_molecule  # noqa: F401
from bhb.figlib import figure, tint

PANELS = [
    ("the hydrogen bond", "shares a hydrogen", "about 20 kJ/mol"),
    ("charge in water", "water cuts the pull", "to about 1/80"),
    ("van der Waals", "brief touch, close fit", "below 1 kJ/mol"),
    ("the push of water", "oil beads to hide", "the hydrogen bonds win"),
]


@figure("f2-05-summary", size=(w(0.95), 3.5), aspect="auto",
        alt="Four small panels in a row, one for each weak force. The first shows two groups sharing a hydrogen, the"
            " hydrogen bond, about 20 kilojoules per mole. The second shows two charges with water molecules between"
            " them, the pull cut to about a eightieth. The third shows two atoms just touching, a van der Waals"
            " contact below 1 kilojoule per mole. The fourth shows a round bead of oil in water, the push of water. A"
            " strap below reads weak alone, strong in numbers.")
def summary(c):
    W, H = 10.0, 6.4
    bw, bx0 = 2.3, 0.1
    gap = (W - 4 * bw - 2 * bx0) / 3
    y0, y1 = 1.6, 5.8

    def box(i):
        x0 = bx0 + i * (bw + gap)
        return x0, x0 + bw

    for i, (title, line1, line2) in enumerate(PANELS):
        x0, x1 = box(i)
        xm = (x0 + x1) / 2
        c.rounded_rect(x0, y0, x1, y1, 0.14, color="muted", width=0.8, fill=tint("ink", 0.95))
        c.text((xm, y1 - 0.22), title, pos="below", size="footnotesize", color="ink")
        cy = (y0 + y1) / 2 + 0.25
        if i == 0:
            panel_hbond(c, xm, cy)
        elif i == 1:
            panel_charge(c, xm, cy)
        elif i == 2:
            panel_vdw(c, xm, cy)
        else:
            panel_water(c, xm, cy)
        c.text((xm, y0 + 0.62), line1, pos="center", size="footnotesize", color="mutedtext")
        c.text((xm, y0 + 0.28), line2, pos="center", size="footnotesize", color="accent")

    c.text((W / 2, 0.55), "weak on their own, strong in numbers", pos="center", size="small", color="accent")


def panel_hbond(c, xm, cy):
    left, right = (xm - 0.75, cy), (xm + 0.75, cy)
    c.circle(left, 0.3, fill=tint("dna", 0.4), color="dna", width=0.7)
    c.circle(right, 0.3, fill=tint("accent", 0.5), color="accent", width=0.7)
    hc = (xm - 0.05, cy)
    c.circle(hc, 0.17, fill=tint("ink", 0.6), color="ink", width=0.5)
    c.segment(left, hc, color="ink", width=1.0)
    c.segment(hc, right, color="ink", width=0.9, dash="dotted")


def panel_charge(c, xm, cy):
    c.circle((xm - 0.9, cy), 0.26, fill=tint("accent", 0.5), color="accent", width=0.7)
    c.label((xm - 0.9, cy), r"+", pos="center", size="small", color="ink", math=True)
    c.circle((xm + 0.9, cy), 0.26, fill=tint("dna", 0.4), color="dna", width=0.7)
    c.label((xm + 0.9, cy), r"-", pos="center", size="small", color="ink", math=True)
    water_molecule(c, (xm, cy + 0.2), r=0.1, angle=-40, charges=False)
    water_molecule(c, (xm, cy - 0.35), r=0.1, angle=120, charges=False)


def panel_vdw(c, xm, cy):
    c.circle((xm - 0.33, cy), 0.33, fill=tint("protein", 0.6), color="protein", width=0.7)
    c.circle((xm + 0.33, cy), 0.33, fill=tint("protein", 0.6), color="protein", width=0.7)
    c.text((xm, cy + 0.5), "just touching", pos="above", size="scriptsize", color="mutedtext")


def panel_water(c, xm, cy):
    c.circle((xm, cy), 0.42, fill=tint("membrane", 0.55), color="membrane", width=0.9)
    for ang, dx, dy in [(0, 0.95, 0.35), (0, 0.95, -0.35), (0, -0.95, 0.35), (0, -0.95, -0.35)]:
        water_molecule(c, (xm + dx, cy + dy), r=0.09, angle=ang, charges=False)
    c.text((xm, cy - 0.02), "oil", pos="center", size="scriptsize", color="ink")
