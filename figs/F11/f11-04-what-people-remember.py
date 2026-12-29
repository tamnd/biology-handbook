"""F11, Chapter 4, fig:what-people-remember. Shares of understanding in trials, pooled by Tam and co-workers (2015)."""

from _f11_04 import CODE, box, tint, w, words  # noqa: F401
from bhb.figlib import figure

BARS = [("you may stop at any time", 76), ("taking part is your choice", 75), ("what the benefits are", 74),
        ("what the study is for", 70), ("what the risks are", 67), ("who sees your data", 66),
        ("what a placebo is", 53), ("that a draw decides", 52)]


@figure("f11-04-what-people-remember", size=(w(0.98), 3.0), aspect="equal",
        alt="Eight horizontal bars, each for one thing that people in trials should know, and the share in "
            "percent who understood it. You may stop at any time: 76. Taking part is your choice: 75. What the "
            "benefits are: 74. What the study is for: 70. What the risks are: 67. Who sees your data: 66. What a "
            "placebo is: 53. That a draw decides: 52. A dashed line marks 100 percent, with the words: all of "
            "them.")
def remember(c):
    x0, full, step = 2.0, 2.85, 0.32
    top = 8 * step
    for k, (name, share) in enumerate(BARS):
        y = top - (k + 1) * step + 0.05
        box(c, x0, y, x0 + full, y + 0.22, fill="white", width=0.6, color="muted")
        box(c, x0, y, x0 + full * share / 100, y + 0.22, fill=tint("series1", 0.45), width=0.9)
        words(c, x0 - 0.04, y + 0.11, name, pos="left")
        words(c, x0 + full * share / 100 + 0.04, y + 0.11, str(share), pos="right")
    c.segment((x0, 0), (x0, top + 0.02), color="ink", width=1.0)
    c.segment((x0 + full, 0), (x0 + full, top + 0.06), color="ink", width=1.2, dash="dashed")
    words(c, x0 + full + 0.06, top + 0.17, "100: all of them", pos="left")
