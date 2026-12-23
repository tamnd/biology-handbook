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
SMALL_COUNTS = [1, 0, 2, 0, 0, 1, 1, 0, 2, 0, 1, 0]


@figure("f1-05-summary", size=(w(0.75), 3.4), aspect="auto",
        alt="The chapter in one picture. In the centre is the relation: the count equals the concentration times the"
            " volume times Avogadro's number. An arrow to the left, labelled divide, leads from a count back to a"
            " concentration. To the right stand three worked rungs for an Escherichia coli: one nanomolar gives about"
            " one copy, one micromolar gives about six hundred, two hundred millimolar gives about one hundred"
            " million. Below sits a field of cells with an average of one copy each, some empty and some with two,"
            " labelled chance rules when the count is small.")
def summary(c):
    # the central relation
    c.rounded_rect(0.5, 5.3, 6.9, 6.7, 0.22, color="ink", width=1.2, fill=tint("accent", 0.9))
    c.label((3.7, 6.0), r"N = c\, V\, N_A", pos="center", size="large", color="ink")

    # the inverse, to the left
    c.arrow((2.3, 5.3), (1.1, 4.4), color="muted", width=0.9)
    c.text((1.0, 4.55), "divide", pos="left", size="footnotesize", color="accent")
    c.text((1.0, 4.2), "count back to a concentration", pos="right", size="footnotesize", color="mutedtext")

    # three worked rungs, to the right
    c.text((9.3, 6.95), "in an E. coli", pos="center", size="footnotesize", color="mutedtext")
    for i, (conc, count) in enumerate(RUNGS):
        y = 6.4 - i * 0.6
        c.label((8.8, y), conc, pos="left", size="footnotesize", color="ink")
        c.arrow((9.0, y), (9.6, y), color="muted", width=0.7)
        c.label((9.8, y), count, pos="right", size="footnotesize", color="ink")

    # a field of cells with a small average, below
    cols, rows, size, gap = 6, 2, 0.5, 0.12
    x0, y0 = 1.3, 1.3
    for i in range(cols * rows):
        col, row = i % cols, i // cols
        cx = x0 + col * (size + gap) + size / 2
        cy = y0 + row * (size + gap) + size / 2
        empty = SMALL_COUNTS[i] == 0
        c.rounded_rect(cx - size / 2, cy - size / 2, cx + size / 2, cy + size / 2, 0.05,
                       color="muted", width=0.7, fill=tint("ink", 0.97) if empty else tint("accent", 0.9))
        for k in range(SMALL_COUNTS[i]):
            c.point((cx - 0.08 + k * 0.16, cy), color="ink", r=1.4)
    c.text((5.0, 0.95), "chance rules when the count is small", pos="below", size="footnotesize", color="mutedtext")
