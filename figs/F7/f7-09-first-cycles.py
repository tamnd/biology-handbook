"""F7, Chapter 9, fig:f7-09-first-cycles. One piece of DNA through three rounds, with two strand colours."""

from _f7_09 import CODE, LONG, NEW, OLD, S, Strand, card, head, inch, piece, rounds, say, strand  # noqa: F401
from bhb.figlib import BACK, figure, tint

PANELS = 6
W, H = 1.68, 1.42
NAMES = ("1 start", "2 hot", "3 cooler", "4 warm", "5 after round 2", "6 after round 3")
RIGHT = tint(NEW, 0.8)


def right(pair):
    return pair[0].kind == pair[1].kind == "right"


@figure(
    "f7-09-first-cycles",
    size=(5.3, 3.55),
    alt=(
        "Six panels with two dotted lines that mark the stretch. 1, start: two long blue strands. 2, hot: the blue strands "
        "lie apart. 3, cooler: a short orange primer sits on each blue strand, at opposite ends of the stretch and pointing "
        "at each other. 4, warm: two pieces, each of one blue and one orange strand, and the orange strand begins at a "
        "dotted line and runs past the other. 5, after round 2: four pieces, and two orange strands reach from one dotted "
        "line to the other. 6, after round 3: eight pieces, and two of them are made of two such strands."
    ))
def cycles(c):
    inch(c)
    top, low = rounds(0)[0]
    for k, name in enumerate(NAMES):
        x, y = (k % 3) * (W + 0.1), -(k // 3) * (H + 0.14)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        head(c, x - W / 2 + 0.08, y + H / 2 - 0.13, name, pos="right", gap=0)
        m = y - 0.1
        for s in (-1, 1):
            c.segment((x + s * S, m - 0.54), (x + s * S, m + 0.54), color="muted", width=0.8, dash="dotted")
        if k == 0:
            piece(c, x, m, (top, low), 0.09, 2.0, 0.045)
        elif k in (1, 2):
            strand(c, x, m + 0.3, top, 2.0, barb=0.045)
            strand(c, x, m - 0.3, low, 2.0, barb=0.045)
            if k == 2:
                strand(c, x, m + 0.21, Strand(S - 0.17, S, -1, "half"), 2.0, barb=0.045)
                strand(c, x, m - 0.21, Strand(-S, -S + 0.17, 1, "half"), 2.0, barb=0.045)
        else:
            n = {3: 1, 4: 2, 5: 3}[k]
            pieces = rounds(n)
            step = {1: 0.6, 2: 0.28, 3: 0.14}[n]
            for i, q in enumerate(pieces):
                v = m + step * ((len(pieces) - 1) / 2 - i)
                if right(q):
                    c.rounded_rect(x - S - 0.09, v - 0.066, x + S + 0.09, v + 0.066, 0.03, fill=RIGHT, color=None, layer=BACK)
                piece(c, x, v, q, {1: 0.09, 2: 0.08, 3: 0.055}[n], {1: 2.0, 2: 1.7, 3: 1.3}[n], {1: 0.045, 2: 0.035, 3: 0.022}[n])
    y = -1.5 * H - 0.14 - 0.17
    for x, color, words in ((-0.8, OLD, "old strand"), (0.5, NEW, "new strand")):
        c.segment((x, y), (x + 0.26, y), color=color, width=2.0)
        say(c, x + 0.33, y, words, pos="right", gap=0)
    c.rounded_rect(1.8, y - 0.05, 2.1, y + 0.05, 0.02, fill=RIGHT, color=None)
    say(c, 2.17, y, "right length in both strands", pos="right", gap=0)
