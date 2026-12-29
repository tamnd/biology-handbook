"""F11, Chapter 8, fig:mouse-face. The five places of the mouse scale, on a mouse that is well [@langford2010]."""

from _f11_08 import CODE, box, head_front, inch, mid, w, words  # noqa: F401
from bhb.figlib import figure


@figure("f11-08-mouse-face", size=(w(0.92), 2.75), aspect="equal",
        alt="The face of a calm mouse from the front, drawn large. Its eyes are open and round, its ears stand up and "
            "open to the front, its whiskers hang in a loose fan, its nose and cheeks are smooth. Five thin lines lead "
            "from the places to five words at the sides: eyes, wide open; nose, smooth; cheeks, flat; ears, round and "
            "forward; whiskers, loose. Below stands a small scale with three boxes: 0 not there, 1 a little, 2 easy to "
            "see.")
def mouse_face(c):
    inch(c)
    x, y, s = 2.45, 1.5, 1.45
    head_front(c, x, y, s)
    left = [("eyes:", "wide open", 1.72, (x - 0.315 * s, y + 0.02)),
            ("cheeks:", "flat", 1.05, (x - 0.24 * s, y - 0.25 * s))]
    right = [("ears: round", "and forward", 2.32, (x + 0.62 * s, y + 0.44 * s)),
             ("nose:", "smooth", 1.55, (x + 0.03, y - 0.36 * s)),
             ("whiskers:", "loose", 0.72, (x + 0.52 * s, y - 0.62 * s))]
    for a, b, h, to in left:
        words(c, 0.0, h + 0.0825, (a, b))
        c.segment((0.72, h), to, color="ink", width=0.8)
        c.circle(to, 0.022, color="ink", width=0.5, fill="white")
    for a, b, h, to in right:
        words(c, 4.1, h + 0.0825, (a, b))
        c.segment((4.05, h), to, color="ink", width=0.8)
        c.circle(to, 0.022, color="ink", width=0.5, fill="white")
    for k, name in enumerate(("not there", "a little", "easy to see")):
        a = 0.5 + 1.35 * k
        box(c, a, 0.02, a + 0.26, 0.28)
        mid(c, a + 0.13, 0.15, str(k))
        words(c, a + 0.32, 0.15, name)
