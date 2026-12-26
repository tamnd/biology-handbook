"""F4, Chapter 8, fig:two-spreads. Single leaves scatter by the same amount at any sample size, while the mean of a

sample scatters less, and less again for a larger sample. Three rows on one scale, centred on the true mean.
"""

from _f4_08 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three rows over one shared horizontal scale of leaf length, all centred on the true mean. The top row is a"
       " wide scatter of single leaf lengths, labelled single leaves, the spread does not change with sample size."
       " The middle row is a narrower cluster of dots, each dot a mean of ten leaves, labelled means of ten. The"
       " bottom row is a tight cluster, each dot a mean of a hundred leaves, labelled means of a hundred. An arrow"
       " down the side reads the mean settles as the sample grows, while the single leaves scatter the same as ever.")

TRUE = 5.0

# fixed offsets from the true mean, in scale units, so the figure is the same every build
SINGLES = [-2.6, -1.9, -1.4, -1.0, -0.6, -0.3, 0.0, 0.2, 0.5, 0.9, 1.3, 1.8, 2.4, -2.1, 1.1, -0.8, 0.7, 2.0]
MEANS10 = [-0.9, -0.6, -0.4, -0.2, -0.05, 0.1, 0.25, 0.45, 0.7, 0.95, -0.75, 0.55]
MEANS100 = [-0.28, -0.18, -0.1, -0.03, 0.04, 0.12, 0.2, 0.28, -0.22, 0.16]

ROWS = [
    (5.4, SINGLES, "single leaves", "spread the same at any sample size"),
    (3.4, MEANS10, "means of ten", ""),
    (1.6, MEANS100, "means of a hundred", ""),
]


@figure("f4-08-two-spreads", size=(w(0.85), 2.9), aspect="auto", alt=ALT)
def two_spreads(c):
    c.segment((TRUE, 0.9), (TRUE, 6.1), color="mutedtext", width=0.7, dash="dashed")
    c.text((TRUE, 6.1), "true mean", pos="above", size="scriptsize", color="mutedtext")
    for y, offs, name, note in ROWS:
        c.segment((0.6, y - 0.55), (9.4, y - 0.55), color="muted", width=0.8)
        for d in offs:
            c.point((TRUE + d, y), color="ink", r=1.6, hollow=True)
        c.text((0.6, y + 0.1), name, pos="right", size="scriptsize")
        if note:
            c.text((9.4, y + 0.1), note, pos="left", size="scriptsize", color="mutedtext")
    c.path([(0.35, 5.2), (0.35, 1.8)], color="accent", width=1.0, arrow="->")
    c.text((5.0, 0.5), "the mean settles as the sample grows", pos="center", size="scriptsize",
           color="accent")
