"""F1, Chapter 5, fig:summary. The chapter in one picture. A count is a concentration times a volume times Avogadro's
number, and the relation runs both ways. In an E. coli the rule reads one nanomolar as about one copy. When the count
is small, the average hides a scatter, and chance rules.
"""

from _f1_05 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


RUNGS = [
    (r"1\ \mathrm{nM}", r"\approx 1"),
    (r"1\ \mu\mathrm{M}", r"\approx 600"),
    (r"200\ \mathrm{mM}", r"\approx 10^{8}"),
]
SMALL_COUNTS = [1, 0, 2, 1, 0, 1, 1, 0, 3, 1, 2, 0]          # an average of one copy


@figure("f1-05-summary", size=(w(0.75), 2.8), aspect="equal",
        alt="The chapter in one picture. In the centre is the relation: the count equals the concentration times the"
            " volume times Avogadro's number. An arrow to the left, labelled divide, leads from a count back to a"
            " concentration. To the right stand three worked rungs for an Escherichia coli: one nanomolar gives about"
            " one copy, one micromolar gives about six hundred, two hundred millimolar gives about one hundred"
            " million. Below sits a field of cells with an average of one copy each, some empty and some with two,"
            " labelled chance rules when the count is small.")
def summary(c):
    # the central relation; the unit of the canvas is one inch
    c.rounded_rect(0.0, 1.95, 2.0, 2.45, 0.06, color="ink", width=1.2, fill=tint("accent", 0.9))
    c.label((1.0, 2.2), r"N = c\, V\, N_A", pos="center", size="large", color="ink")
    # the inverse, below
    c.arrow((1.0, 1.92), (1.0, 1.55), color="accent", width=0.9)
    c.text((1.1, 1.75), "\\strut divide", pos="right", size="footnotesize", color="accent", gap=0)
    c.text((1.0, 1.42), "\\strut count back to a concentration", size="footnotesize", color="mutedtext")
    # three worked rungs, to the right
    c.text((3.15, 2.36), "\\strut in an E. coli", size="footnotesize", color="mutedtext")
    for i, (conc, count) in enumerate(RUNGS):
        y = 2.08 - i * 0.24
        c.label((2.95, y), conc, pos="left", size="footnotesize", color="ink", gap=0)
        c.arrow((3.02, y), (3.27, y), color="muted", width=0.7)
        c.label((3.34, y), count, pos="right", size="footnotesize", color="ink", gap=0)
    # a field of cells with an average of one copy, below
    side, gap = 0.32, 0.07
    x0 = (3.8 - 6 * side - 5 * gap) / 2
    for i, n in enumerate(SMALL_COUNTS):
        x, y = x0 + (i % 6) * (side + gap), 0.28 + (1 - i // 6) * (side + gap)
        c.rounded_rect(x, y, x + side, y + side, 0.04, color="muted", width=0.7,
                       fill=tint("accent", 0.9) if n else tint("ink", 0.97))
        for k in range(n):
            c.point((x + side / 2 + 0.09 * (k - (n - 1) / 2), y + side / 2 + 0.04 * (-1) ** k * (n > 1)), color="ink", r=1.4)
    c.text((1.9, 0.12), "\\strut chance rules when the count is small", size="footnotesize", color="mutedtext")
