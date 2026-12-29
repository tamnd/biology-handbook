"""F5, Chapter 8, fig:f5-08-kai-cycle (06-a-clock-in-a-tube.md). The four forms of KaiC in their order, with the push of
KaiA and the late brake through KaiB. A plan of the steps, not of the shapes."""

from _f5_08 import CODE, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 3.1)


def form(c, x, y, t, s):
    """One part of KaiC with its two places for phosphate, T above and S below."""
    c.rounded_rect(x - 0.36, y - 0.3, x + 0.36, y + 0.3, 0.08, color="ink", width=1.0, fill=tint("ink", 0.93))
    for dy, full, name in ((0.13, t, "T"), (-0.13, s, "S")):
        words(c, x - 0.14, y + dy, name)
        c.circle((x + 0.14, y + dy), 0.075, color="accent" if full else "muted", width=0.9,
                 fill="accent" if full else "white")


@figure("f5-08-kai-cycle", size=SIZE,
        alt="Four boxes in a ring joined by solid arrows. Each box has two places, T and S. In turn they carry no"
            " phosphate, one on T, one on both, and one on S. A box KaiA with a dashed arrow and a plus sign pushes the"
            " first two steps. A box KaiB beside the last form leads with a minus sign to KaiA.")
def kai(c):
    sheet(c, *SIZE)
    left, right, top, low = 1.15, 3.95, 2.38, 0.62
    form(c, left, low, False, False)
    form(c, left, top, True, False)
    form(c, right, top, True, True)
    form(c, right, low, False, True)
    for p, q in (((left, low + 0.34), (left, top - 0.34)), ((left + 0.4, top), (right - 0.4, top)),
                 ((right, top - 0.34), (right, low + 0.34)), ((right - 0.4, low), (left + 0.4, low))):
        c.segment(p, q, width=1.5, arrow="->")
    words(c, left - 0.42, low, "none", pos="left")
    words(c, left - 0.42, top, "on T", pos="left")
    words(c, right + 0.42, top, "on both", pos="right")
    words(c, right + 0.42, low, "on S", pos="right")
    # KaiA pushes, KaiB takes KaiA away
    c.rounded_rect(1.72, 1.42, 2.32, 1.74, 0.07, color="ink", width=1.0, fill="white")
    words(c, 2.02, 1.58, "KaiA")
    c.rounded_rect(2.72, 1.06, 3.32, 1.38, 0.07, color="ink", width=1.0, fill="white")
    words(c, 3.02, 1.22, "KaiB")
    c.segment((1.69, 1.58), (left + 0.08, 1.58), width=1.0, dash="dashed", arrow="->")
    words(c, 1.46, 1.71, "$+$")
    c.segment((2.02, 1.77), (2.02, top - 0.06), width=1.0, dash="dashed", arrow="->")
    words(c, 2.14, 2.05, "$+$")
    c.segment((2.69, 1.31), (2.36, 1.49), color="accent", width=1.2, dash="dashed", arrow="->")
    words(c, 2.6, 1.52, "$-$", color="accent")
    c.segment((right - 0.34, low + 0.33), (3.35, 1.13), color="accent", width=1.2, dash="dashed", arrow="->")
    words(c, 3.38, 0.93, "$+$", color="accent")
    words(c, (left + right) / 2, low - 0.2, "phosphate off")
    words(c, (left + right) / 2, top + 0.2, "phosphate on")
