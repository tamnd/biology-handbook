"""G1, Chapter 16, fig:complex-trait. Two pictures of a complex human trait: the eugenic picture of one gene and two
clean classes, and the real picture of many genes, much environment, and a smooth spread with no single token.
"""

from _g1_16 import CODE, bell, gene_token, two_classes, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-16-complex-trait", size=(w(0.95), 3.0), aspect="auto",
        alt="Two panels side by side, each ending in a human trait drawn as a bar. The left panel, headed the eugenic"
            " picture, has one large gene token with a single arrow to the trait, and the trait shown as two clean"
            " classes, present or absent. The right panel, headed the real picture, has a row of several small gene"
            " tokens and a wide cloud labelled conditions of life, many arrows from both converging on the trait, and"
            " the trait shown as a smooth bell-shaped spread. A note under the right panel reads: many genes, much"
            " environment, no single token to remove.")
def complex_trait(c):
    c.segment((5.0, 0.6), (5.0, 6.6), color="light", width=0.8)

    # left panel: the eugenic picture
    c.text((2.3, 6.3), "the eugenic picture", pos="center", size="footnotesize")
    gene_token(c, 2.3, 4.7, s=0.4)
    c.arrow((2.3, 4.2), (2.3, 3.2), color="muted", width=0.9)
    two_classes(c, 2.3, 1.4, 1.5)
    c.text((2.3, 0.9), "two classes", pos="center", size="footnotesize", color="mutedtext")

    # right panel: the real picture
    c.text((7.7, 6.3), "the real picture", pos="center", size="footnotesize")
    gx = [6.6, 7.1, 7.6, 8.1, 8.6]
    for x in gx:
        gene_token(c, x, 5.2, s=0.16)
    c.text((7.6, 5.7), "many genes", pos="above", size="footnotesize", color="mutedtext")
    c.polygon([(6.5, 4.2), (8.7, 4.2), (8.9, 4.7), (8.5, 4.9), (6.7, 4.9), (6.3, 4.6)],
              color="muted", width=0.9, fill=tint("ink", 0.85))
    c.text((7.6, 4.55), "conditions of life", pos="center", size="footnotesize", color="mutedtext")
    for x in gx:
        c.arrow((x, 5.0), (7.6, 3.2), color="muted", width=0.5)
    c.arrow((7.6, 4.1), (7.6, 3.2), color="muted", width=0.7)
    bell(c, 6.5, 8.7, 1.4, 1.5, color="ink", width=1.2, fill=tint("ink", 0.6))
    c.text((7.6, 0.9), "a smooth spread", pos="center", size="footnotesize", color="mutedtext")

    c.text((7.7, 0.3), "many genes, much environment, no single token", pos="center", size="footnotesize")
