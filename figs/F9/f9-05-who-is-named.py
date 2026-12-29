"""F9, Chapter 5, fig:f9-05-who-is-named. One skeleton and its people (Conybeare 1824; Torrens 1995)."""

from _f9_05 import CODE, MID, PALE, Pen, box, w  # noqa: F401
from bhb.figlib import figure

PEOPLE = [("Mary Anning", "found it", "no"), ("Duke of Buckingham", "bought it", "yes"),
          ("William Conybeare", "described it", "yes"), ("Thomas Webster", "drew it", "no"),
          ("Miss Philpot", "owned a second head", "yes")]


def plesiosaur(c, x, y, s):
    """The animal from above, s units for one foot, with the tip of the tail at (x, y)."""
    p = Pen(c, x, y, s)
    paddles = [[(0.62, 4.0), (1.25, 4.15), (2.0, 3.55), (2.3, 2.95), (2.1, 2.9), (1.4, 3.2), (0.72, 3.35)],
               [(0.55, 2.5), (1.1, 2.5), (1.75, 1.8), (1.95, 1.2), (1.75, 1.18), (1.1, 1.65), (0.45, 1.95)]]
    for q in paddles:
        for f in (-1, 1):
            p.shape([(f * a, b) for a, b in q], fill=MID)
    p.shape([(0.0, 0.0), (0.12, 0.7), (0.3, 1.5), (0.62, 2.2), (0.85, 3.0), (0.76, 3.8), (0.42, 4.4), (0.24, 5.0),
             (0.2, 6.2), (0.3, 7.4), (0.42, 8.25), (0.47, 8.62), (0.42, 8.86), (0.26, 9.0), (0.1, 8.86), (0.05, 8.62),
             (0.08, 8.3), (0.0, 7.5), (-0.13, 6.2), (-0.22, 5.0), (-0.42, 4.4), (-0.76, 3.8), (-0.85, 3.0),
             (-0.62, 2.2), (-0.3, 1.5), (-0.12, 0.7)], fill=PALE)
    p.curve([(0.0, 0.5), (0.0, 2.0), (0.0, 4.2), (0.02, 5.6), (0.12, 7.2), (0.25, 8.3)], color="muted", width=0.7)
    for f in (-1, 1):
        p.dot((0.26 + f * 0.09, 8.68), 0.035)


@figure("f9-05-who-is-named", size=(w(1), 3.2), aspect="equal",
        alt="Left: a plesiosaur seen from above, with a tiny head, a long neck, a broad body with four paddles and a"
            " short tail. Right: a table of five names in equal boxes. Mary Anning found it, the Duke of Buckingham"
            " bought it, William Conybeare described it, Thomas Webster drew it, Miss Philpot owned a second head. The"
            " last column says if the text of 1824 names them: no for Anning and Webster, yes for the others.")
def named(c):
    c.view(0, 15.87, 0, 9.6)
    plesiosaur(c, 2.35, 0.95, 0.94)
    c.segment((0.45, 7.45), (0.45, 9.33), color="ink", width=1.0)
    for y in (7.45, 8.39, 9.33):
        c.segment((0.33, y), (0.57, y), color="ink", width=1.0)
    c.text((0.6, 8.39), "\\strut 2 feet", pos="right", size="footnotesize")
    c.text((2.35, 0.35), "\\strut (a) nine feet long", pos="center", size="footnotesize")
    for x, pos, name in ((7.2, "center", "who"), (9.5, "right", "what"), (14.6, "center", "in the text?")):
        c.text((x, 9.15), "\\strut " + name, pos=pos, size="footnotesize", color="mutedtext")
    for k, (name, what, told) in enumerate(PEOPLE):
        y = 8.1 - 1.5 * k
        box(c, 7.2, y, 4.3, 1.0, [name], 0.5)
        c.text((9.5, y), "\\strut " + what, pos="right", size="footnotesize")
        c.rounded_rect(13.8, y - 0.38, 15.4, y + 0.38, 0.38, color="accent" if told == "no" else "muted",
                       fill="accent" if told == "no" else "white", width=1.0)
        c.text((14.6, y), "\\strut " + told, pos="center", size="footnotesize",
               color="white" if told == "no" else "ink")
    c.text((10.2, 0.35), "\\strut (b) the people", pos="center", size="footnotesize")
