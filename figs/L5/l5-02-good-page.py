"""L5, Chapter 2, fig:l5-02-good-page (05-a-page-for-rain-and-hurry.md). One page of the running notebook of Volume L5, with
its good points marked. All entries are made up. Our own drawing."""

from _l5_02 import CODE, LINE, lines, mark, sheet, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.56
X0, X1, SPLIT = 0.05, 3.74, 2.45
HEAD = [("When", "2026-03-14, 06:30 to 06:40"), ("Where", "Corner 1, bench by the wall"), ("Sky", "half cloud, no wind, dry, 26 °C"),
        ("Who", "An, Mai"), ("How", "10 min, both of us, no binoculars"), ("For", "tree sparrow, pigeon, cat")]


@figure("l5-02-good-page", size=(W, H), aspect="equal",
        alt="A drawn notebook page with six numbered marks. Head: When 2026-03-14, 06:30 to 06:40; Where Corner 1, bench by the"
            " wall; Sky half cloud, no wind, dry, 26 degrees; Who An, Mai; How 10 minutes, both of us, no binoculars; For tree"
            " sparrow, pigeon, cat. Left column SEEN: 06:32, 4 small birds on the wire, brown cap, black spot on cheek; 06:35,"
            " 7 large grey birds on the roof; 06:38, 1 bird, long tail, crossed the street in 2 seconds. Right column GUESS: tree sparrow,"
            " sure; pigeon, sure; a dove, unsure. Foot: tree sparrow 4, pigeon 7, cat 0. Below: page 14, copied 2026-03-15."
            " The marks read: 1 six lines before you look; 2 a time for each line; 3 only what the eye had; 4 a name, and how"
            " sure; 5 the zero is written; 6 the way to the table.")
def good_page(c):
    c.view(0, W, 0, H)
    top = H - 0.05
    y_head = top - 0.14 - 5 * LINE - 0.12
    y_foot = 0.52
    sheet(c, X0, 0.07, X1, top, rules=(y_head, y_foot), split=(SPLIT, y_head, y_foot))
    for k, (a, b) in enumerate(HEAD):
        y = top - 0.14 - LINE * k
        c.text((X0 + 0.08, y), "\\strut " + a, pos="right", color="mutedtext")
        c.text((X0 + 0.62, y), "\\strut " + b, pos="right")
    y = y_head - 0.13
    c.text((X0 + 0.08, y), "\\strut SEEN", pos="right", color="mutedtext")
    c.text((SPLIT + 0.08, y), "\\strut GUESS", pos="right", color="mutedtext")
    y -= 0.2
    rows = [("06:32", ["4 small birds on the wire,", "brown cap, black spot", "on the cheek"], ["tree sparrow,", "sure"]),
            ("06:35", ["7 large grey birds on roof"], ["pigeon, sure"]),
            ("06:38", ["1 bird, long tail, crossed", "the street in 2 seconds"], ["a dove,", "unsure"])]
    for time, seen, guess in rows:
        c.text((X0 + 0.08, y), "\\strut " + time, pos="right")
        lines(c, X0 + 0.52, y, seen, pos="right")
        lines(c, SPLIT + 0.08, y, guess, pos="right")
        y -= LINE * len(seen) + 0.05
    c.text((X0 + 0.08, 0.39), "\\strut FOOT", pos="right", color="mutedtext")
    c.text((X0 + 0.62, 0.39), "\\strut tree sparrow \\textbf{4}", pos="right")
    c.text((X0 + 1.85, 0.39), "\\strut pigeon \\textbf{7}", pos="right")
    c.text((X0 + 2.95, 0.39), "\\strut cat \\textbf{0}", pos="right")
    c.text((X0 + 0.08, 0.19), "\\strut page 14", pos="right")
    c.text((X0 + 1.85, 0.19), "\\strut copied 2026-03-15", pos="right")
    xm, xt = X1 + 0.17, X1 + 0.31
    marks = [(top - 0.2, ["six lines", "before you look"]), (top - 0.72, ["a time for", "each line"]), (top - 1.24, ["only what", "the eye had"]),
             (top - 1.76, ["a name, and", "how sure"]), (top - 2.42, ["the zero", "is written"]), (top - 3.02, ["the way to", "the table"])]
    for k, (y, words) in enumerate(marks):
        mark(c, xm, y, k + 1)
        lines(c, xt, y, words, pos="right", color="accent")
    y_seen = y_head - 0.33
    for k, (x, yy) in enumerate([(X1 - 0.16, top - 0.17), (X0 + 0.3, y_seen - 0.2), (SPLIT - 0.15, y_seen - LINE * 2), (X1 - 0.16, y_seen - 0.17),
                                 (X1 - 0.12, 0.39), (X1 - 0.16, 0.19)]):
        mark(c, x, yy, k + 1)
