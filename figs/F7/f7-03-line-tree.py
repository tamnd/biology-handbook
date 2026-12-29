"""F7, Chapter 3, fig:f7-03-line-tree. Eight lines, joined by the match of their profiles."""

import re

from _f7_03 import CODE, DATA, PALE, inch, say  # noqa: F401
from bhb.figlib import BACK, figure

ORGAN = {"Caco-2": "bowel", "PC-3": "prostate", "K-562": "blood", "A-549": "lung", "MCF-7": "breast", "HT-29": "bowel", "T24": "bladder", "ECV304": "blood vessel"}


def read(text):
    """A tree in the Newick form as (height, name) or (height, [children]); the tips have the height 0."""
    text = text.strip().rstrip(";")

    def node(i):
        if text[i] == "(":
            kids, i = [], i + 1
            while True:
                kid, long, i = node(i)
                kids.append((kid, long))
                if text[i] == ")":
                    break
                i += 1
            i += 1
            me = (kids[0][0][0] + kids[0][1], [k for k, _ in kids])
        else:
            m = re.match(r"[^:,()]+", text[i:])
            i += m.end()
            me = (0.0, m.group(0))
        long = 0.0
        if i < len(text) and text[i] == ":":
            m = re.match(r":([\d.]+)", text[i:])
            long, i = float(m.group(1)), i + m.end()
        return me, long, i

    return node(0)[0]


@figure(
    "f7-03-line-tree",
    size=(5.29, 3.2),
    alt=(
        "A tree on its side with eight tips and a scale for the match from 20 to 100 percent. T24 bladder and ECV304 "
        "blood vessel join at 94 percent. All other joints lie between 28 and 55 percent, in a grey zone with the "
        "words chance level."
    ))
def line_tree(c):
    inch(c)
    wide, dy = 3.5, 0.3

    def at(match):
        return wide * (match - 20) / 80

    tree = read((DATA / "lines.nwk").read_text(encoding="utf-8"))
    rows, joints = [], []

    def draw(n):
        high, what = n
        if isinstance(what, str):
            y = -dy * len(rows)
            rows.append(what)
            say(c, wide + 0.08, y, r"\textbf{" + what + "}", pos="right", gap=0)
            say(c, wide + 0.68, y, ORGAN[what], pos="right", gap=0, color="accent" if what in ("T24", "ECV304") else "ink")
            return y
        ys = []
        x = at(100 - 2 * high)
        joints.append(round(100 - 2 * high))
        close = joints[-1] > 80
        for kid in what:
            y = draw(kid)
            c.segment((x, y), (at(100 - 2 * kid[0]), y), color="accent" if close else "ink", width=2.0 if close else 1.2)
            ys.append(y)
        c.segment((x, min(ys)), (x, max(ys)), color="accent" if close else "ink", width=2.0 if close else 1.2)
        return sum(ys) / len(ys)

    root = draw(tree)
    c.segment((at(28) - 0.12, root), (at(27.8), root), width=1.2)
    assert sorted(joints)[-1] == 94 and sorted(joints)[-2] == 55 and min(joints) == 28
    low = -dy * 7 - 0.22
    c.rounded_rect(at(20), low, at(56), 0.42, 0.03, fill=PALE, color="white", width=0.1, layer=BACK)
    say(c, at(38), 0.28, "chance level")
    c.segment((at(20), low), (at(100), low), width=0.7)
    for m in range(20, 101, 20):
        c.tick((at(m), low), (0, 1))
        c.label((at(m), low), f"{m}", pos="below", gap=3, tick=True)
    c.text((at(60), low - 0.22), "match in percent", pos="below")
