"""F7, Chapter 14, fig:f7-14-decoys. Scores of the best match of 10,000 made-up spectra, on the real half and on the reversed half."""

from _f7_14 import BLUE, CODE, RED, Plot, inch, lines, matches, say  # noqa: F401
from bhb.figlib import figure, tint

W, H = 5.29, 3.4
LINE, BIN = 47, 3


@figure(
    "f7-14-decoys",
    size=(W, H),
    alt=(
        "Two histograms on one axis of scores from 0 to 100. Upward, the 7,008 matches on the real half have two hills: a tall one around a score of 20 and a broad one around 62. "
        "Downward, the 2,992 matches on the reversed half have one hill, around 20, the mirror image of the first hill above. A dashed line stands at a score of 47. Right of it are 3,608 real matches and 32 reversed ones."
    ))
def decoys(c):
    inch(c, W, H)
    right, wrong, decoy = matches()
    real = right + wrong
    f = Plot(c, (0.6, 0.5, 5.1, 3.1), (2, 101), (-800, 1000))
    zero = f(2, 0)[1]
    for data, sign, col in ((real, 1, BLUE), (decoy, -1, RED)):
        for k in range(2, 101, BIN):
            n = sum(k <= s < k + BIN for s in data)
            if n:
                c.polygon([f(k, 0), f(k + BIN, 0), f(k + BIN, sign * n), f(k, sign * n)], fill=tint(col, 0.55), color=col, width=0.5)
    c.segment((0.6, zero), (5.15, zero), width=0.9)
    for t in (0, 400, 800):
        for s in ((1,) if t == 0 else (1, -1)):
            y = f(2, s * t)[1]
            c.segment((0.6, y), (0.56, y), width=0.7)
            c.label((0.55, y), f"{t}", pos="left", tick=True)
    c.segment((0.6, f(2, -800)[1]), (0.6, f(2, 960)[1]), width=0.8)
    for t in (20, 40, 60, 80, 100):
        x = f(t, 0)[0]
        c.segment((x, 0.5), (x, 0.46), width=0.7)
        c.label((x, 0.45), f"{t}", pos="below", tick=True)
    c.segment((0.6, 0.5), (5.15, 0.5), width=0.8)
    say(c, 2.85, 0.12, "score of the best match")
    say(c, 0.1, 3.26, "number of matches", pos="right")
    c.segment(f(LINE, -800), f(LINE, 960), width=1.1, dash="dashed")
    n, d = sum(s >= LINE for s in real), sum(s >= LINE for s in decoy)
    assert (n, d) == (3608, 32), (n, d)
    x = f(LINE, 0)[0] + 0.1
    say(c, x, f(0, 840)[1], "real half: 3,608", pos="right", color=BLUE)
    say(c, x, f(0, -400)[1], "reversed half: 32", pos="right", color=RED)
