"""A1, Chapter 1, fig:a1-01-summary (summary.md). Four signs are evidence; one ancestor makes the name."""

from _a1_01 import CODE, fork, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5
SIGNS = (["cells hold", "together"], ["food", "from others"], ["a ball", "of cells"], ["bare cells", "that move"])


def box(c, x0, y0, x1, y1, **kw):
    c.rounded_rect(x0, y0, x1, y1, 0.06, color=kw.pop("color", "ink"), width=0.9, fill=kw.pop("fill", "white"))


@figure("a1-01-summary", size=(W, H), aspect="equal",
        alt="Four boxes with four signs: cells hold together, food from others, a ball of cells, bare cells that move. Arrows lead to a"
            " box: evidence, not the rule. Below, a tree: choanoflagellates, and a box named animals with sponges, comb jellies"
            " and all others; its root reads one common ancestor.")
def summary(c):
    c.view(0, W, 0, H)
    d = (W - 0.1) / 4
    mid = W / 2
    for k, words in enumerate(SIGNS):
        x = 0.05 + d * (k + 0.5)
        box(c, x - d / 2 + 0.07, 2.98, x + d / 2 - 0.07, 3.45)
        lines(c, x, 3.215 + 0.0825, words)
        c.path([(x, 2.94), (mid + (x - mid) * 0.33, 2.52)], color="muted", width=1.0, arrow="->")
    box(c, mid - 1.05, 2.12, mid + 1.05, 2.47)
    c.text((mid, 2.295), "\\strut evidence, not the rule")
    c.rounded_rect(1.75, 0.55, W - 0.05, 1.92, 0.08, color="accent", width=0.9, fill=tint("accent", 0.88))
    e = 3.6
    ys = [1.42, 1.09, 0.76]
    fork(c, 3.05, ys, e, stem=0.8)
    c.point((3.05, 1.09), r=3.2, color="accent")
    fork(c, 0.8, [1.09, 0.25], [0.8, e], stem=0.3, y=0.67)
    c.text((1.88, 1.73), "\\strut animals", pos="right", gap=0, color="accent")
    lines(c, 2.95, 0.89, ["one common", "ancestor"], pos="left", gap=0)
    for y, t in zip([*ys, 0.25], ("sponges", "comb jellies", "all others", "choanoflagellates")):
        c.text((e + 0.08, y), "\\strut " + t, pos="right", gap=0)
