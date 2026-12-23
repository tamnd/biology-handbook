"""F2, Chapter 14, fig:ph-across-scales. A pH ladder of living fluids and their surroundings."""

from _f2_14 import CODE, w  # noqa: F401
from bhb.figlib import figure

LO, HI = 0, 14
XAXIS = 3.0

# (pH at the point, label text, colour, pH height to place the label text)
MARKS = [
    (2.0, "stomach contents", "accent", 2.0),
    (5.0, "lysosome", "accent", 5.0),
    (7.2, "cell cytoplasm", "ink", 6.5),
    (7.4, "blood", "ink", 7.5),
    (8.0, "small intestine", "muted", 9.3),
    (8.1, "ocean surface", "muted", 10.4),
    (8.5, "pancreatic fluid", "muted", 11.5),
]


@figure("f2-14-ph-across-scales", size=(w(0.85), 3.4), aspect="auto",
        alt="A vertical pH ladder from 0 at the bottom to 14 at the top, with living fluids and surroundings marked at"
            " their pH. Near the bottom, stomach contents at pH 2 and lysosome inside the cell at pH 5. In the middle,"
            " ocean surface at pH 8.1, blood at pH 7.4, and the cell cytoplasm at pH 7.2, all close together and"
            " marked as tightly held. Near the top, the small intestine at pH 8 and pancreatic fluid at pH 8.5. A"
            " bracket on the right marks the narrow band from 7 to 8 as the range of most life.")
def ph_across_scales(c):
    def Y(ph):
        return (ph - LO) / (HI - LO) * 6.6 + 0.3
    c.path([(XAXIS, Y(LO)), (XAXIS, Y(HI))], color="ink", width=1.0, arrow="->")
    c.label((XAXIS, Y(HI)), r"\mathrm{pH}", pos="above", size="footnotesize", color="ink")
    for ph in (0, 2, 4, 6, 8, 10, 12, 14):
        c.tick((XAXIS, Y(ph)), (1, 0), length=3.0)
        c.label((XAXIS, Y(ph)), str(ph), pos="left", size="footnotesize", color="mutedtext", tick=True)
    for ph, name, col, lph in MARKS:
        c.point((XAXIS, Y(ph)), color=col, r=1.6)
        c.path([(XAXIS, Y(ph)), (XAXIS + 0.5, Y(lph))], color=col, width=0.7)
        c.text((XAXIS + 0.6, Y(lph)), name, pos="right", size="footnotesize", color=col)
    # the bracket marking the narrow band of most life
    c.brace((XAXIS - 0.2, Y(8.0)), (XAXIS - 0.2, Y(7.0)), color="ink", amplitude=4.0)
    c.text((XAXIS - 0.95, Y(7.5)), "range of", pos="center", size="footnotesize", color="ink")
    c.text((XAXIS - 0.95, Y(7.5) - 0.28), "most life", pos="center", size="footnotesize", color="ink")
