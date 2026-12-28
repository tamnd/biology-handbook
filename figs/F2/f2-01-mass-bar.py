"""F2, Chapter 1, fig:mass-bar. The mass of a body as one stacked bar, O C H N filling 96 percent.

Mass shares from the open text (flowers2019): O 65, C 18, H 10, N 3 percent, and 4 percent for all other elements.
"""

from _f2_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

BAR = 12.0                              # the length of the bar in canvas units (percent to units: x 0.12)
HT = 1.1
PARTS = [
    ("O", "oxygen", 65, "plastid"),
    ("C", "carbon", 18, "energy"),
    ("H", "hydrogen", 10, "water"),
    ("N", "nitrogen", 3, "dna"),
    ("", "other", 4, "muted"),
]


@figure("f2-01-mass-bar", size=(w(0.9), 1.7),
        alt="A horizontal bar for the mass of a 70 kilogram body, read left to right. The leftmost part, about two"
            " thirds of the bar, is oxygen. Next comes carbon, then a shorter part for hydrogen, then a short part"
            " for nitrogen. Together these four fill 96 percent of the bar, marked by a bracket above them. The last"
            " 4 percent at the right end is one small part labelled all other elements. The share of each element is"
            " printed below it.")
def mass_bar(c):
    x = 0.0
    four_end = 0.0
    for sym, name, pct, col in PARTS:
        wseg = pct / 100 * BAR
        c.polygon([(x, 0), (x + wseg, 0), (x + wseg, HT), (x, HT)], fill=tint(col, 0.55), color="ink", width=0.9)
        mid = x + wseg / 2
        if sym:
            c.text((mid, HT / 2), sym)
        if pct >= 10:
            c.text((mid, -0.35), f"{pct}\\%")
        else:
            low = -0.95 if sym else -1.5
            c.segment((mid, 0.2 if not sym else 0), (mid, low - 0.1), color="muted", width=0.6)
            c.text((mid - 0.03, low), "nitrogen, 3\\%" if sym else "all other elements, 4\\%", pos="left")
        if sym == "N":
            four_end = x + wseg
        x += wseg
    # bracket over the first four
    c.brace((0, HT + 0.25), (four_end, HT + 0.25), "96\\% of the mass", math=False)
