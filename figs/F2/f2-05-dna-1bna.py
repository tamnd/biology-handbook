"""F2, Chapter 5, fig:dna-1bna. The Drew dodecamer CGCGAATTCGCG, Protein Data Bank entry 1BNA, drawn as a double
helix from the measured atom positions. The sequence is marked along one strand, and a bracket notes the stacked base
pairs."""

import numpy as np

from _f2_05 import CODE, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.mol import nucleic

SEQ = "CGCGAATTCGCG"


@figure("f2-05-dna-1bna", size=(w(0.85), 3.2), aspect="auto",
        alt="A DNA double helix drawn from the measured atom positions of Protein Data Bank entry 1BNA. Two backbone"
            " ribbons wind round each other in a right-handed spiral. Between them flat base pairs stack one above"
            " another. The sequence C G C G A A T T C G C G is marked along one strand, and a bracket marks the"
            " stacked base pairs inside.")
def dna_1bna(c):
    axis = [(3.0, y) for y in np.linspace(0.3, 9.7, 60)]
    nucleic.dna(c, form="helix", seq=SEQ, level=2, path=axis, ends=True)

    # the sequence along the right, one letter per step up the helix
    ys = np.linspace(0.8, 9.2, len(SEQ))
    for b, y in zip(SEQ, ys):
        c.text((5.2, y), b, pos="center", size="footnotesize", color="mutedtext")
    c.text((5.2, 9.9), "sequence", pos="above", size="footnotesize", color="mutedtext")

    # a bracket marking the stacked base pairs
    c.brace((1.1, 1.0), (1.1, 9.0), label=r"\text{stacked base pairs}", color="accent")
    c.text((3.0, -0.1), "entry 1BNA", pos="below", size="footnotesize", color="mutedtext")
