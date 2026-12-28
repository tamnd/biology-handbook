"""F3, Chapter 3, fig:f3-03-across-scales. One phosphate group on ATP, in a cell and in a body."""

from _f3_03 import PO
from _f3_kit import CODE, Mol, Part, adenosine, f, inch, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-03-across-scales",
    size=(5.02, 1.9),
    alt="A path with four stops, left to right, each a growing orange circle, showing one functional group"
    " reaching across scales. The group, a phosphate, about a tenth of a nanometre. The molecule, ATP,"
    " about a nanometre. The cell, which spends ATP, about ten micrometres. The body, which runs on ATP,"
    " about a metre. The circles grow from left to right to show the change in size.")
def across_scales(c):
    inch(c)
    stops = (
        (0.42, 0.3, "the group|a phosphate|about 0.1 nm"),
        (1.5, 0.4, "the molecule|ATP|about 1 nm"),
        (2.8, 0.5, "the cell|spends ATP|about 10 µm"),
        (4.35, 0.62, "the body|runs on ATP|about 1 m"),
    )
    for i, (x, r, words) in enumerate(stops):
        c.circle((x, 0), r, color=PO, width=1.3, fill=tint(PO, 0.88))
        lines(c, (x, -0.7), words, pos="below", gap=0)
        if i:
            c.arrow((stops[i - 1][0] + stops[i - 1][1] + 0.05, 0), (x - r - 0.05, 0), color="muted", width=1.0)
    Mol(c, (0.42, 0), "P 0,0; O1 P 90; O2 P 0; O3 P -90; O4 P 180", b=0.19)
    m = adenosine(c, (1.62, 0.12), 3, b=0.062, bare=True, width=0.7)
    for k in "ABG":
        c.point(m[f"P{k}"], color=PO, r=1.8)
    part = Part(c, (2.8, 0))
    part.spline(
        [
            (-0.34, 0.04),
            (-0.22, 0.26),
            (0.05, 0.3),
            (0.3, 0.2),
            (0.34, -0.06),
            (0.2, -0.27),
            (-0.08, -0.3),
            (-0.3, -0.2),
        ],
        closed=True,
        color="ink",
        width=1.0,
        fill=tint("membrane", 0.8),
    )
    part.circle((0.04, 0.03), 0.12, color="ink", width=0.8, fill=tint("dna", 0.7))
    for x, y in ((-0.2, 0.08), (0.22, 0.05), (-0.1, -0.18), (0.14, -0.19), (0.05, 0.22)):
        part.point((x, y), color=PO, r=1.6)
    part = Part(c, (4.35, 0))
    part.circle((0, 0.36), 0.09, color="ink", width=1.0, fill="white")
    part.path(
        [
            (-0.08, 0.24),
            (0.08, 0.24),
            (0.15, 0.19),
            (0.2, -0.08),
            (0.14, -0.09),
            (0.1, 0.1),
            (0.09, -0.1),
            (0.09, -0.48),
            (0.02, -0.48),
            (0, -0.14),
            (-0.02, -0.48),
            (-0.09, -0.48),
            (-0.09, -0.1),
            (-0.1, 0.1),
            (-0.14, -0.09),
            (-0.2, -0.08),
            (-0.15, 0.19),
        ],
        closed=True,
        color="ink",
        width=1.0,
        fill="white",
    )
