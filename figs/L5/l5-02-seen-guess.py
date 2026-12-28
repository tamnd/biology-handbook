"""L5, Chapter 2, fig:l5-02-seen-guess (03-seen-and-guessed.md). The four steps of mech:l5-02-seen-then-guess. Our own
drawing."""

from _l5_02 import BLUE, CODE, PAPER, RED, sparrow, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:l5-02-seen-then-guess
X1, SPLIT, TOP = 2.45, 1.14, 1.3


def page(p):
    p.polygon([(0.03, 0.03), (X1, 0.03), (X1, TOP), (0.03, TOP)], fill=PAPER, color="ink", width=0.8)
    p.segment((SPLIT, 0.03), (SPLIT, TOP), color=RED, width=1.1)
    p.text((0.12, 1.15), "\\strut SEEN", pos="right", color="mutedtext")
    p.text((SPLIT + 0.08, 1.15), "\\strut GUESS", pos="right", color="mutedtext")
    for k, one in enumerate(("1 small bird,", "brown cap,", "black spot", "on the cheek")):
        p.text((0.12, 0.9 - 0.19 * k), "\\strut " + one, pos="right")


@figure("l5-02-seen-guess", size=(w(1), 3.5), panels=4, cols=2,
        alt="Four panels. Panel a, look: a small brown bird on a wire, with the words 3 seconds. Panel b, write what you saw: a"
            " page with two columns; the left one, SEEN, holds the words 1 small bird, brown cap, black spot on the cheek; the"
            " right one, GUESS, is empty. Panel c, then a name: the right column now says lark, likely. Panel d, change"
            " the guess: the words lark, likely have a line through them, and below them stands 3 March, tree sparrow, sure. The left"
            " column is the same in panels b, c and d.")
def seen_guess(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        p.view(0, 2.48, 0, 1.33)
    p1.polygon([(0.03, 0.03), (X1, 0.03), (X1, TOP), (0.03, TOP)], fill=tint(BLUE, 0.88), color="ink", width=0.8)
    p1.segment((0.03, 0.34), (X1, 0.28), color="ink", width=1.0)
    sparrow(p1, 0.8, 0.32, 0.95)
    p1.text((1.8, 0.8), "\\strut 3 seconds")
    p1.caption = "look"
    for p in (p2, p3, p4):
        page(p)
    p2.caption = "write what you saw"
    x = SPLIT + 0.08
    for p in (p3, p4):
        p.text((x, 0.9), "\\strut lark, likely", pos="right")
    p3.caption = "then a name"
    p4.segment((x + 0.03, 0.9), (x + 0.76, 0.9), color="accent", width=0.8)
    for k, one in enumerate(("3 March:", "tree sparrow, sure")):
        p4.text((x, 0.62 - 0.19 * k), "\\strut " + one, pos="right", color="accent")
    p4.caption = "change the guess"
