"""F3, Chapter 7, fig:right-and-wrong. A right arrow beside a wrong one for each of the four rules."""

from _f3_07 import CODE, cross_mark, lone_pair, push, tick_mark, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Four rows, each a pair of drawings, a right arrow with a tick on the left and a wrong arrow with a cross on"
       " the right, with the reason between them. Row one, the tail: right, an arrow starts on a lone pair; wrong, an"
       " arrow starts on a positive carbon with no pair, reason a plus charge has no electrons to give. Row two, the"
       " head: right, a head lands in the gap to make a bond; wrong, a head points into empty space, reason the pair"
       " has no home. Row three, the count: right, a bond made to carbon is matched by a bond broken; wrong, a fifth"
       " bond is drawn to a carbon that keeps all four, reason carbon holds only four bonds. Row four, the charge:"
       " right, the total charge is minus one on both sides; wrong, the total is minus one on the left and minus two"
       " on the right, reason charge must balance.")

ROWS = [
    ("the tail", "a plus charge has no electrons to give"),
    ("the head", "the pair has no home"),
    ("the count", "carbon holds only four bonds"),
    ("the charge", "charge must balance"),
]


@figure("f3-07-right-and-wrong", size=(w(1), 3.5), aspect="auto", alt=ALT)
def right_and_wrong(c):
    ys = [3.1, 2.4, 1.7, 1.0]
    c.text((1.95, 3.6), "right", pos="center", size="footnotesize", color="ink")
    c.text((4.75, 3.6), "wrong", pos="center", size="footnotesize", color="mutedtext")
    c.path([(3.35, 0.5), (3.35, 3.45)], color="light", width=0.8)
    for y, (name, reason) in zip(ys, ROWS):
        c.text((0.55, y), name, pos="center", size="footnotesize", color="ink")
        tick_mark(c, 1.15, y, s=0.12)
        cross_mark(c, 3.95, y, s=0.11)
        c.text((7.4, y), reason, pos="center", size="footnotesize", color="mutedtext")

    # row 1 tail: right starts on a lone pair; wrong starts on a positive carbon
    y = ys[0]
    c.label((1.7, y), r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    lone_pair(c, (1.7, y + 0.2), 90, dist=0.12, color="ink")
    push(c, (1.7, y + 0.3), (2.1, y + 0.5), (2.5, y + 0.2))
    c.label((4.5, y), r"\mathrm{C^+}", pos="center", size="footnotesize", color="accent")
    push(c, (4.5, y + 0.1), (4.9, y + 0.4), (5.3, y + 0.1))

    # row 2 head: right lands in a gap; wrong points into empty space
    y = ys[1]
    c.label((1.7, y), r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    lone_pair(c, (1.7, y + 0.2), 90, dist=0.12, color="ink")
    c.label((2.65, y), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    push(c, (1.7, y + 0.3), (2.2, y + 0.5), (2.5, y + 0.12))
    c.label((4.5, y), r"\mathrm{O}", pos="center", size="footnotesize", color="ink")
    lone_pair(c, (4.5, y + 0.2), 90, dist=0.12, color="ink")
    push(c, (4.5, y + 0.3), (4.95, y + 0.5), (5.4, y + 0.45))

    # row 3 count: right, bond made matched by bond broken; wrong, a fifth bond
    y = ys[2]
    c.label((1.75, y), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    push(c, (1.3, y + 0.05), (1.55, y + 0.4), (1.78, y + 0.14))
    push(c, (1.9, y + 0.14), (2.2, y + 0.4), (2.45, y + 0.05))
    c.label((4.55, y), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    push(c, (4.1, y + 0.05), (4.35, y + 0.4), (4.57, y + 0.14))

    # row 4 charge: right, -1 both sides; wrong, -1 then -2
    y = ys[3]
    c.label((1.95, y), r"-1 \;\to\; -1", pos="center", size="footnotesize", color="ink")
    c.label((4.75, y), r"-1 \;\to\; -2", pos="center", size="footnotesize", color="accent")
