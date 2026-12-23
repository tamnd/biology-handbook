"""G1, Chapter 16, fig:across-scales. The four scales of the chapter, from the gene to the society. A claim can be
exact at the gene and the person and say nothing about what a law should do.
"""

from _g1_16 import CODE, gene_token, person, w  # noqa: F401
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
    def label(x, y, title, detail):
        c.text((x, y + 0.2), title, pos="right", size="footnotesize")
        c.text((x, y - 0.2), detail, pos="right", size="footnotesize", color="mutedtext")

    # level 1: the gene
    gene_token(c, 2.0, 0.9, s=0.2)
    label(2.6, 0.9, "the gene", "one allele")

    # level 2: the person, affected and carrier
    person(c, 1.7, 2.6, s=0.26, fill=tint("ink", 0.5))
    person(c, 2.4, 2.6, s=0.26, fill=tint("accent", 0.25))
    label(3.0, 2.6, "the person", "affected shows it, carrier hides it")

    # level 3: the population, a small grid with one ringed and many shaded
    x0, y0 = 1.3, 4.0
    shaded = {(0, 1), (1, 3), (2, 0), (3, 2), (3, 3), (1, 0)}
    for i in range(4):
        for j in range(4):
            px, py = x0 + i * 0.26, y0 + j * 0.26
            if (i, j) == (2, 2):
                c.point((px, py), color="ink", r=2.0)
                c.circle((px, py), 0.1, color="ink", width=0.8)
            elif (i, j) in shaded:
                c.point((px, py), color=tint("accent", 0.2), r=1.7)
            else:
                c.point((px, py), color=tint("ink", 0.55), r=1.2)
    label(3.0, 4.4, "the population", "most copies hidden in carriers")

    # level 4: the society, a document with a seal
    c.polygon([(1.5, 5.8), (2.5, 5.8), (2.5, 6.9), (1.5, 6.9)], color="ink", width=1.0, fill="white")
    for dy in (6.6, 6.4, 6.2, 6.0):
        c.segment((1.65, dy), (2.35, dy), color="muted", width=0.6)
    c.circle((2.3, 5.95), 0.12, color="accent", width=1.0, fill=tint("accent", 0.4))
    label(3.0, 6.35, "the society", "the law")

    # the two arrows: a true claim rises, but does not justify a law
    c.arrow((0.7, 0.9), (0.7, 6.4), color="muted", width=0.9)
    c.text((0.5, 3.6), "a true claim about a gene", pos="left", size="footnotesize", color="mutedtext")
    c.arrow((9.4, 6.4), (9.4, 0.9), color="accent", width=0.9)
    c.text((9.6, 3.6), "does not justify a law", pos="right", size="footnotesize", color="accent")

    c.text((5.0, 7.5), "the error is to move a claim up the scales without checking it still holds", pos="center",
           size="footnotesize")
