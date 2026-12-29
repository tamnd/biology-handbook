"""F9, Chapter 13, fig:f9-13-opening-plate (index.md). Three ways to hold a sequence. A reconstruction, not to scale."""

from _f9_13 import CYTOCHROME, FAINT, GREY, PALE, RED, SOFT, film, head, rect, say, w
from bhb.figlib import figure

W, H = w(1), 2.45


def ribbon(c, x, y, s):
    """A folded ribbon, s wide: one helix, one flat arrow and the loops between them."""
    def q(*pts):
        return [(x + s * u, y + s * v) for u, v in pts]
    c.spline(q((-0.42, -0.42), (-0.52, -0.24), (-0.42, -0.10)), color="ink", width=1.4)
    for k in range(5):
        u, v = -0.40 + 0.10 * k, -0.10 + 0.115 * k
        c.polygon(q((u - 0.10, v), (u + 0.20, v + 0.12), (u + 0.22, v + 0.20), (u - 0.08, v + 0.08)), fill=RED, color="ink", width=0.8)
    c.spline(q((0.20, 0.54), (0.34, 0.60), (0.42, 0.42)), color="ink", width=1.4)
    c.polygon(q((0.36, 0.42), (0.48, 0.42), (0.42, -0.10), (0.52, -0.08), (0.32, -0.42), (0.18, -0.16), (0.29, -0.13)), fill=SOFT, color="ink", width=0.9)
    c.spline(q((0.32, -0.42), (0.16, -0.54), (-0.06, -0.42)), color="ink", width=1.4)


@figure("f9-13-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of a wide table in three parts. On the left a sheet of film stands on a light box, with four lanes of short dark bars under the letters A, "
        "C, G and T. In the middle lies an open book with rows of capital letters and a stack of punched cards beside it. On the right a screen shows a folded "
        "ribbon. Under the three parts stand the years 1977, 1965 and 2020.")
def opening_plate(c):
    c.view(0, W, 0, H)
    rect(c, 0.02, 0.32, W - 0.02, 0.42, fill=GREY, color="ink", width=0.9)
    # the film on a light box
    rect(c, 0.16, 0.42, 1.62, 0.62, fill=SOFT, color="ink", width=0.9)
    film(c, 0.34, 0.62, 1.10, 1.44, letters=0.12)
    # the open book, seen from the front, and the punched cards
    c.polygon([(1.92, 0.50), (2.72, 0.42), (3.52, 0.50), (3.52, 1.88), (2.72, 1.78), (1.92, 1.88)], fill="white", color="ink", width=1.1)
    c.segment((2.72, 0.42), (2.72, 1.78), color="ink", width=1.0)
    s = CYTOCHROME["horse"]
    for k in range(4):
        for i, b in enumerate(s[5 * k:5 * k + 5]):
            say(c, 2.05 + 0.135 * i, 1.62 - 0.17 * k, r"\texttt{" + b + "}")
    for k in range(6):
        c.segment((1.99, 0.92 - 0.07 * k), (2.62 - (0.2 if k == 5 else 0), 0.915 - 0.075 * k), color="muted", width=0.7)
    for k in range(16):
        c.segment((2.82, 1.68 - 0.07 * k), (3.42 - (0.25 if k % 5 == 4 else 0), 1.72 - 0.07 * k), color="muted", width=0.7)
    for k in range(5):
        a, b = 3.60 + 0.012 * (k % 2), 0.42 + 0.055 * k
        rect(c, a, b, a + 0.50, b + 0.055, fill="white", color="ink", width=0.7)
    c.polygon([(3.61, 0.70), (3.98, 0.70), (4.10, 0.80), (4.10, 1.02), (3.61, 1.02)], fill=PALE, color="ink", width=0.8)
    for i in range(6):
        for j in range(3):
            if (i * 2 + j) % 3:
                rect(c, 3.66 + 0.055 * i, 0.75 + 0.08 * j, 3.685 + 0.055 * i, 0.80 + 0.08 * j, fill="ink", color=None)
    # the screen
    c.polygon([(4.52, 0.42), (4.92, 0.42), (4.80, 0.62), (4.64, 0.62)], fill=GREY, color="ink", width=0.8)
    rect(c, 4.20, 0.62, 5.25, 2.02, fill=GREY, color="ink", width=1.0)
    rect(c, 4.26, 0.68, 5.19, 1.96, fill=FAINT, color="ink", width=0.7)
    ribbon(c, 4.725, 1.30, 0.80)
    for x, t in ((0.89, "1977"), (2.72, "1965"), (4.72, "2020")):
        head(c, x, 0.16, t)
