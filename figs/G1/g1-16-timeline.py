"""G1, Chapter 16, fig:timeline. The chapter on one line, from Mendel's paper in 1866 to the Lysenko session of 1948.
The darker band, 1907 to 1945, is negative eugenics written into law and then into mass murder.
"""

from _g1_16 import CODE, w  # noqa: F401
from bhb.figlib import figure


# (year, text, y of the year, side of the leader on which the words stand)
MARKS = [
    (1866, "Mendel's paper", 1.1, "right"),
    (1883, "Galton: \u201ceugenics\u201d", 2.1, "right"),
    (1900, "Mendel rediscovered", 1.1, "right"),
    (1907, "first sterilisation law", -0.5, "left"),
    (1927, "Buck v. Bell", 1.1, "right"),
    (1933, "German law", -1.45, "left"),
    (1939, "euthanasia begins", -2.3, "left"),
    (1945, "Nazi programmes end", -3.15, "left"),
    (1948, "Lysenko bans genetics", 2.4, "left"),
]


def at(year):
    """The place of a year on the line."""
    return (year - 1864) / 8.5


@figure("g1-16-timeline", size=(w(1), 3.4), aspect="equal",
        alt="A horizontal time line from 1866 to 1948 with nine marks. 1866 Mendel's paper. 1883 Galton coins"
            " eugenics. 1900 Mendel's work rediscovered. 1907 Indiana passes the first sterilisation law. 1927 Buck v."
            " Bell. 1933 the German sterilisation law. 1939 the German euthanasia programme begins. 1945 the Nazi"
            " programmes end. 1948 the Lysenko session bans genetics in the Soviet Union. The first three marks are"
            " drawn as plain science; the marks from 1907 to 1945 are drawn in a darker band labelled negative"
            " eugenics in law; the 1948 mark stands apart, labelled genetics denied.")
def timeline(c):
    # the darker band of negative eugenics in law, 1907 to 1945
    c.region([(at(1907), -1.0), (at(1945), -1.0), (at(1945), 0.35), (at(1907), 0.35)], color="accent", k=0.86)
    c.text((at(1920), -0.35), "negative eugenics", pos="center", size="footnotesize", color="mutedtext")
    c.text((at(1920), -0.73), "in law", pos="center", size="footnotesize", color="mutedtext")
    # the axis
    c.segment((0, 0), (at(1953), 0), color="ink", width=1.0, arrow="->")
    for year, text, y, side in MARKS:
        x = at(year)
        dx = 0.1 if side == "right" else -0.1
        c.point((x, 0), color="ink", r=2.0)
        c.segment((x, 0), (x, y + 0.15 if y > 0 else y - 0.55), color="muted", width=0.7)
        c.text((x + dx, y), str(year), pos=side, size="footnotesize", math=False)
        c.text((x + dx, y - 0.38), text, pos=side, size="footnotesize", color="mutedtext")
    c.text((at(1875), -0.35), "science", pos="center", size="footnotesize", color="mutedtext")
    c.text((at(1948) - 0.1, 2.78), "genetics denied", pos="left", size="footnotesize", color="accent")
