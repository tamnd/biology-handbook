"""F1, Chapter 9, fig:ribosome-timeline. Building a protein against a clock. At 20 amino acids a second a 300-amino-acid
protein is finished at about 15 seconds. A short protein finishes sooner, a long one later. Time from est:translate.
"""

from _f1_09 import CODE, bead_chain, ribosome, w  # noqa: F401
from bhb.figlib import figure


def tx(sec):
    """The place of a time in seconds on the axis, in inches."""
    return 0.55 + 0.12 * sec


@figure("f1-09-ribosome-timeline", size=(w(0.8), 1.6), aspect="equal",
        alt="A horizontal time bar from zero to twenty seconds, marked every five seconds. A ribosome sits at"
            " the left and a growing protein chain stretches along the bar as time passes, reaching its full"
            " length of three hundred amino acids at the fifteen-second mark, which is highlighted. Each bead of"
            " the chain is one second of work. Another mark shows that a short protein of one hundred amino"
            " acids is done at five seconds, and a note at the right says that a long one of six hundred takes"
            " about thirty seconds, off the end of the bar. The picture shows that a typical protein is built in"
            " about fifteen seconds.")
def ribosome_timeline(c):
    # the unit of the canvas is one inch
    c.segment((tx(0), 0.6), (tx(21.5), 0.6), color="ink", width=1.0, arrow="->")
    for s in (0, 5, 10, 15, 20):
        c.tick((tx(s), 0.6), (0, -1), length=4)
        c.text((tx(s), 0.41), str(s), pos="center", size="footnotesize", color="mutedtext")
    c.text((tx(10), 0.17), "\\strut time (seconds)", pos="center", size="footnotesize", color="mutedtext")
    # the ribosome and the growing chain up to 15 seconds: one bead is one second, 20 amino acids
    for s in (5, 15):
        c.segment((tx(s), 0.6), (tx(s), 1.3), color="muted", width=0.8, dash="dotted")
    ribosome(c, 0.36, 0.89, 0.15, fill="light")
    bead_chain(c, tx(0.5), 0.9, 15, 0.12, 0.054)
    c.text((tx(5), 1.42), "\\strut 100 aa done", pos="center", size="footnotesize", color="mutedtext")
    c.text((tx(15), 1.42), "\\strut 300 aa done", pos="center", size="footnotesize")
    c.text((3.7, 1.0), "\\strut 600 aa:", pos="center", size="footnotesize", color="mutedtext")
    c.text((3.7, 0.82), "\\strut about 30 s", pos="center", size="footnotesize", color="mutedtext")
