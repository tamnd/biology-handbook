"""C1, Chapter 7, fig:lab-strands (07-lab.md). A close view of the boundary in the glass: the pale onion liquid below,
the clear spirit above, and at the line between them white cloudy strings of DNA rising and tangling, some caught on a
wooden skewer being pulled up. The clumped DNA of many cells, not one molecule. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import DNA, SKIN

CODE = "C1"
CLOUD = tint(DNA, 0.62)


@figure("c1-07-lab-strands", size=(3.45, 2.8),
        alt="A close view of the boundary in the glass. Below, the pale onion liquid. Above, the clear spirit. At the "
            "line between them, white cloudy strings rise and tangle, some caught on a wooden skewer being pulled up.")
def lab_strands(c):
    c.polygon([(-2.3, -2.4), (2.3, -2.4), (2.3, 0.0), (-2.3, 0.0)], fill=tint(SKIN, 0.82), color=None)
    c.polygon([(-2.3, 0.0), (2.3, 0.0), (2.3, 2.6), (-2.3, 2.6)], fill=tint("water", 0.88), color=None)
    c.segment((-2.3, 0.0), (2.3, 0.0), color="muted", width=0.8, dash="dashed")
    c.segment((-2.3, -2.4), (-2.3, 2.6), color="muted", width=1.2)
    c.segment((2.3, -2.4), (2.3, 2.6), color="muted", width=1.2)
    rng = np.random.RandomState(3)
    for x0 in np.linspace(-1.7, 1.7, 7):          # white cloudy strings rising from the boundary
        pts = [(x0, -0.1)]
        x, y = x0, -0.1
        for _ in range(5):
            x += rng.uniform(-0.4, 0.4)
            y += rng.uniform(0.25, 0.5)
            pts.append((x, y))
        c.spline(pts, color=CLOUD, width=2.2)
    c.segment((1.9, 2.7), (0.1, 0.6), color=SKIN, width=2.6)      # the wooden skewer
    c.spline([(0.1, 0.6), (0.4, 1.0), (-0.1, 1.3), (0.3, 1.7)], color=CLOUD, width=2.6)
    c.text((-1.5, 2.1), "spirit", pos="center", color="muted", size="footnotesize")
    c.text((-1.2, -2.0), "onion liquid", pos="center", color="muted", size="footnotesize")
    c.text((0, 3.0), "white threads of DNA", pos="above")
