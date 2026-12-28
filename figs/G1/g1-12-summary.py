"""G1, Chapter 12, fig:summary. The five changes and their two signs, one in a cross and one under the microscope,
on one table: a deletion, a duplication, an inversion, a reciprocal translocation and polyploidy.
"""

from _g1_12 import CODE, bands, hbar, w  # noqa: F401
from bhb.figlib import figure, tint

HW = 0.08
DARK = tint("ink", 0.45)
LITE = tint("accent", 0.4)


def i_deletion(c, x, y):
    hbar(c, x - 0.5, x - 0.08, y, hw=HW, colour="ink", fill="white")
    hbar(c, x + 0.1, x + 0.5, y, hw=HW, colour="ink", fill="white")


def i_duplication(c, x, y):
    hbar(c, x - 0.5, x + 0.5, y, hw=HW, colour="ink", fill="white")
    bands(c, [x - 0.08, x + 0.08], y, hw=HW, colour="accent", width=1.8)


def i_inversion(c, x, y):
    hbar(c, x - 0.5, x + 0.5, y, hw=HW, colour="ink", fill="white")
    bands(c, [x - 0.12, x, x + 0.12], y, hw=HW, colour="accent", width=1.8)
    c.arc((x, y + 0.11), 0.15, 20, 160, color="muted", width=0.7, arrow="<-")


def i_translocation(c, x, y):
    c.rounded_rect(x - 0.5, y + 0.03, x + 0.02, y + 0.03 + 2 * HW, 0.05, color="ink", width=0.8, fill=DARK)
    c.rounded_rect(x - 0.02, y - 0.03 - 2 * HW, x + 0.5, y - 0.03, 0.05, color="ink", width=0.8, fill=LITE)


def i_polyploidy(c, x, y):
    for dy in (0.14, 0.0, -0.14):
        c.rounded_rect(x - 0.45, y + dy - 0.04, x + 0.45, y + dy + 0.04, 0.04,
                       color="ink", width=0.8, fill=DARK)


ROWS = [
    (i_deletion, "deletion", ["a recessive shows from", "one copy: pseudodominance"], ["a loop opposite the gap"]),
    (i_duplication, "duplication", ["the trait tracks the", "number of copies"], ["a loop over the extra copy"]),
    (i_inversion, "inversion", ["almost no recombinants", "from inside it"], ["a paired loop with", "a lost crossover"]),
    (i_translocation, "translocation", ["about half the seed", "or pollen fails"], ["a cross of four chromosomes"]),
    (i_polyploidy, "polyploidy", ["an odd number of", "sets is sterile"], ["a set with no partner"]),
]


@figure("g1-12-summary", size=(w(0.95), 3.5), aspect="equal",
        alt="A table of five rows, one for each change, with three columns: the change, its sign in a cross, and its"
            " sign under the microscope. Row one, deletion: a chromosome bar with a gap; cross sign, a recessive"
            " shows from one copy, pseudodominance; microscope sign, a loop opposite the gap. Row two, duplication: a"
            " bar with a segment drawn twice; cross sign, the trait tracks the number of copies; microscope sign, a"
            " loop over the extra copy. Row three, inversion: a bar with a reversed middle; cross sign, almost no"
            " recombinants from inside it; microscope sign, a paired loop with a lost crossover. Row four,"
            " translocation: two bars that have swapped ends; cross sign, about half the seed or pollen fails;"
            " microscope sign, a cross of four chromosomes. Row five, polyploidy: three stacked sets; cross sign, an"
            " odd number of sets is sterile; microscope sign, a set with no partner to pair with. A line reads: read"
            " each change in a cross and under the microscope.")
def summary(c):
    x_icon, x_cross, x_micro = 1.2, 4.9, 9.1
    top = 7.2
    # header
    c.text((x_icon, top), "change", pos="center", size="footnotesize")
    c.text((x_cross, top), "sign in a cross", pos="center", size="footnotesize")
    c.text((x_micro, top), "sign under the microscope", pos="center", size="footnotesize")
    c.segment((0.3, top - 0.35), (11.2, top - 0.35), color="muted", width=1.0)
    for r, (icon, name, cross, micro) in enumerate(ROWS):
        y = top - 0.95 - 1.2 * r
        icon(c, x_icon, y + 0.22)
        c.text((x_icon, y - 0.3), name, pos="center", size="footnotesize")
        for k, line in enumerate(cross):
            c.text((x_cross, y + 0.18 - 0.34 * k), line, pos="center", size="footnotesize", color="mutedtext")
        for k, line in enumerate(micro):
            c.text((x_micro, y + 0.18 - 0.34 * k), line, pos="center", size="footnotesize", color="mutedtext")
        c.segment((0.3, y - 0.6), (11.2, y - 0.6), color="light", width=0.7)
    c.text((5.75, top - 0.95 - 1.2 * 5 - 0.1), "read each change in a cross and under the microscope",
           pos="center", size="footnotesize", color="mutedtext")
