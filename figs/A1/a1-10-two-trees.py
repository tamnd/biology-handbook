"""A1, Chapter 10, fig:a1-10-two-trees (section 6). The tree from body features and the tree from genes. The order inside the crustaceans follows Schwentner and others 2017, much shortened."""

from _a1_10 import say, w
from bhb.figlib import figure

PANELS = 2
W, H = w(1), 3.4
VH = 2.75


def tree(c, rows, joins, wide, tip):
    """rows: (name, kind) from top to bottom; joins: (x, [children]) with a child as a row number or the index of an earlier join as a string."""
    n = len(rows)
    ys = [VH - 0.22 - (VH - 0.62) * k / (n - 1) for k in range(n)]
    at = []
    for x, kids in joins:
        p = [(tip, ys[k]) if isinstance(k, int) else at[int(k)] for k in kids]
        v = [q[1] for q in p]
        c.segment((x, min(v)), (x, max(v)), color="ink", width=1.3)
        for q in p:
            c.segment((x, q[1]), q, color="ink", width=1.3)
        at.append((x, (min(v) + max(v)) / 2))
    c.segment((at[-1][0] - 0.14, at[-1][1]), at[-1], color="ink", width=1.3)
    for (name, kind), y in zip(rows, ys, strict=True):
        if kind:
            c.circle((tip + 0.09, y), 0.062, fill="accent" if kind == "insect" else "white", color="accent" if kind == "insect" else "ink", width=1.3)
        say(c, tip + 0.20, y, name, pos="right", gap=0)
    return at


@figure("a1-10-two-trees", size=(W, H), aspect="equal", panels=PANELS, cols=2, ratios=(2.35, 2.85),
        alt="Two trees on their sides. Panel a, from body features: spiders leave first, then crustaceans, and millipedes and insects are sisters. Panel b, from genes: spiders leave first, then millipedes, "
            "then seed shrimps, then crabs and woodlice, then water fleas, and the remipedes and the insects are sisters. Open dots mark the crustaceans and a filled dot the insects. In panel b the "
            "filled dot lies inside the branch of the open dots.")
def two(a, b):
    a.view(0, 2.35, 0, VH)
    b.view(0, 2.85, 0, VH)
    tree(a, [("spiders", ""), ("crustaceans", "crust"), ("millipedes", ""), ("insects", "insect")], [(0.88, [2, 3]), (0.55, [1, "0"]), (0.22, [0, "1"])], 2.35, 1.20)
    a.caption = "from body features"
    tree(b, [("spiders", ""), ("millipedes", ""), ("seed shrimps", "crust"), ("crabs, woodlice", "crust"), ("water fleas", "crust"), ("remipedes", "crust"), ("insects", "insect")],
         [(1.26, [5, 6]), (1.05, [4, "0"]), (0.84, [3, "1"]), (0.63, [2, "2"]), (0.42, [1, "3"]), (0.21, [0, "4"])], 2.85, 1.46)
    b.caption = "from genes"
    a.circle((0.30, 0.12), 0.062, fill="white", color="ink", width=1.3)
    say(a, 0.42, 0.12, "a crustacean", pos="right", gap=0)
    b.circle((0.30, 0.12), 0.062, fill="accent", color="accent", width=1.3)
    say(b, 0.42, 0.12, "the insects", pos="right", gap=0)
