"""F2, Chapter 5, fig:strength-ladder. The energy to break one bond, per mole, on a logarithmic scale from about
0.3 to 500 kJ/mol. Four bands: covalent bonds high, ionic and hydrogen bonds in the middle, van der Waals low, with
a dashed line for the thermal energy at body heat, about 2.6 kJ/mol."""

from _f2_05 import CODE, log_y, w  # noqa: F401
from bhb.figlib import figure, tint

LO, HI = 0.3, 500.0
THERMAL = 2.6

DECADES = [(0.3, "0.3"), (1, "1"), (3, "3"), (10, "10"), (30, "30"), (100, "100"), (300, "300")]
# (low, high, label, column)
BANDS = [
    (150, 500, "covalent bonds", "ink"),
    (5, 50, "hydrogen bonds", "accent"),
    (4, 40, "ionic attraction", "muted"),
    (0.3, 2, "van der Waals", "ink"),
]


@figure("f2-05-strength-ladder", size=(w(0.85), 3.4), aspect="auto",
        alt="A vertical scale of energy per mole on a logarithmic axis from about 0.3 to 500 kilojoules per mole. Four"
            " bands sit on it: covalent bonds high, from about 150 to 500; ionic attraction and the hydrogen bond"
            " overlapping near 5 to 50; and van der Waals contacts low, below 2. A dashed accent line across the scale"
            " marks the thermal energy at body heat, about 2.6 kilojoules per mole, cutting through the lowest band.")
def strength_ladder(c):
    y0, y1, spine = 4, 96, 22

    def Y(v):
        return log_y(v, LO, HI, y0, y1)

    # spine with ticks at powers and part-powers of ten
    c.segment((spine, y0), (spine, y1), color="ink", width=1.2)
    c.text((spine - 6, y1 + 3), "kJ/mol", pos="center", size="footnotesize", color="mutedtext")
    for v, lab in DECADES:
        y = Y(v)
        c.tick((spine, y), (-1, 0), length=2.6)
        c.text((spine - 2.3, y), lab, pos="left", size="footnotesize", color="mutedtext")

    # the four bands as rounded bars, in two columns so the overlapping two sit side by side
    cols = {"covalent bonds": (30, 44), "hydrogen bonds": (30, 44), "ionic attraction": (48, 62),
            "van der Waals": (30, 44)}
    for lo, hi, name, col in BANDS:
        x0, x1 = cols[name]
        yb, yt = Y(lo), Y(hi)
        c.rounded_rect(x0, yb, x1, yt, 1.6, color=col, width=0.9,
                       fill=tint("accent" if col == "accent" else "ink", 0.85))
        c.text(((x0 + x1) / 2, (yb + yt) / 2), name, pos="center", size="footnotesize",
               color="accent" if col == "accent" else "ink")

    # the thermal line
    yl = Y(THERMAL)
    c.segment((spine, yl), (70, yl), color="accent", width=1.2, dash="dashed")
    c.text((70, yl), "thermal jostle at body heat, 2.6", pos="right", size="footnotesize", color="accent")
