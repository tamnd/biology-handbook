"""G2, Chapter 6, fig:g2-06-cap. The cap: 7-methylguanosine, three phosphates and the first nucleotide of the message."""

import numpy as np
from _g2_06 import CODE, PALE, RNA, Mol, inch, say  # noqa: F401
from bhb.figlib import figure, tint


def sugar(c, x, y, turn=False):
    """A ribose seen from the edge, as Haworth drew it. Gives back the corners by name; turn=True: half a turn."""
    pts = {"O4": (0, 0.2), "C1": (0.3, 0.02), "C2": (0.18, -0.22), "C3": (-0.18, -0.22), "C4": (-0.3, 0.02)}
    k = -1 if turn else 1
    at = {n: np.array([x + k * p[0], y + k * p[1]]) for n, p in pts.items()}
    c.polygon([at[n] for n in ("O4", "C1", "C2", "C3", "C4")], fill=tint("rna", 0.85), color="ink", width=0.9)
    c.circle(at["O4"], 0.062, fill="white", color=None)
    c.label(at["O4"], r"\mathrm{O}", pos="center")
    return at, k


@figure(
    "g2-06-cap",
    size=(5.29, 2.75),
    alt=(
        "A chemical drawing in one line. At the left a guanine with a red methyl group and a plus sign hangs on a "
        "sugar that is turned by half a turn. The 5' carbon of this sugar points to the right. From it runs a chain of three phosphate groups "
        "to the 5' carbon of the second sugar, which stands upright and carries the base A. From the 3' carbon of the second "
        "sugar an orange arrow leads down to the rest of the message."
    ))
def cap(c):
    inch(c)
    # the first nucleotide of the message, upright
    right, _ = sugar(c, 4.62, 0.98)
    left, _ = sugar(c, 1.5, 1.68, turn=True)
    p5r, p5l = right["C4"] + (0, 0.33), left["C4"] + (0, -0.33)
    c.segment(right["C4"], p5r, width=0.9)
    c.segment(left["C4"], p5l, width=0.9)
    y = p5r[1]
    yl = p5l[1]
    b = (p5r[0] - p5l[0]) / 8
    spec = "C0 0,0; " + "; ".join(f"{e} {k + 1},{(y - yl) / b * (k + 1) / 8}" for k, e in enumerate(("O1", "P1", "O2", "P2", "O3", "P3", "O4", "C9")))
    chain = spec + "".join(f"; U{k}:O P{k} 90 =; D{k}:O- P{k} 270 -" for k in (1, 2, 3))
    m = Mol(c, p5l, chain, "C0-O1 O1-P1 P1-O2 O2-P2 P2-O3 O3-P3 P3-O4 O4-C9", b=b, width=1.0)
    c.text(p5l + (-0.02, -0.0), r"$5'$", pos="below left", gap=1.5)
    c.text(p5r + (0.02, 0.0), r"$5'$", pos="above right", gap=1.5)
    c.brace(m["P1"] + (-0.12, 0.42), m["P3"] + (0.12, 0.42), "three phosphates", math=False)
    # the base of the first nucleotide, and the way to the rest of the message
    c.segment(right["C1"], right["C1"] + (0, 0.2), width=0.9)
    x, z = right["C1"] + (0, 0.2)
    c.rounded_rect(x - 0.13, z, x + 0.13, z + 0.3, 0.03, fill=PALE, color="ink", width=0.9)
    c.text((x, z + 0.15), "A")
    c.text((x, z + 0.32), "first base", pos="above", gap=2)
    for n, d in (("C2", -0.2), ("C3", -0.2)):
        c.segment(right[n], right[n] + (0, d), width=0.9)
    c.label(right["C2"] + (0, -0.27), r"\mathrm{OH}", pos="center")
    c.label(right["C3"] + (0, -0.27), r"\mathrm{O}", pos="center")
    c.text(right["C3"] + (-0.02, -0.07), r"$3'$", pos="left", gap=2.5)
    p = right["C3"] + (0, -0.36)
    c.arrow(p, p + (0, -0.42), color=RNA, width=2.0)
    c.text(p + (0.1, -0.3), "rest of the message", pos="left", gap=14)
    # 7-methylguanine, turned with its sugar
    r = 0.23
    pts = {"C4": (0.866, -0.5), "C5": (0.866, 0.5), "C6": (0, 1), "N1": (-0.866, 0.5), "C2": (-0.866, -0.5), "N3": (0, -1),
           "N9": (1.817, -0.809), "N7": (1.817, 0.809), "C8": (2.405, 0)}
    start = left["C1"] + (0, -0.26)
    c.segment(left["C1"], start + (0, 0.075), width=0.9)
    word = {"N1": "NH", "N7": "N"}
    spec = "; ".join(f"{n}{':' + word.get(n, n[0]) if n[0] == 'N' else ''} {u - 1.817:.3f},{-(v + 0.809):.3f}" for n, (u, v) in pts.items())
    g = Mol(c, start, spec + "; O6:O C6 270 =; NA:H2N C2 150; M:CH3 N7 -72", "N1-C2 C2=N3 N3-C4 C4=C5 C5-C6 C6-N1 C4-N9 N9-C8 C8=N7 N7-C5", b=r, width=1.0,
            hi="M N7-M")
    c.label(g["N7"] + (0.1, 0.0), "+", pos="center", color="accent")
    for n, d, pos in (("C2", 0.2, "above"), ("C3", 0.2, "above")):
        c.segment(left[n], left[n] + (0, d), width=0.9)
        c.label(left[n] + (0, d + 0.07), r"\mathrm{OH}" if n == "C3" else r"\mathrm{OH}", pos="center")
    c.text(left["C3"] + (0.02, 0.06), r"$3'$", pos="right", gap=2.5)
    say(c, left["C1"][0] + 0.3, left["C2"][1] + 0.5, "turned sugar", pos="above", gap=0)
    say(c, 0.02, 0.18, "guanine with a methyl group", pos="right", gap=0)
