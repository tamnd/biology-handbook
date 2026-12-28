"""G1, Chapter 12, fig:rearrangement-meiosis. The three structural changes as they pair in one meiosis. A deletion
loops the extra length of the normal chromosome out opposite the gap. An inversion twists the reversed stretch into
a loop so it can meet its partner. A reciprocal translocation brings four chromosomes into a cross. Each shape is
the plain sign of its change under the microscope.
"""

from _g1_12 import CODE, cross_of_four, hbar, inversion_loop, looped, w  # noqa: F401
from bhb.figlib import figure, tint


HW = 0.1
DARK = tint("ink", 0.45)
LITE = tint("accent", 0.4)


def words(c, x, over, under):
    c.text((x, 4.35), over, pos="above", size="footnotesize")
    for k, line in enumerate(under):
        c.text((x, 1.75 - 0.38 * k), line, pos="below", size="footnotesize", color="mutedtext")


def deletion_panel(c, x, y):
    """The normal chromosome loops out over the gap of the shorter one below it."""
    looped(c, x - 1.2, x - 0.12, x + 0.12, x + 1.2, y, HW, r=0.4)
    for x0, x1 in ((x - 1.3, x - 0.12), (x + 0.12, x + 1.3)):
        hbar(c, x0, x1, y - 0.28, hw=HW, fill=DARK)


@figure("g1-12-rearrangement-meiosis", size=(w(1), 3.0), aspect="equal",
        alt="Three panels side by side, each showing how a pair or group of chromosomes pairs in meiosis. The"
            " left panel, a deletion, shows two chromosomes lined up gene for gene; one is shorter, and the"
            " longer normal one buckles out into a small loop opposite the missing stretch, labelled deletion"
            " loop, extra bulges out. The middle panel, an inversion, shows two chromosomes that both twist into"
            " a matching loop so the reversed stretch of one can lie against the normal stretch of the other,"
            " labelled inversion loop, reversed stretch lines up. The right panel, a reciprocal translocation,"
            " shows four chromosomes meeting in a cross with the break point at the centre, each bent there so"
            " that it lies along two arms, labelled translocation cross, four chromosomes share genes. A line"
            " reads: each change makes its own shape when the chromosomes pair.")
def rearrangement_meiosis(c):
    deletion_panel(c, 1.5, 2.8)
    words(c, 1.5, "deletion loop:", ("extra bulges out",))
    inversion_loop(c, 5.0, 2.5, 0.62, 1.35, 0.075, width=2.0)
    words(c, 5.0, "inversion loop:", ("reversed stretch", "lines up"))
    cross_of_four(c, 8.5, 3.05, (1.05, 1.05, 1.05, 1.05), 0.09, 0.115, DARK, LITE)
    words(c, 8.5, "translocation cross:", ("four chromosomes", "share genes"))
    c.segment((3.25, 1.0), (3.25, 4.8), color="light", width=0.8)
    c.segment((6.75, 1.0), (6.75, 4.8), color="light", width=0.8)
    c.text((5.0, 0.7), "each change makes its own shape when the chromosomes pair",
           pos="below", size="footnotesize", color="mutedtext")
