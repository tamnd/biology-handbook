"""F2, Chapter 7, fig:opening-plate. A glass of oral rehydration drink and the counts it holds.

The drink is the reduced-osmolarity oral rehydration solution of the WHO (whoors2006): sodium and glucose each near
75 mmol per litre. A glass of 200 mL then holds about 0.015 mol of sodium ions and about 0.015 mol of glucose, and
about 11 mol of water. The point of the plate: the numbers of particles are far too large to count, yet the mass of
each is easy to weigh.
"""

from _f2_07 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

ROWS = [
    ("water", "about 11 mol", "about $7\\times10^{24}$ molecules", "water"),
    ("glucose", "about 0.015 mol", "about $9\\times10^{21}$ molecules", "energy"),
    ("sodium ions", "about 0.015 mol", "about $9\\times10^{21}$ ions", "signal"),
]


@figure("f2-07-opening-plate", size=(w(1), 2.9),
        alt="On the left, a drinking glass holds a pale solution, labelled oral rehydration drink, 200 millilitres."
            " On the right, three stacked rows name what the glass holds: water, about 11 moles, about 7 times ten to"
            " the 24 molecules; glucose, about 0.015 moles, about 9 times ten to the 21 molecules; sodium ions, about"
            " 0.015 moles, about 9 times ten to the 21 ions. A bracket on the right reads: too many to count, easy to"
            " weigh.")
def opening_plate(c):
    # the glass
    gx, gw, gy, gh = 0.0, 2.4, 0.0, 4.2
    c.polygon([(gx + 0.15, gy), (gx + gw - 0.15, gy), (gx + gw, gy + gh), (gx, gy + gh)],
              fill=tint("water", 0.72), color="ink", width=1.1)
    # the liquid line
    ly = gy + gh * 0.82
    c.segment((gx + 0.08, ly), (gx + gw - 0.08, ly), color="water", width=1.0, dash="dashed")
    c.text((gx + gw / 2, gy - 0.4), "oral rehydration drink", pos="center", size="footnotesize")
    c.text((gx + gw / 2, gy - 0.8), "200 mL", pos="center", size="footnotesize")

    # the three rows of counts
    x0 = gw + 0.9
    y = gy + gh - 0.5
    dy = 1.25
    for name, mol, num, col in ROWS:
        c.circle((x0, y), 0.26, fill=tint(col, 0.5), color="ink", width=0.8)
        c.text((x0 + 0.5, y + 0.02), name, pos="right", size="footnotesize")
        c.text((x0 + 0.5, y - 0.4), f"{mol} ({num})", pos="right", size="footnotesize")
        y -= dy

    c.brace((x0 + 6.1, y + dy - 0.2), (x0 + 6.1, gy + gh - 0.7), "too many to count, easy to weigh",
            math=False, size="footnotesize")
