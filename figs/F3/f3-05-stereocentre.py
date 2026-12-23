"""F3, Chapter 5, fig:stereocentre. One carbon with four different groups is a stereocentre. Two bonds lie in the
plane of the page, one comes toward the reader on a wedge, and one goes back on a hashed wedge."""

from _f3_05 import hashed, w, wedge  # noqa: F401
from bhb.figlib import figure


@figure("f3-05-stereocentre", size=(w(0.6), 2.5),
        alt="A single central carbon with four bonds to four different groups, written W, X, Y and Z. Two bonds go up"
            " to the left and up to the right in the plane of the page. One bond comes toward the reader on a solid"
            " wedge, down to the left. One bond goes back on a hashed wedge, down to the right. A red dot marks the"
            " central carbon. A note reads four different groups.")
def stereocentre(c):
    o = (0.0, 0.1)
    ul, ur = (-0.95, 0.95), (0.95, 0.95)
    dl, dr = (-0.6, -1.05), (0.75, -0.9)
    c.segment(o, ul, color="ink", width=1.3)
    c.segment(o, ur, color="ink", width=1.3)
    wedge(c, o, dl)
    hashed(c, o, dr)
    c.circle(o, 0.08, fill="accent", color="accent", width=0.8)
    c.label(o, r"\mathrm{C}", pos="center")
    c.label(ul, r"\mathrm{W}", pos="above left")
    c.label(ur, r"\mathrm{X}", pos="above right")
    c.label(dl, r"\mathrm{Y}", pos="below left")
    c.label(dr, r"\mathrm{Z}", pos="below right")
    c.text((0.0, -1.55), "four different groups", pos="below")
