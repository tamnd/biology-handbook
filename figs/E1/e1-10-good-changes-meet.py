"""E1, Chapter 10, fig:e1-10-good-changes-meet (03-what-mixing-breaks-and-makes.md). Two helpful changes without sex
and with it. The panels match the steps of mech:e1-10-good-changes-meet. Our own drawing."""

from _e1_10 import CODE, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:e1-10-good-changes-meet
N, X0, DX, TOP, DY = 9, 0.25, 0.3375, 3.0, 0.36

# Each row holds the places of the individuals: . neither change, A, B, or 2 for both.
ARISE = [".........", ".........", ".A.....B."]
COMPETE = ARISE + [".AA....B.", "AAA...BB.", "AAAA.BBBB", "AAAAABBBB"]
LOST = ["AAAAABBBB", "AAAAAABBB", "AAAAAAAB.", "AAAAAAAAB", "AAAAAAAAA", "AAAAAAAAA"]
MEET = [".AA...BB.", "AAAA.BBBB", "AAAA2BBBB", "AAA222BBB", "AA22222BB", "A2222222B", "222222222"]


def dot(p, x, y, kind):
    if kind == ".":
        p.circle((x, y), 0.07, color=None, fill=tint("ink", 0.7))
    elif kind == "A":
        p.circle((x, y), 0.12, color="accent", width=0.8, fill="accent")
    elif kind == "B":
        p.circle((x, y), 0.105, color="ink", width=1.1, fill="white")
    else:
        p.circle((x, y), 0.13, color="ink", width=1.1, fill="white")
        p.circle((x, y), 0.075, color=None, fill="accent")


def rows(p, table, top=TOP):
    for j, row in enumerate(table):
        for i, kind in enumerate(row):
            dot(p, X0 + DX * i, top - DY * j, kind)


def key(p, names):
    """The names of the marks under the rows."""
    for x, kind, name in names:
        dot(p, x, 0.2, kind)
        words(p, x + 0.12, 0.2, name, pos="right", gap=2)


@figure("e1-10-good-changes-meet", size=(w(1), 1.85), panels=4, cols=4,
        alt="Four panels, each a block of rows of small dots, with time from top to bottom. Panel a, two changes: "
            "grey dots with one dot marked A and one dot marked B. Panel b, no sex, they compete: the lower rows "
            "hold two groups that grow and meet in the middle, one with A and one with B. Panel c, no sex, one is "
            "lost: the bottom row holds only A dots, and the B group ends. Panel d, with sex, they meet: an A dot "
            "and a B dot are joined by lines to a dot that carries both marks, and the bottom row holds many dots "
            "with both marks.")
def good_changes_meet(p1, p2, p3, p4):
    for p, table, cap in ((p1, ARISE, "two changes"), (p2, COMPETE, "no sex, they compete"),
                          (p3, LOST, "no sex, one is lost"), (p4, MEET, "with sex, they meet")):
        sheet(p, 3.2, 3.5)
        if p is p4:
            for i in (3, 5):
                p.segment((X0 + DX * i, TOP + 0.2 - DY), (X0 + DX * 4, TOP + 0.2 - 2 * DY), color="ink", width=1.0)
        rows(p, table, TOP + 0.2)
        p.caption = cap
    p1.arrow((X0, 2.1), (X0, 0.6), color="muted", width=1.0)
    words(p1, X0 + 0.1, 1.4, "time", pos="right", color="mutedtext")
    key(p1, [(1.6, "A", "A"), (2.5, "B", "B")])
    key(p2, [(0.8, "A", "A"), (2.1, "B", "B")])
    key(p3, [(0.8, "A", "A"), (2.1, "B", "B")])
    key(p4, [(0.8, "2", "both changes")])
