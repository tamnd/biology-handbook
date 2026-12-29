"""M1, Chapter 16, fig:m1-16-globin-tree (section 4). The tree of seven human globins, drawn from data/M1/globins/extract/globin-tree.nwk."""

import re

from _m1_16 import GLOBINS, inch, say, w
from bhb.figlib import figure

W, H = w(1), 2.55
X0, S = 0.15, 4.30
NAMES = {"gamma-1": "gamma 1"}


def read(text):
    """A Newick tree as nested [children, name or support, length]."""
    tokens = iter(re.findall(r"[(),;]|[^(),;]+", text.strip()))
    stack, node = [], [[], "", 0.0]
    for t in tokens:
        if t == "(":
            stack.append(node)
            node = [[], "", 0.0]
        elif t in ",)":
            stack[-1][0].append(node)
            node = [[], "", 0.0] if t == "," else stack.pop()
        elif t != ";":
            node[1], _, length = t.partition(":")
            node[2] = float(length or 0)
    return node


@figure("m1-16-globin-tree", size=(W, H), aspect="equal",
        alt="A tree that lies on its side, with its root at the left and seven tips at the right. The first fork parts myoglobin from all others. The next fork parts alpha and "
            "zeta from the beta group. In the beta group one fork joins gamma 1 and epsilon, and another joins beta and delta. Numbers stand at the forks: 91 at alpha and zeta, "
            "100 at the beta group, 93 at gamma 1 and epsilon, 98 at beta and delta. A bar shows the length for 0.2 changes in each place.")
def tree(c):
    inch(c, W, H)
    left = [2.42]
    supports = []

    def draw(node, x):
        kids, name, length = node
        end = x + S * length
        if not kids:
            y = left[0]
            left[0] -= 0.33
            say(c, end + 0.03, y, NAMES.get(name, name), pos="right")
        else:
            ys = [draw(k, end) for k in kids]
            c.segment((end, min(ys)), (end, max(ys)), width=1.6)
            y = sum(ys) / len(ys)
            if name:
                supports.append(int(name))
                say(c, end - 0.03, y + 0.11, name, pos="left", color="accent", gap=0)
        c.segment((x, y), (end, y), width=1.6)
        return y

    draw(read((GLOBINS / "globin-tree.nwk").read_text()), X0)
    assert sorted(supports) == [91, 93, 98, 100]
    c.segment((X0, 0.14), (X0 + 0.2 * S, 0.14), width=1.6)
    say(c, X0 + 0.2 * S + 0.06, 0.14, "0.2 changes in each place", pos="right")
