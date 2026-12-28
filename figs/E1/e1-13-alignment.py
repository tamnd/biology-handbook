"""E1, Chapter 13, fig:e1-13-alignment (05-votes-in-the-dna.md). Thirty places of the kappa-casein gene of four animals, from the
data set hippo-whale-genes (accession numbers in its LICENSE.md). The marks are worked out here from the letters."""

from _e1_13 import SHADE, say, w
from bhb.figlib import figure

W, H = w(1), 1.72
FIRST = 79
ROWS = [("camel", "TACCAACACAGACTAGCTGTACCAATTAAT"), ("pig", "TACCAACATAGATCAGCTGTATCACCTAAT"),
        ("hippopotamus", "TACCAATGCAGACCAGCTGCACTAATTAAT"), ("whale", "TACCAGCACAGACTAGCTGCACTAATTAAT")]
X0, STEP, TOP, LINE = 0.99, 0.1445, 1.30, 0.215


@figure("e1-13-alignment", size=(W, H), aspect="equal",
        alt="Four rows of thirty DNA letters, for camel, pig, hippopotamus and whale. In most columns all four letters "
            "are equal and printed in grey. Eleven columns differ. Under eight of them stands a small dot, because one "
            "animal only has another letter. Under three columns stands a vote. At place 92 pig and hippopotamus share a "
            "C where camel and whale have a T. At places 98 and 101 hippopotamus and whale share a letter that camel and "
            "pig do not have.")
def alignment(c):
    c.view(0, W, 0, H)
    at = lambda k: X0 + STEP * (k + 0.5)  # noqa: E731
    votes = []
    for k, col in enumerate(zip(*(r for _, r in ROWS), strict=True)):
        camel, new = col[0], [n for (n, _), ch in zip(ROWS, col, strict=True) if ch != col[0]]
        vote = len(new) == 2 and len({ch for ch in col if ch != camel}) == 1
        if vote:
            votes.append((k, new))
            c.rounded_rect(at(k) - 0.075, TOP - 3 * LINE - 0.11, at(k) + 0.075, TOP + 0.11, 0.04, color=None, width=0, fill=SHADE)
        elif len(set(col)) > 1:
            c.circle((at(k), TOP - 3 * LINE - 0.18), 0.022, fill="ink", color=None)
        for r, ch in enumerate(col):
            odd = col.count(ch) == 1 or (vote and ch != camel)
            colour = "accent" if vote and ch != camel else "ink" if odd else "mutedtext"
            c.text((at(k), TOP - LINE * r), r"\strut " + (rf"\textbf{{{ch}}}" if odd else ch), color=colour)
    for r, (n, _) in enumerate(ROWS):
        say(c, 0.02, TOP - LINE * r, n, pos="right")
    for k in [0, 29] + [k for k, _ in votes]:
        say(c, at(k), TOP + 0.24, str(FIRST + k), color="mutedtext")
    say(c, 0.02, TOP + 0.24, "place", pos="right", color="mutedtext")
    y = TOP - 3 * LINE - 0.40
    say(c, at(votes[0][0]), y, "pig and hippo")
    a, b = at(votes[1][0]), at(votes[2][0])
    c.path([(a, y + 0.25), (a, y + 0.16), (b, y + 0.16), (b, y + 0.25)], color="accent", width=1.0)
    c.segment((at(votes[0][0]), y + 0.25), (at(votes[0][0]), y + 0.16), color="accent", width=1.0)
    say(c, (a + b) / 2, y, "hippo and whale")
