"""F11, Chapter 12, fig:promise-and-proof. Three treaties and three questions. Numbers: the pages of the United Nations on the
treaty on nuclear weapons (191 parties), of the OPCW (193 parties, about 500 people) and the report of the Implementation
Support Unit for 2026 (189 parties, four full-time posts)."""

from _f11_12 import CODE, eye, mid, tint, w, words  # noqa: F401
from bhb.figlib import figure

XS = [1.62, 3.06, 4.52]
HEADS = [("nuclear weapons", "in force 1970"), ("chemical weapons", "in force 1997"), ("weapons of disease", "in force 1975")]
BANNED = [("no new state may", "get them"), ("all, for", "everyone"), ("all, for", "everyone")]
LOOK = [("inspectors of the", "agency in Vienna"), ("inspectors of", "its own office"), ("nobody has", "a right to look")]
STAFF = ["a large agency", "about 500 people", "four full-time posts"]


@figure("f11-12-promise-and-proof", size=(w(1), 3.55), aspect="equal",
        alt="A table with three columns and three rows of small drawings. The columns are: nuclear weapons, "
            "in force 1970; chemical weapons, in force 1997; weapons of disease, in force 1975. Row one, "
            "what is banned: for nuclear weapons, new states may not get them, some keep them; for chemical "
            "weapons, all, for everyone; for weapons of disease, all, for everyone. Row two, who may look: "
            "inspectors of the agency in Vienna; inspectors of its own office; nobody has a right to look. "
            "Row three, who has staff: a large agency; about 500 people; four full-time posts. A row below "
            "shows parties: 191, 193, 189.")
def promise_and_proof(c):
    edges = [3.12, 2.32, 1.62, 0.36]
    c.path([(3.82, 0.03), (5.27, 0.03), (5.27, 3.53), (3.82, 3.53)], closed=True, color=None, fill=tint("ink", 0.92))
    for y in edges:
        c.segment((0.0, y), (5.27, y), color="muted", width=0.8)
    for x, h in zip(XS, HEADS):
        mid(c, x, 3.33, h)
    for y, lines in ((2.72, ("what is", "banned?")), (1.97, ("who may", "look?")), (0.99, ("who has", "staff?")),
                     (0.18, "parties")):
        words(c, 0.0, y + (0.0 if isinstance(lines, str) else 0.0825), lines)
    for k, x in enumerate(XS):
        for i in range(6):
            keeps = k == 0 and i < 2
            c.circle((x - 0.3 + 0.12 * i, 2.98), 0.042, n=40, color="ink", width=0.8, fill="ink" if keeps else "white")
        lines = BANNED[k] + (("some keep them",) if k == 0 else ())
        for i, line in enumerate(lines):
            mid(c, x, (2.79 if k == 0 else 2.72) - 0.165 * i, line)
        eye(c, x, 2.24 if k == 2 else 2.18, 0.85, shut=k == 2)
        mid(c, x, 1.855, LOOK[k])
        mid(c, x, 0.5, STAFF[k])
    # one dot for each person: 500 in the middle, 4 on the right
    dots = [(XS[1] - 0.48 + 0.04 * i, 0.72 + 0.04 * j) for i in range(25) for j in range(20)]
    for p in dots:
        c.circle(p, 0.0125, n=10, color=None, fill="ink")
    for i in range(4):
        c.circle((XS[2] - 0.06 + 0.04 * i, 0.72), 0.0125, n=10, color=None, fill="ink")
    x = XS[0]
    c.path([(x - 0.4, 0.71), (x + 0.4, 0.71), (x + 0.4, 1.3), (x - 0.4, 1.3)], closed=True, color="ink", width=1.0,
           fill="white")
    for i in range(6):
        for j in range(3):
            a, b = x - 0.32 + 0.115 * i, 0.82 + 0.16 * j
            c.path([(a, b), (a + 0.065, b), (a + 0.065, b + 0.09), (a, b + 0.09)], closed=True, color="ink", width=0.5,
                   fill=tint("ink", 0.7))
    for x, n in zip(XS, ("191", "193", "189")):
        mid(c, x, 0.18, n)
