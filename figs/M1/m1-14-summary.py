"""M1, Chapter 14, fig:m1-14-summary. The four ways of the chapter to block an enzyme, and two tests that tell them apart."""

from _m1_14 import INH, body, card, inch, lines, plug, wedge
from bhb.figlib import figure

WIDE = 1.10
ROWS = (("more|substrate", 1.02), ("after|dilution", 0.54), ("in this|chapter", 0.0))


@figure("m1-14-summary", size=(5.29, 2.85),
        alt="Four columns with a sketch of an enzyme on top. Competitive: the blocker fills the active site; more substrate"
            " brings the rate back; after dilution the enzyme works again; malonate, statins, indinavir. Uncompetitive: the"
            " blocker sits beside a bound substrate; more substrate makes the block stronger; works again; lithium."
            " Non-competitive: the blocker sits in a pocket of its own; more substrate changes nothing; works again;"
            " nevirapine. Irreversible: a part of the blocker is joined to the enzyme; more substrate does not undo it; the"
            " enzyme stays blocked; aspirin, penicillin.")
def draw(c):
    inch(c)
    for word, y in ROWS:
        lines(c, (0.36, y), word, pos="center", color="muted")
    cols = (("competitive", "undoes|the block", "works|again", "malonate|statins|indinavir"),
            ("un-|competitive", "makes it|stronger", "works|again", "lithium"),
            ("non-|competitive", "changes|nothing", "works|again", "nevirapine"),
            ("irreversible", "does not|undo it", "stays|blocked", "aspirin|penicillin"))
    for k, words in enumerate(cols):
        x = 0.80 + (WIDE + 0.05) * k + WIDE / 2
        card(c, x - WIDE / 2, -0.34, x + WIDE / 2, 2.40)
        lines(c, (x, 2.16), words[0], pos="center")
        body(c, x, 1.60, 0.72, extra=k in (1, 2))
        if k in (0, 3):
            plug(c, x, 1.60, 0.72, color=INH, k=0.45)
        if k in (1, 2):
            wedge(c, x, 1.60, 0.72)
        if k == 1:
            plug(c, x, 1.60, 0.72)
        if k == 3:
            c.path([(x, 1.62), (x, 1.47)], color="ink", width=2.4)
            c.point((x, 1.46), color="ink", r=2.0)
        for (_, y), w in zip(ROWS, words[1:], strict=True):
            lines(c, (x, y), w, pos="center")
    for y in (1.27, 0.78, 0.29):
        c.path([(0.02, y), (0.80 + 4 * WIDE + 0.15, y)], color="light", width=0.6)
