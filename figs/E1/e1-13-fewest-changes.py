"""E1, Chapter 13, fig:e1-13-fewest-changes (04-the-fewest-changes.md). The seven traits of the table on two trees. A full mark is a
trait that appears, an open mark a trait that is lost."""

from _e1_13 import animal, say, w
from bhb.figlib import figure

W, H = w(1), 3.6
PW = 2.50
SIZES = {"trout": 0.36, "frog": 0.27, "mouse": 0.30, "lizard": 0.36, "crocodile": 0.42, "hen": 0.27}
TOP = 2.72


def mark(c, x, y, number, gain=True):
    c.circle((x, y), 0.083, fill="accent" if gain else "white", color="accent", width=1.2)
    c.text((x, y), str(number), color="white" if gain else "accent")


def upright(c, x, y0, y1, marks):
    """An upright line from y0 to y1 that stops at the edge of each mark (y, number, gain), and the marks."""
    at = y0
    for y, n, gain in sorted(marks):
        c.segment((x, at), (x, y - 0.083), color="ink", width=1.4)
        mark(c, x, y, n, gain)
        at = y + 0.083
    c.segment((x, at), (x, y1), color="ink", width=1.4)


def panel(c, xs, names, heights, inner, tips):
    """A tree with square corners in which the tips leave one by one. `heights` are those of the nodes from the root up,
    `inner` the marks on the line below each node (none for the oldest), `tips` the marks on the line to each tip."""
    ends = {i: [(TOP - 0.16 - 0.21 * j, *m) for j, m in enumerate(tips.get(i, []))] for i in range(6)}
    right, over = xs[5], ends[5]
    for k in range(4, -1, -1):
        y, up = heights[k], TOP if k == 4 else heights[k + 1]
        c.segment((xs[k], y), (right, y), color="ink", width=1.4)
        upright(c, xs[k], y, TOP, ends[k])
        upright(c, right, y, up, over)
        right = (xs[k] + right) / 2
        if k:
            gap = (y - heights[k - 1]) / len(inner[k])
            over = [(heights[k - 1] + gap * (j + 0.5), *m) for j, m in enumerate(inner[k])]
    c.segment((right, heights[0]), (right, heights[0] - 0.12), color="ink", width=1.4)
    for x, n in zip(xs, names, strict=True):
        animal(c, n, x, TOP + 0.29, SIZES[n])
        say(c, x, TOP + 0.13, n)


@figure("e1-13-fewest-changes", size=(W, H), aspect="equal",
        alt="Two trees of the same six animals with numbered marks for the changes. In tree a the lizard joins the pair "
            "crocodile and hen, and the mouse joins these three. Marks 1, 2, 3 and 5 stand once each. Mark 4 stands once "
            "full and once open, on the line to crocodile and hen. Marks 6 and 7 stand twice, on two separate lines. In "
            "all there are ten changes. In tree b the hen joins the mouse, then the crocodile and then the lizard. Marks "
            "1, 2, 6 and 7 stand once. Marks 3 and 5 stand once full and once open on the line of the mouse. Mark 4 "
            "stands once full and twice open, on the crocodile and on the hen. In all there are eleven changes.")
def fewest_changes(c):
    c.view(0, W, 0, H)
    up, lost = True, False
    x1 = W - PW
    panel(c, [0.19, 0.53, 0.88, 1.32, 1.78, 2.21], ("trout", "frog", "mouse", "lizard", "crocodile", "hen"), [0.50, 1.00, 1.28, 1.56, 2.24],
          {1: [(1, up), (4, up)], 2: [(2, up)], 3: [(3, up)], 4: [(4, lost), (5, up), (6, up)]},
          {2: [(7, up), (6, up)], 5: [(7, up)]})
    panel(c, [x1 + x for x in (0.19, 0.55, 0.93, 1.40, 1.88, 2.25)], ("trout", "frog", "lizard", "crocodile", "mouse", "hen"), [0.50, 1.00, 1.48, 1.93, 2.19],
          {1: [(1, up), (4, up)], 2: [(2, up), (3, up)], 3: [(5, up), (6, up)], 4: [(7, up)]},
          {3: [(4, lost)], 4: [(3, lost), (5, lost)], 5: [(4, lost)]})
    say(c, 0.02, H - 0.10, "(a)", pos="right")
    say(c, x1 + 0.02, H - 0.10, "(b)", pos="right")
    say(c, PW / 2, 0.15, "10 changes")
    say(c, x1 + PW / 2, 0.15, "11 changes")
