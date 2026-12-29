"""F9, Chapter 1, fig:f9-01-chance-to-see. The chance to meet at least one case of harm: 1 - (1 - p)^n."""

import math

from _f9_01 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

CASES = [(10, 29, "1 in 10", "solid"), (100, 299, "1 in 100", "dashed"), (1000, 2995, "1 in 1,000", "solid")]
for m, n, _, _ in CASES:
    assert math.ceil(math.log(0.05) / math.log(1 - 1 / m)) == n


@figure("f9-01-chance-to-see", size=(w(1), 2.7), aspect="auto",
        alt="Three rising curves of the chance that at least one user is harmed, against the number of users from 1 to 10,000."
            " They reach 0.95 at 29 users for a harm in 1 of 10, at 299 for 1 of 100, and at 2,995 for 1 of 1,000.")
def chance(c):
    frame(c, 0, 4.12, 0, 1.08, x="number of users (each step is ten times more)", y="chance of at least one case",
          xticks=[0, 1, 2, 3, 4], xticklabels=["1", "10", "100", "$1{,}000$", "$10{,}000$"], yticks=[0, 0.5, 0.95],
          yticklabels=["0", "0.5", "0.95"], drop=0.23, lift=0.1)
    for (m, n, name, dash), (lx, ly), col in zip(CASES, ((0.9, 0.62), (1.88, 0.62), (2.86, 0.62)), ("muted", "ink", "accent")):
        c.path([(k / 60, 1 - (1 - 1 / m) ** (10 ** (k / 60))) for k in range(241)], color=col, width=1.5)
        c.point((math.log10(n), 0.95), color=col, r=2.6)
        c.text((lx - 0.03, ly), "\\strut " + name, pos="left", size="footnotesize", color="mutedtext" if col == "muted" else col)
        c.text((math.log10(n) + 0.05, 0.86), "\\strut " + f"{n:,}", pos="right", size="footnotesize",
               color="mutedtext" if col == "muted" else col)
