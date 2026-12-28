"""F2, Chapter 6, fig:heat-compare. A horizontal bar chart of the specific heat capacity of water against four other
materials. Values in kJ/(kg K): water 4.18, ethanol 2.44 and iron 0.45 from flowers2019; cooking oil and dry soil are
representative values (near 2.0 and 0.8), marked as rough in the caption."""

from _f2_06 import CODE, WATER, w
from _f2_kit import lines
from bhb.figlib import figure, tint

# material, specific heat capacity in kJ/(kg K)
DATA = [("water", 4.18), ("ethanol", 2.44), ("cooking oil", 2.0), ("dry soil", 0.8), ("iron", 0.45)]
K = 0.74      # inches for one kJ/(kg K)


@figure("f2-06-heat-compare", size=(w(0.85), 2.3),
        alt="A horizontal bar chart of specific heat capacity in kilojoules per kilogram per kelvin for five"
            " materials. Water is the longest bar at about 4.2. Ethanol is about 2.4. Cooking oil is about 2.0. Dry"
            " soil is about 0.8. Iron is the shortest at about 0.45. A note reads: water needs the most heat to warm by"
            " one degree.")
def heat_compare(c):
    for i, (name, val) in enumerate(DATA):
        y = 0.18 + 0.32 * (len(DATA) - 1 - i)
        col = WATER if name == "water" else "ink"
        c.polygon([(0, y - 0.11), (K * val, y - 0.11), (K * val, y + 0.11), (0, y + 0.11)], color=col, width=0.8,
                  fill=tint(col, 0.45 if name == "water" else 0.8))
        c.text((-0.03, y), name, pos="left")
        c.text((K * val + 0.02, y), f"{val:.2f}", pos="right")
    lines(c, (2.4, 0.42), r"water needs the most heat\\to warm by one degree", color="accent")
    c.segment((0, 0), (K * 4.6, 0), width=1.0)
    for v in range(5):
        c.tick((K * v, 0), (0, 1))
        c.text((K * v, -0.03), str(v), pos="below", gap=1.5)
    c.text((K * 2.3, -0.22), "specific heat capacity / kJ per kg per K", pos="below")
