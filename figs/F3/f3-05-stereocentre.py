"""F3, Chapter 5, fig:f3-05-stereocentre. One carbon with four different groups."""

from _f3_05 import centre
from _f3_kit import CODE, Mol, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-05-stereocentre", size=(3.15, 2.0),
        alt="A single central carbon with four bonds to four different groups, written W, X, Y and Z. Two bonds"
            " go up to the left and up to the right in the plane of the page. One bond comes toward the reader on"
            " a solid wedge, down to the left. One bond goes back on a hashed wedge, down to the right. A red dot"
            " marks the central carbon. A note reads four different groups.")
def stereocentre(c):
    inch(c)
    m = Mol(c, (0, 0), "C 0,0; W C 145; X C 35; Y C -125 >; Z C -55 /", b=0.62, width=1.3)
    centre(m, "C", r=3.2)
    c.text((0, -0.75), "four different groups", pos="center")
