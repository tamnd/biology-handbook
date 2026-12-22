"""C1, Chapter 10, fig:chase-opening (index.md). A neutrophil crawls after a bacterium. Our own drawing. One unit
is one micrometre."""

import numpy as np

from bhb.figlib import FULL, figure, tint

from _c1_10 import THREAD, ground, scalebar, signal_rings

CODE = "C1"

CELL_WIDTH = 12.0      # neutrophil width in micrometres
BACT_LEN = 2.0         # bacterium rod length in micrometres


@figure("c1-10-chase", size=(FULL, 3.1),
        alt="A large white blood cell with a broad ruffled front edge crawls to the right across a surface towards a "
            "small rod-shaped bacterium that gives off faint rings of signal. A dotted crooked path trails behind the "
            "cell. Inside the front edge fine threads fan out towards the membrane.")
def chase(c):
    assert CELL_WIDTH == 12.0 and BACT_LEN == 2.0
    ground(c, -9, 19, -6.2)
    # the bacterium and its fading signal, ahead on the right
    bx, by = 16.0, -1.0
    signal_rings(c, (bx, by), n=5, step=2.2)
    c.rounded_rect(bx - BACT_LEN / 2, by - 0.4, bx + BACT_LEN / 2, by + 0.4, 0.4,
                   fill=tint("ink", 0.6), color="ink", width=0.8)
    c.text((bx, by - 1.6), "bacterium", pos="below")
    # the neutrophil: a broad round body with a wide ruffled front edge on the right
    r = CELL_WIDTH / 2
    ang = np.linspace(-np.pi, np.pi, 240)
    ruffle = 1 + 0.10 * np.sin(9 * ang) * np.clip(np.cos(ang), 0, 1)
    body = np.stack([ruffle * r * np.cos(ang), 0.9 * ruffle * r * np.sin(ang)], axis=1)
    c.path(body, color="ink", width=1.2, fill=tint("ink", 0.92), closed=True)
    c.text((-2.6, 0), "neutrophil", pos="center", color="ink")
    # fine threads fan from inside the front towards the membrane: the subject of the chapter, in the accent
    base = np.array([2.0, 0.0])
    for a in np.linspace(-0.9, 0.9, 11):
        tip = np.array([r * 0.96 * np.cos(a), 0.9 * r * 0.96 * np.sin(a)])
        c.segment(base + (tip - base) * 0.12, tip, color="accent", width=0.9)
    c.text((8.8, 4.2), "actin threads", pos="right", color="accent")
    c.segment((7.1, 1.6), (8.6, 4.0), color="accent", width=0.5)
    # the past path: a crooked dotted track that always drifts right, towards the bacterium
    rng = np.random.default_rng(10)
    xs = np.linspace(-8.5, -r + 0.5, 9)
    track = np.stack([xs, -4.6 + rng.normal(0, 0.6, xs.size)], axis=1)
    for p in track:
        c.point(p, color="muted", r=1.3)
    c.path(track, color="muted", width=0.8, dash="dotted")
    c.text((-7.0, -4.6), "past path", pos="above", color="muted")
    scalebar(c, (8.5, -5.6), 10, r"10\ \mu\mathrm{m}")
