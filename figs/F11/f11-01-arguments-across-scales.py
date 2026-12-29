"""F11, Chapter 1, fig:arguments-across-scales. Five levels of one question, from one woman to those who are not born."""

from _f11_01 import CODE, cross, dots, globe, tint, w, walker, words  # noqa: F401
from bhb.figlib import figure

STEP = 0.62


def pair(c, x, y):
    walker(c, x - 0.05, y - 0.25, 0.72)
    c.circle((x + 0.12, y + 0.0), 0.05, color="ink", width=0.8, fill="white")
    c.rounded_rect(x + 0.06, y - 0.18, x + 0.18, y - 0.05, 0.04, color="ink", width=0.8, fill=tint("series1", 0.8))


def country(c, x, y):
    c.spline([(x - 0.2, y - 0.08), (x - 0.17, y + 0.12), (x - 0.04, y + 0.17), (x + 0.1, y + 0.13), (x + 0.2, y + 0.16),
              (x + 0.18, y - 0.04), (x + 0.05, y - 0.18), (x - 0.1, y - 0.14)], closed=True, color="ink", width=1.0,
             fill="white")
    cross(c, x, y)


def to_come(c, x, y):
    for k in range(5):
        c.circle((x - 0.2 + 0.1 * k, y), 0.04, color=tint("ink", 0.12 + 0.18 * k), width=0.8,
                 fill=tint("series1", 0.3 + 0.15 * k))


LEVELS = [
    (pair, ("one woman", "and her baby"), ("what is owed to you,", "who sit here?")),
    (dots, "a trial", ("do both groups get", "what is fair?")),
    (country, "a country", ("can our clinics", "use the answer?")),
    (globe, "the world", ("who pays, who decides,", "who gains?")),
    (to_come, "those to come", ("who speaks for the", "babies of next year?")),
]


@figure("f11-01-arguments-across-scales", size=(w(1), 3.2), aspect="equal",
        alt="A ladder of five levels from bottom to top, each with a question. One woman and her baby: what "
            "is owed to you, who sit here? A trial: do both groups get what is fair? A country: can our "
            "clinics use the answer? The world: who pays, who decides, who gains? Those to come: who speaks "
            "for the babies of next year? A double arrow on the right side reads: a reason must say its "
            "level.")
def across_scales(c):
    top = 5 * STEP
    for x in (0.03, 4.3):
        c.segment((x, 0), (x, top), color="ink", width=1.2)
    for k in range(6):
        c.segment((0.03, STEP * k), (4.3, STEP * k), color="muted", width=0.7)
    for k, (icon, name, question) in enumerate(LEVELS):
        y = STEP * (k + 0.5)
        icon(c, 0.36, y)
        lines = (name,) if isinstance(name, str) else name
        words(c, 0.72, y + 0.083 * (len(lines) - 1), lines)
        words(c, 2.15, y + 0.083, question, color="mutedtext")
    c.segment((4.5, 0.08), (4.5, top - 0.08), color="ink", width=1.4, arrow="<->")
    words(c, 4.58, top / 2 + 0.17, ("a reason", "must say", "its level"))
