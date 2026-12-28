"""L5, Chapter 5, fig:l5-05-three-marks (01-list-before-you-look-it-up.md). Wings, feelers and eyes of a bee, a wasp and a hoverfly."""

from _l5_05 import CODE, face, head, honeybee, hoverfly, put, say, w, wasp  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.55
THREE = [("bee", honeybee, "bee", ["two pairs of wings", "long bent feelers", "hairy body"]),
         ("wasp", wasp, "wasp", ["two pairs of wings", "long feelers", "thin waist"]),
         ("hoverfly", hoverfly, "fly", ["one pair of wings", "short stubs", "large eyes, no waist"])]


@figure("l5-05-three-marks", size=(W, H), aspect="equal",
        alt="Three insects from above with their wings spread, and below each its head from the front. The bee: two pairs of wings, a hairy body, long bent feelers, an eye "
            "on each side of the head. The wasp: two pairs of wings, a thin waist, an almost bare banded body, long feelers. The hoverfly: one pair of wings, bands but no "
            "thin waist, large eyes that take up most of the head, and two short stubs for feelers.")
def three_marks(c):
    c.view(0, W, 0, H)
    d = W / 3
    for i, (name, insect, kind, marks) in enumerate(THREE):
        x = d * (i + 0.5)
        head(c, x, H - 0.11, name)
        insect(c, put(x, 2.52, 0.92), 1.1)
        face(c, put(x, 1.18, 0.62), kind, 0.9)
        for k, words in enumerate(marks):
            say(c, x, 0.57 - 0.20 * k, words)
        if i:
            c.segment((d * i, 0.10), (d * i, H - 0.10), color="muted", width=0.5)
