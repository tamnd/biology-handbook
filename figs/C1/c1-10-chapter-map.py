"""C1, Chapter 10, fig:chapter-map (index.md). The path of the chapter. No scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_10 import THREAD, smooth_arrow

CODE = "C1"

W, H = 4.8, 2.9


def box(c, cx, cy, w, h, title, num, accent=False):
    col = "accent" if accent else "ink"
    c.rounded_rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 0.08,
                   fill=tint(col, 0.9 if accent else 0.96), color=col, width=1.0)
    c.text((cx, cy + 0.14), title, pos="center", color=col)
    if num:
        c.label((cx - w / 2 + 0.16, cy + h / 2 - 0.12), num, pos="center", color="muted", size="footnotesize")


def thread_icon(c, cx, cy):
    xs = np.linspace(cx - 0.3, cx + 0.3, 20)
    c.path(np.stack([xs, cy - 0.28 + 0.05 * np.sin(12 * xs)], axis=1), color=THREAD, width=1.0)


def motor_icon(c, cx, cy):
    y = cy - 0.3
    c.segment((cx - 0.3, y), (cx + 0.3, y), color=THREAD, width=0.8)
    c.circle((cx - 0.08, y + 0.07), 0.07, color=THREAD, width=0.8)
    c.circle((cx + 0.08, y + 0.07), 0.07, color=THREAD, width=0.8)


def crawl_icon(c, cx, cy):
    c.path([(cx - 0.3, cy - 0.26), (cx - 0.1, cy - 0.2), (cx + 0.15, cy - 0.26), (cx + 0.3, cy - 0.18)],
           color="accent", width=1.0)


@figure("c1-10-chapter-map", size=(W, H), aspect="auto",
        alt="Boxes on a path. The chase leads to the three kinds of thread. From the threads the path splits into two "
            "branches that both rejoin at the chase: an upper branch through motors that walk and moving things "
            "inside, and a lower branch through how a cell crawls. The lab hangs below the thread box.")
def chapter_map(c):
    box(c, 0.6, 1.45, 1.0, 0.7, "the chase", "")
    box(c, 2.1, 1.45, 1.1, 0.7, "three threads", "2", accent=True)
    thread_icon(c, 2.1, 1.45)
    box(c, 3.5, 2.45, 1.2, 0.6, "motors walk", "3")
    motor_icon(c, 3.5, 2.45)
    box(c, 3.5, 1.75, 1.2, 0.5, "moving inside", "4")
    box(c, 3.5, 0.55, 1.2, 0.6, "a cell crawls", "5")
    crawl_icon(c, 3.5, 0.55)
    box(c, 4.4, 1.45, 0.8, 0.6, "the chase", "1")
    box(c, 2.1, 0.35, 0.9, 0.5, "the lab", "6")
    # the path
    smooth_arrow(c, (1.1, 1.45), (1.55, 1.45), width=1.1)
    smooth_arrow(c, (2.65, 1.6), (2.9, 2.35), width=1.1)
    smooth_arrow(c, (2.65, 1.3), (2.9, 0.65), width=1.1)
    smooth_arrow(c, (4.1, 2.45), (4.1, 1.95), width=1.1)
    smooth_arrow(c, (4.0, 0.55), (4.2, 1.15), width=1.1)
    smooth_arrow(c, (4.0, 1.75), (4.15, 1.6), width=1.1)
    c.segment((2.1, 1.1), (2.1, 0.6), color="muted", width=0.8, dash="dashed")
