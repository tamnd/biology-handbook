"""G1, Chapter 16, fig:complex-trait. Two pictures of a complex human trait: the eugenic picture of one gene and two
clean classes, and the real picture of many genes, much environment, and a smooth spread with no single token.
"""

from _g1_16 import CODE, bell, cloud, gene_token, two_classes, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-16-complex-trait", size=(w(0.95), 3.0), aspect="equal",
        alt="Two panels side by side, each ending in a human trait drawn as a bar. The left panel, headed the eugenic"
            " picture, has one large gene token with a single arrow to the trait, and the trait shown as two clean"
            " classes, present or absent. The right panel, headed the real picture, has a row of several small gene"
            " tokens and a wide cloud labelled conditions of life, many arrows from both converging on the trait, and"
            " the trait shown as a smooth bell-shaped spread. A note under the right panel reads: many genes, much"
            " environment, no single token to remove.")
def complex_trait(c):
    c.segment((3.3, 0.1), (3.3, 6.2), color="light", width=0.8)

    # left panel: the eugenic picture
    c.text((1.5, 6.0), "the eugenic picture", pos="center", size="footnotesize")
    gene_token(c, 1.5, 4.6, s=0.42)
    c.arrow((1.5, 4.1), (1.5, 3.0), color="muted", width=0.9)
    two_classes(c, 1.5, 1.2, 1.5)
    c.text((1.5, 0.75), "two classes", pos="center", size="footnotesize", color="mutedtext")

    # right panel: the real picture, genes and conditions side by side above the trait
    c.text((7.0, 6.0), "the real picture", pos="center", size="footnotesize")
    gx = [4.2, 4.7, 5.2, 5.7, 6.2]
    c.text((5.2, 5.2), "many genes", pos="center", size="footnotesize", color="mutedtext")
    for k, x in enumerate(gx):
        gene_token(c, x, 4.6, s=0.18)
        c.arrow((x, 4.4), (6.5 + 0.12 * k, 2.95), color="muted", width=0.6)
    cloud(c, 8.7, 4.7, 1.5, 0.5)
    c.text((8.7, 4.7), "conditions of life", pos="center", size="footnotesize", color="mutedtext")
    for k, x in enumerate((7.8, 8.4, 9.0)):
        c.arrow((x, 4.1), (7.15 + 0.12 * k, 2.95), color="muted", width=0.6)
    bell(c, 5.4, 8.6, 1.2, 1.5, color="ink", width=1.2, fill=tint("ink", 0.6))
    c.text((7.0, 0.75), "a smooth spread", pos="center", size="footnotesize", color="mutedtext")

    c.text((7.0, 0.2), "many genes, much environment, no single token", pos="center", size="footnotesize")
