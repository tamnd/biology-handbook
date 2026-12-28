"""G1, Chapter 16, fig:across-scales. The four scales of the chapter, from the gene to the society. A claim can be
exact at the gene and the person and say nothing about what a law should do.
"""

from _g1_16 import CODE, dot_grid, gene_token, person, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-16-genetics-misused-across-scales", size=(w(1), 3.5), aspect="equal",
        alt="A ladder of four levels, drawn from bottom to top. The lowest level, the gene, shows a single allele as a"
            " small tag. The next level, the person, shows two figures: one solid, labelled affected, shows the trait;"
            " one half-shaded, labelled carrier, hides a copy. The next level, the population, shows a small grid with"
            " one dot ringed and many shaded, labelled most copies hidden. The top level, the society, shows a"
            " document with a seal, labelled the law. An upward arrow on the left is labelled a true claim about a"
            " gene; a downward arrow on the right is labelled does not justify a law. A note reads: the error is to"
            " move a claim up the scales without checking that it still holds.")
def across_scales(c):
    def label(y, title, detail):
        c.text((4.0, y + 0.2), title, pos="right", size="footnotesize")
        c.text((4.0, y - 0.22), detail, pos="right", size="footnotesize", color="mutedtext")

    # level 1: the gene
    gene_token(c, 2.95, 0.4, s=0.28)
    label(0.4, "the gene", "one allele")

    # level 2: the person, one affected (solid) and one carrier (half shaded)
    person(c, 2.65, 1.9, s=0.36, fill="ink")
    s, x, y = 0.36, 3.3, 1.9
    person(c, x, y, s=s, fill="white")
    c.polygon([(x, y - 0.9 * s), (x + 0.42 * s, y - 0.9 * s), (x + 0.26 * s, y + 0.55 * s), (x, y + 0.55 * s)],
              color="ink", width=0.8, fill=tint("accent", 0.25))
    label(1.95, "the person", "affected shows it, carrier hides it")

    # level 3: the population, a small grid with one ringed and many shaded
    dot_grid(c, 2.95, 3.5, n=5, cell=0.26, ring=(2, 2), shaded=[(0, 1), (1, 4), (2, 0), (4, 3), (3, 1), (0, 3), (4, 0)])
    label(3.5, "the population", "most copies hidden in carriers")

    # level 4: the society, a document with a seal
    c.polygon([(2.5, 4.6), (3.4, 4.6), (3.4, 5.7), (2.5, 5.7)], color="ink", width=1.0, fill="white")
    for dy in (5.5, 5.32, 5.14, 4.96):
        c.segment((2.63, dy), (3.27, dy), color="muted", width=0.6)
    c.circle((3.2, 4.77), 0.1, color="accent", width=1.0, fill=tint("accent", 0.4))
    label(5.15, "the society", "the law")

    # the two arrows: a true claim rises, but does not justify a law
    c.arrow((2.05, 0.2), (2.05, 5.7), color="muted", width=0.9)
    c.text((1.85, 3.15), "a true claim", pos="left", size="footnotesize", color="mutedtext")
    c.text((1.85, 2.75), "about a gene", pos="left", size="footnotesize", color="mutedtext")
    c.arrow((8.4, 5.7), (8.4, 0.2), color="accent", width=0.9)
    c.text((8.6, 3.15), "does not", pos="right", size="footnotesize", color="accent")
    c.text((8.6, 2.75), "justify a law", pos="right", size="footnotesize", color="accent")

    c.text((5.2, 6.4), "the error is to move a claim up the scales without checking it still holds", pos="center",
           size="footnotesize")
