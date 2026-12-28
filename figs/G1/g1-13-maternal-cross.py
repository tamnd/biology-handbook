"""G1, Chapter 13, fig:maternal-cross. Why an organelle gene passes through the mother. The egg is large and carries

the cytoplasm, with all its mitochondria; the sperm is small and gives almost none. So the offspring carry the
mother's mitochondria, and the reciprocal cross gives the reverse result [@correns1909; @giles1980].
"""

from _g1_13 import CODE, MITO, MITO_PALE, egg, sperm, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-13-maternal-cross", size=(w(0.95), 3.4), aspect="equal",
        alt="A reciprocal cross for a mitochondrial gene, in two rows. In the top row a mother cell drawn large and"
            " full of dark mitochondria is crossed with a father drawn as a tiny sperm with pale mitochondria; an"
            " arrow leads to offspring all full of dark mitochondria. In the bottom row the cross is reversed: a"
            " mother full of pale mitochondria is crossed with a tiny father carrying dark mitochondria, and the"
            " offspring are all pale. A label reads: the offspring carry the mother's mitochondria, because the egg"
            " gives the cytoplasm and the sperm does not.")
def maternal_cross(c):
    def row(y, mother_dark):
        mcol = MITO if mother_dark else MITO_PALE
        fcol = MITO_PALE if mother_dark else MITO
        egg(c, 1.3, y, 0.8, mcol, n=11)
        c.text((1.3, y - 1.05), "mother", pos="below", size="footnotesize", color="mutedtext")
        c.text((2.45, y), "x", pos="center", size="footnotesize", color="mutedtext")
        sperm(c, 3.2, y, 1.0, fcol, left=True)
        c.text((3.6, y - 1.05), "father", pos="below", size="footnotesize", color="mutedtext")
        c.arrow((5.5, y), (6.5, y), color="muted", width=1.0)
        egg(c, 7.6, y, 0.8, mcol, n=11)
        c.text((7.6, y - 1.05), "all young", pos="below", size="footnotesize", color="mutedtext")

    row(5.5, True)
    c.segment((0.5, 4.0), (8.7, 4.0), color="light", width=0.8)
    row(2.5, False)
    c.text((4.6, 0.75), "the offspring carry the mother's mitochondria,", pos="center", size="footnotesize")
    c.text((4.6, 0.35), "because the egg gives the cytoplasm and the sperm does not", pos="center",
           size="footnotesize")
