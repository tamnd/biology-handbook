"""M1, Chapter 7, fig:m1-07-coiled-coil (section 6). The oily stripe in keratin 14, the pair of keratins 14 and 5 (entry 3TNU), and the ropes above it."""

import math

import numpy as np

from _m1_07 import ALONG, atoms, ball, inch, lead, ribbon, roll, rope, say, sh, tint, w
from bhb.figlib import figure

W, H = w(1), 3.55
PIECE = "LAQIQEMIGSVEEQLAQLRCEMEQQNQE"            # keratin 14, residues 370 to 397
OILY = "AVLIMFWP"
HAIR = tint("series2", 0.30)


@figure("m1-07-coiled-coil", size=(W, H), aspect="equal",
        alt="Panel a: the 28 letters of a piece of keratin 14 in four groups of seven. The letters at the first and the fourth place of each group have a dark ring, and "
            "seven of these eight are oily. Panel b: two alpha helices, drawn as ribbons from the coordinates of entry 3TNU, wind round each other to the left. Panel c: "
            "from left to right a pair of helices, a filament cut across with eight groups of four chains, and a hair with many bundles of filaments. Small bridges "
            "marked S join a filament to the matter around it.")
def coiled_coil(c):
    inch(c, W, H)
    for y, words in ((3.44, "(a)"), (2.62, "(b)"), (1.42, "(c)")):
        say(c, 0.02, y, words, pos="right")
    # (a) the letters
    x = 0.42
    for i, letter in enumerate(PIECE):
        k = i % 7
        x += 0.07 if i and k == 0 else 0
        if letter in OILY:
            ball(c, x, 3.07, 0.082, tint("series1", 0.5), None)
        if k in (0, 3):
            c.circle((x, 3.07), 0.088, color="ink", width=1.8)
        c.text((x, 3.07), letter, pos="center")
        c.text((x, 3.29), r"\strut\textit{%s}" % "abcdefg"[k], pos="center", color="ink" if k in (0, 3) else "muted")
        x += 0.169
    ball(c, 1.15, 2.80, 0.075, tint("series1", 0.5), None)
    say(c, 1.27, 2.80, "oily", pos="right")
    c.circle((2.25, 2.80), 0.075, color="ink", width=1.8)
    say(c, 2.37, 2.80, r"places \textit{a} and \textit{d}", pos="right")
    # (b) the pair
    chain, _ = atoms("keratin-coiled-coil", "backbone.csv")
    rot, s = roll(ALONG, 100), 0.0345
    parts = [q for k, color, k0 in (("A", "series2", 0.20), ("B", "series4", 0.28)) for q in ribbon(c, chain[k], rot, (W / 2 + 0.05, 2.05), s, color, k0)]
    for _, draw in sorted(parts, key=lambda t: t[0]):
        draw()
    say(c, 0.06, 2.32, "N", pos="right")
    say(c, W - 0.06, 2.32, "C", pos="left")
    # (c) from the pair to the hair
    y = 0.86
    rope(c, 0.18, 1.22, y, 0.075, 0.95, -1, [HAIR, tint("series4", 0.35)], 6.0, 1.0, start=30)
    say(c, 0.70, 0.22, "a pair")
    at = np.array([2.35, y])
    ball(c, *at, 0.50, tint("muted", 0.86), None)
    for g in range(8):
        a = math.radians(22.5 + 45 * g)
        m = at + 0.235 * np.array([math.cos(a), math.sin(a)])
        for j in range(4):
            b = a + math.radians(45 + 90 * j)
            ball(c, *(m + 0.050 * np.array([math.cos(b), math.sin(b)])), 0.036, HAIR if j % 2 else tint("series4", 0.35), "ink", 0.6)
    for deg in (0, 135, 213):
        a = math.radians(deg)
        u = np.array([math.cos(a), math.sin(a)])
        c.path([at + 0.31 * u, at + 0.52 * u], color="series3", width=2.6)
        c.text(at + 0.62 * u, r"\textbf{S}", pos="center", color="series3")
    say(c, 2.35, 0.22, "a filament, 32 chains")
    hair = np.array([4.15, y])
    c.path([hair + (-0.62, -0.42), hair + (0.42, -0.42), hair + (0.42, 0.42), hair + (-0.62, 0.42), hair + (-0.70, 0.25), hair + (-0.58, 0.05), hair + (-0.70, -0.20)], closed=True, fill=tint("series2", 0.72), color="ink", width=1.0)
    c.path(sh.blob(0.17, 0.42, rough=0, n=60) + hair + (0.42, 0), closed=True, fill="white", color="ink", width=1.0)
    for i in range(-3, 4):
        for j in range(-1, 2):
            p = np.array([0.052 * (2 * j + (i % 2)), 0.105 * i])
            if (p[0] / 0.14) ** 2 + (p[1] / 0.38) ** 2 < 1:
                ball(c, *(hair + (0.42, 0) + p), 0.040, HAIR, "ink", 0.5)
    for q in (-0.30, -0.10, 0.10, 0.30):
        c.path([hair + (-0.54, q), hair + (0.20 + 0.06 * (0.3 - abs(q)), q)], color=tint("series2", 0.35), width=0.9)
    say(c, 4.15, 0.22, "a hair, many bundles")
    lead(c, (1.30, y), (1.72, y))
    lead(c, (3.12, y), (3.38, y))
