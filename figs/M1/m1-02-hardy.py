"""M1, Chapter 2, fig:m1-02-hardy. Hardy's trial with egg white in a U-shaped tube (Hardy 1899)."""

import numpy as np
from _m1_02 import CODE, KIND, inch, say, sign  # noqa: F401
from bhb.figlib import BACK, tint
from bhb.figlib import figure


@figure("m1-02-hardy",
    size=(5.3, 3.05),
    alt="Three U-shaped tubes side by side, each with a minus pole in the left arm and a plus pole in the right "
    "arm. Panel a, a trace of acid: the cloud of particles has risen in the left arm, and the particle below "
    "has mostly plus signs. Panel b, nothing added: the cloud lies in the bend, and the particle has as many "
    "plus as minus signs. Panel c, a trace of alkali: the cloud has risen in the right arm, and the particle "
    "has mostly minus signs.")
def draw_hardy(c):
    inch(c)
    a, b, top = 0.26, 0.5, 1.25  # the inner and outer half widths of the tube and the height of its arms

    def band(x, left, right, **kw):
        """The space of the tube at the middle x, filled to the height `left` in one arm and `right` in the other."""
        t = np.linspace(np.pi, 2 * np.pi, 50)
        out = [(x - b, left)] + [(x + b * np.cos(s), b * np.sin(s)) for s in t] + [(x + b, right)]
        inn = [(x + a, right)] + [(x + a * np.cos(s), a * np.sin(s)) for s in t[::-1]] + [(x - a, left)]
        c.path(out + inn, closed=True, **kw)

    for i, (title, left, right, signs) in enumerate(
        (
            ("(a)~trace of acid", 0.85, 0.05, "++-+++"),
            ("(b)~nothing added", 0.35, 0.35, "+-+-+-"),
            ("(c)~trace of alkali", 0.05, 0.85, "--+---"),
        )
    ):
        x = 0.85 + 1.8 * i
        say(c, (x, top + 0.45), title)
        band(x, 1.08, 1.08, fill=tint("ink", 0.95), color=None, layer=BACK)
        band(x, left, right, fill=tint("ink", 0.68), color=None, layer=BACK)
        t = np.linspace(np.pi, 2 * np.pi, 50)
        for r in (a, b):
            c.path([(x - r, top)] + [(x + r * np.cos(s), r * np.sin(s)) for s in t] + [(x + r, top)], width=1.2)
        for d, s in ((-1, "-"), (1, "+")):
            m = x + d * (a + b) / 2
            c.segment((m, 0.93), (m, top + 0.03), width=2.0)
            sign(c, (m, top + 0.12), s, 0.085)
        # one particle
        c.circle((x, -0.95), 0.2, fill=tint("ink", 0.68), color="ink", width=0.8)
        for k, s in enumerate(signs):
            w = np.pi / 2 + k * np.pi / 3
            sign(c, (x + 0.2 * np.cos(w), -0.95 + 0.2 * np.sin(w)), s, 0.07)
    say(c, (2.65, 0.67), "cloud", pos="above", gap=0.02, size="small,align=center")
    c.segment((2.65, 0.65), (2.65, -0.36), color="ink", width=0.7)
    say(c, (0.55, -0.95), "particle", pos="left", gap=0)
