"""G2, Chapter 3, fig:g2-03-chapter-map. The eight sections in three rows."""

import numpy as np
from _g2_03 import CODE, NEW, OLD, OLD2, PALE, RNA, arcs, card, helix, inch, lines, pol, tipped, tint  # noqa: F401
from bhb.figlib import BACK, figure

W, H = 1.36, 0.98


def models(c, x, y):
    helix(c, x, y + 0.13, 0.7, "o", "n", 0.09)
    helix(c, x, y - 0.13, 0.7, "n", "o", 0.09)


def tube(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.14, x + 0.42, y + 0.14, 0.04, fill=PALE, color="ink", width=0.9)
    for dx, col in ((-0.18, OLD), (0.02, NEW), (0.22, OLD)):
        c.segment((x + dx, y - 0.13), (x + dx, y + 0.13), color=col, width=2.6)


def grow(c, x, y):
    c.segment((x - 0.45, y - 0.12), (x + 0.45, y - 0.12), color=OLD, width=2.6)
    pol(c, x + 0.1, y - 0.03, 0.19, 0.2)
    tipped(c, [(x - 0.45, y + 0.04), (x + 0.16, y + 0.04)])


def start(c, x, y):
    c.segment((x - 0.45, y - 0.1), (x + 0.45, y - 0.1), color=OLD, width=2.6)
    c.segment((x - 0.45, y + 0.05), (x - 0.2, y + 0.05), color=RNA, width=3.2)
    tipped(c, [(x - 0.2, y + 0.05), (x + 0.2, y + 0.05)])


def pieces(c, x, y):
    c.segment((x - 0.45, y + 0.02), (x + 0.45, y + 0.02), color=OLD, width=2.6)
    for a in (0.45, 0.12, -0.21):
        tipped(c, [(x + a, y + 0.17), (x + a - 0.25, y + 0.17)], size=0.08)


def bubble(c, x, y):
    for s in (1, -1):
        c.path([(x - 0.5, y + 0.03 * s), (x - 0.32, y + 0.03 * s), (x - 0.2, y + 0.17 * s), (x + 0.2, y + 0.17 * s), (x + 0.32, y + 0.03 * s), (x + 0.5, y + 0.03 * s)], color=OLD if s > 0 else OLD2, width=2.0)
        c.path([(x - 0.17, y + 0.1 * s), (x + 0.17, y + 0.1 * s)], color=NEW, width=2.0)


def scales(c, x, y):
    c.circle((x - 0.33, y), 0.06, color=OLD, width=1.6)
    c.segment((x - 0.12, y), (x + 0.5, y), color=OLD, width=1.8)
    for dx in (0.0, 0.16, 0.32, 0.46):
        c.circle((x + dx - 0.04, y), 0.05, fill="white", color=NEW, width=1.4)


def wrong(c, x, y):
    helix(c, x, y, 0.7, "o", "o", 0.12)
    c.segment((x - 0.2, y - 0.2), (x + 0.2, y + 0.2), color=NEW, width=2.0)
    c.segment((x - 0.2, y + 0.2), (x + 0.2, y - 0.2), color=NEW, width=2.0)


ROWS = [
    ("Which|model?", [("1", "three ways", models), ("2", "heavy DNA", tube)]),
    ("How a|strand|grows", [("3", "one end only", grow), ("4", "a start of RNA", start), ("5", "short pieces", pieces)]),
    ("The whole|chromo-|some", [("6", "where it begins", bubble), ("7", "across scales", scales), ("8", "wrong ideas", wrong)]),
]


@figure(
    "g2-03-chapter-map",
    size=(5.29, 3.5),
    alt=(
        "Eight numbered boxes in three rows, joined by arrows. Which model: 1 three ways, 2 heavy DNA. How a "
        "strand grows: 3 one end only, 4 a start of RNA, 5 short pieces. The whole chromosome: 6 where it "
        "begins, 7 across scales, 8 wrong ideas. Each box has a small drawing."))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.2
        lines(c, (0.0, y), title, pos="right", align="left", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 1.52 + i * 1.44
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.05, y + 0.08)
            c.text((x, y - H / 2 + 0.13), r"\strut " + words)
        if k < 2:
            for x in (1.52, 2.96) if k == 0 else (1.52, 2.96, 4.4):
                c.arrow((x, y - H / 2 - 0.03), (x, y - 1.2 + H / 2 + 0.03), color="muted", width=1.2)
