"""C1, Chapter 6, fig:summary. The whole chapter on one membrane. Above, osmosis: water crosses to the salty side. Below, four crossings in a row: the oil passing oxygen, a channel passing an ion fast downhill, a carrier turning a sugar downhill, and the sodium-potassium pump driving three sodium and two potassium uphill for one ATP. Downhill is free; uphill costs ATP. A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from _c1_06 import POTASSIUM, SODIUM, SOLUTE, WATER, crooked, ion, membrane, open_head, protein, sugar, water


CODE = "C1"




@figure("c1-06-summary", size=(5.0, 2.9),
        alt="A single membrane across the picture, outside above and inside below, with five crossings in a row."
            " A crooked arrow of water crosses to the salty side, with the words water goes to the salt. Oxygen"
            " passes straight through the oil. A channel passes potassium ions out, fast and downhill. A carrier"
            " turns a sugar in, downhill. The sodium-potassium pump moves three sodium out and two potassium in"
            " with an ATP. A line below lists downhill: free, and uphill: ATP.")
def summary(c):
    inches(c, 5.0, 2.9)
    y, w = 1.62, 0.5
    xw, xg, xc, xr, xp = 0.95, 1.5, 2.12, 2.94, 3.92
    edges = [0.66] + [q for x in (xc, xr, xp) for q in (x - w / 2, x + w / 2)] + [4.86]
    membrane(c, list(zip(edges[::2], edges[1::2])), y)
    c.text((0, y + 0.42), "outside", pos="right", gap=0, color="muted")
    c.text((0, y - 0.42), "inside", pos="right", gap=0, color="muted")
    # Osmosis: water crosses to the salty side.
    for dx, dy in ((-0.14, -0.52), (0.02, -0.6), (0.16, -0.5), (-0.08, -0.7), (0.12, -0.72)):
        c.circle((xw + dx, y + dy), 0.045, fill=tint(SOLUTE, 0.3), color=SOLUTE)
    water(c, (xw, y + 0.52), r=0.06)
    crooked(c, (xw, y + 0.44), (xw, y - 0.42), color=WATER, amp=0.03, waves=4, width=1.3)
    lines(c, (xw, y + 0.82), r"water goes\\to the salt", color=WATER)
    # The oil: oxygen straight through.
    c.circle((xg, y + 0.52), 0.06, fill=tint("light", 0.2), color="ink")
    c.label((xg, y + 0.58), r"\mathrm{O_2}", pos="above")
    c.arrow((xg, y + 0.44), (xg, y - 0.52), color="ink", width=1.2)
    # Channel: potassium, crowded inside, runs out downhill.
    protein(c, xc, y, "pore", w)
    ion(c, (xc, y - 0.48), r"\mathrm{K^+}", POTASSIUM, r=0.1, size="footnotesize")
    open_head(c, (xc, y - 0.36), (xc, y + 0.6), POTASSIUM)
    # Carrier: a sugar turned downhill.
    protein(c, xr, y, "in", w)
    sugar(c, (xr, y + 0.5))
    sugar(c, (xr, y - 0.09))
    open_head(c, (xr, y - 0.2), (xr, y - 0.62), SOLUTE)
    # Pump: 3 Na out and 2 K in, both uphill, for one ATP.
    protein(c, xp, y, "closed", w)
    c.arrow((xp - 0.12, y - 0.5), (xp - 0.12, y + 0.56), color=SODIUM, width=1.4)
    c.arrow((xp + 0.12, y + 0.5), (xp + 0.12, y - 0.56), color=POTASSIUM, width=1.4)
    c.label((xp - 0.14, y + 0.58), r"3\,\mathrm{Na^+}", pos="above left", gap=0, color=SODIUM)
    c.label((xp + 0.14, y + 0.58), r"2\,\mathrm{K^+}", pos="above right", gap=0, color=POTASSIUM)
    c.label((xp + 0.3, y - 0.45), r"\mathrm{ATP}\to\mathrm{ADP}", pos="right", gap=0, color="energy")
    for x, name in ((xg, "oil"), (xc, "channel"), (xr, "carrier"), (xp, "pump")):
        c.text((x, 0.76), name, pos="center", color="protein" if name != "oil" else "ink")
    # The one rule of the chapter.
    c.segment((0.66, 0.52), (4.86, 0.52), color="light", width=0.8)
    c.text(((xg + xr) / 2, 0.36), "downhill: free", pos="center")
    c.text((xp, 0.36), "uphill: ATP", pos="center", color="accent")
