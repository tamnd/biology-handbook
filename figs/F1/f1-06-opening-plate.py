"""F1, Chapter 6, fig:opening-plate. Two panels at one scale: proteins in a dilute laboratory tube, and the same kind
of proteins in the crowd of a cell. The only difference is how many molecules fill the space. After Goodsell's
drawn-to-scale cells [goodsell1991]; the cell concentration from Zimmerman and Trach [zimmerman1991].
"""

from _f1_06 import CODE, blob, pack, ribosome, w, wave  # noqa: F401
from bhb.figlib import figure


@figure("f1-06-opening-plate", size=(w(1), 3.0), panels=2, cols=2, aspect="equal",
        alt="Two panels at the same scale. The left panel, marked a test tube, shows two protein shapes far"
            " apart in clear space, the way an enzyme is studied in the laboratory. The right panel, marked the"
            " inside of a cell, shows the same kind of protein shapes packed so close that they almost touch,"
            " with two ribosomes, a strand of DNA and a strand of RNA between them and only thin channels of"
            " water left. Both panels are drawn to one scale, so the only difference is how many molecules fill"
            " the space. The cell holds about a hundred times as many large molecules in the same volume as the"
            " tube.")
def opening_plate(*ps):
    # the unit of the canvas is one nanometre, and both panels show a square of 60 nm
    side = 60
    for c in ps:
        c.rounded_rect(0, 0, side, side, 1.2, color="ink", width=1.2, fill="white")
    # left: a dilute test tube, two proteins far apart in clear space
    c = ps[0]
    blob(c, 16, 43, 2.7, seed=0.2)
    blob(c, 42, 17, 2.4, seed=1.1)
    c.caption = "a test tube, 1 to 10 g/L"
    # right: the crowd of a cell, with ribosomes 20 nm across, a strand of DNA and one of RNA
    c = ps[1]
    machines = [(12.5, 47, 10), (46.5, 13.5, 10)]
    dna = wave(1.5, 21.5, 63, 2.6, 1.5, tilt=0.42)
    rna = wave(3, 5, 27, 1.8, 2)
    c.spline(dna, color="ink", width=1.0, real=2.0)
    c.spline(dna, color="light", width=0.5, real=1.3)
    c.path(rna, color="ink", width=1.0)
    for x, y, r in machines:
        ribosome(c, x, y, r)
    for i, (x, y, r) in enumerate(pack(side, side, 90, (2.0, 2.9), 0.35, 4, machines, [(dna, 1.0), (rna, 0.3)])):
        blob(c, x, y, r, seed=i, width=0.8)
    c.caption = "the inside of a cell, 300 to 400 g/L"
