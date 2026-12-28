"""L5, Chapter 2, fig:l5-02-resurvey (08-notebooks-across-a-century.md). Numbers of Iknayan and Beissinger 2018, PNAS 115:8597:
means with 95 percent credible intervals."""

from _l5_02 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def two(p, vals, ymax, ticks, labels):
    p.view(-0.75, 2.45, -0.17 * ymax, 1.14 * ymax)
    p.axes(0, 2.3, 0, ymax, xlabel="", ylabel="", xticks=(), yticks=ticks, yticklabels=labels, over=0.05)
    for k, (m, lo, hi) in enumerate(vals):
        x = 0.65 + 1.0 * k
        col = "mutedtext" if k == 0 else "accent"
        p.segment((x, lo), (x, hi), color=col, width=1.6)
        for q in (lo, hi):
            p.segment((x - 0.09, q), (x + 0.09, q), color=col, width=1.2)
        p.point((x, m), r=3.0, color=col)
        p.text((x + 0.13, m), f"\\strut {m:.2f}", pos="right", color=col)
    p.text((0.65, -0.11 * ymax), "\\strut then", color="mutedtext")
    p.text((1.65, -0.11 * ymax), "\\strut now", color="accent")


@figure("l5-02-resurvey", size=(w(1), 2.45), panels=2,
        alt="Two panels, each with a point for then and a point for now, with bars for the uncertainty. Panel a, the chance to note a"
            " kind that is there: then 0.57, bar from 0.48 to 0.65; now 0.94, bar from 0.91 to 0.96. Panel b, the share of sites"
            " with an average kind: then 0.24, bar from 0.17 to 0.32; now 0.11, bar from 0.07 to 0.15.")
def resurvey(p1, p2):
    two(p1, [(0.57, 0.48, 0.65), (0.94, 0.91, 0.96)], 1.0, [0, 0.5, 1.0], ["0", "0.5", "1"])
    p1.caption = "chance to note a kind that is there"
    two(p2, [(0.24, 0.17, 0.32), (0.11, 0.07, 0.15)], 1.0, [0, 0.5, 1.0], ["0", "0.5", "1"])
    p2.caption = "share of sites with an average kind"
