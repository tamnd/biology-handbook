"""F4, Chapter 14, fig:lurking. The foot length and reading score of schoolchildren, drawn twice. On the left one
climbing cloud. On the right the same points split by age into three bunches, where inside each age the link
vanishes, so the age is doing the work.
"""

from _f4_14 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels, each plotting reading score up the side against foot length along the bottom for the same twelve"
       " made-up schoolchildren. The left panel, one cloud, shows the points climbing from the lower left to the"
       " upper right: longer feet go with higher reading scores. The right panel, split by age, shows the same points"
       " as three separate bunches, a young bunch at bottom left, a middle bunch, and an older bunch at top right."
       " Through each bunch runs a short level line: inside one age, reading score does not change with foot length."
       " The climb is only across the bunches, which the age sets.")

CLUSTERS = [
    [(18, 23), (19, 22), (19, 25), (20, 23)],      # younger; inside each bunch the correlation is zero
    [(22, 32), (23, 31), (23, 34), (24, 32)],      # middle
    [(26, 41), (27, 40), (27, 43), (28, 41)],      # older
]
XLO, XHI = 16, 30
YLO, YHI = 18, 46


@figure("f4-14-lurking", size=(w(1.0), 3.0), panels=2, cols=2, aspect="auto", alt=ALT)
def lurking(left, right):
    for c, split in ((left, False), (right, True)):
        c.axes(XLO, XHI, YLO, YHI, xlabel=r"\text{foot length / cm}", ylabel=r"\text{reading score}",
               xticks=(18, 22, 26, 30), yticks=(20, 30, 40), origin=(XLO, YLO))
        for cluster in CLUSTERS:
            for p in cluster:
                c.point(p, color="ink", r=1.4)
            if split:
                xs = [p[0] for p in cluster]
                ym = sum(p[1] for p in cluster) / len(cluster)
                c.segment((min(xs) - 0.4, ym), (max(xs) + 0.4, ym), color="accent", width=1.2)
        c.caption = "split by age" if split else "one cloud"
