"""G2, Chapter 2, fig:g2-02-opening. The dodecamer 1BNA from its measured coordinates, from the side, and its fifth pair from above."""

import numpy as np

from _g2_02 import PAIR, STRAND, bonds, dodecamer, fill, flat_pair, helix_items, inch, lead, paint, part, rings, say, tint, w
from bhb.figlib import figure

W, H = w(1), 3.55
S, TURN = 0.80, 165                 # inches in a nanometre, and the turn that shows both grooves
SP, PX, PY = 1.10, 3.98, 2.56       # the same for the pair


@figure("g2-02-opening", size=(W, H), aspect="equal",
        alt=("Two drawings from the same measured atoms. On the left a short double helix stands upright: two thick bands in two shades of "
        "grey wind round each other to the right, with twelve coloured pairs between them. The gap between the bands is wide in the "
        "upper half, marked major groove, and narrow in the lower half, marked minor groove. The left band begins with 5' at the top, "
        "the other ends with 3' there. On the right one pair is seen along the axis: adenine and thymine, joined by "
        "two dotted lines, with a sugar and a phosphate at each outer end."))
def opening(c):
    inch(c, W, H)
    items, put = helix_items(TURN, S, (1.02, H / 2 - 0.02), 7.0)
    paint(c, items)
    # one pair along the axis
    pair = flat_pair(5, full=True)

    def q(p):
        return np.array([PX, PY]) + SP * np.asarray(p)
    for (at, b), shade in zip(pair, STRAND, strict=True):
        for r in rings(at):
            c.path([q(at[a]) for a in r], closed=True, fill=fill(b, 0.55), color=fill(b, 0.55), width=0.4)
        for a1, a2 in bonds(at, 0.175):
            back = any(a.endswith("'") or "P" in a for a in (a1, a2))
            c.path([q(at[a1]), q(at[a2])], color=shade if back else tint({"A": "series1", "T": "series2"}[b], 0.0), width=2.2 if back else 1.6)
        c.circle(q(at["P"]), 0.10, fill=shade, color="ink", width=0.6)
        c.text(q(np.mean([at[a] for a in rings(at)[0]], axis=0)), r"\strut\textbf{" + b + "}", pos="center")
    (a, _), (t, _) = pair
    for p, r in (("N6", "O4"), ("N1", "N3")):
        c.path([q(a[p]), q(t[r])], color="ink", width=1.3, dash="dotted")
    # the words
    # "groove{}" prints as "groove": two keys, because other languages put the noun first
    for y, name, noun, tip in ((2.53, "major", "groove", (1.17, 2.42)), (1.34, "minor", "groove{}", (1.10, 1.34))):
        say(c, 2.03, y + 0.09, name, "right")
        say(c, 2.03, y - 0.09, noun, "right")
        lead(c, (2.01, y), tip)
        c.circle(tip, 0.025, fill="ink", color="ink", width=0.3)
    for x, y, end in ((0.44, 3.32, "5'"), (0.76, 3.40, "3'"), (0.17, 0.27, "3'"), (1.72, 0.16, "5'")):
        say(c, x, y, end)
    say(c, PX, 3.36, "major groove")
    say(c, PX, 1.86, "minor groove")
    at = pair[0][0]
    say(c, 2.75, 2.13, "sugar", "right")
    lead(c, (2.98, 2.22), q(at["C3'"]) + (-0.03, -0.05))
    say(c, 5.27, 2.13, "phosphate", "left")
    lead(c, (5.06, 2.23), q(pair[1][0]["P"]) + (0.02, -0.12))
    # the twelve pairs, laid flat
    top = "".join(dodecamer()[1][i] for i in range(1, 13))
    x0, step, y = 2.84, 0.187, 0.88
    for i, b in enumerate(top):
        x = x0 + i * step
        cut = y + 0.38 - 0.76 * part(b)
        for b1, y1, y2 in ((b, cut, y + 0.38), (PAIR[b], cut, y - 0.38)):
            c.path([(x, y1), (x + step - 0.025, y1), (x + step - 0.025, y2), (x, y2)], closed=True, fill=fill(b1), color="white", width=0.8)
            c.text((x + step / 2 - 0.012, (y1 + y2) / 2), r"\strut " + b1, pos="center")
    x1 = x0 + 12 * step - 0.025
    for sign, shade in ((1, STRAND[0]), (-1, STRAND[1])):
        c.path([(x0 - 0.02, y + sign * 0.40), (x1 + 0.02, y + sign * 0.40)], color=shade, width=3.5)
    say(c, x0 - 0.06, y + 0.40, "5'", "left")
    say(c, x1 + 0.06, y + 0.40, "3'", "right")
    say(c, x0 - 0.06, y - 0.40, "3'", "left")
    say(c, x1 + 0.06, y - 0.40, "5'", "right")
