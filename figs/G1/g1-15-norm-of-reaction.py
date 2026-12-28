"""G1, Chapter 15, fig:norm-of-reaction. Three norms of reaction for plant height against altitude, measured on yarrow.
The numbers are the longest stems in centimetres of plants 3970-11, -24 and -15, from table 12, page 57, of Clausen,
Keck and Hiesey 1948 [@clausen1948]: the gardens at Stanford, Mather and Timberline.
"""

from _g1_15 import CODE, w  # noqa: F401
from bhb.figlib import figure

XS = [2.0, 5.0, 8.0]
GENOTYPES = [
    ("genotype 1", [64, 56, 29], "accent"),
    ("genotype 2", [47, 84, 23], "muted"),
    ("genotype 3", [14, 62, 40], "ink"),
]
YBASE = 0.9
PER_CM = 0.06


def py(cm):
    return YBASE + cm * PER_CM


def draw_line(c, ys, color, label):
    pts = [(x, py(y)) for x, y in zip(XS, ys)]
    c.path(pts, color=color, width=1.4)
    for p in pts:
        c.point(p, color=color, r=2.4)
    c.text((XS[-1] + 0.2, pts[-1][1]), label, pos="right", size="footnotesize", color=color)


@figure("g1-15-norm-of-reaction", size=(w(0.95), 3.2), aspect="auto",
        alt="A line graph. The bottom axis runs from low through middle to high altitude; the side axis is "
            "plant height in centimetres, from 0 to 80. Three lines, one for each of three genotypes, run "
            "across the graph with a marked point at each altitude. Genotype 1 is at 64 at low altitude, 56 at "
            "middle altitude and 29 at high altitude. Genotype 2 is at 47, 84 and 23. Genotype 3 is at 14, 62 "
            "and 40. So genotype 1 is highest at low altitude, genotype 2 at middle altitude and genotype 3 at "
            "high altitude, and the lines cross between the gardens. A note reads the lines cross: no genotype "
            "is tallest everywhere. The heights are those measured by Clausen, Keck and Hiesey.")
def norm_of_reaction(c):
    # axes
    c.segment((1.2, YBASE), (10.2, YBASE), color="ink", width=1.0)
    c.segment((1.2, YBASE), (1.2, py(92)), color="ink", width=1.0)
    c.text((1.3, py(103)), "plant height (cm)", pos="right", size="footnotesize", color="mutedtext")
    for cm in (0, 20, 40, 60, 80):
        c.tick((1.2, py(cm)), (1, 0))
        c.text((1.1, py(cm)), str(cm), pos="left", size="footnotesize", color="mutedtext", math=False)
    for x, lab in zip(XS, ["low", "middle", "high"]):
        c.text((x, YBASE - 0.15), lab, pos="below", size="footnotesize", color="mutedtext")
    c.text((5.0, YBASE - 0.7), "altitude", pos="below", size="footnotesize", color="mutedtext")

    for label, ys, color in GENOTYPES:
        draw_line(c, ys, color, label)

    c.text((5.9, py(94)), "the lines cross: no genotype is tallest everywhere", pos="center",
           size="footnotesize", color="mutedtext")
