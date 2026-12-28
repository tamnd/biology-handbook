"""F2, Chapter 5, fig:strength-ladder. The energy to break one bond, per mole, on a logarithmic scale from about
0.3 to 500 kJ/mol. Four bands: covalent bonds high, ionic and hydrogen bonds in the middle, van der Waals low, with
a dashed line for the thermal energy at body heat, about 2.6 kJ/mol."""

from _f2_05 import CODE, log_y, w
from bhb.figlib import figure, tint

THERMAL = 2.6
DECADES = [(0.3, "0.3"), (1, "1"), (3, "3"), (10, "10"), (30, "30"), (100, "100"), (300, "300")]
# (low, high, label, colour, left edge of the bar in inches)
BANDS = [
    (150, 500, "covalent bonds", "ink", 0.3),
    (5, 50, "hydrogen bonds", "accent", 0.3),
    (4, 40, "ionic attraction", "muted", 2.2),
    (0.3, 2, "van der Waals", "ink", 0.3),
]


def Y(v):
    """The height in inches of an energy from 0.3 to 500 kJ/mol."""
    return log_y(v, 0.3, 500.0, 0.0, 3.0)


@figure("f2-05-strength-ladder", size=(w(0.85), 3.4),
        alt="A vertical scale of energy per mole, drawn on a logarithmic axis from about 0.3 to 500 kilojoules per"
            " mole. Four bands sit on it. At the top, covalent bonds, from about 150 to 500. Lower down, ionic"
            " attraction and the hydrogen bond overlap near 5 to 50. Near the bottom, van der Waals contacts, below"
            " 2. A dashed line across the whole scale marks the thermal energy at body heat, about 2.6 kilojoules per"
            " mole, a little above the lowest band.")
def strength_ladder(c):
    c.segment((0, 0), (0, 3.0), width=1.2)
    c.text((0, 3.05), "kJ/mol", pos="above", gap=1)
    for v, lab in DECADES:
        c.tick((0, Y(v)), (1, 0))
        c.text((-0.03, Y(v)), lab, pos="left")
    for lo, hi, name, col, x in BANDS:
        c.rounded_rect(x, Y(lo), x + 0.42, Y(hi), 0.06, color=col, width=0.9, fill=tint(col, 0.82))
        c.text((x + 0.47, (Y(lo) + Y(hi)) / 2), name, pos="right", color=col if col == "accent" else "ink")
    # the thermal line, across the whole scale
    c.segment((0, Y(THERMAL)), (4.0, Y(THERMAL)), color="accent", width=1.2, dash="dashed")
    c.text((4.0, Y(THERMAL) - 0.02), "thermal jostle at body heat, 2.6", pos="below left", color="accent", gap=1.5)
