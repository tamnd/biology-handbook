"""F7, Chapter 16, fig:f7-16-what-is-identifiable. Vasilevsky and co-workers: share of resources a reader could identify."""

from _f7_16 import CODE, inch, say  # noqa: F401
from bhb.figlib import figure

# share identifiable, per kind of material (Vasilevsky et al. 2013, Table)
ROWS = [
    ("constructs", 25),
    ("cell lines", 43),
    ("antibodies", 44),
    ("organisms", 77),
    ("knockdown reagents", 83),
]
ALL = 54


@figure(
    "f7-16-what-is-identifiable",
    size=(5.3, 3.1),
    alt=(
        "A bar chart. For each kind of material, the share that a reader could identify without doubt: constructs "
        "25 percent, cell lines 43, antibodies 44, organisms 77, knockdown reagents 83. A dashed line marks the "
        "whole at 54 percent. Counts of Vasilevsky and co-workers."
    ))
def what_is_identifiable(c):
    inch(c)
    x0, y0, w = 1.95, 0.1, 2.9  # left of bars, baseline, width for 100 percent
    bh, gap = 0.34, 0.16
    # axis
    for p in (0, 25, 50, 75, 100):
        px = x0 + w * p / 100
        c.segment((px, y0 - 0.04), (px, y0 + 5 * (bh + gap) - gap + 0.1), color="#DDDDDD", width=0.8)
        say(c, px, y0 - 0.18, str(p))
    say(c, x0 + w / 2, y0 - 0.42, "share a reader could identify (percent)")
    for i, (name, val) in enumerate(ROWS):
        y = y0 + i * (bh + gap) + bh / 2
        c.rounded_rect(x0, y - bh / 2, x0 + w * val / 100, y + bh / 2, 0.02, fill="series1", color=None)
        say(c, x0 - 0.1, y, name, pos="left")
        say(c, x0 + w * val / 100 + 0.08, y, str(val), pos="right", gap=0)
    # the whole
    yl = y0 + 5 * (bh + gap) - gap + 0.02
    px = x0 + w * ALL / 100
    c.segment((px, y0 - 0.02), (px, yl + 0.14), color="series2", width=1.4, dash="dashed")
    say(c, px + 0.06, yl + 0.14, "all together: 54", pos="right", gap=0, color="series2")
