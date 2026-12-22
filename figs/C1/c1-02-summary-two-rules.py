"""C1, Chapter 2, fig:summary-two-rules. Where diffusion is enough, and the five ways a larger cell gets out."""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib import physics as ph

from _c1_02 import CODE, KEY, LIVING, ICONS, D_PROTEIN, YEAR, lg, time_dir  # noqa: F401

XEXP = [0, 1, 2, 3, 4, 5, 6]
XLAB = [r"1\,\mu\mathrm{m}", r"10\,\mu\mathrm{m}", r"100\,\mu\mathrm{m}", r"1\,\mathrm{mm}", r"1\,\mathrm{cm}",
        r"10\,\mathrm{cm}", r"1\,\mathrm{m}"]
# (exponent of length in micrometres, printed time for a protein)
TIMES = [(0, "0.05 s"), (1, "5 s"), (2, "8 min"), (3, "14 h"), (4, "58 days"), (6, "1,600 years")]
# where each escape icon sits (flat, long, stirred, folded, mostly empty), and whether it is a small cell
# drawn at the band edge with an arrow back to the band
PLACES = [(2.5, True), (6.0, False), (4.2, False), (3.3, True), (5.1, False)]


@figure("c1-02-summary-two-rules", size=(5.0, 3.0), aspect="auto",
        alt="A line of lengths from 1 micrometre to 1 metre. A shaded band from 1 to 100 micrometres holds "
            "round cells and is marked: diffusion is enough. Beyond it stand the five kinds of cells that "
            "escape, each with a small picture: flat, long, stirred, folded, mostly empty. Above the line, the "
            "time for a protein grows from a twentieth of a second to 14 hours and to 1,600 years.")
def summary_two_rules(c):
    assert abs(time_dir(100, D_PROTEIN) / 60 - 8.33) < 0.1          # 8 minutes at 100 micrometres
    assert abs(time_dir(1000, D_PROTEIN) / 3600 - 13.9) < 0.1       # 14 hours at 1 mm
    assert round(time_dir(1e6, D_PROTEIN) / YEAR) == 1584           # about 1,600 years at 1 m
    f = ph.Frame(c, (0, 6), (0, 5))
    # the band where diffusion is enough
    c.path([f(0, 0.6), f(2, 0.6), f(2, 3.3), f(0, 3.3)], color=None, fill=tint(LIVING, 0.82), width=0, layer=0)
    c.text(f(1.0, 2.9), "round cells:", pos="center", color=LIVING, size="footnotesize")
    c.text(f(1.0, 2.4), "diffusion is enough", pos="center", color=LIVING, size="footnotesize")
    # the length line with its distance marks
    c.path([f(0, 0.6), f(6.3, 0.6)], color="ink", width=0.9, arrow="->")
    for e, lab in zip(XEXP, XLAB):
        c.tick(f(e, 0.6), (0, 1))
        c.label(f(e, 0.6), lab, pos="below", size="footnotesize", gap=2.6, tick=True)
    # the time for a protein above each mark
    for e, txt in TIMES:
        c.label(f(e, 0.6), txt, pos="above", color=KEY, size="footnotesize", gap=3, math=False)
    # the five ways out
    for (name, draw), (ex, small) in zip(ICONS, PLACES):
        draw(c, f(ex, 4.1), 0.33)
        if " " in name:
            w1, w2 = name.split(" ", 1)
            c.text(f(ex, 3.45), w1, pos="center", size="footnotesize")
            c.text(f(ex, 3.0), w2, pos="center", size="footnotesize")
        else:
            c.text(f(ex, 3.3), name, pos="center", size="footnotesize")
        if small:
            c.path([f(ex, 3.5), f(2.0, 3.1)], color="muted", width=0.5, arrow="->")
