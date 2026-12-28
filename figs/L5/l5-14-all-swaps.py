"""L5, Chapter 14, fig:l5-14-all-swaps (05-swap-the-labels.md). The mean difference of all 256 arrangements of the eight
pairs, one dot each, made-up numbers."""

from collections import Counter

from _l5_14 import CODE, MEANS, REAL, w  # noqa: F401
from bhb.figlib import figure

PILE = Counter(MEANS)
TOP = max(PILE.values())
W, STEP = w(1), 0.108
UNIT, Y0 = STEP / 0.125, 0.55
H = Y0 + STEP * TOP + 0.2


@figure("l5-14-all-swaps", size=(W, H), aspect="equal",
        alt="A heap of 256 dots over an axis of mean differences from minus 3 to 3. The heap is highest near 0 and thin at"
            " both ends. Five dots at 2.2 and beyond on the right and five at minus 2.2 and beyond on the left are filled"
            " in colour, and a line marks the real mean, 2.2.")
def all_swaps(c):
    c.view(0, W, 0, H)
    mid = W / 2
    c.segment((mid - 3 * UNIT, Y0), (mid + 3 * UNIT, Y0), color="ink", width=0.9)
    for v in range(-3, 4):
        x = mid + UNIT * v
        c.segment((x, Y0), (x, Y0 - 0.05), color="ink", width=0.9)
        c.text((x, Y0 - 0.16), f"\\strut ${v}$")
    c.text((mid, 0.14), "\\strut mean difference, hedge minus fence")
    for m, n in PILE.items():
        for k in range(n):
            c.circle((mid + UNIT * m, Y0 + 0.06 + STEP * k), 0.044, color=None, fill="accent" if abs(m) >= REAL else "muted", n=16)
    x = mid + UNIT * REAL
    c.segment((x, Y0 + 0.14), (x, Y0 + 0.6), color="accent", width=1.0)
    c.text((x, Y0 + 0.89), "\\strut the real", color="accent")
    c.text((x, Y0 + 0.725), "\\strut mean, 2.2", color="accent")
