"""F3, Chapter 14, fig:oxidation-level. The counting rule and the one-carbon ladder from methane to carbon dioxide."""

from _f3_14 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two parts. On the left, the counting rule: a central carbon with four bonds drawn out, one to O marked plus"
       " one, one to H marked minus one, one to another C marked zero, and a note that a double bond to O counts plus"
       " two. On the right, a ladder of five one-carbon molecules drawn as rungs rising left to right, each with its"
       " oxidation level below it: methane at minus four, methanol at minus two, methanal at zero, formic acid at"
       " plus two, and carbon dioxide at plus four. An upward arrow along the ladder is labelled more oxidised, a"
       " downward arrow more reduced.")


@figure("f3-14-oxidation-level", size=(w(1), 3.0), aspect="auto", alt=ALT)
def oxidation_level(c):
    # left: the counting rule
    cx, cy = 1.1, 2.0
    c.label((cx, cy), r"\mathrm{C}", pos="center", size="small", color="ink")
    arms = [(45, r"\mathrm{O}", "+1", "ink"), (135, r"\mathrm{H}", "-1", "accent"),
            (225, r"\mathrm{C}", "0", "mutedtext"), (315, r"\mathrm{O}", "+2", "ink")]
    import math
    for ang, atom, cnt, col in arms:
        a = math.radians(ang)
        p0 = (cx + 0.16 * math.cos(a), cy + 0.16 * math.sin(a))
        p1 = (cx + 0.55 * math.cos(a), cy + 0.55 * math.sin(a))
        if cnt == "+2":
            double_bond(c, p0, p1, offset=0.04, color=col, width=0.8)
        else:
            c.segment(p0, p1, color=col, width=0.8)
        c.label((cx + 0.78 * math.cos(a), cy + 0.78 * math.sin(a)), atom, pos="center", size="scriptsize", color=col)
        c.text((cx + 1.08 * math.cos(a), cy + 0.78 * math.sin(a)), cnt, pos="center", size="scriptsize", color=col)
    c.text((cx, 0.65), "count up to O or N,", pos="center", size="scriptsize", color="ink")
    c.text((cx, 0.4), "down to H, zero to C", pos="center", size="scriptsize", color="ink")

    # right: the ladder
    mols = [(r"\mathrm{CH_4}", "-4"), (r"\mathrm{CH_3OH}", "-2"), (r"\mathrm{CH_2O}", "0"),
            (r"\mathrm{HCOOH}", "+2"), (r"\mathrm{CO_2}", "+4")]
    x0, dx = 3.3, 0.78
    for i, (lab, lvl) in enumerate(mols):
        x = x0 + i * dx
        y = 1.0 + i * 0.4
        c.segment((x - 0.28, y - 0.22), (x + 0.28, y - 0.22), color="muted", width=0.8)
        c.label((x, y), lab, pos="center", size="scriptsize", color="ink")
        c.text((x, y - 0.42), lvl, pos="center", size="scriptsize", color="accent")
    c.arrow((3.0, 0.8), (3.0, 2.9), color="ink", width=0.8)
    c.text((2.78, 2.6), "more", pos="center", size="scriptsize", color="ink")
    c.text((2.78, 2.4), "oxidised", pos="center", size="scriptsize", color="ink")
