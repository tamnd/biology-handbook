"""M2, Chapter 3, fig:m2-03-summary. NAD, FAD and NADP side by side."""

from _m2_03 import blob, card, diamond, inch, lines, square
from bhb.figlib import figure


@figure("m2-03-summary", size=(5.29, 2.45),
        alt="Three columns. NAD, a square: takes a hydride from food, is mostly empty, goes from enzyme to enzyme. FAD, a"
            " diamond in an enzyme: takes two hydrogens and stays. NADP, a square with a cut corner: brings a hydride to"
            " where the cell builds, is mostly full.")
def draw(c):
    inch(c)
    w, gap = 1.66, 0.11
    for i, (name, full) in enumerate(((r"\mathrm{NAD^{+}}", r"\mathrm{NADH}"), (r"\mathrm{FAD}", r"\mathrm{FADH_2}"),
                                      (r"\mathrm{NADP^{+}}", r"\mathrm{NADPH}"))):
        x = i * (w + gap)
        m = x + w / 2
        card(c, x, 0.0, x + w, 2.3)
        c.label((m, 2.10), name + r"\;/\;" + full, pos="center")
        if i == 1:
            blob(c, m, 1.52, w=0.86, h=0.66)
            diamond(c, (m - 0.14, 1.50), full=False, r=0.09, word=None)
            diamond(c, (m + 0.14, 1.50), full=True, r=0.09, word=None)
        else:
            for k in range(10):
                p = (m + 0.22 * (k % 5 - 2), 1.72 - 0.22 * (k // 5))
                square(c, p, full=(k == 9) if i == 0 else (k != 0), cut=i == 2, word=None)
        first = ("takes a hydride|from food", "takes two hydrogens|from food", "takes a hydride|to where a cell builds")[i]
        lines(c, (m, 0.90), first)
        last = ("goes from enzyme|to enzyme", "stays in|its enzyme", "goes from enzyme|to enzyme")[i]
        lines(c, (m, 0.32), last)
        if i != 1:
            c.text((m, 1.24), "mostly empty" if i == 0 else "mostly full", pos="center", size="small")
