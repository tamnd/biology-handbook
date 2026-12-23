"""G1, Chapter 12, fig:rearrangement-meiosis. The three structural changes as they pair in one meiosis. A deletion
loops the extra length of the normal chromosome out opposite the gap. An inversion twists the reversed stretch into
a loop so it can meet its partner. A reciprocal translocation brings four chromosomes into a cross. Each shape is
the plain sign of its change under the microscope.
"""

from _g1_12 import CODE, hbar, w  # noqa: F401
from bhb.figlib import figure, tint

HW = 0.1
DARK = tint("ink", 0.45)
LITE = tint("accent", 0.4)


def deletion_panel(c, x, y):
    # two paired chromosomes, the lower one short; the upper loops out opposite the gap
    hbar(c, x - 0.9, x - 0.1, y + 0.18, hw=HW, colour="ink", fill="white")
    hbar(c, x + 0.1, x + 0.9, y + 0.18, hw=HW, colour="ink", fill="white")
    hbar(c, x - 0.9, x + 0.9, y - 0.18, hw=HW, colour="ink", fill="white")
    # the loop on the upper chromosome, opposite the gap
    c.spline([(x - 0.1, y + 0.18 + HW), (x - 0.02, y + 0.62), (x + 0.02, y + 0.62),
              (x + 0.1, y + 0.18 + HW)], color="ink", width=1.0)
    c.text((x, y + 0.72), "deletion loop:", pos="above", size="footnotesize")
    c.text((x, y - 0.5), "extra bulges out", pos="below", size="footnotesize", color="mutedtext")


def inversion_panel(c, x, y):
    hbar(c, x - 0.9, x - 0.35, y, hw=HW, colour="ink", fill="white")
    c.spline([(x - 0.35, y + HW), (x - 0.12, y + 0.6), (x + 0.12, y + 0.6), (x + 0.35, y + HW)],
             color="ink", width=1.1)
    c.spline([(x - 0.35, y - HW), (x - 0.12, y - 0.6), (x + 0.12, y - 0.6), (x + 0.35, y - HW)],
             color="accent", width=1.1)
    hbar(c, x + 0.35, x + 0.9, y, hw=HW, colour="ink", fill="white")
    c.text((x, y + 0.72), "inversion loop:", pos="above", size="footnotesize")
    c.text((x, y - 0.72), "reversed stretch lines up", pos="below", size="footnotesize", color="mutedtext")


def translocation_panel(c, x, y):
    c.rounded_rect(x - HW, y + 0.15, x + HW, y + 0.95, 0.08, color="ink", width=0.9, fill=DARK)
    c.rounded_rect(x - HW, y - 0.95, x + HW, y - 0.15, 0.08, color="ink", width=0.9, fill=LITE)
    c.rounded_rect(x - 0.95, y - HW, x - 0.15, y + HW, 0.08, color="ink", width=0.9, fill=LITE)
    c.rounded_rect(x + 0.15, y + HW, x + 0.95, y - HW, 0.08, color="ink", width=0.9, fill=DARK)
    c.circle((x, y), 0.07, color="ink", width=0.9, fill="white")
    c.text((x, y + 1.15), "translocation cross:", pos="above", size="footnotesize")
    c.text((x, y - 1.15), "four chromosomes share genes", pos="below", size="footnotesize", color="mutedtext")


@figure("g1-12-rearrangement-meiosis", size=(w(1), 3.0), aspect="equal",
        alt="Three panels side by side, each showing how a pair or group of chromosomes pairs in meiosis. The left"
            " panel, a deletion, shows two chromosomes lined up gene for gene; one is shorter, and the longer normal"
            " one buckles out into a small loop opposite the missing stretch, labelled deletion loop, extra bulges"
            " out. The middle panel, an inversion, shows two chromosomes that both twist into a matching loop so the"
            " reversed stretch of one can lie against the normal stretch of the other, labelled inversion loop,"
            " reversed stretch lines up. The right panel, a reciprocal translocation, shows four chromosomes meeting"
            " in a cross with the break point at the centre and an arm reaching to each, labelled translocation"
            " cross, four chromosomes share genes. A line reads: each change makes its own shape when the"
            " chromosomes pair.")
def rearrangement_meiosis(c):
    deletion_panel(c, 1.3, 3.0)
    inversion_panel(c, 4.6, 3.0)
    translocation_panel(c, 7.9, 3.0)
    c.segment((3.0, 1.5), (3.0, 4.2), color="light", width=0.8)
    c.segment((6.2, 1.5), (6.2, 4.2), color="light", width=0.8)
    c.text((4.6, 1.1), "each change makes its own shape when the chromosomes pair",
           pos="below", size="footnotesize", color="mutedtext")
