"""Helpers of the figures of F3, Chapter 10, "Carbonyl"."""

import numpy as np
from _f3_kit import Mol, push
from bhb.figlib import BACK, tint


def carbonyl(c, at, b=0.4, turn=0, lone=(60, -60), delta=True, spots=True, **kw):
    """A carbonyl group with the oxygen at the right, or turned; the carbon has a tint of the accent colour."""
    m = Mol(c, at, f"C:C 0,0; O:O C {turn} =; C1 C {turn + 120}; C2 C {turn + 240}", b=b, width=1.2, **kw)
    if spots:
        c.circle(m["C"], 0.105, color=None, fill=tint("accent", 0.72), width=0, layer=BACK)
        c.circle(m["O"], 0.105, color=None, fill=tint("dna", 0.72), width=0, layer=BACK)
    if delta:
        c.label(m.off("C", turn + 180, 0.19), r"\delta^{+}", pos="center", color="accent")
        c.label(m.off("O", turn, 0.2), r"\delta^{-}", pos="center", color="dna")
    if lone:
        m.lone("O", *[turn + a for a in lone], color="dna")
    return m


HAWORTH = {
    "C1": (1, 0),
    "C2": (0.52, -0.46),
    "C3": (-0.52, -0.46),
    "C4": (-1, 0),
    "C5": (-0.52, 0.46),
    "O5": (0.52, 0.46),
}


def sugar(c, at, s=0.4, one="down", all=True, link=0.27, hi="", four=True):
    """The flat ring of D-glucose seen from the front, with the ring oxygen at the back on the right. one is the side of
    the OH on carbon one ("down" is alpha, "up" is beta), "" leaves it out, and "open" draws the open chain, folded."""
    spot = {k: np.array(v) * s for k, v in HAWORTH.items()}
    if one == "open":
        spot["C1"] = spot["C1"] + (0.1, -0.06)
    spec = [f"{k}{':HO' if k == 'O5' and one == 'open' else ''} {x},{y}" for k, (x, y) in spot.items()]
    ring = ["C4-C5", "C5-O5"] + ([] if one == "open" else ["O5-C1"])

    def put(name, word, parent, side):
        x, y = spot[parent] + np.array([0, link * side])
        spec.append(f"{name}:{word} {x},{y}")
        ring.append(f"{parent}-{name}")

    if all:
        put("O2", "OH", "C2", -1)
        put("O3", "OH", "C3", 0.72)
        if four:
            put("O4", "HO", "C4", -1)
        put("M", "CH2OH", "C5", 1)
    if one in ("up", "down"):
        put("O1", "OH", "C1", 1 if one == "up" else -1)
    if one == "open":
        x, y = spot["C1"] + (0.27, -0.0)
        spec.append(f"O1:O {x},{y}")
        ring.append("C1=O1")
    m = Mol(c, at, "; ".join(spec), " ".join(ring), b=1.0, width=1.1, hi=hi)
    p = [np.asarray(at) + spot[k] for k in ("C4", "C3", "C2", "C1")]
    t = 0.022
    low = [p[0], p[1] + (0.012, -t), p[2] + (-0.012, -t), p[3], p[2] + (-0.012 - 0.012, t), p[1] + (0.012 + 0.012, t)]
    c.path(low, closed=True, color="ink", fill="ink", width=0.6)
    return m


def fold(c, m):
    """The two arrows that shut the open chain m."""
    q = m.lone("O5", -25, color="accent")
    push(c, q + (0.02, -0.03), m["C1"] + (0.0, 0.07), bend=0.05)
    push(c, m.mid("C1", "O1", 0.45) + (0, -0.05), m["O1"] + (0.0, -0.1), bend=-0.08)
