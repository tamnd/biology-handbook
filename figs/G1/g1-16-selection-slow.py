"""G1, Chapter 16, fig:selection-slow. How slowly selection against a recessive lowers its frequency, in the best
case where every affected person is prevented from having children. A worked illustration of the Volume E2 result.
"""

from _g1_16 import CODE, w  # noqa: F401
from bhb.figlib import figure


def fall(q0, t):
    """The recessive allele frequency after t generations of the strongest selection, from 1/q_t = 1/q_0 + t."""
    return 1.0 / (1.0 / q0 + t)


@figure("g1-16-selection-slow", size=(w(0.95), 3.0), aspect="auto",
        alt="A plot with generations from 0 to 100 on the horizontal axis and the recessive allele frequency from 0"
            " to 0.1 on the vertical axis. Two curves fall from left to right, both gently. The upper curve starts at"
            " 0.1 and falls to about 0.009 by generation 100, steep at first then flattening. The lower curve starts"
            " at 0.01 and falls almost as a straight gentle slope, reaching only about 0.005, half its start, by"
            " generation 100. A label on the lower curve reads starts at 1 in 100, halved only after 100 generations."
            " A note reads best case: every affected person prevented from having children.")
def selection_slow(c):
    # one unit is ten generations across and 0.02 of allele frequency up
    c.axes(0, 10, 0, 5, xlabel="", ylabel="", xticks=[0, 2, 4, 6, 8, 10], yticks=[0, 1, 2, 3, 4, 5],
           xticklabels=["0", "20", "40", "60", "80", "100"], yticklabels=["0", "0.02", "0.04", "0.06", "0.08", "0.1"])
    c.text((5, -0.55), "generations", pos="below", size="footnotesize", color="mutedtext")
    c.text((0.2, 5.4), "allele frequency", pos="right", size="footnotesize", color="mutedtext")
    gens = list(range(0, 101, 2))
    c.spline([(t / 10, 50 * fall(0.1, t)) for t in gens], color="ink", width=1.2)
    c.spline([(t / 10, 50 * fall(0.01, t)) for t in gens], color="accent", width=1.4)
    c.text((1.35, 2.6), "starts at 1 in 10", pos="right", size="footnotesize")
    c.text((4.5, 2.1), "starts at 1 in 100, halved", pos="right", size="footnotesize", color="accent")
    c.text((4.5, 1.7), "only after 100 generations", pos="right", size="footnotesize", color="accent")
    c.segment((6.2, 1.45), (6.2, 50 * fall(0.01, 62) + 0.05), color="accent", width=0.6)
    c.text((1.35, 4.4), "best case: every affected person prevented from having children", pos="right",
           size="footnotesize", color="mutedtext")
