"""M1, Chapter 5, fig:m1-05-first-fold (section 1). Myoglobin of the sperm whale from entry 1MBN: eight helices, the haem and its two histidines."""

import numpy as np

from _m1_05 import HAEM, atoms, chain, haem, head, inch, lead, myo_turn, ribbon, say, w
from bhb.figlib import figure

W, H = w(1), 3.55
PLACES = {"A": (2.92, 0.72), "B": (1.42, 2.14), "C": (2.02, 3.02), "D": (0.98, 2.84), "E": (2.56, 1.42), "F": (3.38, 1.98), "G": (1.42, 1.62), "H": (4.22, 1.78)}


@figure("m1-05-first-fold", size=(W, H), aspect="equal",
        alt="A ribbon drawing of sperm whale myoglobin. Eight coiled helices in one colour carry the letters A to H. The haem, a dark flat ring seen almost on "
            "edge, stands in a gap between helix E and helix F, with an iron atom at its centre. Histidine 93 of helix F touches the iron from the right. "
            "Histidine 64 of helix E points at the iron from the left and leaves a gap.")
def fold(c):
    inch(c, W, H)
    mb = chain("1MBN")
    near, far = atoms("1MBN", "HIS 93"), atoms("1MBN", "HIS 64")
    fe = [p for e, p in zip(*atoms("1MBN", "HEM"), strict=True) if e.upper() == "FE"][0]
    k = int(np.argmin(np.linalg.norm(near[1] - fe, axis=1)))
    near = (near[0] + ["FE"], np.vstack([near[1], fe])) if np.linalg.norm(near[1][k] - fe) < 2.6 else near
    page = ribbon(c, [(mb, "accent", 0.40)], myo_turn(), (2.6, 1.8), 0.080, small=[haem("1MBN"), (*far, HAEM, 0.28), (*near, HAEM, 0.28)])
    for letter, (x, y) in PLACES.items():
        head(c, x, y, letter)
    n, e = page(mb["ca"][0]), page(mb["ca"][-1])
    say(c, n[0] + 0.05, n[1], "N end", pos="right")
    lead(c, e + (0.03, 0.05), (3.98, 2.72))
    say(c, 4.0, 2.72, "C end", pos="right")
    lead(c, (2.64, 2.55), (2.79, 3.02), (2.93, 3.38))
    say(c, 2.95, 3.40, "histidine 64", pos="right")
    lead(c, (2.88, 2.93), (3.10, 3.10))
    say(c, 3.12, 3.12, "haem", pos="right")
    lead(c, (3.34, 2.45), (3.50, 2.72), (3.96, 3.03))
    say(c, 3.98, 3.04, "histidine 93", pos="right")
