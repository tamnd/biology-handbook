"""F11, Chapter 7, fig:who-decides. Where opt in and opt out part, in simple form."""

from _f11_07 import CODE, card, go, mid, tint, w, words  # noqa: F401
from bhb.figlib import figure

FULL, OPEN = tint("series1", 0.45), "white"


@figure("f11-07-who-decides", size=(w(1), 3.5), aspect="equal",
        alt="A path of decision from top to bottom. What did the person say in life? Said no: no donation. Said yes: "
            "donation is possible. Said nothing: the family is asked, and its answer counts. So far both laws agree. If "
            "nobody can be asked, the two laws part. Opt in: no donation. Opt out: donation is possible.")
def who_decides(c):
    m = 2.65
    card(c, m, 3.25, "What did the person say in life?", 2.5, 0.34)
    c.segment((0.75, 2.92), (4.55, 2.92), color="ink", width=1.4)
    c.segment((m, 3.08), (m, 2.92), color="ink", width=1.4)
    for x, said in ((0.75, "no"), (m, "nothing"), (4.55, "yes")):
        c.segment((x, 2.92), (x, 2.83), color="ink", width=1.4)
        mid(c, x, 2.72, said)
        go(c, (x, 2.61), (x, 2.4))
    card(c, 0.75, 2.18, "no donation", 1.2, 0.42, fill=tint("muted", 0.8))
    card(c, 4.55, 2.18, ("donation", "is possible"), 1.2, 0.42, fill=tint("muted", 0.8))
    card(c, m, 2.18, ("the family is asked,", "and its answer counts"), 1.75, 0.42, fill=tint("muted", 0.8))
    c.segment((0.05, 1.78), (1.6, 1.78), color="muted", width=1.2, dash="dashed")
    c.segment((3.7, 1.78), (5.24, 1.78), color="muted", width=1.2, dash="dashed")
    words(c, 0.05, 1.63, "above: both laws agree")
    words(c, 5.24, 1.63, "below: they part", pos="left")
    c.segment((m, 1.96), (m, 1.58), color="ink", width=1.4)
    mid(c, m, 1.38, ("nobody", "can be asked"))
    c.segment((m, 1.2), (m, 1.08), color="ink", width=1.4)
    c.segment((1.4, 1.08), (3.9, 1.08), color="ink", width=1.4)
    for x in (1.4, 3.9):
        go(c, (x, 1.08), (x, 0.86))
    card(c, 1.4, 0.5, ("opt in:", "no donation"), 1.7, 0.7, fill=OPEN)
    card(c, 3.9, 0.5, ("opt out:", "donation is possible"), 1.7, 0.7, fill=FULL)
