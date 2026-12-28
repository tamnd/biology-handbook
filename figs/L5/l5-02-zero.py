"""L5, Chapter 2, fig:l5-02-zero (04-the-count-and-the-zero.md). Ten mornings in two notebooks, one with zeros and one
without. The numbers are made up."""

from _l5_02 import CODE, PAPER, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.55
DAYS = ["2", "0", "1", "/", "0", "3", "0", "1", "/", "1"]
X, D = 1.12, 0.3


@figure("l5-02-zero", size=(W, H), aspect="equal",
        alt="Two rows of ten boxes, one box for each morning from 1 to 10. Row An, with zeros: 2, 0, 1, slash, 0, 3, 0, 1, slash,"
            " 1. Beside it: 8 cats in 8 looks, 1.0 for each look. Row Bo, only finds: 2, empty, 1, empty, empty, 3, empty, 1,"
            " empty, 1. Beside it: 8 cats in how many looks, a question mark. Below: 0 means looked, found none; a slash means did not look.")
def zero(c):
    c.view(0, W, 0, H)
    c.text((0.05, 2.36), "\\strut morning", pos="right", color="mutedtext")
    for k in range(10):
        c.text((X + D * (k + 0.5), 2.36), f"{k + 1}", color="mutedtext")
    for y, who, how, zeros in ((1.82, "An", "with zeros", True), (0.98, "Bo", "only finds", False)):
        lines(c, 0.05, y + 0.08, [who, how], pos="right")
        for k, n in enumerate(DAYS):
            empty = not zeros and n in "0/"
            fill = "white" if empty else (tint("accent", 0.8) if n == "0" else tint("ink", 0.8) if n == "/" else PAPER)
            c.polygon([(X + D * k, y - 0.17), (X + D * (k + 1), y - 0.17), (X + D * (k + 1), y + 0.17), (X + D * k, y + 0.17)],
                      fill=fill, color="ink", width=0.8)
            if not empty:
                c.text((X + D * (k + 0.5), y), "\\textbf{0}" if n == "0" else n)
    x = X + 10 * D + 0.1
    lines(c, x, 1.99, ["8 cats", "in 8 looks:", "1.0 each"], pos="right")
    lines(c, x, 1.15, ["8 cats", "in ? looks"], pos="right")
    c.polygon([(X, 0.27), (X + D, 0.27), (X + D, 0.53), (X, 0.53)], fill=tint("accent", 0.8), color="ink", width=0.8)
    c.text((X + D / 2, 0.4), "\\textbf{0}")
    c.text((X + D + 0.07, 0.4), "\\strut looked, found none", pos="right")
    c.polygon([(X + 2.0, 0.27), (X + D + 2.0, 0.27), (X + D + 2.0, 0.53), (X + 2.0, 0.53)], fill=tint("ink", 0.8), color="ink", width=0.8)
    c.text((X + 2.0 + D / 2, 0.4), "/")
    c.text((X + D + 2.07, 0.4), "\\strut did not look", pos="right")
