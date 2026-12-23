"""F2, Chapter 14, fig:titration. A weak acid titrated with a strong base; the half point reads the pKa."""

from _f2_14 import CODE, w  # noqa: F401
from bhb.figlib import figure

CURVE = [
    (0, 2.9), (2, 3.9), (4, 4.2), (6, 4.4), (8, 4.5), (10, 4.7), (12, 4.9),
    (14, 5.2), (16, 5.6), (18, 6.3), (19, 7.1), (20, 8.6), (21, 10.1),
    (23, 10.7), (26, 11.0),
]


@figure("f2-14-titration", size=(w(0.9), 3.1), aspect="auto",
        alt="A titration curve with volume of strong base added on the horizontal axis and pH on the vertical axis,"
            " running from about pH 3 up to about pH 11. The curve rises gently, then steeply through a point marked"
            " the equivalence point near pH 8 to 9, then gently again. A point halfway to the equivalence point is"
            " marked the half point, with a horizontal dashed line from it to the pH axis showing pH equals pKa. A"
            " short note reads at the half point half the acid is split, so pH equals pKa.")
def titration(c):
    c.axes(0, 28, 2, 12, xlabel=r"\text{base added}", ylabel=r"\mathrm{pH}",
           xticks=(0, 10, 20), yticks=(2, 4, 6, 8, 10, 12))
    c.curve(CURVE, color="accent", width=1.4)
    # the half point at V = 10, pH = 4.7
    c.point((10, 4.7), color="ink", r=2.0)
    c.path([(0, 4.7), (10, 4.7)], color="muted", width=0.7, dash="dashed")
    c.path([(10, 2), (10, 4.7)], color="muted", width=0.7, dash="dashed")
    c.label((0.3, 4.7), r"\mathrm{pH}=\mathrm{p}K_\mathrm{a}", pos="right", size="footnotesize", color="ink")
    c.text((10, 4.1), "half point", pos="below", size="footnotesize", color="ink")
    # the equivalence point at V = 20
    c.point((20, 8.6), color="ink", r=2.0)
    c.text((22.5, 8.6), "equivalence", pos="right", size="footnotesize", color="mutedtext")
    c.text((22.5, 8.1), "point", pos="right", size="footnotesize", color="mutedtext")
    c.text((14, 2.7), "at the half point half the acid is split, so pH equals pKa",
           pos="center", size="footnotesize", color="mutedtext")
