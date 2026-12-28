"""F1, Chapter 5, fig:molar-to-copies. Two logarithmic axes side by side for one Escherichia coli: concentration on
the left, the count of molecules on the right, joined by level lines. The whole ladder is one multiplication, by the
volume of the cell times Avogadro's number, about six hundred million. Volume and counting step from [milo2015].
"""

from _f1_05 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

XL, XR = 2.0, 6.0
# (height by powers of ten, concentration label, count label)
RUNGS = [
    (0.9, r"1\ \mathrm{nM}", r"\approx 1"),
    (2.25, r"1\ \mu\mathrm{M}", r"\approx 600"),
    (3.6, r"1\ \mathrm{mM}", r"\approx 6\times10^{5}"),
    (4.64, r"200\ \mathrm{mM}", r"\approx 10^{8}"),
]


@figure("f1-05-molar-to-copies", size=(w(0.85), 3.2), aspect="auto",
        alt="Two vertical axes side by side, both by powers of ten, joined by level lines. The left axis is"
            " concentration in an Escherichia coli, marked at one nanomolar, one micromolar, one millimolar and two"
            " hundred millimolar. The right axis is the count of molecules in the cell, marked at one, about six"
            " hundred, about six hundred thousand, and about one hundred million. A level line joins one nanomolar to"
            " about one copy, another joins one micromolar to about six hundred, and another joins two hundred"
            " millimolar to about one hundred million. A label reads multiply by six hundred million, the volume of"
            " the cell times Avogadro's number. The ladder shows that in a bacterium a concentration and a count are"
            " the same information, read on two scales.")
def molar_to_copies(c):
    ylo, yhi = 0.5, 5.1
    c.segment((XL, ylo), (XL, yhi), color="muted", width=1.0, arrow="->")
    c.segment((XR, ylo), (XR, yhi), color="muted", width=1.0, arrow="->")
    c.text((XL, yhi + 0.25), "concentration", pos="center", size="footnotesize", color="mutedtext")
    c.text((XR, yhi + 0.25), "count in the cell", pos="center", size="footnotesize", color="mutedtext")

    for y, conc, count in RUNGS:
        c.point((XL, y), color="ink", r=2.0)
        c.point((XR, y), color="ink", r=2.0)
        c.segment((XL, y), (XR, y), color="muted", width=0.6, dash="dotted")
        c.label((XL - 0.2, y), conc, pos="left", size="footnotesize", color="ink")
        c.label((XR + 0.2, y), count, pos="right", size="footnotesize", color="ink")

    c.label(((XL + XR) / 2, 3.12), r"\times\, 6\times10^{8}", pos="center", size="footnotesize", color="accent")
    c.text(((XL + XR) / 2, 2.76), "V times Avogadro's number", pos="center",
           size="footnotesize", color="accent")
