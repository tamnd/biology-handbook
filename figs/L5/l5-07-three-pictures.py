"""L5, Chapter 7, fig:l5-07-three-pictures (04-the-sound-picture.md). Three sound pictures drawn as schemes, no recording was
used. Spotted dove: band 0.4 to 1.1 kHz (Shieh et al. 2016), the times are our guess. Great tit: two notes in half a
second, 4.5 to 5 kHz falling a little and 3.5 to 4.5 kHz (Hails, Wildechoes). Wren: about 5 s, trills of different
patterns, clicks, a trill (Hails), 15 or more notes in a second, mean 5.5 kHz (Animal Diversity Web)."""

import numpy as np

from _l5_07 import w
from bhb.figlib import figure


def frame(c):
    c.view(-0.85, 5.75, -1.2, 9.3)
    c.axes(0, 5, 0, 8, r"\mathrm{s}", r"\mathrm{kHz}", xticks=[1, 2, 3, 4, 5], yticks=[2, 4, 6, 8], over=0.3)


@figure("l5-07-three-pictures", size=(w(1), 2.2), panels=3, aspect="auto",
        alt="Three schemes with the same axes: time from 0 to 5 seconds across, pitch from 0 to 8 kilohertz up. (a) The"
            " spotted dove: a few thick marks at the bottom, near 1 kilohertz or lower. (b) The great tit: ten pairs of"
            " notes, the first of each pair near 5 kilohertz and the second near 4. (c) The wren: a dense row of steep"
            " strokes between 3 and 8 kilohertz in six blocks, with a block of thin clicks before the last trill.")
def three(a, b, c):
    for p in (a, b, c):
        frame(p)
    for t0 in (0.3, 3.1):
        for x, d, f0, f1 in ((0.0, 0.26, 0.62, 0.72), (0.42, 0.14, 0.66, 0.62), (0.72, 0.18, 0.74, 0.80), (1.04, 0.40, 0.80, 0.62)):
            assert 0.4 <= min(f0, f1) and max(f0, f1) <= 1.1
            a.spline([(t0 + x, f0), (t0 + x + d / 2, max(f0, f1) + 0.05), (t0 + x + d, f1)], color="accent", width=2.4, cap="round")
    for k in range(10):
        t = 0.05 + 0.5 * k
        b.spline([(t, 5.0), (t + 0.08, 4.75), (t + 0.15, 4.55)], color="accent", width=1.9, cap="round")
        b.spline([(t + 0.24, 3.6), (t + 0.31, 4.0), (t + 0.42, 4.3)], color="accent", width=1.9, cap="round")
    blocks = [(0.05, 0.9, 16, 7.2, 4.6), (0.98, 1.75, 18, 6.2, 3.8), (1.83, 2.7, 16, 7.6, 5.0), (2.78, 3.5, 18, 5.8, 3.6), (3.6, 4.05, 26, 5.7, 5.0), (4.15, 4.98, 20, 6.8, 4.4)]
    for t0, t1, rate, hi, lo in blocks:
        n = int(round((t1 - t0) * rate))
        for t in np.linspace(t0, t1, n):
            c.segment((t, hi), (t + 0.022, lo), color="accent", width=0.6)
    for p, t in zip((a, b, c), ("spotted dove", "great tit", "wren")):
        p.caption = t
