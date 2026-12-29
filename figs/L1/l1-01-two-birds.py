"""L1, Chapter 1, fig:l1-01-two-birds. A made-up example: two birds that go together across woods and avoid each other
inside one wood."""

from _l1_01 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

WOODS = [(1, 4), (4, 6), (8, 9), (12, 14), (15, 15)]
QUARTERS = [(0, 6), (1, 5), (5, 2), (6, 1)]


@figure("l1-01-two-birds", size=(w(1), 2.45), panels=2, cols=2, aspect="free",
        alt="Two graphs with the number of flycatcher pairs along the bottom and the number of redstart pairs up the side."
            " Panel a, five woods: five dots rise from 1 and 4 at the lower left to 15 and 15 at the upper right. The dot"
            " at 12 and 14 has a ring around it. Panel b, the four quarters of the ringed wood: four dots fall from 0 and"
            " 6 at the upper left to 6 and 1 at the lower right.")
def two_birds(a, b):
    assert (sum(x for x, _ in QUARTERS), sum(y for _, y in QUARTERS)) == WOODS[3]
    frame(a, (0, 16), (0, 16), "pairs of flycatchers", "pairs of redstarts", xticks=(0, 5, 10, 15), yticks=(0, 5, 10, 15))
    a.points(WOODS, color="ink", r=2.6)
    a.point(WOODS[3], color="accent", hollow=True, r=5.0)
    a.point(WOODS[3], color="ink", r=2.6)
    a.caption = "five woods"
    frame(b, (0, 7), (0, 7), "pairs of flycatchers", "pairs of redstarts", xticks=(0, 2, 4, 6), yticks=(0, 2, 4, 6))
    b.points(QUARTERS, color="accent", r=2.6)
    b.caption = "quarters of the ringed wood"
