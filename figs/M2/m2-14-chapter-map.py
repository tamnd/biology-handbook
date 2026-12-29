"""M2, Chapter 14, fig:m2-14-chapter-map. The lit part of the map and six stops."""

import numpy as np
from _m2_14 import PURINE, card, inch, lines, needles, ring, sugar
from _m2_map import metabolic_map
from bhb.figlib import figure, tint

W, H, DX, DY = 1.16, 1.32, 1.29, 1.55


def gap(c, x, y):
    for k in range(20):
        p = (x - 0.4 + 0.2 * (k % 5), y + 0.27 - 0.18 * (k // 5))
        on = k in (1, 3, 6, 9, 10, 13, 14, 17, 18)
        c.circle(p, 0.06, n=20, fill="white" if on else "ink", color="accent" if on else "ink", width=1.1)


def tree(c, x, y):
    for k, far in enumerate((0.25, 0.7, 0.85, 0.45)):
        yy = y + 0.27 - 0.18 * k
        tone = "accent" if far > 0.6 else "ink"
        c.path([(x - 0.45, y), (x - 0.45, yy), (x - 0.45 + far, yy)], color=tone, width=1.2)
        c.circle((x - 0.45 + far, yy), 0.035, n=16, fill=tone, color=tone, width=0.4)
    c.circle((x - 0.45, y), 0.06, n=20, fill="ink", width=0.4)


def rungs(c, x, y):
    for k in range(3):
        yy = y + 0.26 - 0.26 * k
        c.rounded_rect(x - 0.36, yy - 0.08, x + 0.12, yy + 0.08, 0.03, fill=tint("muted", 0.8), color="muted", width=0.9)
        c.segment((x + 0.12, yy), (x + 0.24, yy), width=1.0)
        c.circle((x + 0.3, yy), 0.065, n=20, fill="accent", color="accent", width=0.4)


def rings(c, x, y):
    tones = {n: ("accent", "accent", "white") if n in ("C4", "C5", "N7") else ("white", "ink", "ink") for n in PURINE}
    ring(c, (x + 0.03, y), 0.24, tones, letters=False, r=0.065)


def again(c, x, y):
    for s, tone in ((1, "ink"), (-1, "accent")):
        t = np.radians(np.linspace(200, 340, 24)) if s < 0 else np.radians(np.linspace(20, 160, 24))
        c.path(np.stack([x + 0.36 * np.cos(t), y + 0.27 * np.sin(t)], axis=1), color=tone, width=1.4, arrow="->")
    sugar(c, (x, y), 0.12)


def crystal(c, x, y):
    needles(c, x, y, 1.5, "ink", seed=5, n=11)


STOPS = [("1", "what is|not made", gap), ("2", "six parents", tree), ("3", "one carbon", rungs), ("4", "rings from|scraps", rings),
         ("5", "used again", again), ("6", "a crystal|in a joint", crystal)]


@figure(
    "m2-14-chapter-map",
    size=(5.35, 3.15),
    alt=(
        "Left, a small map of metabolism; the ways that build amino acids and nucleotides are in colour. Right, six numbered"
        " boxes. 1, what is not made: twenty discs, nine of them empty. 2, six parents: a point with four branches, two of them"
        " long. 3, one carbon: three holders with one coloured disc each. 4, rings from scraps: a double ring with three"
        " coloured places. 5, used again: two arrows round a sugar. 6, a crystal in a joint: a heap of needles."
    ))
def chapter_map(c):
    inch(c)
    metabolic_map(c, lit=14, at=(-0.62, -DY / 2 - 0.45), width=1.35, tone="accent")
    for k, (n, words, icon) in enumerate(STOPS):
        x, y = 1.5 + DX * (k % 3), -DY * (k // 3)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        c.text((x - W / 2 + 0.11, y + H / 2 - 0.12), r"\textbf{" + n + "}")
        icon(c, x + 0.03, y + 0.14)
        lines(c, (x, y - H / 2 + 0.21), words)
        if k % 3 < 2:
            c.arrow((x + W / 2, y), (x + DX - W / 2, y), color="muted", width=1.1)
    y = -DY / 2
    c.path([(1.5 + 2 * DX, -H / 2), (1.5 + 2 * DX, y), (1.5, y), (1.5, -DY + H / 2)], color="muted", width=1.1, arrow="->")
