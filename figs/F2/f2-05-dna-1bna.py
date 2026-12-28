"""F2, Chapter 5, fig:dna-1bna. The Drew dodecamer CGCGAATTCGCG, Protein Data Bank entry 1BNA, drawn as a double
helix from the measured atom positions. The sequence is marked along one strand, and a bracket notes the stacked base
pairs."""

import numpy as np

from _f2_05 import CODE, w  # noqa: F401
from bhb.figlib import bio, figure
from bhb.figlib.mol import nucleic

SEQ = "CGCGAATTCGCG"
NM = bio.shape.NM                      # the kit draws in micrometres, so the page of this figure does too
RISE = nucleic.screw("DNA")[1]         # the rise of one base pair along the axis


@figure("f2-05-dna-1bna", size=(w(0.85), 3.6), aspect="equal",
        alt="A DNA double helix drawn from the measured atom positions of Protein Data Bank entry 1BNA. Two backbone"
            " ribbons wind round each other in a right-handed spiral. Between them, flat base pairs stack one above"
            " another. The sequence C G C G A A T T C G C G is marked beside the helix, one letter at the height of"
            " each base pair, and a bracket marks the stacked base pairs. The ends of the two strands are marked five"
            " prime and three prime, and the strands run in opposite directions.")
def dna_1bna(c):
    n = len(SEQ)
    axis = [(0.0, y) for y in np.linspace(0.0, n * RISE, 60)]
    nucleic.dna(c, form="helix", seq=SEQ, level=2, path=axis, ends=True)

    # the sequence along the right, one letter at the height of its base pair
    for i, b in enumerate(SEQ):
        c.text((2.1 * NM, (i + 0.5) * RISE), b, pos="center", size="footnotesize", color="mutedtext")
    c.text((2.1 * NM, n * RISE + 0.08 * NM), "sequence", pos="above", size="footnotesize", color="mutedtext")

    # a bracket marking the stacked base pairs
    c.brace((-1.45 * NM, 0.0), (-1.45 * NM, n * RISE), label=r"\text{stacked base pairs}", color="accent")
    c.text((0.0, -0.45 * NM), "entry 1BNA", pos="below", size="footnotesize", color="mutedtext")
