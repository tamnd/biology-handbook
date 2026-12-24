"""F1, Chapter 9, fig:ribosome-timeline. Building a protein against a clock. At 20 amino acids a second a 300-amino-acid

protein is finished at about 15 seconds. A short protein finishes sooner, a long one later. Time from est:translate.
"""

from _f1_09 import CODE, bead_chain, ribosome, w  # noqa: F401
from bhb.figlib import figure

X0, X1 = 1.4, 9.4          # the axis from 0 to 20 seconds
Y = 5.4


def tx(sec):
    return X0 + (X1 - X0) * sec / 20.0


@figure("f1-09-ribosome-timeline", size=(w(0.8), 2.4), aspect="auto",
        alt="A horizontal time bar from zero to twenty seconds, marked every five seconds. A ribosome sits at the left"
            " and a growing protein chain stretches along the bar as time passes, reaching its full length of three"
            " hundred amino acids at the fifteen-second mark, which is highlighted. Short notes under the bar read a"
            " short protein of one hundred amino acids finishes at about five seconds, and a long one of six hundred"
            " at about thirty seconds, off the end of the bar. The picture shows that a typical protein is built in"
            " about fifteen seconds.")
def ribosome_timeline(c):
    # the axis
    c.segment((X0, Y - 1.1), (X1 + 0.3, Y - 1.1), color="ink", width=1.0, arrow="->")
    for s in (0, 5, 10, 15, 20):
        c.tick((tx(s), Y - 1.1), (0, -1), length=0.18)
        c.text((tx(s), Y - 1.35), str(s), pos="below", size="footnotesize", color="mutedtext")
    c.text(((X0 + X1) / 2, Y - 1.9), "time (seconds)", pos="below", size="footnotesize", color="mutedtext")

    # the ribosome and the growing chain up to 15 seconds
    ribosome(c, X0 - 0.2, Y, 0.5)
    bead_chain(c, X0 + 0.5, Y, 9, (tx(15) - X0 - 0.5) / 9, 0.2)
    # highlight the 15-second finish
    c.segment((tx(15), Y - 1.1), (tx(15), Y + 0.9), color="ink", width=1.0, dash="dotted")
    c.text((tx(15), Y + 1.0), "300 aa done", pos="above", size="footnotesize")

    c.text((tx(5), Y - 0.45), "100 aa: about 5 s", pos="below", size="footnotesize", color="mutedtext")
    c.text((X1, Y + 0.3), "600 aa: about 30 s", pos="right", size="footnotesize", color="mutedtext")
