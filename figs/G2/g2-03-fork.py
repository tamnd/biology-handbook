"""G2, Chapter 3, fig:g2-03-fork. The replication fork at two moments: one new strand grows after the fork, the other in
pieces away from it."""

from _g2_03 import CODE, NEW, OLD, OLD2, RNA, end, head, inch, lead, lines, pol, say, tipped  # noqa: F401
from bhb.figlib import BACK, figure

ARM, IN = 0.42, 0.29


def fork(c, y, xf, lag, joined):
    """The fork at xf. lag has the pieces as (start on the right, end on the left, polymerase at the end)."""
    for s, col in ((1, OLD), (-1, OLD2)):
        c.path([(0.18, y + s * ARM), (xf - 0.42, y + s * ARM), (xf, y + s * 0.065), (5.02, y + s * 0.065)], color=col, width=2.6)
    x = xf + 0.12
    while x < 5.0:
        c.segment((x, y - 0.065), (x, y + 0.065), color="muted", width=0.6, layer=BACK)
        x += 0.12
    # leading strand
    tip = xf - 0.42
    x = 0.3
    while x < tip:
        c.segment((x, y - ARM), (x, y - IN), color="muted", width=0.6, layer=BACK)
        x += 0.12
    pol(c, tip - 0.02, y - 0.355, 0.17, 0.15)
    tipped(c, [(0.18, y - IN), (tip + 0.04, y - IN)])
    # lagging strand
    c.path([(0.18, y + IN), (joined, y + IN)], color=NEW, width=2.6)
    x = 0.3
    while x < joined:
        c.segment((x, y + ARM), (x, y + IN), color="muted", width=0.6, layer=BACK)
        x += 0.12
    for a, b, busy in lag:
        x = a - 0.04
        while x > b:
            c.segment((x, y + ARM), (x, y + IN), color="muted", width=0.6, layer=BACK)
            x -= 0.12
        c.path([(a, y + IN), (a - 0.2, y + IN)], color=RNA, width=3.4)
        if busy:
            pol(c, b, y + 0.355, 0.17, 0.15)
        tipped(c, [(a - 0.2, y + IN), (b, y + IN)])
    end(c, (0.18, y + ARM), 5, pos="left")
    end(c, (0.18, y - ARM), 3, pos="left")
    end(c, (5.02, y + 0.065), 3, pos="above right")
    end(c, (5.02, y - 0.065), 5, pos="below right")


@figure(
    "g2-03-fork",
    size=(5.3, 3.3),
    alt=(
        "A replication fork at two moments. The fork opens the old double helix toward the right. On the lower arm one "
        "long new strand grows to the right, toward the fork. On the upper arm the new strand is made as pieces that grow "
        "to the left, away from the fork, each from a short piece of RNA. A moment later the fork is farther right, the "
        "lower strand is longer, one more piece has started near the fork, and the oldest pieces have been joined."
    ))
def fork_figure(c):
    inch(c)
    fork(c, 0, 2.85, [(2.38, 1.98, True), (1.53, 0.73, False)], 0.65)
    fork(c, -1.78, 3.7, [(3.23, 2.83, True)], 2.18)
    c.path([(2.38, -1.78 + IN), (2.18, -1.78 + IN)], color=RNA, width=3.4)
    head(c, 0.0, 0.92, "now", pos="right", gap=0)
    head(c, 0.0, -0.93, "a moment later", pos="right", gap=0)
    say(c, 1.5, 0.63, "lagging strand, in pieces")
    say(c, 1.5, -0.63, "leading strand, in one piece")
    c.arrow((3.0, 0.32), (3.75, 0.32), width=1.2)
    say(c, 3.82, 0.32, "the fork moves", pos="right", gap=0)
    say(c, 3.55, -1.12, "RNA primer", pos="right", gap=0, color=RNA)
    c.path([(3.5, -1.14), (3.2, -1.42)], color=RNA, width=0.7)
    say(c, 1.32, -1.75, "joined by ligase")
    c.arrow((1.32, -1.64), (1.53, -1.53), width=0.7)
