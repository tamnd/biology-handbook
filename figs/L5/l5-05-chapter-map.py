"""L5, Chapter 5, fig:l5-05-chapter-map (index.md). Six sections in three groups, with a small picture for each."""

import numpy as np

from _l5_05 import CODE, GREY, PALE, SHADE, closed, fur, head, hoverfly, line, oval, put, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.42
COLS = [(0.02, 1.62), (1.84, 3.44), (3.66, W - 0.02)]
BH = 0.92


def marks(c, x, y):
    hoverfly(c, put(x - 0.34, y, 0.42), 0.55)
    c.polygon([(x + 0.16, y - 0.21), (x + 0.62, y - 0.21), (x + 0.62, y + 0.21), (x + 0.16, y + 0.21)], fill="white", color="ink", width=0.9)
    for k in range(3):
        yy = y + 0.12 - 0.12 * k
        c.path([(x + 0.21, yy), (x + 0.24, yy - 0.03), (x + 0.29, yy + 0.04)], color="accent", width=1.2)
        c.segment((x + 0.34, yy), (x + 0.57, yy), color="muted", width=1.2)


def key(c, x, y):
    c.path([(x - 0.50, y), (x - 0.24, y)], color="ink", width=1.3)
    for m in (1, -1):
        c.path([(x - 0.24, y), (x - 0.24, y + 0.11 * m), (x + 0.10, y + 0.11 * m)], color="ink", width=1.3)
        for n in (1, -1):
            c.path([(x + 0.10, y + 0.11 * m), (x + 0.10, y + 0.11 * m + 0.055 * n), (x + 0.40, y + 0.11 * m + 0.055 * n)], color="ink", width=1.1)
            c.circle((x + 0.44, y + 0.11 * m + 0.055 * n), 0.036, fill=GREY, color="ink", width=0.5)


def guide(c, x, y):
    """A book, a pin on the ground and a sun."""
    for m in (1, -1):
        c.polygon(np.array([(0, 0.13), (0.24, 0.17), (0.24, -0.12), (0, -0.16)]) * [m, 1] + [x - 0.34, y], fill="white", color="ink", width=1.0)
        for k in range(3):
            c.path(np.array([(0.05, 0.075 - 0.07 * k), (0.19, 0.10 - 0.07 * k)]) * [m, 1] + [x - 0.34, y], color="muted", width=0.9)
    c.polygon(closed((0.0, -0.19), (0.10, 0.02), (0.075, 0.13), (0.0, 0.17), (-0.075, 0.13), (-0.10, 0.02), n=6) + np.array([x + 0.12, y]), fill=GREY, color="ink", width=0.8)
    c.circle((x + 0.12, y + 0.05), 0.04, fill="white", color="ink", width=0.6)
    c.circle((x + 0.50, y), 0.095, fill=SHADE, color="ink", width=0.9)
    for a in np.linspace(0, 2 * np.pi, 9)[:-1]:
        c.segment((x + 0.50 + 0.13 * np.cos(a), y + 0.13 * np.sin(a)), (x + 0.50 + 0.185 * np.cos(a), y + 0.185 * np.sin(a)), color="ink", width=0.9)


def app(c, x, y):
    c.rounded_rect(x - 0.20, y - 0.23, x + 0.20, y + 0.23, 0.05, color="ink", width=1.3, fill="white")
    c.rounded_rect(x - 0.16, y - 0.16, x + 0.16, y + 0.17, 0.02, color="muted", width=0.7, fill=PALE)
    hoverfly(c, put(x, y + 0.01, 0.24), 0.35)
    for m in (1, -1):
        c.path(np.array([(0.30, 0.10), (0.38, 0.10), (0.38, 0.02)]) * [m, 1] + [x, y + 0.08], color="ink", width=1.1)
        c.path(np.array([(0.30, -0.10), (0.38, -0.10), (0.38, -0.02)]) * [m, 1] + [x, y - 0.08], color="ink", width=1.1)


def unknown(c, x, y):
    """A dark shape behind a label with a question mark."""
    q = put(x - 0.28, y, 0.40)
    p = oval(0, 0, 0.30, 0.44)
    fur(c, q, p, 0.10, 3, 0.8)
    c.polygon(q(p), fill=GREY, color="ink", width=0.8)
    c.rounded_rect(x + 0.06, y - 0.13, x + 0.52, y + 0.13, 0.03, color="ink", width=1.0, fill="white")
    c.path([(x - 0.13, y), (x + 0.06, y)], color="ink", width=0.8)
    say(c, x + 0.29, y, r"\textbf{?}", color="accent")


def counts(c, x, y):
    """Ten marks, three of them crossed."""
    for i in range(10):
        a, b = x - 0.44 + 0.22 * (i % 5), y + 0.10 - 0.20 * (i // 5)
        c.circle((a, b), 0.075, fill="white", color="ink", width=0.9)
        if i in (3, 5, 8):
            for m in (1, -1):
                c.segment((a - 0.05, b - 0.05 * m), (a + 0.05, b + 0.05 * m), color="accent", width=1.5)
        else:
            c.circle((a, b), 0.035, fill="ink", color=None)


@figure("l5-05-chapter-map", size=(W, H), aspect="equal",
        alt="A map with six numbered boxes in three groups. Your eyes: 1 a list of marks, 2 a key. Helpers: 3 guide, place, season, 4 an app. How sure: 5 I do not know, "
            "6 how often people err. Arrows join the groups.")
def chapter_map(c):
    c.view(0, W, 0, H)
    groups = [("Your eyes", [("1  a list of marks", marks), ("2  a key", key)]),
              ("Helpers", [("3  guide, place, season", guide), ("4  an app", app)]),
              ("How sure", [("5  I do not know", unknown), ("6  how often people err", counts)])]
    mid = (H - 0.28) / 2
    for (x0, x1), (name, boxes) in zip(COLS, groups, strict=True):
        head(c, (x0 + x1) / 2, H - 0.12, name)
        for k, (words, icon) in enumerate(boxes):
            y = mid + 0.51 - 1.02 * k
            c.rounded_rect(x0, y - BH / 2, x1, y + BH / 2, 0.08, color="muted", width=0.8, fill="white")
            icon(c, (x0 + x1) / 2, y + 0.13)
            say(c, (x0 + x1) / 2, y - 0.32, words)
    for a, b in ((COLS[0][1], COLS[1][0]), (COLS[1][1], COLS[2][0])):
        c.arrow((a + 0.02, mid), (b - 0.02, mid), color="ink", width=1.6)
