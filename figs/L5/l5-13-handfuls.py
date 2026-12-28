"""L5, Chapter 13, fig:l5-13-handfuls (03-an-honest-range.md). All second handfuls of 50 from a jar with 200 beads, 50 of them red. The bars come from the exact count of the hands
(Step 1 of the proof of prop:l5-13-chapman-unbiased), not from a trial."""

from math import comb

from _l5_13 import CODE, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.2
N, M, C = 200, 50, 50
LOW, HIGH = 4, 21
SHARE = {r: 100 * comb(M, r) * comb(N - M, C - r) / comb(N, C) for r in range(C + 1)}
GUESS = {r: (M + 1) * (C + 1) / (r + 1) - 1 for r in range(C + 1)}
DARK = [r for r in SHARE if 150 <= GUESS[r] <= 250]
assert DARK == list(range(10, 17)) and 80 <= sum(SHARE[r] for r in DARK) < 81
assert max(SHARE, key=SHARE.get) == 12 and sum(SHARE[r] for r in range(LOW, HIGH + 1)) > 99.8
X0, STEP, Y0, UP = 0.72, 0.258, 0.62, 0.118


@figure("l5-13-handfuls", size=(W, H), aspect="equal",
        alt="A bar chart of the number of red beads in a second handful of 50, from 4 to 21. The bars rise to about 15 of 100 handfuls at 12 and 13 and fall again. The bars from 10 to"
            " 16 are dark. A second scale above gives the estimate: 6 gives 371, 9 gives 259, 12 gives 199, 16 gives 152 and 20 gives 123.")
def handfuls(c):
    c.view(0, W, 0, H)
    right = X0 + STEP * (HIGH - LOW) + 0.16
    for v in (5, 10, 15):
        c.segment((X0 - 0.16, Y0 + UP * v), (right, Y0 + UP * v), color="light", width=0.7)
        say(c, X0 - 0.2, Y0 + UP * v, str(v), pos="left", color="mutedtext")
    for r in range(LOW, HIGH + 1):
        x, h = X0 + STEP * (r - LOW), UP * SHARE[r]
        c.polygon([(x - 0.1, Y0), (x + 0.1, Y0), (x + 0.1, Y0 + h), (x - 0.1, Y0 + h)], fill="accent" if r in DARK else tint("accent", 0.7), color="ink", width=0.6)
        if r % 2 == 0:
            say(c, x, Y0 - 0.12, str(r), color="mutedtext")
    c.segment((X0 - 0.16, Y0), (right, Y0), color="ink", width=1.0)
    say(c, (X0 + right) / 2, Y0 - 0.38, "red beads in the hand")
    say(c, 0.0, Y0 + UP * 15 + 0.2, "of 100 handfuls", pos="right")
    top = Y0 + UP * 15 + 0.48
    c.segment((X0 - 0.16, top), (right, top), color="ink", width=1.0)
    for r in (6, 9, 12, 16, 20):
        x = X0 + STEP * (r - LOW)
        c.segment((x, top - 0.04), (x, top + 0.04), color="ink", width=1.0)
        say(c, x, top + 0.13, f"{GUESS[r]:.0f}", color="mutedtext")
    say(c, (X0 + right) / 2, top + 0.34, "estimate of the number of beads in the jar")
