"""F3, Chapter 7, fig:formal-charge. Charge bookkeeping across one arrow in a proton transfer."""

from _f3_07 import CODE, lone_pair, proton, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A proton transfer drawn with charge bookkeeping. On the left, an amine nitrogen with a lone pair, neutral,"
       " sits beside a proton written H plus. A curved arrow runs from the lone pair to the proton. Below the left"
       " side a sum reads total charge zero plus one equals plus one. On the right, after the arrow, the nitrogen now"
       " carries the new hydrogen and a plus charge, written N H plus, and there is no separate proton. Below the"
       " right side a sum reads total charge plus one. A note reads the atom the pair leaves gains a plus; the atom"
       " it joins loses a plus. The total is the same on both sides.")


@figure("f3-07-formal-charge", size=(w(1), 2.8), aspect="auto", alt=ALT)
def formal_charge(c):
    y = 1.95
    # left: amine nitrogen with a lone pair, neutral, and a proton
    c.label((1.1, y), r"\mathrm{R_3N}", pos="right", size="small", color="ink")
    lone_pair(c, (1.45, y + 0.2), 90, dist=0.14, color="ink")
    c.text((1.3, y - 0.42), "neutral", pos="center", size="footnotesize", color="mutedtext")
    proton(c, 2.9, y + 0.5)
    push(c, (1.55, y + 0.3), (2.2, y + 0.6), (2.74, y + 0.5))
    c.label((1.9, 0.95), r"0 + 1 = +1", pos="center", size="footnotesize", color="accent")
    # reaction arrow
    c.arrow((3.5, y), (4.45, y), color="ink", width=1.0)
    # right: ammonium
    c.label((4.8, y), r"\mathrm{R_3N\!-\!H^+}", pos="right", size="small", color="accent")
    c.text((5.4, y - 0.42), "nitrogen now plus", pos="center", size="footnotesize", color="mutedtext")
    c.label((5.4, 0.95), r"+1", pos="center", size="footnotesize", color="accent")
    # note
    c.text((3.6, 0.5), "the pair leaves the nitrogen, so it gains a plus; the total is the same",
           pos="center", size="footnotesize", color="mutedtext")
