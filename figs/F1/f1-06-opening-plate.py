"""F1, Chapter 6, fig:opening-plate. Two panels at one scale: proteins in a dilute laboratory tube, and the same kind

of proteins in the crowd of a cell. The only difference is how many molecules fill the space. After Goodsell's
drawn-to-scale cells [goodsell1991]; the cell concentration from Zimmerman and Trach [zimmerman1991].
"""

from _f1_06 import CODE, blob, crowd, rna, ribosome, w  # noqa: F401
from bhb.figlib import figure

R = 0.6                        # the drawn radius of a protein, the same in both panels


@figure("f1-06-opening-plate", size=(w(1), 3.2), panels=2, cols=2, aspect="equal",
        alt="Two panels at the same scale. The left panel, marked a test tube, shows a few protein shapes scattered"
            " in clear space with wide gaps between them, the way an enzyme is studied in the laboratory. The right"
            " panel, marked the inside of a cell, shows the same kind of protein shapes packed almost solid, with"
            " ribosomes, strands of RNA and DNA threaded between them and only thin channels of water left. Both"
            " panels are drawn to one scale, so the only difference is how many molecules fill the space. The cell"
            " holds about a hundred times as many large molecules in the same volume as the tube.")
def opening_plate(*ps):
    # left: a dilute test tube, a few proteins in clear space
    c = ps[0]
    c.rounded_rect(3.2, 0.6, 6.8, 9.2, 1.7, color="ink", width=1.2, fill="white")
    for x, y, s in [(4.4, 7.3, 0.2), (5.7, 5.6, 1.1), (4.3, 3.4, 2.0), (5.6, 8.4, 0.7), (4.9, 1.9, 1.5)]:
        blob(c, x, y, R, seed=s)
    c.caption = "a test tube, 1 to 10 g/L"

    # right: the crowd of a cell, packed about a quarter full with a few larger machines
    c = ps[1]
    c.rounded_rect(0.4, 0.4, 9.6, 9.6, 0.5, color="ink", width=1.2, fill="white")
    crowd(c, 1.0, 1.0, 9.0, 9.0, step=1.45, r=R, seed=0.0)
    ribosome(c, 2.4, 7.6, 1.0)
    ribosome(c, 7.2, 2.6, 1.0)
    rna(c, 3.2, 4.5, 3.4)
    c.caption = "the inside of a cell, 300 to 400 g/L"
