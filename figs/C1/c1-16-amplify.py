"""C1, Chapter 16, fig:amplify. Why a slow stem cell can still feed a fast tissue: a few doublings of the committed
cells turn one cell into thousands. Schematic, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

import _c1_16 as k

CODE = "C1"

ROUNDS = 12
assert 2 ** 10 == 1024
assert 2 ** ROUNDS == 4096


@figure("c1-16-amplify", size=(4.4, 2.7), aspect="auto",
        alt="Two rows. The top row shows one stem cell that divides slowly, about once a year, into two cells. The "
            "bottom row shows a committed cell doubling again and again: one, two, four, eight, sixteen, and so on, "
            "reaching about four thousand cells after twelve rounds. A bracket over the bottom row is labelled "
            "amplification.")
def amplify(c):
    # Top: one slow stem division.
    c.circle((0.6, 2.4), 0.3, color=k.STEM, width=1.0, fill=tint(k.STEM, 0.6))
    k.loop_arrow(c, (0.6, 2.75), 0.22)
    c.arrow((1.0, 2.4), (3.6, 2.4), color=k.INK, width=1.0)
    c.circle((4.0, 2.62), 0.22, color=k.STEM, width=1.0, fill=tint(k.STEM, 0.6))
    c.circle((4.0, 2.18), 0.22, color=k.STEM, width=1.0, fill=tint(k.STEM, 0.6))
    c.text((2.3, 2.9), "one slow division, about once a year", pos="above", color="muted")

    # Bottom: the committed cells double round after round.
    y = 0.6
    xs = [0.6, 1.5, 2.4, 3.3, 4.2]
    counts = [2 ** i for i in range(len(xs))]
    for x, n in zip(xs, counts, strict=True):
        col = int(np.ceil(np.sqrt(n)))
        for j in range(n):
            dx, dy = (j % col) * 0.1, (j // col) * 0.1
            c.point((x + dx, y + dy), color=k.COMMIT, r=1.6)
        c.text((x, y - 0.25), str(n), pos="below")
        if x != xs[-1]:
            c.arrow((x + 0.5, y), (x + 0.75, y), color="muted", width=0.8)
    c.text((5.1, y), "...", pos="right")
    c.arrow((5.5, y), (5.85, y), color="muted", width=0.8)
    c.text((6.3, y + 0.05), r"4096", pos="center", color=k.COMMIT)
    c.text((6.3, y - 0.25), "after 12 rounds", pos="below", color="muted")

    # The bracket over the cascade.
    c.polyline([(0.5, 1.35), (0.5, 1.5), (6.6, 1.5), (6.6, 1.35)], color="accent", width=1.0)
    c.text((3.55, 1.5), "amplification", pos="above", color="accent")
