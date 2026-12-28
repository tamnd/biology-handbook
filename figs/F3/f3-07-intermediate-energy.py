"""F3, Chapter 7, fig:f3-07-intermediate-energy. One barrier in a one-step mechanism; two barriers with a dip between
them in a two-step mechanism."""

from _f3_07 import two_peaks
from _f3_kit import CODE, Part, frame, hill, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-07-intermediate-energy", size=(5.02, 2.6),
        alt="Two energy graphs side by side, each with the reaction progress on the horizontal axis and energy on"
            " the vertical axis. On the left, a one-step mechanism: a single smooth hill from the starting"
            " materials up to one peak and down to the products, the peak marked the barrier. On the right, a"
            " two-step mechanism: the curve rises to a first peak, falls into a dip, then rises to a second peak"
            " and falls to the products. The dip is marked the reactive intermediate, above the start and the"
            " product but below both peaks. The first peak is drawn higher than the second. A note reads the"
            " intermediate rests in the dip; it does not last because the peaks on each side are easy to cross.")
def intermediate_energy(c):
    inch(c)
    for x, title in ((0.0, "one step"), (2.75, "two steps")):
        p = Part(c, (x, 0))
        frame(p, 2.15, 1.55, "progress", "energy")
        p.text((1.2, 1.72), title, pos="center")
    p = Part(c, (0.15, 0))
    hill(p, [0, 0.95, 1.8], [0.5, 1.2, 0.3])
    p.text((0.95, 1.22), "the barrier", pos="above", color="accent")
    p.text((0.18, 0.44), "start", pos="below", gap=0)
    p.text((1.72, 0.25), "product", pos="below", gap=0)
    p = Part(c, (2.9, 0))
    q = two_peaks(p, 1.8, 1.3, 0.42)
    p.point(q, color="accent", r=2.8)
    lines(p, q + (0, -0.05), "the|intermediate", pos="below", gap=0, color="accent")
    lines(c, (2.5, -0.3), "the intermediate rests in the dip; it does not last,|because the peaks on each side are easy to cross", pos="below",
          gap=0, color="muted")
