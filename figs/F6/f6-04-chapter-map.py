"""F6, Chapter 4, fig:f6-04-chapter-map (index.md). Six stops on a path that turns back."""

import numpy as np

from _f6_04 import ball, box, egg, say, step, strand, w, yeast
from bhb.figlib import figure, tint

W, H = w(1), 3.32
X = [0.88, 2.65, 4.36]
UP, LOW = 2.32, 0.62


@figure("f6-04-chapter-map", size=(W, H), aspect="equal",
        alt="A winding path with six numbered stops and a small picture at each. One, say it once, three round cells of different size. Two, in and out, a box with an arrow in and two arrows out. Three, one job, a grid of squares with "
            "dots. Four, no answer, a strip of letters with a question mark. Five, copies, two boxes with a number. Six, functions of functions, three joined boxes.")
def chapter_map(c):
    c.view(0, W, 0.18, 0.18 + H)
    r = (UP - LOW) / 2
    t = np.linspace(np.pi / 2, -np.pi / 2, 40)
    turn = np.stack([4.62 + 0.52 * np.cos(t), (UP + LOW) / 2 + r * np.sin(t)], axis=1)
    x = np.linspace(0.10, 4.62, 90)
    wave = 0.05 * np.sin(np.linspace(0, 3 * np.pi, 90)) * np.linspace(1, 0, 90)
    way = np.vstack([np.stack([x, UP + wave], axis=1), turn, np.stack([x[::-1], LOW - wave[::-1]], axis=1)])
    c.path(way, color=tint("ink", 0.72), width=9.0)
    c.path(way, color="white", width=1.0, dash="dashed")
    words = ["say it once", "in and out", "one job", "no answer", "copies", "functions of functions"]
    for i in range(6):
        v, y = (X[i], UP) if i < 3 else (X[5 - i], LOW)
        c.circle((v, y), 0.135, fill="white", color="ink", width=1.2)
        say(c, v, y, r"\textbf{" + str(i + 1) + "}")
        say(c, v, y - 0.29, words[i])
    # 1: three cells
    ball(c, 0.34, 2.96, 0.07)
    yeast(c, 0.66, 2.96, 0.14)
    egg(c, 1.20, 2.98, 0.28)
    # 2: one way in, two ways out
    step(c, 2.65, 2.98, 0.56, 0.44)
    c.arrow((1.98, 2.98), (2.34, 2.98), width=1.3)
    c.arrow((2.96, 3.08), (3.32, 3.18), width=1.3)
    c.arrow((2.96, 2.88), (3.32, 2.78), width=1.3)
    # 3: a grid with cells
    s = 0.17
    x0, y0 = X[2] - 2 * s, 2.64
    for i in range(5):
        c.segment((x0 + i * s, y0), (x0 + i * s, y0 + 4 * s), width=0.6)
        c.segment((x0, y0 + i * s), (x0 + 4 * s, y0 + i * s), width=0.6)
    for u, v in [(0.5, 0.6), (1.4, 2.5), (2.6, 1.4), (3.4, 3.5), (0.6, 3.3), (3.5, 0.4), (2.5, 2.6)]:
        yeast(c, x0 + u * s, y0 + v * s, 0.050, k=0.6)
    # 4: a strange letter
    strand(c, X[2] - 0.55, 1.06, "GAN?C", 0.22, {"N": tint("accent", 0.82), "?": tint("accent", 0.82)})
    # 5: two boxes with the same number
    box(c, 2.27, 1.17, 0.42, 0.28, "100")
    box(c, 3.03, 1.17, 0.42, 0.28, "100")
    c.arrow((2.51, 1.17), (2.79, 1.17), width=1.3)
    # 6: three boxes that hang together
    step(c, 0.88, 1.48, 0.44, 0.22)
    for v in (0.48, 1.28):
        step(c, v, 1.05, 0.44, 0.22)
        c.segment((0.88 + 0.35 * (v - 0.88), 1.365), (v, 1.165), width=1.1)
