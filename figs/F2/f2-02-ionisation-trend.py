"""F2, Chapter 2, fig:ionisation-trend. First ionisation energy across the third row, sodium to argon (flowers2019).
The overall climb is the shrinking of the atoms across the row; the two small dips, at aluminium and sulfur, come from
the finer orbital structure. Argon, with a full outer shell, holds its electrons tightest.
"""

from _f2_02 import CODE, bar, w  # noqa: F401
from bhb.figlib import figure, tint

# element, first ionisation energy in kJ/mol (flowers2019)
DATA = [("Na", 496), ("Mg", 738), ("Al", 578), ("Si", 786), ("P", 1012), ("S", 1000), ("Cl", 1251), ("Ar", 1521)]

YMAX = 1600.0
H = 2.6
SCALE = H / YMAX


@figure("f2-02-ionisation-trend", size=(w(0.9), 3.1), aspect="auto",
        alt="A bar chart. The horizontal axis lists the eight elements of the third row in order: sodium, magnesium,"
            " aluminium, silicon, phosphorus, sulfur, chlorine, argon. The vertical axis is first ionisation energy in"
            " kilojoules per mole, from zero to about 1600. The bars rise overall from sodium at 496 to argon at 1521,"
            " with a small dip at aluminium below magnesium and a small dip at sulfur below phosphorus.")
def ionisation_trend(c):
    dx, x0, bw = 0.78, 0.9, 0.52
    xs = [x0 + k * dx for k in range(len(DATA))]
    # y-axis with ticks
    c.segment((0.45, 0), (0.45, H + 0.1), color="ink", width=0.6)
    for val in (0, 500, 1000, 1500):
        y = val * SCALE
        c.tick((0.45, y), (1, 0), length=4.0)
        c.text((0.4, y), str(val), pos="left", size="footnotesize", tick=True, math=False)
    c.text((0.2, H + 0.35), "first ionisation energy (kJ/mol)", pos="right", size="footnotesize", math=False)
    # bars
    for x, (sym, val) in zip(xs, DATA):
        h = val * SCALE
        bar(c, x, 0, h, bw, fill=tint("accent", 0.45))
        c.text((x, h), str(val), pos="above", size="footnotesize", color="mutedtext", math=False)
        c.text((x, -0.05), sym, pos="below", size="footnotesize", math=False)
    c.segment((0.45, 0), (xs[-1] + 0.5, 0), color="ink", width=0.8)
