"""G1, Chapter 4, fig:morgan-cross. Morgan's cross and its reciprocal, drawn as a strip of flies. Eye colour is shown
by the fly's eyes (filled for red, open for white), and sex by the glyph below each fly. The two reciprocal crosses
give different results: the mark of a gene on the X chromosome.
"""

from _g1_04 import CODE, fly, female, male, w  # noqa: F401
from bhb.figlib import figure


def one(c, x, y, eye, sex, s=0.8):
    fly(c, x, y, eye=eye, s=s)
    if sex == "female":
        female(c, x, y - 0.95, s=0.7)
    else:
        male(c, x, y - 0.95, s=0.7)


@figure("g1-04-morgan-cross", size=(w(1), 3.6), aspect="equal",
        alt="Two bands of fruit flies. The top band, the cross, reads left to right: a red-eyed female crossed with"
            " a white-eyed male, labelled P; an arrow to the first generation, a red-eyed female and a red-eyed"
            " male, labelled F1; an arrow to the second generation, a red-eyed female, a red-eyed male and a"
            " white-eyed male, labelled F2. No female in the second generation is white-eyed. The bottom band, the"
            " reciprocal cross, reads: a white-eyed female crossed with a red-eyed male, labelled P; an arrow to the"
            " first generation, a red-eyed female and a white-eyed male. Each fly has a glyph below it for its sex,"
            " a circle with a cross for a female and a circle with an arrow for a male. Red eyes are filled, white"
            " eyes are open.")
def morgan_cross(c):
    yt, yb = 6.6, 2.4
    gl = 0.95   # the generation label sits this far above the flies
    # ---- the cross ----
    c.text((0.5, 8.6), "the cross", pos="right", size="footnotesize")
    one(c, 1.0, yt, "red", "female")
    c.text((1.75, yt), "x", pos="center", size="footnotesize", color="mutedtext")
    one(c, 2.5, yt, "white", "male")
    c.text((1.75, yt + gl), "P", pos="above", size="footnotesize", color="mutedtext")
    c.arrow((3.3, yt), (4.2, yt), color="muted", width=0.9)
    one(c, 5.0, yt, "red", "female")
    one(c, 6.2, yt, "red", "male")
    c.text((5.6, yt + gl), "F1", pos="above", size="footnotesize", color="mutedtext")
    c.arrow((7.0, yt), (7.9, yt), color="muted", width=0.9)
    one(c, 8.7, yt, "red", "female")
    one(c, 9.9, yt, "red", "male")
    one(c, 11.1, yt, "white", "male")
    c.text((9.9, yt + gl), "F2", pos="above", size="footnotesize", color="mutedtext")
    # ---- the reciprocal cross ----
    c.text((0.5, 4.3), "the reciprocal cross", pos="right", size="footnotesize")
    one(c, 1.0, yb, "white", "female")
    c.text((1.75, yb), "x", pos="center", size="footnotesize", color="mutedtext")
    one(c, 2.5, yb, "red", "male")
    c.text((1.75, yb + gl), "P", pos="above", size="footnotesize", color="mutedtext")
    c.arrow((3.3, yb), (4.2, yb), color="muted", width=0.9)
    one(c, 5.0, yb, "red", "female")
    one(c, 6.2, yb, "white", "male")
    c.text((5.6, yb + gl), "F1", pos="above", size="footnotesize", color="mutedtext")
