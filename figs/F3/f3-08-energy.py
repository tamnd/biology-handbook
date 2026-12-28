"""F3, Chapter 8, fig:f3-08-energy. One barrier on the one-step path, two barriers with the carbocation between them on
the two-step path."""

from _f3_kit import CODE, Part, frame, hill, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-08-energy", size=(5.02, 2.7),
        alt="Two energy graphs side by side, each with reaction progress on the horizontal axis and energy on the"
            " vertical axis. On the left, the one-step path: a single smooth hill from start up to one peak and"
            " down to product, the peak marked one transition state. On the right, the two-step path: the curve"
            " rises to a first high peak, falls into a dip, then rises to a second lower peak and falls to the"
            " product. The dip is marked carbocation, above the start and product but below both peaks. The first"
            " peak is drawn higher than the second and is marked the slow step. A note reads the one-step path"
            " climbs one hill; the two-step path climbs two, resting at the carbocation between them.")
def draw_energy(c):
    inch(c)
    for x, title in ((0.0, "one step"), (2.75, "two steps")):
        p = Part(c, (x, 0))
        frame(p, 2.15, 1.6, "reaction progress", "energy")
        p.text((1.3, 1.78), title, pos="center")
    p = Part(c, (0.15, 0))
    hill(p, [0, 0.95, 1.8], [0.5, 1.2, 0.3])
    p.text((0.95, 1.22), "one transition state", pos="above", color="accent")
    p.text((0.18, 0.44), "start", pos="below", gap=0)
    p.text((1.72, 0.25), "product", pos="below", gap=0)
    p = Part(c, (2.9, 0))
    hill(p, [0, 0.55, 1.02, 1.4, 1.85], [0.3, 1.3, 0.62, 0.95, 0.12])
    p.text((0.6, 1.32), "the slow step", pos="above", color="accent")
    p.point((1.02, 0.62), color="accent", r=2.8)
    p.text((0.98, 0.56), "carbocation", pos="below", gap=0, color="accent")
    lines(c, (2.5, -0.32), "the one-step path climbs one hill; the two-step path|climbs two, and rests at the carbocation between them",
          pos="below", gap=0, color="muted")
