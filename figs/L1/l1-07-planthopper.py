"""L1, Chapter 7, fig:l1-07-planthopper (06-a-rice-field-without-spiders.md). The chain from spray to planthoppers as a
drawing, and the planthoppers per hill on day 68 from Table 1 of Chelliah and Heinrichs (1984)."""

from _l1_07 import BLUE, BROWN, CODE, frame, hopper, rice, spider, w  # noqa: F401
from bhb.figlib import figure, tint

BARS = [(1.0, 60, None), (2.6, 112, 0.70), (3.5, 145, 0.40), (4.4, 360, 0.0), (6.0, 210, 0.70), (6.9, 220, 0.40), (7.8, 850, 0.0)]


@figure("l1-07-planthopper", size=(w(1), 2.9), panels=2, cols=2, ratios=(1.0, 1.25), aspect="auto",
        alt="Two panels. Panel a, a drawing of a hill of rice in water, with small brown insects on the stems and a spider. Three words"
            " stand in a chain, joined by dashed arrows with a minus sign: spray, spiders, planthoppers. Panel b, a bar chart of"
            " planthoppers per hill on day 68: none 60; methyl parathion 112, 145 and 360 for low, middle and high dose; deltamethrin"
            " 210, 220 and 850.")
def planthopper(p1, p2):
    W, H = 2.25, 2.35
    p1.view(0, W, 0, H)
    p1.polygon([(0, 0), (W, 0), (W, 0.20), (0, 0.20)], fill=tint(BROWN, 0.45), color=None)
    p1.polygon([(0, 0.20), (W, 0.20), (W, 0.44), (0, 0.44)], fill=tint(BLUE, 0.72), color=None)
    p1.segment((0, 0.44), (W, 0.44), color=BLUE, width=0.9)
    rice(p1, 0.76, 0.18, 1.68)
    for x, y, a, m in ((0.54, 0.74, 68, True), (0.99, 0.72, 65, False), (0.66, 1.02, 85, True), (0.93, 1.05, 75, False), (0.80, 0.58, 82, False)):
        hopper(p1, x, y, 0.23, angle=a if not m else -a, mirror=m)
    spider(p1, 1.28, 0.62, 0.40, angle=150)
    for y, word in ((2.10, "spray"), (1.52, "spiders"), (0.94, "planthoppers")):
        p1.text((1.78, y), word, pos="center", size="footnotesize")
    for y in (1.97, 1.39):
        p1.path([(1.78, y), (1.78, y - 0.32)], color="ink", width=1.0, dash="dashed", arrow="->")
        p1.circle((1.98, y - 0.15), 0.075, fill="white", color="ink", width=0.8)
        p1.segment((1.94, y - 0.15), (2.02, y - 0.15), color="ink", width=1.1)
    p1.caption = "one possible chain"
    frame(p2, (0, 8.6), (0, 900), "", "planthoppers per hill", xticks=(), yticks=(0, 300, 600, 900), xticklabels=(),
          yticklabels=("0", "300", "600", "900"), over=(0.0, 0.06))
    for x, v, k in BARS:
        fill = "white" if k is None else tint("accent", k) if k else "accent"
        p2.polygon([(x - 0.36, 0), (x + 0.36, 0), (x + 0.36, v), (x - 0.36, v)], fill=fill, color="ink", width=0.7)
        p2.text((x, v), str(v), pos="above", gap=2, size="footnotesize")
    for x, name in ((1.0, ("none",)), (3.5, ("methyl", "parathion")), (6.9, ("delta-", "methrin"))):
        for k, line in enumerate(name):
            p2.text((x, -70 - 82 * k), "\\strut " + line, pos="center", size="footnotesize")
    for k, (t, word) in enumerate(((0.70, "low dose"), (0.40, "middle dose"), (0.0, "high dose"))):
        y = 800 - 95 * k
        p2.polygon([(0.7, y - 26), (1.1, y - 26), (1.1, y + 26), (0.7, y + 26)], fill=tint("accent", t) if t else "accent", color="ink", width=0.6)
        p2.text((1.3, y), word, pos="right", size="footnotesize")
    p2.caption = "the counts on day 68"
