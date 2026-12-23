"""F1, Chapter 4, fig:condition. Two benchmarks of E. coli that move with growth rate. The length rises from about
one to about four micrometres, and the ribosome count from about ten thousand to about seventy thousand, from slow
growth on the left to fast growth on the right. A benchmark moves with its condition [schaechter1958, milo2015].
"""

from _f1_04 import CODE, w  # noqa: F401
from bhb.figlib import figure

BARS = [
    (3.5, "E. coli length", r"1\ \mu\mathrm{m}", r"4\ \mu\mathrm{m}"),
    (1.7, "number of ribosomes", r"10^{4}", r"7\times10^{4}"),
]


@figure("f1-04-condition", size=(w(0.85), 2.9), aspect="auto",
        alt="Two horizontal bars, one above the other, each showing a benchmark that moves with growth rate. The top"
            " bar is the length of Escherichia coli: about one micrometre at the slow-growth end on the left, rising"
            " to about four micrometres at the fast-growth end on the right. The bottom bar is the number of ribosomes"
            " in the cell: about ten thousand at the slow end, rising to about seventy thousand at the fast end. Both"
            " bars widen from left to right, which shows that the same cell is larger and holds more ribosomes when it"
            " grows faster. The message is that a benchmark moves with its condition.")
def condition(c):
    for y, title, v_lo, v_hi in BARS:
        c.region([(1.6, y - 0.1), (8.4, y - 0.5), (8.4, y + 0.5), (1.6, y + 0.1)], color="accent")
        c.text((5.0, y + 0.95), title, pos="center", size="footnotesize")
        c.label((1.4, y), v_lo, pos="left", size="footnotesize", color="ink")
        c.label((8.6, y), v_hi, pos="right", size="footnotesize", color="ink")
    c.arrow((1.6, 0.6), (8.4, 0.6), color="muted", width=0.7)
    c.text((1.6, 0.2), "slow growth", pos="right", size="footnotesize", color="mutedtext")
    c.text((8.4, 0.2), "fast growth", pos="left", size="footnotesize", color="mutedtext")
