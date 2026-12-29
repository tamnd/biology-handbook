"""F9, Chapter 7, fig:f9-07-opening-plate. The forty reprints and the garden. 14 found, 7 of them with corrections."""

from _f9_07 import CODE, pea, person, rect, sheet, w, words  # noqa: F401
from bhb.figlib import figure

FILLS = ["accent"] * 7 + ["muted"] * 7 + ["white"] * 26
M = 0.24                   # units for one metre of the garden


@figure("f9-07-opening-plate", size=(w(1), 3.5), aspect="equal",
        alt=("Left: forty small sheets in five rows of eight. Seven are red (found, corrected by hand), seven "
             "dark grey (found, no corrections) and twenty-six white (not found by 1984). Right: a long "
             "narrow garden from above, 35 metres by 7 metres, and beside it, larger, two pea plants on "
             "sticks and a person."))
def plate(c):
    c.view(0, 15.87, 0, 10.5)
    for k, f in enumerate(FILLS):
        x, y = 0.75 + 0.92 * (k % 8), 9.75 - 1.33 * (k // 8)
        sheet(c, x, y, 0.72, 1.05, fill=f, ink="white" if f != "white" else "muted", lines=4)
    for k, (f, t) in enumerate((("accent", "found, corrected by hand: 7"), ("muted", "found, no corrections: 7"),
                                ("white", "not found by 1984: 26"))):
        y = 2.5 - 0.72 * k
        rect(c, 0.4, y - 0.22, 0.75, y + 0.22, fill=f)
        c.text((1.0, y), "\\strut " + t, pos="right", size="footnotesize")
    c.segment((8.15, 0.5), (8.15, 10.2), color="light", width=1.0)
    x0, y0 = 9.3, 1.35
    rect(c, x0, y0, x0 + 7 * M, y0 + 35 * M, fill="white", width=1.1)
    for r in range(17):
        for q in range(9):
            c.point((x0 + 0.17 + q * (7 * M - 0.34) / 8, y0 + 0.3 + r * (35 * M - 0.6) / 16), color="muted", r=1.3)
    c.path([(x0 - 0.35, y0), (x0 - 0.35, y0 + 35 * M)], color="ink", width=0.8, arrow="<->")
    c.text((x0 - 0.35, y0 + 35 * M + 0.35), "35 m", pos="center", size="footnotesize")
    c.path([(x0, y0 - 0.32), (x0 + 7 * M, y0 - 0.32)], color="ink", width=0.8, arrow="<->")
    c.text((x0 + 3.5 * M, y0 - 0.8), "7 m", pos="center", size="footnotesize")
    c.segment((11.6, 3.2), (15.6, 3.2), color="ink", width=1.0)
    pea(c, 12.3, 3.2, 3.6)
    pea(c, 13.75, 3.2, 3.2)
    person(c, 15.1, 3.2, 3.05)
    words(c, 13.6, 8.3, ["peas on sticks", "and a person,", "drawn larger"])
    words(c, 13.6, 2.4, ["the garden", "from above, left"])
