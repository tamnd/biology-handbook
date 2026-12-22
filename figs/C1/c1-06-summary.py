"""C1, Chapter 6, fig:summary. The whole chapter on one membrane. Above, osmosis: water crosses to the salty side. Below, four crossings in a row: the oil passing oxygen, a channel passing an ion fast downhill, a carrier turning a sugar downhill, and the sodium-potassium pump driving three sodium and two potassium uphill for one ATP. Downhill is free; uphill costs ATP. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_06 import (POTASSIUM, PROTEIN, SODIUM, SOLUTE, WATER, atp_token,
                    bilayer, crooked, ion, water)

CODE = "C1"


def open_head(c, p, q, color):
    """A downhill, free crossing: a smooth arrow with an open chevron head."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    c.segment(p, q, color=color, width=1.3)
    u = (q - p) / np.hypot(*(q - p))
    n = np.array([-u[1], u[0]])
    for s in (1, -1):
        c.segment(q, q - 0.5 * u + 0.36 * s * n, color=color, width=1.3)


def body(c, x, w=1.1, h=1.4):
    c.rounded_rect(x - w, -h, x + w, h, 0.35, fill=tint(PROTEIN, 0.5), color=PROTEIN)


def hexagon(c, p, r=0.36):
    t = np.linspace(0, 2 * np.pi, 6, endpoint=False) + np.pi / 6
    c.polygon(np.stack([p[0] + r * np.cos(t), p[1] + r * np.sin(t)], axis=1),
              fill=tint(SOLUTE, 0.4), color=SOLUTE)


@figure("c1-06-summary", size=(5.0, 3.0),
        alt="One lipid bilayer across the middle. Above it a crooked water arrow crosses to a salty side marked with solute dots, labelled water goes to the salt. Below, four crossings in a row: oxygen straight through the oil, an ion through an open channel on a downhill open-head arrow, a sugar turned by a carrier downhill, and the sodium-potassium pump driving three sodium and two potassium uphill with an ATP. A side bar reads downhill free, uphill ATP.")
def summary(c):
    bilayer(c, -14.5, 11, 0, h=2.0)
    c.text((-14.8, 1.5), "outside", pos="left", color="muted")
    c.text((-14.8, -1.5), "inside", pos="left", color="muted")

    # Osmosis: water crosses to the salty side.
    xo = -12.0
    for dx in (-0.6, 0.0, 0.6):
        c.circle((xo + dx, -2.2), 0.24, fill=tint(SOLUTE, 0.3), color=SOLUTE)
    crooked(c, (xo, 2.6), (xo, -1.3), color=WATER, amp=0.18, waves=3, width=1.3)
    water(c, (xo, 3.1), r=0.26)
    c.text((xo, 3.8), "water goes to the salt", pos="center", color=WATER)

    # Oil: oxygen straight through.
    xg = -7.0
    c.circle((xg, 2.7), 0.3, fill=tint("light", 0.2), color="ink")
    c.label((xg, 3.2), r"\mathrm{O_2}", pos="above")
    c.arrow((xg, 2.3), (xg, -2.3), color="ink", width=1.2)
    c.text((xg, -3.3), "oil", pos="center")

    # Channel: an ion fast downhill, open head.
    xc = -2.8
    body(c, xc, w=0.9)
    c.rounded_rect(xc - 0.3, -1.3, xc + 0.3, 1.3, 0.25, fill="white", color=None)
    ion(c, (xc, 2.4), r"\mathrm{K^+}", POTASSIUM, r=0.4, size="footnotesize")
    open_head(c, (xc, 1.9), (xc, -2.3), POTASSIUM)
    c.text((xc, -3.3), "channel", pos="center")

    # Carrier: a sugar turned downhill.
    xr = 2.0
    body(c, xr, w=1.0)
    hexagon(c, (xr, 2.3))
    open_head(c, (xr + 1.4, 2.0), (xr + 1.4, -2.0), SOLUTE)
    c.text((xr, -3.3), "carrier", pos="center")

    # Pump: 3 Na and 2 K uphill for one ATP.
    xp = 7.5
    body(c, xp, w=1.1)
    ion(c, (xp - 0.5, 0.0), r"\mathrm{Na^+}", SODIUM, r=0.36, size="scriptsize")
    ion(c, (xp + 0.5, 0.0), r"\mathrm{K^+}", POTASSIUM, r=0.36, size="scriptsize")
    c.arrow((xp - 0.5, -2.3), (xp - 0.5, 2.3), color=SODIUM, width=1.3)
    c.arrow((xp + 0.5, -2.3), (xp + 0.5, 2.3), color=POTASSIUM, width=1.3)
    atp_token(c, (xp + 2.4, 0.0), w=1.5, h=0.8)
    c.text((xp, -3.3), "pump", pos="center", color=PROTEIN)
    c.text((xp, 3.4), "3 Na, 2 K uphill", pos="center", color="accent")

    # Side bar: the one rule of the chapter.
    c.rounded_rect(12.5, -1.6, 19.0, 1.6, 0.25, fill=tint("light", 0.12), color="muted")
    c.text((15.75, 0.7), "downhill: free", pos="center")
    c.text((15.75, -0.7), "uphill: ATP", pos="center", color="accent")
