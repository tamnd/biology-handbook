"""F4, Chapter 15, fig:opening-plate. Two studies of the same true effect, a small one and a large one, each shown
as two group means with bars of one standard error, for a standard deviation of 4 g. The small study's bars
overlap and it misses the effect; the large study's bars clear apart and it catches it. Same truth, two sizes.
"""

import math

from _f4_15 import CODE, errbar, w  # noqa: F401
from _f4_page import page, plot
from bhb.figlib import figure

ALT = ("Two panels on one scale of mass in grams. Each shows the mean of a control group at 40 grams and the mean of a"
       " treated group at 42 grams, with a bar of one standard error on each side of the mean. Two dotted lines run"
       " across both panels at the two means. In the left panel, a small study with five in each group, the two bars"
       " are long and overlap, and a note reads bars overlap, effect missed. In the right panel, a large study with"
       " sixty in each group, the two bars are short and stand clear of each other, and a note reads bars clear,"
       " effect caught. The heading reads the same true effect, two sizes.")

SIZE = (w(0.96), 3.0)
CTRL, TREAT, SD = 40.0, 42.0, 4.0


@figure("f4-15-opening-plate", size=SIZE, alt=ALT)
def opening_plate(c):
    wid, hei = page(c, *SIZE)
    f = plot(c, (0, 8), (37, 45), (0.32, 0.45, wid - 0.02, 2.2), ylabel="mass / g", yticks=(38, 40, 42, 44))
    c.text((wid / 2 + 0.15, hei - 0.08), "the same true effect, two sizes")
    for v in (CTRL, TREAT):
        c.segment(f(0, v), f(8, v), color="muted", width=0.6, dash="dotted")
    for x, n, head, note in ((2, 5, "a small study (n = 5)", "bars overlap, effect missed"),
                             (6, 60, "a large study (n = 60)", "bars clear, effect caught")):
        se = SD / math.sqrt(n)
        assert (CTRL + se > TREAT - se) == (n == 5)
        errbar(c, f, x - 0.9, CTRL, se)
        errbar(c, f, x + 0.9, TREAT, se, color="accent")
        c.text((f(x, 0)[0], 2.24), head)
        for dx, name in ((-0.9, "control"), (0.9, "treated")):
            c.text((f(x + dx, 0)[0], 0.32), name, color="muted")
        c.text((f(x, 0)[0], 0.08), note)
