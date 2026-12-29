"""M1, Chapter 16, fig:m1-16-two-triads (section 6). Chymotrypsin (4CHA) and subtilisin (1GCI): folds, triads laid on each other, and the order in the chain."""

import numpy as np

from _m1_16 import MAIN, atoms, bonds, chain, gene, inch, lead, ribbon, rod, rot, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.40
TRIADS = {"4CHA": (("SER 195", "C"), ("HIS 57", "B"), ("ASP 102", "B")), "1GCI": (("SER 221", "A"), ("HIS 64", "A"), ("ASP 32", "A"))}
S = 0.0385
TILT = 70          # degrees: the folds are seen from the side of the triad


def together(entry):
    """All chains of the entry one after the other, as a list for ribbon()."""
    names = ("A", "B", "C") if entry == "4CHA" else ("A",)
    return [chain(entry, n) for n in names]


def view():
    """The turn that shows the triad flat: aspartate at the left, serine at the right."""
    mids = [atoms("4CHA", g, n)[1].mean(0) for g, n in TRIADS["4CHA"]]
    s, h, a = mids
    x = (s - a) / np.linalg.norm(s - a)
    y = h - a - np.dot(h - a, x) * x
    y /= np.linalg.norm(y)
    return np.stack([x, y, np.cross(x, y)]), sum(mids) / 3


@figure("m1-16-two-triads", size=(W, H), aspect="equal",
        alt="Two rows. Upper row, three drawings: the ribbon of chymotrypsin, mostly flat arrows in two barrels, the ribbon of subtilisin, a sheet of arrows between coiled "
            "helices, and between them the three triad side chains of both enzymes laid on each other, nearly in one place. Lower row: two horizontal bars for the two chains "
            "with three marks each. Chymotrypsin: H 57, D 102, S 195. Subtilisin: D 32, H 64, S 221.")
def triads(c):
    inch(c, W, H)
    turn, mid = view()
    for entry, x, tone in (("4CHA", 0.98, "series1"), ("1GCI", W - 0.98, "series3")):
        parts = together(entry)
        centre = np.concatenate([p["ca"] for p in parts]).mean(0)
        ribbon(c, [(p, tone, 0.36) for p in parts], rot(TILT) @ turn, (x, 2.40), S, centre=centre,
               small=[(*atoms(entry, g, n), "ink", 0.42) for g, n in TRIADS[entry]], edge=0.3)
    # the triads laid on each other
    at, s = np.array([W / 2, 2.42]), 0.125

    def page(p):
        return at + s * ((p - mid) @ turn.T)[:, :2]

    for entry, color, wide in (("1GCI", tint("series3", 0.45), 6.5), ("4CHA", "ink", 1.6)):
        for g, n in TRIADS[entry]:
            el, xyz = atoms(entry, g, n)
            q = page(xyz)
            for i, j in bonds(el, xyz):
                rod(c, [q[i], q[j]], color, wide)
    for g, (dx, dy), word in ((("SER 195", "C"), (0.0, -0.42), "serine"), (("HIS 57", "B"), (0.0, 0.52), "histidine"), (("ASP 102", "B"), (0.0, -0.42), "aspartate")):
        x, y = page(atoms("4CHA", *g)[1]).mean(0)
        say(c, x + dx, y + dy, word)
    for x, words in ((0.98, "(a) chymotrypsin"), (W / 2, "(b) both triads"), (W - 0.98, "(c) subtilisin")):
        say(c, x, 1.26, words)
    # the order in the chain
    x0, k = 1.12, 3.95 / 275
    for y, name, n, marks, tone in ((0.80, "chymotrypsin", 245, (("H", 57), ("D", 102), ("S", 195)), "series1"), (0.22, "subtilisin", 275, (("D", 32), ("H", 64), ("S", 221)), "series3")):
        say(c, 0.02, y, name, pos="right", gap=0)
        gene(c, x0, y, k * n, tint(tone, 0.72), high=0.13)
        for letter, number in marks:
            x = x0 + k * number
            lead(c, (x, y - 0.065), (x, y + 0.12), width=1.6)
            say(c, x, y + 0.22, f"{letter} {number}")
