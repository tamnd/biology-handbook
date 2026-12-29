"""E4, Chapter 3, fig:e4-03-light-carbon (04-light-carbon-in-old-rock.md). The carbon isotope values of the chapter in parts per
thousand, from the text of the sources: Schopf and co-workers (2018), Rosing (1999), Bell and co-workers (2015)."""

from _e4_03 import CODE, MAT_PALE, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.6
X0, X1 = 2.02, 5.12
LOW, TOP = 0.47, 2.45
THREADS = [-30.9, -31.6, -35.4, -39.2, -39.4]


def X(v):
    return X0 + (X1 - X0) * (v + 45) / 50


ROWS = ["carbonate of the sea", "life that uses light", "graphite, Isua", "graphite in one zircon", "Apex chert, whole rock", "threads in the Apex chert"]


@figure("e4-03-light-carbon", size=(W, H), aspect="equal",
        alt="A scale from minus 45 to plus 5 per mille with six rows. Carbonate near 0; life that uses light from minus 35 to minus 15; Isua graphite at minus 19; graphite in one zircon at"
            " minus 24 with a bar from minus 29 to minus 19, hollow; the Apex chert at minus 27; five kinds of Apex threads at minus 31, 32, 35, 39 and 39.")
def light(c):
    c.view(0, W, 0, H)
    y = [TOP - 0.17 - 0.33 * k for k in range(6)]
    c.polygon([(X(-35), LOW), (X(-15), LOW), (X(-15), TOP), (X(-35), TOP)], fill=tint("plastid", 0.86), color=None)
    for v in range(-45, 6, 5):
        c.segment((X(v), LOW), (X(v), LOW - (0.06 if v % 10 == 0 else 0.035)), color="ink", width=0.6)
        if v % 10 == 0:
            say(c, X(v), LOW - 0.16, f"$-{-v}$" if v else "$0$")
    c.segment((X0, LOW), (X1, LOW), color="ink", width=0.8)
    c.segment((X(0), LOW), (X(0), TOP), color="muted", width=0.5, dash="dashed")
    say(c, (X0 + X1) / 2 + 0.25, 0.1, "parts per thousand", color="mutedtext")
    say(c, X0, 0.1, "$\\leftarrow$ lighter", pos="right", color="mutedtext")
    for q, name in zip(y, ROWS):
        say(c, X0 - 0.1, q, name, pos="left")
    bar = lambda a, b, q, col: c.polygon([(X(a), q - 0.055), (X(b), q - 0.055), (X(b), q + 0.055), (X(a), q + 0.055)], fill=col, color="ink", width=0.6)  # noqa: E731
    bar(-1.5, 1.5, y[0], tint("muted", 0.4))
    bar(-35, -15, y[1], tint("plastid", 0.25))
    dot = lambda v, q: c.circle((X(v), q), 0.052, fill="ink", color="ink", width=0.6, n=30)  # noqa: E731
    dot(-19, y[2])
    c.segment((X(-29), y[3]), (X(-19), y[3]), color="ink", width=1.0)
    for v in (-29, -19):
        c.segment((X(v), y[3] - 0.05), (X(v), y[3] + 0.05), color="ink", width=1.0)
    c.circle((X(-24), y[3]), 0.06, fill="white", color="ink", width=1.4, n=30)
    dot(-27, y[4])
    for v in THREADS:
        dot(v, y[5])
