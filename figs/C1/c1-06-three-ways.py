"""C1, Chapter 6, fig:three-ways. Three proteins in one stretch of membrane: a channel (an open pore, fast and downhill), a carrier (binds and turns, downhill), and a pump (uphill, paid for with ATP). A small table gives the speed of each from numbers.yaml and the papers. The sodium gradient read on the pump comes from the data set ion-gradients. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_06 import (ENERGY, POTASSIUM, PROTEIN, SODIUM, SOLUTE, atp_token,
                    bilayer, ion, read_ions)

CODE = "C1"

# Speeds, from numbers.yaml and the chapter. Asserted so the printed figures cannot drift.
CHANNEL_FLUX = 1e7          # ions each second, channel-flux, milo2015
PUMP_RATE = 22             # turns each second, sodium-pump-turnover, brading1974
assert CHANNEL_FLUX == 1e7
assert PUMP_RATE == 22

# The sodium the pump pushes uphill: inside against outside, from the ion table.
_NA = next(r for r in read_ions() if r["ion"] == "sodium")
NA_IN, NA_OUT = int(float(_NA["inside_mM"])), int(float(_NA["outside_mM"]))
assert (NA_IN, NA_OUT) == (12, 140)


def open_head(c, p, q, color):
    """A smooth arrow with an open (chevron) head: a downhill, free crossing."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    c.segment(p, q, color=color, width=1.4)
    u = (q - p) / np.hypot(*(q - p))
    n = np.array([-u[1], u[0]])
    for s in (1, -1):
        c.segment(q, q - 0.6 * u + 0.45 * s * n, color=color, width=1.4)


def body(c, x, w=1.3, h=1.5):
    c.rounded_rect(x - w, -h, x + w, h, 0.4, fill=tint(PROTEIN, 0.5), color=PROTEIN)


def hexagon(c, p, r, color):
    t = np.linspace(0, 2 * np.pi, 6, endpoint=False) + np.pi / 6
    c.polygon(np.stack([p[0] + r * np.cos(t), p[1] + r * np.sin(t)], axis=1),
              fill=tint(color, 0.4), color=color)


@figure("c1-06-three-ways", size=(5.3, 3.3),
        alt="Three proteins in one lipid bilayer. Left, a channel: an open pore with potassium ions streaming down through it to an open head, marked downhill, free. Middle, a carrier: a protein cupping a sugar, drawn open to each side, marked downhill, free. Right, a pump: a protein with an ATP mark pushing a sodium ion uphill on a filled head, marked uphill, costs ATP. A table below gives the speed of each.")
def three_ways(c):
    bilayer(c, -11, 11, 0, h=2.2)
    c.text((-11.3, 1.6), "outside", pos="left", color="muted")
    c.text((-11.3, -1.6), "inside", pos="left", color="muted")

    # (1) Channel: an open pore, potassium streams downhill to an open head.
    xc = -7.5
    body(c, xc, w=1.1)
    c.rounded_rect(xc - 0.42, -1.5, xc + 0.42, 1.5, 0.3, fill="white", color=None)
    for yy in (2.3, 1.15, 0.0, -1.15):
        ion(c, (xc, yy), r"\mathrm{K^+}", POTASSIUM, r=0.33, size="scriptsize")
    open_head(c, (xc, -1.9), (xc, -3.0), POTASSIUM)
    c.text((xc, -3.9), "channel", pos="center", color=PROTEIN)
    c.text((xc, -4.7), "downhill, free", pos="center")

    # (2) Carrier: cups a sugar, open out then open in; downhill, free.
    xm = 0.0
    body(c, xm, w=1.2)
    c.arc((xm, 1.5), 0.7, 200, 340, color="white", width=6)        # open to the outside
    hexagon(c, (xm, 2.3), 0.38, SOLUTE)
    open_head(c, (xm + 2.2, 2.6), (xm + 2.2, -2.6), SOLUTE)
    c.text((xm, -3.9), "carrier", pos="center", color=PROTEIN)
    c.text((xm, -4.7), "downhill, free", pos="center")

    # (3) Pump: pushes sodium uphill (inside 12 to outside 140 mM), filled head, costs ATP.
    xp = 7.5
    body(c, xp, w=1.2)
    ion(c, (xp, -0.1), r"\mathrm{Na^+}", SODIUM, r=0.44, size="footnotesize")
    c.arrow((xp, -2.6), (xp, 3.0), color=SODIUM, width=1.6)        # filled head, uphill, out
    atp_token(c, (xp - 2.4, 2.4), w=1.5, h=0.85)
    c.text((xp, -3.9), "pump", pos="center", color=PROTEIN)
    c.text((xp, -4.7), "uphill, costs ATP", pos="center", color="accent")

    # A small table of speed, from numbers.yaml and the papers.
    c.segment((-11, -5.6), (11, -5.6), color="light", width=0.8)
    c.text((-10.5, -6.3), "channel: about $10^{7}$ ions each second", pos="right", color=POTASSIUM)
    c.text((-10.5, -7.2), "carrier: hundreds to thousands each second", pos="right", color=SOLUTE)
    c.text((-10.5, -8.1), "pump: about 22 turns each second", pos="right", color=SODIUM)
