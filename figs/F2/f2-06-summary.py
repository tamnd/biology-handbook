"""F2, Chapter 6, fig:summary. Four small panels, one for each property of water: it holds heat, it has a tight
surface, its ice floats, and it wraps an ion in a shell. A strap reads "one net of hydrogen bonds, four surprises"."""

import math

from _f2_06 import CODE, OIL, WATER, ion_ball, water_molecule, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = [
    ("holds heat", "warms and cools slowly", "about 4.2 kJ/(kg K)"),
    ("a tight surface", "the skin of water", "about 0.072 N/m"),
    ("ice that floats", "open lattice, less dense", "about 1/10 roomier"),
    ("the shell around an ion", "water wraps each charge", "like dissolves like"),
]


@figure("f2-06-summary", size=(w(0.95), 3.2), aspect="auto",
        alt="Four panels in a row, each a property of water with its cause. Holds heat, a flame under water with a"
            " small thermometer rise, marked specific heat about 4.2 kilojoules per kilogram per kelvin. A tight"
            " surface, an insect on water, marked surface tension about 0.072 newtons per metre. Ice that floats, a"
            " block of ice bobbing with an open six-sided lattice drawn inside it. The shell around an ion, a central"
            " ion ringed by water molecules. Below all four, a line reads: one net of hydrogen bonds, four surprises.")
def summary(c):
    W = 10.0
    bw, bx0 = 2.3, 0.1
    gap = (W - 4 * bw - 2 * bx0) / 3
    y0, y1 = 1.4, 5.6

    def box(i):
        x0 = bx0 + i * (bw + gap)
        return x0, x0 + bw

    for i, (title, line1, line2) in enumerate(PANELS):
        x0, x1 = box(i)
        xm = (x0 + x1) / 2
        c.rounded_rect(x0, y0, x1, y1, 0.14, color="muted", width=0.8, fill=tint("ink", 0.95))
        c.text((xm, y1 - 0.22), title, pos="below", size="footnotesize", color="ink")
        cy = (y0 + y1) / 2 + 0.25
        (panel_heat, panel_surface, panel_ice, panel_shell)[i](c, xm, cy)
        c.text((xm, y0 + 0.62), line1, pos="center", size="footnotesize", color="mutedtext")
        c.text((xm, y0 + 0.28), line2, pos="center", size="footnotesize", color="accent")

    c.text((W / 2, 0.55), "one net of hydrogen bonds, four surprises", pos="center", size="small", color="accent")


def panel_heat(c, xm, cy):
    # a beaker of water over a flame, with an upward thermometer arrow
    c.rounded_rect(xm - 0.55, cy - 0.3, xm + 0.25, cy + 0.5, 0.06, color=WATER, width=0.8, fill=tint(WATER, 0.75))
    for fx in (-0.3, -0.05, 0.2):
        c.polygon([(xm + fx - 0.08, cy - 0.3), (xm + fx + 0.08, cy - 0.3), (xm + fx, cy - 0.55)],
                  color="accent", width=0.6, fill=tint("accent", 0.4))
    c.arrow((xm + 0.5, cy - 0.2), (xm + 0.5, cy + 0.4), color="accent", width=0.8)
    c.text((xm + 0.6, cy + 0.1), "T", pos="right", size="scriptsize", color="mutedtext")


def panel_surface(c, xm, cy):
    surf = cy
    c.segment((xm - 0.9, surf), (xm + 0.9, surf), color=WATER, width=1.1)
    body = (xm, surf + 0.4)
    c.circle(body, 0.1, fill=tint("ink", 0.5), color="ink", width=0.6)
    for fx in (-0.5, -0.18, 0.18, 0.5):
        c.segment(body, (xm + fx, surf + 0.02), color="ink", width=0.5)
        c.spline([(xm + fx - 0.12, surf), (xm + fx, surf - 0.1), (xm + fx + 0.12, surf)], color=WATER, width=0.7)


def panel_ice(c, xm, cy):
    surf = cy + 0.15
    c.segment((xm - 0.9, surf), (xm + 0.9, surf), color=WATER, width=1.0)
    c.polygon([(xm - 0.9, surf), (xm + 0.9, surf), (xm + 0.9, surf - 0.6), (xm - 0.9, surf - 0.6)],
              color=WATER, width=0.4, fill=tint(WATER, 0.7))
    # an ice block bobbing, most of it below the surface
    c.rounded_rect(xm - 0.4, surf - 0.45, xm + 0.4, surf + 0.2, 0.04, color="muted", width=0.8, fill="white")
    # an open six-sided ring drawn inside the block
    verts = [(xm + 0.18 * math.cos(math.radians(60 * k - 90)), surf - 0.12 + 0.18 * math.sin(math.radians(60 * k - 90)))
             for k in range(6)]
    for k in range(6):
        c.segment(verts[k], verts[(k + 1) % 6], color="muted", width=0.6)


def panel_shell(c, xm, cy):
    ion_ball(c, (xm, cy), 0.16, "+", color="accent")
    for k in range(6):
        ang = 60 * k + 20
        p = (xm + 0.52 * math.cos(math.radians(ang)), cy + 0.52 * math.sin(math.radians(ang)))
        water_molecule(c, p, r=0.09, angle=ang + 180, color=WATER)
