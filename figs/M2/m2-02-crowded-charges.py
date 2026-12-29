"""M2, Chapter 2, fig:m2-02-crowded-charges (section 2). ATP, and below it ADP with the free phosphate."""

from _m2_02 import Mol, adenosine, inch, lines, minus, say, w
from bhb.figlib import figure

W, H = w(1), 3.55


def tail(m, n):
    """The charges of a chain of n phosphates, as discs beside the oxygens that carry them."""
    for k in "ABG"[:n]:
        minus(m.c, m[f"O{k}2"] + (0.0, -0.15))
    last = "ABG"[n - 1]
    minus(m.c, m[f"O{last}3"] + (-0.15, 0.0))


@figure("m2-02-crowded-charges", size=(W, H), aspect="equal",
        alt="Above, ATP drawn as a structure: adenine and ribose, and three phosphates in a row with four negative charges on their oxygens, close together, with small "
            "arrows that push them apart. An arrow marked water leads down. Below, ADP with two phosphates and three negative charges, and far from it a free phosphate "
            "with two.")
def crowded(c):
    c.view(0, W, 0, H)
    inch(c)
    b = 0.215
    at = (4.05, 3.02)
    m = adenosine(c, at, n=3, b=b, charges=False)
    tail(m, 3)
    say(c, 2.10, 2.66, r"\textbf{ATP}", pos="left", gap=0)
    # the push between neighbours
    y = m["OB2"][1] - 0.36
    xs = [m[f"O{k}2"][0] for k in "GBA"]
    for u, v in zip(xs, xs[1:], strict=False):
        mid = (u + v) / 2
        c.arrow((mid - 0.03, y + 0.02), (mid - 0.20, y + 0.02), color="accent", width=1.1)
        c.arrow((mid + 0.03, y + 0.02), (mid + 0.20, y + 0.02), color="accent", width=1.1)
    # down
    c.arrow((1.85, 2.12), (1.85, 1.56), color="ink", width=1.4)
    say(c, 1.95, 1.84, "with water", pos="right", gap=0)
    # below
    d = adenosine(c, (4.05, 1.27), n=2, b=b, charges=False)
    tail(d, 2)
    say(c, 2.52, 0.91, r"\textbf{ADP}", pos="left", gap=0)
    p = Mol(c, (0.62, 0.91), "P 0,0; O1 P 90 =; O2:O P -90; O3:O P 180; O4:OH P 0", b=b)
    minus(c, p["O2"] + (0.0, -0.15))
    minus(c, p["O3"] + (-0.15, 0.0))
    lines(c, (0.62, 0.30), "free phosphate", pos="below", gap=0)
    c.arrow((1.36, 0.60), (1.10, 0.60), color="accent", width=1.1)
    c.arrow((1.46, 0.60), (1.72, 0.60), color="accent", width=1.1)
