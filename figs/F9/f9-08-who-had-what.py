"""F9, Chapter 8, fig:f9-08-who-had-what. Two time lines, London and Cambridge, from November 1951 to April 1953. Months
are to scale. Red arrows: data that crossed."""

from _f9_08 import CODE, box, w, words  # noqa: F401
from bhb.figlib import figure

UP, LOW = 6.15, 3.7


def at(month):
    """The place of a date, in months after 1 November 1951."""
    return 1.2 + 0.76 * month


@figure("f9-08-who-had-what", size=(w(1), 3.3), aspect="equal",
        alt="A time line from November 1951 to April 1953 with two lanes, King's College London and Cambridge. Two red arrows"
            " go from London to Cambridge, one for the report and one for the photograph. In April 1953 a box spans both"
            " lanes: three papers.")
def who_had_what(c):
    c.view(0, 15.87, 0, 9.9)
    for y in (UP, LOW):
        c.segment((0.5, y), (at(17.8), y), color="ink", width=1.2)
        for m in range(18):
            c.segment((at(m), y - 0.07), (at(m), y + 0.07), color="muted", width=0.7)
    c.text((0.4, UP - 0.42), "\\strut King's College London", pos="right", size="footnotesize", color="mutedtext")
    c.text((0.4, LOW + 0.42), "\\strut Cambridge", pos="right", size="footnotesize", color="mutedtext")
    upper = [(0.65, 1.75, ["Nov 1951", "two forms,", "A and B"], 2.6), (6.15, 5.9, ["May 1952", "photographs", "49 and 51"], 2.6),
             (10.1, 8.9, ["Sept 1952", "report: turn", "of 34 \\AA"], 2.6), (15.3, 12.3, ["Feb 1953", "search for", "two chains"], 2.6)]
    for m, x, lines, wd in upper:
        box(c, x, 8.4, wd, 1.75, lines, color="muted")
        c.segment((x, 7.52), (at(m), UP), color="muted", width=0.8)
        c.circle((at(m), UP), 0.11, color="ink", width=0.8, fill="ink")
    box(c, 1.75, 1.45, 2.6, 1.75, ["Nov 1951", "first model:", "wrong"], color="muted")
    c.segment((1.75, 2.33), (at(0.85), LOW), color="muted", width=0.8)
    c.circle((at(0.85), LOW), 0.11, color="ink", width=0.8, fill="ink")
    c.segment((at(14.2), LOW), (at(16.2), LOW), color="muted", width=5)
    box(c, 11.9, 1.45, 3.4, 1.75, ["early 1953", "second model,", "with the pairs"], color="muted")
    c.segment((11.9, 2.33), (at(15.0), LOW - 0.1), color="muted", width=0.8)
    # the data that crossed
    c.path([(at(10.1), UP - 0.12), (at(14.25), LOW + 0.16)], color="accent", width=1.6, arrow="->")
    c.path([(at(15.07), UP), (at(15.07), LOW + 0.16)], color="accent", width=1.6, arrow="->")
    c.segment((at(14.95), LOW), (at(15.18), LOW), color="accent", width=5)
    words(c, 8.55, 4.75, ["report,", "by Perutz"], color="ink")
    words(c, at(15.07) - 0.95, 5.55, ["film, by", "Wilkins"], color="ink")
    box(c, at(17.8), (UP + LOW) / 2, 1.3, 3.6, ["25 Apr", "1953", "three", "papers"], color="ink")
