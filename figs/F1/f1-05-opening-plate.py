"""F1, Chapter 5, fig:opening-plate. One Escherichia coli drawn large, its volume one femtolitre, holding a single
molecule, with the one line of arithmetic that turns one nanomolar into one copy. The chapter in one view. The
volume and the counting step come from Cell Biology by the Numbers [milo2015] and Physical Biology of the Cell
[phillips2012].
"""

from _f1_05 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-05-opening-plate", size=(w(1), 3.2), aspect="auto",
        alt="A single Escherichia coli cell drawn large as a rounded rod, labelled with its volume, one femtolitre,"
            " which is the same as one cubic micrometre. Inside the cell sits one small filled dot, labelled one"
            " molecule. Below the cell a short line of arithmetic reads: one nanomolar times one femtolitre times"
            " Avogadro's number is about one. The plate says that a molecule held at one nanomolar is present at about"
            " one copy in a bacterium, so a concentration turns into a count of molecules through the volume of the"
            " cell and Avogadro's number.")
def opening_plate(c):
    # the cell, a rounded rod
    c.rounded_rect(1.2, 4.0, 8.8, 7.0, 1.5, color="ink", width=1.4, fill=tint("accent", 0.9))
    c.text((5.0, 6.55), "one E. coli", pos="center", size="small", color="mutedtext")
    c.label((5.0, 5.95), r"V = 1\ \mathrm{fL} = 1\ \mu\mathrm{m}^3", pos="center", size="small", color="ink")
    # one molecule inside
    c.point((5.0, 4.9), color="ink", r=3.2)
    c.text((5.0, 4.55), "one molecule", pos="below", size="footnotesize", color="mutedtext")
    # the one line of arithmetic
    c.label((5.0, 2.2),
            r"1\ \mathrm{nM}\times 1\ \mathrm{fL}\times N_A \approx 1",
            pos="center", size="normalsize", color="ink")
    c.text((5.0, 1.1), "one nanomolar is about one molecule in a bacterium",
           pos="center", size="footnotesize", color="mutedtext")
