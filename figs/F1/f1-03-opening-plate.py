"""F1, Chapter 3, fig:opening-plate. The back of an envelope with Fermi's piano-tuner guess worked as a chain of
factors, the last line ringed.
"""

from _f1_03 import CODE, w  # noqa: F401
from math import cos, radians, sin

from bhb.figlib import figure


@figure("f1-03-opening-plate", size=(w(1.0), 3.3), aspect="equal",
        alt="The back of an envelope with a worked guess on it, written as a chain of factors. It reads: three million"
            " people in the city, divided by three people to a home, gives a million homes; one home in thirty has a"
            " piano, giving thirty thousand pianos; one tuner keeps a thousand pianos in a year, giving about thirty"
            " tuners. The last line is ringed: about thirty piano tuners. No measurement was taken; only guesses were"
            " multiplied.")
def opening_plate(c):
    # the envelope, with its flap; the unit of the canvas is one inch
    c.rounded_rect(0.0, 0.0, 5.2, 3.2, r=0.05, color="ink", width=1.1)
    c.path([(0.02, 3.18), (2.6, 2.3), (5.18, 3.18)], color="muted", width=0.9)
    # the chain of factors
    lines = ["$3\\times10^{6}$ people in the city",
             "$\\div\\ 3$ people to a home $=10^{6}$ homes",
             "$\\times\\ \\tfrac{1}{30}$ with a piano $=3\\times10^{4}$ pianos",
             "$\\div\\ 1000$ pianos a tuner keeps"]
    for i, words in enumerate(lines):
        c.text((0.3, 2.06 - 0.31 * i), "\\strut " + words, pos="right", size="small", gap=0)
    # the answer, ringed by hand
    c.text((1.4, 0.5), "$\\approx 30$ piano tuners", size="normalsize", color="accent")
    ring = [(1.4 + 1.2 * cos(radians(t)), 0.5 + 0.3 * sin(radians(t))) for t in range(0, 360, 15)]
    c.path(ring, closed=True, color="accent", width=1.1)
    c.text((4.0, 0.59), "\\strut no measurement,", size="footnotesize", color="mutedtext")
    c.text((4.0, 0.42), "\\strut only guesses", size="footnotesize", color="mutedtext")
