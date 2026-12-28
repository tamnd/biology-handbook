"""F1, Chapter 15, fig:summary. The chapter in one picture: the log-log tool, the three-quarter law, the open
debate over the slope, and the shared pace of life, from the way we read a straight line on paper to the beats of
a life.
"""

from _f1_15 import CODE, heart, trace, w  # noqa: F401
from bhb.figlib import figure


BOXES = [(0.62, "the tool", ("a power law", "is a line, its slope", "the exponent")),
         (1.97, "the law", ("resting power", "rises as mass", "to about 3/4")),
         (3.32, "the debate", ("3/4 or 2/3,", "still open")),
         (4.67, "the pace", ("about one", "thousand million", "beats in a life"))]


@figure("f1-15-summary", size=(w(1), 1.95), aspect="equal",
        alt="Four panels in a row joined by arrows, each a step from the chapter. The first, the tool, shows"
            " two logarithmic axes with a straight line and reads a power law is a straight line, its slope is"
            " the exponent. The second, the law, shows a line climbing with size and reads resting power rises"
            " as mass to about three quarters. The third, the debate, shows two lines spreading apart and reads"
            " three quarters or two thirds, still open. The fourth, the pace, shows a fast small heart and a"
            " slow large heart and reads about one thousand million beats in a life. The picture carries one"
            " slope from the line, through the law and the debate, to the pace of life.")
def summary(c):
    # the unit of the canvas is one inch
    for x, title, lines in BOXES:
        c.rounded_rect(x - 0.58, 0.05, x + 0.58, 1.9, 0.08, color="ink", width=1.0, fill="white")
        c.text((x, 1.76), "\\strut " + title, pos="center", size="footnotesize")
        for k, line in enumerate(lines):
            c.text((x, 0.58 - 0.18 * k), "\\strut " + line, pos="center", size="footnotesize", color="mutedtext")
        if x < 4:
            c.segment((x + 0.59, 0.98), (x + 0.76, 0.98), color="ink", width=1.0, arrow="->")
            c.path([(x - 0.4, 1.58), (x - 0.4, 0.84), (x + 0.42, 0.84)], color="muted", width=0.8)
    # one unit of mass is as long as one unit of power, so the slopes are true
    c.segment((0.22, 0.88), (0.88, 1.54), color="ink", width=1.2)
    c.segment((1.57, 0.88), (2.37, 1.48), color="ink", width=1.2)
    for a in (0.12, 0.42, 0.68):
        c.point((1.57 + a, 0.88 + 0.75 * a), color="ink", r=1.8 + 2.5 * a)
    c.segment((2.92, 0.88), (3.72, 1.48), color="ink", width=1.2)
    c.segment((2.92, 0.88), (3.72, 1.41), color="ink", width=1.2, dash="dashed")
    # a small heart that beats fast and a large heart that beats slowly
    heart(c, 4.33, 1.3, s=0.3)
    trace(c, 4.5, 5.13, 1.26, 12, h=0.12)
    heart(c, 4.36, 0.96, s=0.6)
    trace(c, 4.62, 5.13, 0.9, 1, h=0.12)
