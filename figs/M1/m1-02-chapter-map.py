"""M1, Chapter 2, fig:m1-02-chapter-map. The six stops of the chapter."""

import numpy as np
from _m1_02 import CODE, KIND, bead, chapter_map, f, inch, sign  # noqa: F401
from bhb.figlib import figure


@figure("m1-02-chapter-map",
    size=(5.3, 1.5),
    alt="A map with six numbered stops on a path. 1: one amino acid, a carbon with four bonds. 2: oily side chains, a"
    " drop. 3: polar and odd ones, an O H group beside a water molecule. 4: charged side chains, a plus and a minus"
    " sign. 5: counting the charge, a chain of beads with signs. 6: the point of no charge, a falling curve that"
    " crosses a line.")
def draw_chapter_map(c):
    inch(c)

    def carbon(p, color):
        for x, y in ((0, 0.24), (0.24, 0), (0, -0.24), (-0.24, 0)):
            p.segment((0.36 * x, 0.36 * y), (x, y), width=1.2)
        p.label((0, 0), r"\mathrm{C}", pos="center")

    def drop(p, color):
        t = np.linspace(0, 2 * np.pi, 80)
        x = 0.15 * np.sin(t) * np.sin(t / 2) ** 1.3
        y = 0.2 * np.cos(t)
        p.path(np.stack([x, y], axis=1), fill=KIND["oily"], color="ink", width=1.0, closed=True)

    def water(p, color):
        p.label((-0.17, 0.09), f("OH"), pos="center")
        p.segment((-0.03, 0.045), (0.06, 0.0), dash="dashed", width=0.9)
        o = np.array([0.13, -0.05])
        for d in ((0.07, -0.09), (0.1, 0.05)):
            p.segment(o, o + d, width=1.0)
            p.circle(o + d, 0.035, fill="white", color="ink", width=0.7)
        p.circle(o, 0.06, fill=KIND["polar"], color="ink", width=0.8)

    def signs(p, color):
        sign(p, (-0.13, 0.04), "+", 0.1)
        sign(p, (0.13, -0.04), "-", 0.1)

    def chain(p, color):
        xs = [-0.195, -0.065, 0.065, 0.195]
        p.segment((xs[0], -0.05), (xs[-1], -0.05), width=1.0)
        for x, a, s in zip(xs, "ADHK", "0-++", strict=True):
            p.circle((x, -0.05), 0.05, fill=KIND["oily" if a == "A" else "minus" if a == "D" else "plus"], width=0.7)
            if s != "0":
                sign(p, (x, 0.09), s, 0.05)

    def fall(p, color):
        x = np.linspace(-0.23, 0.23, 60)
        p.segment((-0.26, 0), (0.26, 0), color="muted", width=0.8)
        p.path(np.stack([x, -0.15 * np.tanh(9 * x)], axis=1), color="ink", width=1.4)
        p.point((0, 0), r=2.4)

    chapter_map(
        c,
        [
            ("1. One|amino acid", carbon),
            ("2. Oily|side chains", drop),
            ("3. Polar and|odd ones", water),
            ("4. Charged|side chains", signs),
            ("5. Counting|the charge", chain),
            ("6. The point of|no charge", fall),
        ],
        width=5.28,
        r=0.34,
        last="ink",
    )
