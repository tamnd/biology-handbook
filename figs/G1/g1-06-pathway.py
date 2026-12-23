"""G1, Chapter 6, fig:pathway. The two-step pigment pathway of a flower. Gene C runs the first step and gene P the

second; a block at either step, from c c or p p, leaves the flower white, and only C_ P_ reaches the purple end.
"""

from _g1_06 import CODE, PURPLE, WHITE, blob, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-06-pathway", size=(w(0.95), 1.95), aspect="equal",
        alt="A horizontal pathway of three boxes joined by two arrows. The first box is a white circle labelled"
            " colourless start. The first arrow is labelled with the gene C and its enzyme, and leads to a second"
            " white circle labelled colourless intermediate. The second arrow is labelled with the gene P and its"
            " enzyme, and leads to a purple circle labelled purple pigment. Below the first arrow a note says if c c,"
            " this step fails. Below the second arrow a note says if p p, this step fails. A caption says a block at"
            " either step leaves the flower white.")
def pathway(c):
    y = 1.25
    xs = [0.85, 2.75, 4.65]
    blob(c, xs[0], y, r=0.3, fill=WHITE, label=["colourless", "start"])
    blob(c, xs[1], y, r=0.3, fill=WHITE, label=["colourless", "intermediate"])
    blob(c, xs[2], y, r=0.3, fill=PURPLE, label=["purple", "pigment"])
    for (x0, x1, gene, bad) in [(xs[0], xs[1], "C", "cc"), (xs[1], xs[2], "P", "pp")]:
        c.arrow((x0 + 0.38, y), (x1 - 0.38, y), color="muted", width=1.0)
        xm = (x0 + x1) / 2
        c.text((xm, y + 0.42), "$%s$" % gene, pos="center", size="footnotesize", math=True)
        c.text((xm, y + 0.18), "enzyme", pos="center", size="footnotesize", color="mutedtext")
        c.text((xm, y - 0.2), "if $%s$, fails" % bad, pos="center", size="footnotesize", color="mutedtext",
               math=True)
    c.text((2.75, 0.2), "A block at either step leaves the flower white.", pos="center", size="footnotesize",
           color="mutedtext")
