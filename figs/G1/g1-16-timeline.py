"""G1, Chapter 16, fig:timeline. The chapter on one line, from Mendel's paper in 1866 to the Lysenko session of 1948.
The darker band, 1907 to 1945, is negative eugenics written into law and then into mass murder.
"""

from _g1_16 import CODE, w  # noqa: F401
from bhb.figlib import figure


# (year, text, y of the label centre); labels are staggered so the close late marks do not collide
MARKS = [
    (1866, "Mendel's paper", 1.4),
    (1883, "Galton: \"eugenics\"", 2.4),
    (1900, "Mendel rediscovered", 1.4),
    (1907, "first sterilisation law", -1.3),
    (1927, "Buck v. Bell", 2.4),
    (1933, "German law", -2.2),
    (1939, "euthanasia begins", -3.1),
    (1945, "Nazi programmes end", -4.0),
    (1948, "Lysenko bans genetics", 1.4),
]


@figure("g1-16-timeline", size=(w(1), 3.4), aspect="auto",
        alt="A horizontal time line from 1866 to 1948 with nine marks. 1866 Mendel's paper. 1883 Galton coins"
            " eugenics. 1900 Mendel's work rediscovered. 1907 Indiana passes the first sterilisation law. 1927 Buck v."
            " Bell. 1933 the German sterilisation law. 1939 the German euthanasia programme begins. 1945 the Nazi"
            " programmes end. 1948 the Lysenko session bans genetics in the Soviet Union. The first three marks are"
            " drawn as plain science; the marks from 1907 to 1945 are drawn in a darker band labelled negative"
            " eugenics in law; the 1948 mark stands apart, labelled genetics denied.")
def timeline(c):
    # the darker band of negative eugenics in law, 1907 to 1945
    c.region([(1907, -0.5), (1945, -0.5), (1945, 0.5), (1907, 0.5)], color="accent", k=0.86)
    c.text((1926, 0.0), "negative eugenics in law", pos="center", size="footnotesize", color="mutedtext")
    # the axis
    c.segment((1864, 0), (1951, 0), color="ink", width=1.0, arrow="->")
    for year, text, yc in MARKS:
        c.point((year, 0), color="ink", r=2.0)
        c.segment((year, 0), (year, yc * 0.82), color="muted", width=0.6)
        c.text((year, yc + 0.2), str(year), pos="center", size="footnotesize", math=False)
        c.text((year, yc - 0.18), text, pos="center", size="footnotesize", color="mutedtext")
    c.text((1875, 3.2), "science", pos="center", size="footnotesize", color="mutedtext")
    c.text((1948, -1.0), "genetics denied", pos="center", size="footnotesize", color="accent")
