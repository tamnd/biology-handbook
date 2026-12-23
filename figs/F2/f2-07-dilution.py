"""F2, Chapter 7, fig:dilution. Dilution keeps the particles and adds volume, so the concentration falls.

The same twelve particles sit first in a small volume and then in a larger one. The count does not change, so the
amount in moles does not change; only the volume grows. This is why the amount before equals the amount after, which
is the rule c1 V1 = c2 V2.
"""

import numpy as np

from _f2_07 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

N = 12                                   # the same number of particles before and after


def _dots(c, x0, y0, bw, bh, n, seed):
    rng = np.random.default_rng(seed)
    pts = []
    for _ in range(n):
        pts.append((x0 + 0.3 + rng.uniform() * (bw - 0.6), y0 + 0.3 + rng.uniform() * (bh - 0.6)))
    for p in pts:
        c.circle(p, 0.12, fill=tint("signal", 0.3), color="ink", width=0.6)


def _beaker(c, x0, bw, bh, label, n, seed):
    c.polygon([(x0, 0), (x0 + bw, 0), (x0 + bw, bh), (x0, bh)], fill=tint("water", 0.8), color="ink", width=1.0)
    _dots(c, x0, 0, bw, bh, n, seed)
    c.text((x0 + bw / 2, -0.4), label, pos="center", size="footnotesize")


@figure("f2-07-dilution", size=(w(0.95), 2.3),
        alt="On the left, a small beaker holds twelve particles close together, labelled high concentration in a"
            " small volume. A wide arrow points right, labelled add water. On the right, a larger beaker holds the"
            " same twelve particles spread out, labelled low concentration in a larger volume. The count of"
            " particles is the same in both; only the volume has grown, so the concentration has fallen.")
def dilution(c):
    _beaker(c, 0.0, 1.6, 2.2, "small volume", N, 1)
    c.text((0.8, 2.55), "high concentration", pos="center", size="footnotesize")

    c.arrow((2.0, 1.1), (3.4, 1.1), width=1.1)
    c.text((2.7, 1.5), "add water", pos="center", size="footnotesize")

    _beaker(c, 3.8, 3.4, 2.2, "larger volume", N, 1)
    c.text((5.5, 2.55), "low concentration", pos="center", size="footnotesize")

    c.text((3.9, -1.1), "same particles, more volume: $c_1 V_1 = c_2 V_2$", pos="center", size="footnotesize")
