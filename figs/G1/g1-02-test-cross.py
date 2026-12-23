"""G1, Chapter 2, fig:test-cross. A test cross against a wrinkled rr partner. An RR plant gives all round offspring; an

Rr plant gives half round and half wrinkled. Any wrinkled offspring shows the unknown plant carried a hidden r.
"""

from _g1_02 import CODE, punnett, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-02-test-cross", size=(w(0.95), 2.8), aspect="equal",
        alt="Two Punnett squares side by side, each one row by two columns, for a test cross against an r r partner."
            " The left square is headed unknown is R R: its top labels are R and R, its side label r, and both cells"
            " read R r, round, shaded in the accent colour, with the note all round. The right square is headed"
            " unknown is R r: its top labels are R and r, its side label r, and the cells read R r, round, shaded, and"
            " r r, wrinkled, pale, with the note half round, half wrinkled, a one to one ratio.")
def test_cross(c):
    punnett(c, x0=0.9, ytop=2.7, cell=1.0,
            top=["R", "R"], side=["r"],
            contents=[["Rr", "Rr"]], shaded={(0, 0), (0, 1)})
    c.text((1.9, 3.35), "unknown is RR", pos="above", size="footnotesize")
    c.text((1.9, 1.3), "all round", pos="below", size="footnotesize", color="mutedtext")

    punnett(c, x0=5.4, ytop=2.7, cell=1.0,
            top=["R", "r"], side=["r"],
            contents=[["Rr", "rr"]], shaded={(0, 0)})
    c.text((6.4, 3.35), "unknown is Rr", pos="above", size="footnotesize")
    c.text((6.4, 1.3), "half round, half wrinkled", pos="below", size="footnotesize", color="mutedtext")
