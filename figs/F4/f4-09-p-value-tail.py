"""F4, Chapter 9, fig:p-value-tail. The p value read off the null distribution as the share of deals as wide as the
result. The left panel shades the one-sided tail, the right panel shades both tails.
"""

from _f4_09 import CODE, NULL, frame, histogram, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two copies of the null distribution of the difference of means, each a symmetric mound of bars from minus"
       " nine to plus nine millimetres over twenty deals. In the left panel, headed one-sided, only the far right bar"
       " at plus nine is shaded, and the note reads one deal in twenty, p equals 0.05. In the right panel, headed"
       " two-sided, both end bars, at minus nine and plus nine, are shaded, and the note reads two deals in twenty, p"
       " equals 0.10. In both panels an arrow marked observed points to the plus nine bar.")

def panel(c, shade, note):
    n = sum(cnt for val, cnt in NULL if val in shade)
    assert note.startswith(f"{n} deal") and note.endswith(f"in 20, p = {n / 20:.2f}")
    frame(c, (-10.4, 10.4), (0, 4.4), xname=r"\text{difference of means (mm)}", yname=r"\text{number of deals}",
          xticks=(-9, -5, -1, 1, 5, 9), xticklabels=("-9", "-5", "-1", "+1", "+5", "+9"), yticks=(0, 1, 2, 3))
    histogram(c, NULL, shade=shade)
    c.text((0, 4.2), note, pos="center", color="accent")
    c.path([(9, 3.1), (9, 1.1)], color="accent", width=1.0, arrow="->")
    c.text((11.2, 3.05), "observed", pos="above left", color="accent")


@figure("f4-09-p-value-tail", size=(w(1.0), 2.9), panels=2, cols=2, aspect="auto", alt=ALT)
def p_value_tail(left, right):
    panel(left, (9,), "1 deal in 20, p = 0.05")
    left.caption = "one-sided"
    panel(right, (-9, 9), "2 deals in 20, p = 0.10")
    right.caption = "two-sided"
