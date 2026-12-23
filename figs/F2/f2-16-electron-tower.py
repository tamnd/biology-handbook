"""F2, Chapter 16, fig:electron-tower. The respiratory chain as a staircase: electrons from food fall step by step
to oxygen, and the fall drives the making of ATP."""

from _f2_16 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-16-electron-tower", size=(w(1), 3.0), aspect="auto",
        alt="A descending staircase from upper left to lower right, with energy up the side. At the top left, a step"
            " labelled NADH holds high-energy electrons. The electrons fall down three large steps, each marked pumps"
            " protons, to reach the bottom right, where oxygen takes them and becomes water. A down arrow beside each"
            " step is labelled energy released. A bracket on the right spans the whole drop and reads about 1.1 volts"
            " of pull from NADH to oxygen. A line below reads the energy of the fall pumps protons across a membrane,"
            " and the protons flowing back make ATP.")
def electron_tower(c):
    # the staircase: (x, y) corners, high left to low right
    pts = [(0.6, 5.2), (2.2, 5.2), (2.2, 3.9), (4.2, 3.9), (4.2, 2.6), (6.2, 2.6), (6.2, 1.3), (8.2, 1.3)]
    c.polyline(pts, color="ink", width=1.4)

    c.text((1.4, 5.5), "NADH", pos="above", size="footnotesize", color="accent")
    c.text((1.4, 5.0), "high-energy electrons", pos="below", size="footnotesize", color="mutedtext")
    c.text((8.2, 1.55), r"\mathrm{O_2} \rightarrow \mathrm{H_2O}", pos="above", size="footnotesize", color="ink",
           math=True)
    c.text((8.2, 1.1), "low energy", pos="below", size="footnotesize", color="mutedtext")

    for x, y in [(2.2, 3.9), (4.2, 2.6), (6.2, 1.3)]:
        c.arrow((x, y + 1.25), (x, y + 0.1), color="muted", width=1.0)
        c.text((x + 0.1, y + 0.7), "pumps", pos="right", size="footnotesize", color="mutedtext")
        c.text((x + 0.1, y + 0.4), "protons", pos="right", size="footnotesize", color="mutedtext")

    c.brace((9.0, 1.3), (9.0, 5.2), label=r"\text{about }1.1\ \mathrm{V}", color="accent")

    c.text((4.5, 0.4), "the fall pumps protons across a membrane; their flow back makes ATP",
           pos="center", size="footnotesize", color="mutedtext")
