"""M2, Chapter 10, fig:m2-10-malaria-evidence. Odds ratios of severe malaria with a deficiency variant of G6PD."""

from _m2_10 import inch, lines, log_place
from bhb.figlib import BACK, figure, tint

ROWS = (  # words, odds ratio, 95 percent interval; Mali and the studies together [@guindo2007], twelve places [@clarke2017]
    ("Mali, 2007", (("boys", 0.42, 0.23, 0.73), ("girls, one copy", 1.00, 0.62, 1.55)), "series1"),
    ("several|studies", (("boys", 0.51, 0.33, 0.77), ("girls, one copy", 0.96, 0.68, 1.34)), "series4"),
    ("twelve places,|2017", (("malaria of the brain", 0.91, 0.85, 0.97), ("severe anaemia", 1.18, 1.09, 1.28),
                             ("all severe malaria", 1.01, 0.97, 1.06)), "protein"),
)


@figure("m2-10-malaria-evidence", size=(5.29, 3.0),
        alt="A chart with seven rows and a scale of odds ratios from 0.2 to 2, with a line at 1. Mali 2007, boys 0.42; girls with"
            " one copy 1.00. Several studies together, boys 0.51; girls 0.96. Twelve places 2017: malaria of the brain 0.91;"
            " severe anaemia 1.18; all severe malaria 1.01. Each point has a bar for its range.")
def draw(c):
    inch(c)
    x0, x1 = 2.52, 5.18

    def at(v):
        return log_place(v, x0, x1, 0.2, 2.0)

    y, top = 2.30, 2.30
    for k, (group, rows, col) in enumerate(ROWS):
        high = 0.25 * (len(rows) - 1)
        if k % 2 == 0:
            c.path([(0.0, y + 0.15), (x1, y + 0.15), (x1, y - high - 0.15), (0.0, y - high - 0.15)], closed=True, color=None,
                   fill=tint("ink", 0.95), layer=BACK)
        lines(c, (0.05, y - high / 2), group, pos="right", gap=0, align="left")
        for word, v, lo, hi in rows:
            c.text((x0 - 0.06, y), word, pos="left", gap=0)
            c.path([(at(lo), y), (at(hi), y)], color=col, width=2.2)
            c.circle((at(v), y), 0.055, fill=col, color=col, width=0.8)
            y -= 0.25
        y -= 0.05
    base = y + 0.10
    c.path([(at(1), base), (at(1), top + 0.18)], color="ink", width=1.0, dash="dashed")
    c.path([(x0, base), (x1, base)], color="ink", width=1.0)
    for v, word in ((0.2, "0.2"), (0.5, "0.5"), (1, "1"), (2, "2")):
        c.path([(at(v), base), (at(v), base - 0.05)], color="ink", width=1.0)
        c.text((at(v), base - 0.05), word, pos="below", gap=1)
    c.text(((x0 + x1) / 2, base - 0.36), "odds ratio", pos="center")
    c.text((at(1) - 0.05, top + 0.28), "rarer among the sick", pos="left", gap=0)
    c.text((at(1) + 0.05, top + 0.28), "commoner", pos="right", gap=0)
