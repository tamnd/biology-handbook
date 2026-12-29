"""F7, Chapter 10, fig:f7-10-worm. The touch cells of the worm, and three pictures that belong together."""

import numpy as np
from _f7_10 import BLUE, CODE, DARK, GLOW, GREEN, TOUCH, Worm, card, inch, lines, say, touch  # noqa: F401
from bhb.figlib import BACK, figure, tint


@figure(
    "f7-10-worm",
    size=(5.29, 3.6),
    alt=(
        "Above, a worm from its left side with the head on the left. Six touch cells: ALM, a pair at the middle of the body, near the back; AVM, one cell in the front half, near the belly; PVM, one in the rear half, near the belly; "
        "PLM, a pair in the tail. A long fibre runs forward from each. Below, three dark pictures. Switch and GFP: the gut is dim and the touch cells shine. No GFP: the gut is dim and nothing else shows. GFP, no switch: the gut is dim and nothing else shows."
    ))
def worm(c):
    inch(c, 5.29, 3.6)
    w = Worm(c, 2.66, 2.46, 4.9, wave=0.045, fat=0.095)
    w.throat()
    touch(w, 0.06, GREEN, 1.4)
    v = w.on(0.54, -1.0)
    c.segment(v, (v[0], v[1] - 0.12), width=0.8)
    say(c, v[0], v[1] - 0.2, "egg opening")
    say(c, 0.28, w.on(0.02, 1)[1] + 0.3, "head")
    say(c, 5.0, w.on(0.99, 1)[1] - 0.3, "tail")
    for name, word, s, up in (("ALM", "ALM, a pair", 0.42, 1), ("PLM", "PLM, a pair", 0.925, 1), ("AVM", "AVM", 0.33, -1), ("PVM", "PVM", 0.66, -1)):
        cell = next(t for t in TOUCH if t[0] == name)
        p = w.on(cell[1], cell[2])
        q = w.on(s, up * 1.0)
        if name == "PLM":
            q = (q[0] - 0.12, q[1])
        e = (q[0], q[1] + up * 0.18)
        c.segment((p[0], p[1] + up * 0.06), e, width=0.7)
        say(c, e[0], e[1] + up * 0.09, word)
    for k, (word, lit) in enumerate((("switch and GFP", True), ("no GFP", False), ("GFP, no switch", False))):
        x0 = 0.06 + k * 1.75
        c.rounded_rect(x0, 0.36, x0 + 1.67, 1.2, 0.04, fill=DARK, color="ink", width=0.9, layer=BACK)
        s = Worm(c, x0 + 0.835, 0.78, 1.46, wave=0.06, fat=0.12, fill="#2A3A33", color="#8CA396", dark=True, width=0.7)
        if lit:
            touch(s, 0.03, GLOW, 1.0, edge=GLOW)
        say(c, x0 + 0.835, 0.17, word)
