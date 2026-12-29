"""F11, Chapter 12, fig:can-gio. The mangrove of Can Gio in hundredths. Numbers: V. N. Nam and co-workers (2003): 57 percent
destroyed; 30,385 hectares of forest about 25 years after planting began, 21,427 of them planted."""

from _f11_12 import CODE, tree, w, words  # noqa: F401
from bhb.figlib import figure

DESTROYED = 57
PLANTED = round(100 * 21427 / 30385)
D = 0.235


@figure("f11-12-can-gio", size=(w(1), 3.35), panels=2, aspect="equal",
        alt="Two panels, each with 100 small trees in ten rows of ten. (a) After the war: 57 of 100 trees are "
            "drawn as bare grey stems, destroyed, and 43 are green, left standing. (b) About 25 years after "
            "planting began: 71 of 100 trees are green with a square foot, planted by people, and 29 are "
            "green without it, grown again or left.")
def can_gio(a, b):
    for c, n in ((a, DESTROYED), (b, PLANTED)):
        c.view(0, 2.5, -0.15, 2.95)
        for k in range(100):
            i, j = k % 10, 9 - k // 10
            first = k < n
            tree(c, 0.19 + i * D, 0.6 + j * D, 0.87, bare=c is a and first, planted=c is b and first)
    tree(a, 0.19, 0.24, 1.0, bare=True)
    words(a, 0.29, 0.33, "57 destroyed")
    tree(a, 0.19, -0.03, 1.0)
    words(a, 0.29, 0.06, "43 left standing")
    tree(b, 0.19, 0.24, 1.0, planted=True)
    words(b, 0.29, 0.33, "71 planted by people")
    tree(b, 0.19, -0.03, 1.0)
    words(b, 0.29, 0.06, "29 grown again or left")
    a.caption = "after the war"
    b.caption = "about 25 years after planting began"
