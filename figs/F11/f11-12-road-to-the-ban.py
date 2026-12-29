"""F11, Chapter 12, fig:road-to-the-ban. Harm above the line, rules below it. Dates: the texts of the protocol and of the
treaties, the statement of 25 November 1969, the list of the United Nations, and the sources of the chapter."""

from _f11_12 import CODE, bent, box, mid, tint, w, words  # noqa: F401
from bhb.figlib import figure

Y = 1.95


def at(year):
    return 0.12 + (year - 1920) * 0.0457


@figure("f11-12-road-to-the-ban", size=(w(1), 3.1), aspect="equal",
        alt="A time line from 1920 to 2030. Above the line stand round marks with dark outlines for harm. A "
            "bar from the 1930s to 1945 reads: units in occupied China. A bar from 1961 to 1971 reads: "
            "herbicides over Viet Nam. A mark at 1992 reads: a party admits a breach. Below the line stand "
            "squares for rules: 1925 Geneva, no use. 1969 the United States gives it up. 1972 the treaty, "
            "no weapons. 1975 in force. 1976 the environment. 2001 talks on checking end.")
def road_to_the_ban(c):
    c.segment((0.0, Y), (5.27, Y), color="ink", width=1.2, arrow="->")
    for year in range(1920, 2021, 10):
        c.segment((at(year), Y), (at(year), Y + (0.07 if year % 20 == 0 else 0.04)), color="ink", width=0.9)
        if year % 20 == 0:
            c.text((at(year), Y + 0.16), str(year), pos="center", size="footnotesize")
    for a, b, lines in ((1933, 1945, ("units in", "occupied China")), (1961, 1971, ("herbicides", "over Viet Nam"))):
        c.rounded_rect(at(a), Y + 0.33, at(b), Y + 0.47, 0.07, color="ink", width=1.4, fill=tint("ink", 0.6))
        mid(c, (at(a) + at(b)) / 2, Y + 0.72, lines)
    c.circle((at(1992), Y + 0.4), 0.07, color="ink", width=1.4, fill=tint("ink", 0.6))
    mid(c, at(1992), Y + 0.72, ("a party admits", "a breach"))

    def rule(year, depth, lines, side, shift=0.0):
        x, y = at(year), Y - depth
        if shift:
            bent(c, [(x, Y), (x, Y - 0.08), (x + shift, Y - 0.3), (x + shift, y)])
        else:
            bent(c, [(x, Y), (x, y)])
        x += shift
        box(c, x - 0.05, y - 0.05, x + 0.05, y + 0.05, fill=tint("series5", 0.35))
        words(c, x + (0.07 if side == "right" else -0.07), y, lines, pos=side)

    rule(1925, 0.4, ("1925", "Geneva: no use"), "right")
    rule(1969, 0.85, ("1969, the United", "States gives it up"), "left")
    rule(1972, 1.3, ("1972, the treaty:", "no weapons"), "left")
    rule(1975, 1.65, "1975, in force", "right")
    rule(1976, 1.2, "1976, the environment", "right", 0.14)
    rule(2001, 0.4, ("2001, talks", "on checking end"), "right")
