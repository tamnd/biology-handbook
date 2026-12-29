"""M2, Chapter 14, fig:m2-14-two-orders. A purine is built on the sugar; a pyrimidine ring comes first and gets the sugar."""

import numpy as np
from _m2_14 import PURINE, PYRIMIDINE, PYRIMIDINE_BONDS, atom, inch, ring, sugar
from bhb.figlib import figure

B, R = 0.2, 0.078
PLAIN = {n: ("white", "ink", "ink") for n in (*PURINE, *PYRIMIDINE)} | {"N1": ("accent", "accent", "white")}
FIVE = ["N9", "C4", "C5", "N7", "C8", "N3"]
UP = [("0", []), ("1", ["N9"]), ("5", FIVE), ("7", [*FIVE, "C6", "N1"]), ("10", list(PURINE))]
OPEN = [b for b in PYRIMIDINE_BONDS if b != "N3-C4"]
DOWN = [("1", ["C2", "N3"], 0, 0, OPEN), ("2", list(PYRIMIDINE), 1, 0, OPEN), ("3", list(PYRIMIDINE), 1, 0, PYRIMIDINE_BONDS),
        ("5", list(PYRIMIDINE), 1, 1, PYRIMIDINE_BONDS), ("6", list(PYRIMIDINE), 0, 1, PYRIMIDINE_BONDS)]
DX = 1.06


@figure(
    "m2-14-two-orders",
    size=(5.35, 3.45),
    alt=(
        "Two rows of five pictures, with the number of the step under each. Above, a purine: a sugar with a phosphate; the sugar"
        " with one nitrogen, N9; at step 5 a ring of five atoms and N3 on the sugar; at step 7 also C6 and N1; at step 10 the"
        " full double ring on the sugar. Below, a pyrimidine: at step 1 a piece of two atoms, at step 2 an open chain of six"
        " with one carbon to spare, at step 3 a closed ring, at step 5 the ring on the sugar, at step 6 the spare carbon has"
        " gone. The nitrogen from aspartate, N1 in both rings, is in colour."
    ))
def orders(c):
    inch(c)
    c.text((-0.42, 0.98), r"\textbf{a purine: on the sugar from the start}", pos="right")
    c.text((-0.42, -0.98), r"\textbf{a pyrimidine: the ring first, then the sugar}", pos="right")
    for k, (n, here) in enumerate(UP):
        x, y = DX * k, 0.25
        p = {m: np.array([x + 0.02, y + 0.12]) + B * np.asarray(v) for m, v in PURINE.items()}
        s = p["N9"] + (0.03, -0.32)
        if here:
            c.segment(p["N9"], s, width=1.1, layer=3)
            ring(c, (x + 0.02, y + 0.12), B, PLAIN, letters=False, r=R, only=here)
        sugar(c, s, 0.115)
        c.label((x + 0.02, -0.52), n, pos="center")
        if k < 4:
            c.arrow((x + 0.44, y + 0.1), (x + 0.62, y + 0.1), color="muted", width=1.2)
    for k, (n, here, spare, sug, bonds) in enumerate(DOWN):
        x, y = DX * k + 0.03, -1.5
        p = {m: np.array([x, y]) + B * np.asarray(v) for m, v in PYRIMIDINE.items()}
        if spare:
            q = p["C6"] + B * np.array([0.9, -0.5])
            c.segment(p["C6"], q, width=1.1, layer=3)
            atom(c, q, "", R * 0.8, fill="#B3B9C2")
        if sug:
            s = p["N1"] + (0, -0.27)
            c.segment(p["N1"], s, width=1.1, layer=3)
            sugar(c, s, 0.115)
        ring(c, (x, y), B, PLAIN, letters=False, r=R, plan=PYRIMIDINE, bonds=bonds, only=here)
        c.label((x, -2.28), n, pos="center")
        if k < 4:
            c.arrow((x + 0.47, y), (x + 0.62, y), color="muted", width=1.2)
    c.text((-0.5, -0.52), "step", pos="center")
    c.text((-0.5, -2.28), "step", pos="center")
