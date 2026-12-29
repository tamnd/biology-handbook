"""M1, Chapter 16, fig:m1-16-globin-folds (section 5). Whale myoglobin with the eight places that four globins share, and three chains laid on each other."""

import numpy as np

from _m1_16 import MAIN, chain, globin_turn, haem, inch, lead, ribbon, rows, say
from bhb.figlib import figure, tint

W, H = 2.60, 2.95
S = 0.0545
KEPT = {2: ("L2", (2.42, 0.65)), 10: ("V10", (1.62, 0.20)), 14: ("W14", (0.75, 0.30)), 37: ("P37", (0.22, 2.60)), 43: ("F43", (0.95, 2.82)), 64: ("H64", (0.18, 1.65)),
        68: ("V68", (0.18, 1.00)), 93: ("H93", (2.42, 2.50))}


def kept():
    """The places with the same letter in the four globins, as numbers of 1MBN."""
    letters = {}
    for r in rows("matches.csv"):
        if r["on_structure"] == "1MBN":
            letters.setdefault(int(r["on_number"]), [r["on_letter"]]).append(r["letter"])
    return sorted(k for k, v in letters.items() if len(v) == 4 and len(set(v)) == 1)


@figure("m1-16-globin-folds", size=(5.2, 3.15), panels=2, aspect="equal",
        alt="Two drawings side by side. Panel a: sperm whale myoglobin as a ribbon of eight helices round a dark haem. Eight numbered dots mark the amino acids that are the same in "
            "four globins: Leu 2, Val 10, Trp 14, Pro 37, Phe 43, His 64, Val 68 and His 93. Phe 43, His 64, Val 68 and His 93 stand near the haem. Panel b: the paths of three "
            "chains as thin lines laid on each other, whale myoglobin, human beta chain and lupin leghaemoglobin. The three lines run side by side through all helices and part a "
            "little in the loops.")
def folds(a, b):
    whale = chain("1MBN")
    mid, turn = whale["ca"].mean(0), globin_turn()
    for c in (a, b):
        inch(c, W, H)
    # the pairing in order puts the lupin histidine that holds the iron one place off, see the text of the section
    assert sorted([*kept(), 93]) == list(KEPT) and np.linalg.norm(whale["ca"][92] - chain("1GDJ")["ca"][96]) < 1.4
    page = ribbon(a, [(whale, "series3", 0.40)], turn, (1.32, 1.56), S, centre=mid, small=[haem("1MBN")], edge=0.35)
    for k, (word, (x, y)) in KEPT.items():
        p = page(whale["ca"][k - 1])
        d = np.array([x, y]) - p
        lead(a, p, p + d * (1 - min(0.17 / max(abs(d[0]), 1e-9), 0.10 / max(abs(d[1]), 1e-9))), width=0.7)
        a.circle(p, 0.055, fill="white", color="ink", width=1.1, layer=MAIN)
        say(a, x, y, word)
    a.caption = "eight shared places"
    for entry, name, tone, wide in (("1GDJ", "A", tint("series4", 0.15), 1.2), ("2DN2", "B", tint("series2", 0.15), 1.2), ("1MBN", "A", tint("series3", 0.15), 1.2)):
        ca = (chain(entry, name)["ca"] - mid) @ turn.T
        b.spline(np.array([1.32, 1.56]) + S * ca[:, :2], color=tone, width=wide)
    for x, word, tone in ((0.02, "beta", "series2"), (0.76, "whale", "series3"), (1.60, "lupin", "series4")):
        b.segment((x, 0.09), (x + 0.20, 0.09), color=tint(tone, 0.15), width=1.8)
        say(b, x + 0.23, 0.09, word, pos="right", gap=0)
    b.caption = "three chains laid on each other"
