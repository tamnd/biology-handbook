"""F11, Chapter 13, fig:time-line-of-rules. Pauses above the line and rules below it, 2011 to 2027."""

from _f11_13 import CODE, box, hx, mid, w, words  # noqa: F401
from bhb.figlib import figure, tint

YEAR = 0.298               # inches for one year
AXIS = 2.36


def at(year, month=1, day=1):
    """The place of a date on the line, in inches."""
    return 0.16 + YEAR * (year - 2011 + (month - 1 + (day - 1) / 30) / 12)


LANES = [
    (2.0, [((2012, 3, 29), 1.79, "right", "March 2012: first policy"),
           ((2017, 12, 19), 1.79, "right", "December 2017: framework"),
           ((2024, 5, 6), 1.57, "left", "May 2024: policy"),
           ((2025, 5, 5), 1.40, "left", "May 2025: order"),
           ((2026, 7, 20), 1.23, "left", "July 2026: policy"),
           ((2027, 1, 16), 1.06, "left", "January 2027: in full force")]),
    (0.72, [((2021, 4, 15), 0.48, "left", "April 2021: law of China"),
            ((2022, 9, 13), 0.31, "left", "September 2022: WHO framework"),
            ((2026, 7, 1), 0.14, "left", "July 2026: law of Viet Nam")]),
]


@figure("f11-13-time-line-of-rules", size=(w(1), 3.55), aspect="equal",
        alt="A time line from 2011 to 2027 with equal steps. Above the line, with dark outlines, stand two bars and "
            "two marks. The bars are pauses: 2012 to 2013, by the scientists; October 2014 to December 2017, on new "
            "money. The marks are: winter 2011, two papers; July 2014, two statements. Below the line stand squares "
            "for rules. In the row United States: March 2012 first policy; December 2017 framework; May 2024 policy; "
            "May 2025 order; July 2026 policy; and an open square at January 2027, in full force. In the row other "
            "rules: April 2021, law of China; September 2022, WHO framework; July 2026, law of Viet Nam.")
def time_line_of_rules(c):
    box(c, 0.02, 0.95, 5.27, 2.12, fill=hx("F2F4F7"), color="light", width=0.5)
    box(c, 0.02, 0.02, 5.27, 0.86, fill=hx("F2F4F7"), color="light", width=0.5)
    words(c, 0.08, 1.08, "United States")
    words(c, 0.08, 0.14, "other rules")
    c.segment((0.02, AXIS), (5.27, AXIS), color="ink", width=1.2)
    for y in range(2011, 2028):
        c.segment((at(y), AXIS - 0.04), (at(y), AXIS + 0.04), color="ink", width=0.8)
        if (y - 2011) % 4 == 0:
            mid(c, at(y), AXIS - 0.14, str(y))
    # above the line: two marks and two pauses
    above = [(at(2011, 12, 1), 3.4, "winter 2011: two papers"), (at(2012, 7, 15), 3.21, "2012 to 2013: a pause by the scientists"),
             (at(2014, 7, 21), 3.02, "July 2014: two statements"),
             (at(2016, 5, 15), 2.83, "2014 to 2017: a stop of new money")]
    for x, h, line in above:
        foot = AXIS + (0.1 if "papers" in line or "statements" in line else 0.22)
        c.path([(x, foot), (x, h), (x + 0.07, h)], color="muted", width=0.8)
        words(c, x + 0.05, h, line)
    for a, b in ((at(2012, 1, 20), at(2013, 1, 23)), (at(2014, 10, 17), at(2017, 12, 19))):
        box(c, a, AXIS + 0.06, b, AXIS + 0.22, fill="white", width=1.5)
    for x in (above[0][0], above[2][0]):
        c.circle((x, AXIS + 0.055), 0.036, color="ink", width=1.5, fill="white")
    # below the line: the rules
    for y, rules in LANES:
        c.segment((at(2011), y), (at(2027, 1, 16), y), color="muted", width=0.8)
        for date, h, side, line in rules:
            x, d = at(*date), 1 if side == "right" else -1
            c.path([(x, y), (x, h), (x + d * 0.05, h)], color="muted", width=0.8)
            words(c, x + d * 0.04, h, line, pos=side)
            box(c, x - 0.05, y - 0.05, x + 0.05, y + 0.05, fill="white" if date[0] == 2027 else tint("series5", 0.25),
                width=1.0)
