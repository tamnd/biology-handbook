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
    c.axes(0, 100, 0, 0.1, xlabel="generations", ylabel="allele frequency q",
           xticks=[0, 20, 40, 60, 80, 100], yticks=[0, 0.02, 0.04, 0.06, 0.08, 0.1])
    gens = list(range(0, 101, 2))
    upper = [(t, fall(0.1, t)) for t in gens]
    lower = [(t, fall(0.01, t)) for t in gens]
    c.spline(upper, color="ink", width=1.2)
    c.spline(lower, color="accent", width=1.4)
    c.text((46, 0.03), "starts at 1 in 10", pos="above", size="footnotesize", color="mutedtext")
    c.text((60, 0.014), "starts at 1 in 100, halved only after 100 generations", pos="above",
           size="footnotesize", color="accent")
    c.text((50, 0.093), "best case: every affected person prevented from having children", pos="center",
           size="footnotesize")
