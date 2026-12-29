"""G2, Chapter 8, fig:g2-08-chapter-map. The eight sections in three rows."""

import numpy as np
from _g2_08 import AMINO, BASE, CODE, OLD, POL, RNA, arcs, beads, card, inch, lines, ribosome, tile, tint, trna  # noqa: F401
from bhb.figlib import BACK, figure

W, H = 1.11, 0.98


def adaptor(c, x, y):
    c.segment((x - 0.4, y - 0.2), (x + 0.4, y - 0.2), color=RNA, width=2.4)
    c.rounded_rect(x - 0.13, y - 0.16, x + 0.13, y + 0.1, 0.04, fill=tint(RNA, 0.6), color=RNA, width=0.9)
    c.circle((x, y + 0.19), 0.075, fill=tint(AMINO, 0.35), color=AMINO, width=0.7)


def bent(c, x, y):
    trna(c, x - 0.14, y - 0.21, 0.46, 1, 0.26, width=5, load=tint(AMINO, 0.35))


def loading(c, x, y):
    c.spline([(x - 0.42, y - 0.18), (x - 0.42, y + 0.18), (x - 0.12, y + 0.25), (x + 0.02, y + 0.05), (x + 0.02, y - 0.2), (x - 0.2, y - 0.26)], closed=True, fill=tint(POL, 0.72), color=POL, width=0.9)
    trna(c, x + 0.14, y - 0.22, 0.44, 1, 0.16, width=4, load=tint(AMINO, 0.35))


def third(c, x, y):
    for k, (a, b) in enumerate((("C", "G"), ("U", "A"), ("U", "G"))):
        dx = x - 0.24 + 0.24 * k
        tile(c, dx, y - 0.12, a)
        tile(c, dx + (0.06 if k == 2 else 0), y + 0.14, b)


def steps(c, x, y):
    c.segment((x - 0.46, y - 0.13), (x + 0.46, y - 0.13), color=RNA, width=2.4)
    ribosome(c, x - 0.08, y - 0.13, 0.72)
    c.arrow((x + 0.23, y + 0.16), (x + 0.48, y + 0.16), color="ink", width=1.2)


def centre(c, x, y):
    t = np.linspace(0, 2 * np.pi, 30, endpoint=False)
    c.spline(np.stack([x + 0.3 * np.cos(t), y + 0.25 * np.sin(t)], axis=1), closed=True, fill=tint(RNA, 0.6), color=RNA, width=0.9)
    for a in (20, 75, 130, 185, 250, 310):
        q = np.radians(a)
        c.circle((x + 0.3 * np.cos(q), y + 0.25 * np.sin(q)), 0.055, fill=tint(POL, 0.4), color=POL, width=0.7)
    c.circle((x, y), 0.05, fill=AMINO, color="white", width=0.8)


def scales(c, x, y):
    c.segment((x - 0.5, y - 0.12), (x + 0.42, y - 0.12), color=RNA, width=2.2)
    for k, dx in enumerate((-0.36, -0.04, 0.28)):
        ribosome(c, x + dx, y - 0.12, 0.42)
        beads(c, [(x + dx + 0.03 * (j % 2), y + 0.11 + 0.055 * j) for j in range(1 + k)], r=0.026)


def wrong(c, x, y):
    c.segment((x - 0.4, y - 0.2), (x + 0.4, y - 0.2), color=RNA, width=2.4)
    c.circle((x, y - 0.09), 0.075, fill=tint(AMINO, 0.35), color=AMINO, width=0.7)
    c.segment((x - 0.2, y - 0.24), (x + 0.2, y + 0.2), color="ink", width=1.8)
    c.segment((x - 0.2, y + 0.2), (x + 0.2, y - 0.24), color="ink", width=1.8)


ROWS = [
    ("The|adaptor", [("1", "an adaptor", adaptor), ("2", "like an L", bent), ("3", "the loaders", loading), ("4", "third place", third)]),
    ("The|ribosome", [("5", "step by step", steps), ("6", "RNA centre", centre)]),
    ("The|whole", [("7", "across scales", scales), ("8", "wrong ideas", wrong)]),
]


@figure(
    "g2-08-chapter-map",
    size=(5.29, 3.5),
    alt=(
        "Eight numbered boxes in three rows, joined by arrows. The adaptor: 1 an adaptor, 2 shaped like an L, 3 the "
        "loading enzymes, 4 the third place. The ribosome: 5 step by step, 6 a centre of RNA. The whole: 7 across "
        "scales, 8 wrong ideas. Each box has a small drawing."))
def chapter_map(c):
    inch(c)
    x0, step = 0.64, 1.17
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.2
        lines(c, (0.0, y), title, pos="right", align="left", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = x0 + i * step + W / 2
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.11, y + H / 2 - 0.12), r"\textbf{" + n + "}")
            icon(c, x + 0.05, y + 0.08)
            c.text((x, y - H / 2 + 0.13), r"\strut " + words)
        if k < 2:
            for x in (x0 + W / 2, x0 + step + W / 2):
                c.arrow((x, y - H / 2 - 0.03), (x, y - 1.2 + H / 2 + 0.03), color="muted", width=1.2)
