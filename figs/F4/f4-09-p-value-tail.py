"""F4, Chapter 9, fig:p-value-tail. The p value read off the null distribution as the share of deals as wide as the
result. The left panel shades the one-sided tail, the right panel shades both tails.
"""

from _f4_09 import CODE, NULL, histogram, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two copies of the null distribution of the difference of means, each a symmetric mound of bars from minus"
       " nine to plus nine millimetres over twenty deals. In the left panel, headed one-sided, only the far right bar"
       " at plus nine is shaded; the note reads one deal in twenty, p equals 0.05. In the right panel, headed"
       " two-sided, both end bars, at minus nine and plus nine, are shaded; the note reads two deals in twenty, p"
       " equals 0.10. The same cut-off, nine millimetres, counts one tail or both.")

X0, DX, Y0, HBAR, HALF = 0.34, 0.52, 0.35, 1.0, 0.2


def _panel(c, shade, head, note):
    c.axes(0, 5.2, 0, 4.0, xlabel="", ylabel="", xticks=(), yticks=())
    histogram(c, NULL, X0, DX, Y0, HBAR, HALF, shade=shade)
    c.text((2.6, 3.7), head, pos="center", size="footnotesize", color="ink")
    c.text((2.6, 3.3), note, pos="center", size="scriptsize", color="accent")


@figure("f4-09-p-value-tail", size=(w(1.0), 2.7), panels=2, cols=2, aspect="auto", alt=ALT)
def p_value_tail(left, right):
    _panel(left, (9,), "one-sided", "1 deal in 20, p = 0.05")
    _panel(right, (-9, 9), "two-sided", "2 deals in 20, p = 0.10")
