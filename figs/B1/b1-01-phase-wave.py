"""B1, Chapter 1, fig:b1-01-phase-wave (section 3). Two light waves, one through water and one through a cell 1 um thick, and what the eye gets from them.
Index of the cell from its dry mass (oldewurtel2021): 1.333 + 0.30 * 0.175 = 1.386. Light of 550 nm. All curves and greys are computed."""

import math

import numpy as np

from _b1_01 import FAINT, bar, line, rod, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.62
LAM, NW, NC, D = 0.55, 1.333, 1.333 + 0.30 * 0.175, 1.0
DELAY = (NC - NW) * D                       # micrometres of path in empty space
PHI = 2 * math.pi * DELAY / LAM
assert abs(DELAY - 0.0525) < 1e-9 and abs(DELAY / LAM - 0.095) < 0.001
THROUGH = 0.2                               # the ring lets a fifth of the background light through
BACK = THROUGH
CELL = abs(complex(math.cos(PHI) - 1, math.sin(PHI)) - 1j * math.sqrt(THROUGH)) ** 2
CONTRAST = (BACK - CELL) / BACK
assert 0.70 < CONTRAST < 0.85, CONTRAST


def wave(x, cell):
    """The phase along the way: slower inside the cell, which lies from 0.8 to 1.8 um."""
    x = np.asarray(x, float)
    inside = np.clip(x - 0.8, 0, D) if cell else 0 * x
    return 2 * np.pi / LAM * (NW * x + (NC - NW) * inside)


@figure("b1-01-phase-wave", size=(W, H), aspect="equal", panels=2, ratios=(2.05, 1), share=False,
        alt="Two drawings. Drawing a: two waves run from left to right with the same height. The upper one goes through water only. The lower one goes through a "
            "grey block, a cell one micrometre thick, and comes out with the same height but a little behind: a short red bar marks the delay. Drawing b: two round "
            "fields with the same rod-shaped cell. In the upper field, bright field, only a faint outline shows. In the lower field, phase contrast, the cell is dark on "
            "a grey ground.")
def phase(a, b):
    s = 1.30                                 # inches of the drawing for a micrometre
    a.view(0, 3.45, 0, 2.22)
    x = np.linspace(0, 2.65, 700)
    a.polygon([(0.8 * s, 0.22), (1.8 * s, 0.22), (1.8 * s, 0.98), (0.8 * s, 0.98)], fill=tint("ink", 0.80), color="ink", width=0.8)
    for y, cell in ((1.55, False), (0.60, True)):
        a.path(np.stack([x * s, y + 0.20 * np.sin(wave(x, cell))], axis=1), color="ink", width=1.3)
    # the same crest in both waves, after the cell
    m = 5
    top = (m + 0.25) * LAM / NW
    low = top - (NC - NW) * D / NW
    assert low > 1.8
    a.segment((top * s, 1.75), (top * s, 0.02), color="ink", width=0.7, dash="dashed")
    a.segment((low * s, 0.80), (low * s, 0.02), color="ink", width=0.7, dash="dashed")
    a.path([(low * s, 0.12), (top * s, 0.12)], color="accent", width=3.2)
    say(a, top * s + 0.10, 0.12, "delay", pos="right")
    say(a, 1.3 * s, 2.0, "water")
    say(a, 1.3 * s, 1.12, "cell")
    a.path([(0.05, 0.10), (0.05 + 0.5 * s, 0.10)], color="ink", width=1.8)
    say(a, 0.05 + 0.25 * s, 0.13, "0.5~µm", pos="above")
    a.caption = "same height, one a little late"

    b.view(-0.85, 0.85, 0, 2.22)
    for y, back, cell, words in ((1.66, 1.0, 1.0, "bright field"), (0.60, 0.62, 0.62 * (1 - CONTRAST), "phase contrast")):
        g = lambda v: tint("ink", max(0.0, min(1.0, v)))      # noqa: E731
        b.circle((-0.0, y), 0.42, fill="white" if back == 1.0 else g(back), color="ink", width=0.9)
        b.polygon(rod(0, y, 0.54, 0.22, 25), fill="white" if back == 1.0 else g(cell), color=tint("ink", 0.72) if back == 1.0 else g(cell), width=0.7)
        say(b, 0, y - 0.52, words)
    b.caption = "what the eye gets"
