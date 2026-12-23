"""F2, Chapter 6, fig:heat-compare. A horizontal bar chart of the specific heat capacity of water against four other
materials. Values in kJ/(kg K): water 4.18, ethanol 2.44 and iron 0.45 from flowers2019; cooking oil and dry soil are
representative values (near 2.0 and 0.8), marked as rough in the caption."""

from _f2_06 import CODE, WATER, w  # noqa: F401
from bhb.figlib import figure, tint

# material, specific heat capacity in kJ/(kg K)
DATA = [("water", 4.18), ("ethanol", 2.44), ("cooking oil", 2.0), ("dry soil", 0.8), ("iron", 0.45)]

XMAX = 4.6
X0 = 2.6                # left edge of the bars, leaving room for the labels
XLEN = 7.2             # drawing length for XMAX


def X(v):
    return X0 + v / XMAX * XLEN


@figure("f2-06-heat-compare", size=(w(0.85), 2.7), aspect="auto",
        alt="A horizontal bar chart of specific heat capacity in kilojoules per kilogram per kelvin for five"
            " materials. Water is the longest bar at about 4.2. Ethanol is about 2.4. Cooking oil is about 2.0. Dry"
            " soil is about 0.8. Iron is the shortest at about 0.45. A note reads: water needs the most heat to warm by"
            " one degree.")
def heat_compare(c):
    bh, gap = 0.34, 0.52
    y = 0.3 + gap * (len(DATA) - 1)
    for name, val in DATA:
        colour = WATER if name == "water" else "ink"
        k = 0.45 if name == "water" else 0.8
        c.polygon([(X0, y - bh / 2), (X(val), y - bh / 2), (X(val), y + bh / 2), (X0, y + bh / 2)],
                  fill=tint(colour, k), color=colour, width=0.7)
        c.text((X0 - 0.15, y), name, pos="left", size="footnotesize", color="mutedtext", math=False)
        c.text((X(val) + 0.1, y), f"{val:.2f}", pos="right", size="footnotesize", color="mutedtext", math=False)
        y -= gap
    # axis
    c.segment((X0, 0.0), (X(XMAX), 0.0), color="ink", width=0.8)
    for v in (0, 1, 2, 3, 4):
        c.segment((X(v), 0.0), (X(v), -0.1), color="ink", width=0.7)
        c.text((X(v), -0.18), str(v), pos="below", size="footnotesize", color="mutedtext", math=False)
    c.text((X(2.0), -0.6), "specific heat capacity / kJ per kg per K",
           pos="below", size="footnotesize", color="mutedtext", math=False)
