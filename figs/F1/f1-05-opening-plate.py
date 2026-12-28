"""F1, Chapter 5, fig:opening-plate. One Escherichia coli drawn large, its volume one femtolitre, holding a single
molecule, with the one line of arithmetic that turns one nanomolar into one copy. The chapter in one view. The
volume and the counting step come from Cell Biology by the Numbers [milo2015] and Physical Biology of the Cell
[phillips2012].
"""

from _f1_05 import CODE, w  # noqa: F401
from _f1_shapes import rod
from bhb.figlib import figure, tint


@figure("f1-05-opening-plate", size=(w(1), 3.0), aspect="equal",
        alt="A single Escherichia coli cell drawn large as a rounded rod, labelled with its volume, one femtolitre,"
            " which is the same as one cubic micrometre. Inside the cell sits one small filled dot, labelled one"
            " molecule. Below the cell a short line of arithmetic reads: one nanomolar times one femtolitre times"
            " Avogadro's number is about one. The plate says that a molecule held at one nanomolar is present at about"
            " one copy in a bacterium, so a concentration turns into a count of molecules through the volume of the"
            " cell and Avogadro's number.")
def opening_plate(c):
    # the cell, a rod; the unit of the canvas is one inch
    rod(c, 2.6, 1.75, 4.6, 1.9, fill=tint("accent", 0.9), width=1.4)
    c.text((2.6, 2.42), "\\strut one E. coli", size="small", color="mutedtext")
    c.label((2.6, 2.18), r"V = 1\ \mathrm{fL} = 1\ \mu\mathrm{m}^3", pos="center", size="small", color="ink")
    # one molecule inside
    c.point((2.6, 1.6), color="ink", r=3.2)
    c.text((2.6, 1.4), "\\strut one molecule", size="footnotesize", color="mutedtext")
    # the one line of arithmetic
    c.label((2.6, 0.42), r"1\ \mathrm{nM}\times 1\ \mathrm{fL}\times N_A \approx 1", pos="center", size="normalsize", color="ink")
    c.text((2.6, 0.12), "\\strut one nanomolar is about one molecule in a bacterium", size="footnotesize",
           color="mutedtext")
