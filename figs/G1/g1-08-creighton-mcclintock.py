"""G1, Chapter 8, fig:creighton-mcclintock. The marked maize chromosome 9 of Creighton and McClintock: a knob at
one end and a translocated piece at the other bracket the genes, so a recombinant for the genes has also swapped a
visible end marker.
"""

from _g1_08 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


XL = 2.3
XR = 6.1
H = 0.14


def rod(c, y, left_knob, right_block, gene_a, gene_b):
    """A horizontal maize chromosome 9. Optional knob at the left end and translocated block at the right end, with
    two gene labels marked along it."""
    c.rounded_rect(XL, y - H, XR, y + H, H, color="ink", width=1.1, fill="white")
    if left_knob:
        c.circle((XL - 0.14, y), 0.14, color="ink", width=1.1, fill=tint("ink", 0.55))
    if right_block:
        c.rounded_rect(XR, y - 0.18, XR + 0.3, y + 0.18, 0.04, color="ink", width=1.1, fill=tint("ink", 0.35))
    xa, xb = 3.3, 4.9
    c.circle((xa, y), 0.06, color="ink", width=0.8, fill="ink")
    c.circle((xb, y), 0.06, color="ink", width=0.8, fill="ink")
    c.text((xa, y - 0.22), gene_a, pos="below", size="footnotesize")
    c.text((xb, y - 0.22), gene_b, pos="below", size="footnotesize")


@figure("g1-08-creighton-mcclintock", size=(w(1), 3.5), aspect="equal",
        alt="Three chromosomes drawn as rods, each standing for one copy of maize chromosome 9. At the top, two"
            " parental chromosomes. The first has a round knob at its left end, carries marks for coloured and waxy"
            " along it, and has a short extra block at its right end for the piece of chromosome 8. The second is"
            " plain at both ends, with no knob and no extra block, and carries colourless and normal. An arrow"
            " labelled crossover between the genes points down to a recombinant chromosome. It has the knob at its"
            " left end but a plain right end with no extra block, and it now carries coloured and normal, a new"
            " combination. A note reads: the recombinant kept the knob but lost the extra piece, so the visible"
            " marker changed hands with the genes.")
def creighton_mcclintock(c):
    c.text((XL - 0.6, 4.85), "parental chromosomes", pos="right", size="footnotesize", color="mutedtext")
    rod(c, 4.4, left_knob=True, right_block=True, gene_a="coloured", gene_b="waxy")
    c.text((XL - 0.5, 4.4), "knob", pos="left", size="footnotesize", color="mutedtext")
    c.text((XR + 0.5, 4.4), "piece of chr 8", pos="right", size="footnotesize", color="mutedtext")
    rod(c, 3.55, left_knob=False, right_block=False, gene_a="colourless", gene_b="normal")

    c.arrow((XL - 0.2, 3.1), (XL - 0.2, 2.35), color="ink", width=1.1)
    c.text((XL + 0.0, 2.72), "crossover between the genes", pos="right", size="footnotesize")

    c.text((XL - 0.6, 2.15), "recombinant", pos="right", size="footnotesize", color="accent")
    rod(c, 1.75, left_knob=True, right_block=False, gene_a="coloured", gene_b="normal")

    c.text((4.2, 1.0), "the recombinant kept the knob but lost the extra piece,", pos="center",
           size="footnotesize", color="mutedtext")
    c.text((4.2, 0.72), "so the visible marker changed hands with the genes", pos="center",
           size="footnotesize", color="mutedtext")
