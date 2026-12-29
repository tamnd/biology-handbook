"""G2, Chapter 5, fig:g2-05-sigma. The same polymerase with no sigma, and with two different ones."""

from _g2_05 import CODE, SIGMA, boxes, dna, inch, pol, sigma, start_arrow, thread  # noqa: F401
from bhb.figlib import figure


@figure(
    "g2-05-sigma",
    size=(5.29, 3.35),
    alt=(
        "Three rows, each with a double blue DNA and plum RNA polymerases. Row a, without sigma: three polymerases sit at different places of the DNA, none on the two pale boxes, and there is no RNA. Row b, with sigma-70: a dark piece with "
        "two feet joins the polymerase to the two boxes, and an orange RNA grows from the start. Row c, with sigma-32: the same body has a dark piece with a pattern of white dots and sits on two other boxes "
        "further to the right, where another RNA grows."
    ))
def sigma_figure(c):
    inch(c)
    x0, x1 = 0.25, 5.0
    a, b = 1.65, 3.5  # the first bases of two genes
    for k, title in enumerate(("(a)~no sigma", r"(b)~with $\sigma^{70}$", r"(c)~with $\sigma^{32}$")):
        y = -1.15 * k
        for g in (a, b):
            boxes(c, g - 0.62, g - 0.22, y, 0.16)
            if (g == a) != (k == 2) and k:
                start_arrow(c, g, y + 0.04, 0.42, 0.34)
        dna(c, x0, x1, y)
        c.text((0, y + 0.62), title, pos="right", gap=0)
        if k == 0:
            for x in (0.6, 2.35, 4.35):
                pol(c, x, y, 0.62)
        else:
            g = a if k == 1 else b
            pol(c, g - 0.3, y, 1.0, wide=1.25)
            sigma(c, g - 0.62, g - 0.22, y, letter=False)
            if k == 2:
                for u in range(5):
                    c.circle((g - 0.62 + 0.1 * u, y + 0.176), 0.017, fill="white", color=None)
            thread(c, [(g + 0.02, y - 0.05), (g - 0.12, y - 0.2), (g - 0.35, y - 0.36), (g - 0.75, y - 0.38), (g - 1.05, y - 0.33)])
            c.text((g - 1.08, y - 0.33), "RNA", pos="left", gap=2)
    c.text((a - 0.42, -0.22), "boxes of gene 1")
    c.text((b - 0.42, -0.22), "boxes of gene 2")
