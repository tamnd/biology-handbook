"""M1, Chapter 3, fig:m1-03-chapter-map. The seven sections in three rows."""

import numpy as np
from _m1_03 import CODE, PALE, YELLOW, blob, card, chain, flag, head, inch, lines  # noqa: F401
from bhb.figlib import BACK, figure, tint

W, H = 1.36, 0.98


def egg(c, x, y):
    t = np.linspace(0, 2 * np.pi, 30, endpoint=False)
    c.spline(np.stack([x + 0.18 * np.cos(t), y + (0.25 - 0.04 * np.sin(t)) * np.sin(t)], axis=1), closed=True, fill="#F6E9D6", color="ink", width=1.0)


def gel(c, x, y):
    c.rounded_rect(x - 0.33, y - 0.25, x + 0.33, y + 0.25, 0.02, fill=PALE, color="ink", width=0.9)
    for dx, bands in ((-0.2, (0.16, 0.06, -0.02, -0.15)), (0.0, (0.06, -0.15)), (0.2, (-0.15,))):
        for dy in bands:
            c.segment((x + dx - 0.07, y + dy), (x + dx + 0.07, y + dy), color="ink", width=2.2)


def tag(c, x, y):
    at = chain(c, x - 0.4, y - 0.1, "." * 5, 0.2, 0.08)
    flag(c, at[0][0], at[0][1] + 0.08)


def bars(c, x, y):
    for y0, cuts in ((0.14, (-0.48, -0.1, 0.2, 0.48)), (-0.08, (-0.48, -0.28, 0.05, 0.48))):
        for a, b in zip(cuts, cuts[1:], strict=False):
            c.rounded_rect(x + a + 0.015, y + y0 - 0.06, x + b - 0.015, y + y0 + 0.06, 0.02, fill=tint("muted", 0.6 if y0 > 0 else 0.85), color="ink", width=0.7)


def pair(c, x, y):
    a = chain(c, x - 0.4, y + 0.13, "." * 5, 0.17, 0.065)
    b = chain(c, x - 0.4, y - 0.13, "." * 6, 0.17, 0.065)
    for i, j in ((1, 1), (4, 3)):
        c.segment(a[i], b[j], color="accent", width=1.6, layer=BACK)


def link(c, x, y):
    chain(c, x - 0.12, y - 0.08, "." * 4, 0.18, 0.075)
    c.circle((x - 0.45, y + 0.12), 0.075, fill=tint("accent", 0.6), color="ink", width=0.8)
    c.arrow((x - 0.2, y + 0.03), (x - 0.35, y + 0.1), color="accent", width=0.9)


def peaks(c, x, y):
    c.segment((x - 0.42, y - 0.2), (x + 0.42, y - 0.2), width=0.9)
    for dx, h in ((-0.32, 0.2), (-0.1, 0.4), (0.14, 0.28), (0.33, 0.44)):
        c.segment((x + dx, y - 0.2), (x + dx, y - 0.2 + h), color="accent", width=1.6)


ROWS = [
    ("Purify", [("1", "out of an egg", egg), ("2", "how pure?", gel)]),
    ("Cut and|read", [("3", "yellow tag", tag), ("4", "cut and overlap", bars), ("5", "one sequence", pair)]),
    ("Read|faster", [("6", "link by link", link), ("7", "weigh the pieces", peaks)]),
]


@figure(
    "m1-03-chapter-map",
    size=(5.29, 3.5),
    alt=(
        "A map with seven numbered boxes in three rows. Purify: 1 out of an egg, with a drawing of an egg, and "
        "2 how pure, with a gel. Cut and read: 3 yellow tag, with a chain whose first bead is marked, 4 cut "
        "and overlap, with two rows of bars, and 5 one sequence, with two joined chains. Read faster: 6 link "
        "by link, with a bead leaving a chain, and 7 weigh the pieces, with four peaks. Arrows lead from the "
        "first row to the second and from the second to the third."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.2
        lines(c, (-0.02, y), title, pos="right", align="left", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 1.52 + i * 1.44
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.05, y + 0.1)
            c.text((x, y - H / 2 + 0.13), r"\strut " + words)
        if k < 2:
            for x in (1.52, 2.96):
                c.arrow((x, y - H / 2 - 0.03), (x, y - 1.2 + H / 2 + 0.03), color="muted", width=1.2)
