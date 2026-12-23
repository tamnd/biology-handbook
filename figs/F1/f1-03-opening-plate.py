"""F1, Chapter 3, fig:opening-plate. The back of an envelope with Fermi's piano-tuner guess worked as a chain of
factors, the last line ringed.
"""

from _f1_03 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-03-opening-plate", size=(w(1.0), 3.3), aspect="auto",
        alt="The back of an envelope with a worked guess on it, written as a chain of factors. It reads: three million"
            " people in the city, divided by three people to a home, gives a million homes; one home in thirty has a"
            " piano, giving thirty thousand pianos; one tuner keeps a thousand pianos in a year, giving about thirty"
            " tuners. The last line is ringed: about thirty piano tuners. No measurement was taken; only guesses were"
            " multiplied.")
def opening_plate(c):
    # the envelope
    c.rounded_rect(0.0, 0.0, 10.0, 6.0, r=0.1, color="ink")
    c.polyline([(0.0, 6.0), (5.0, 3.2), (10.0, 6.0)], color="muted", width=0.8)
    # the chain of factors
    lines = [
        (5.2, "$3\\times10^{6}$ people in the city"),
        (4.3, "$\\div\\ 3$ people to a home $=10^{6}$ homes"),
        (3.4, "$\\times\\ \\tfrac{1}{30}$ with a piano $=3\\times10^{4}$ pianos"),
        (2.5, "$\\div\\ 1000$ pianos a tuner keeps"),
    ]
    for y, words in lines:
        c.text((0.7, y), words, pos="right", size="small", color="ink")
    # the ringed answer
    c.text((2.6, 1.3), "$\\approx 30$ piano tuners", pos="center", size="normalsize", color="accent")
    c.circle((2.6, 1.3), 2.2, color="accent")
    c.text((7.6, 1.0), "no measurement,\nonly guesses", pos="center", size="footnotesize", color="muted")
