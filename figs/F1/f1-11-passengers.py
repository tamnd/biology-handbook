"""F1, Chapter 11, fig:passengers. Where the bacteria live. Almost all of them, about 38 trillion, are packed into
the colon; the skin, mouth, stomach and small intestine together hold only a few per cent. All of them weigh about
0.2 kilograms. Counts and mass from Sender, Fuchs and Milo [senderfuchs2016].
"""

from _f1_11 import CODE, trunk, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-11-passengers", size=(w(0.85), 2.3), aspect="equal",
        alt="A human body in outline with the gut drawn inside. The large intestine, the colon, is shaded dark"
            " and labelled about thirty-eight trillion bacteria in about four tenths of a litre. The mouth,"
            " stomach and small intestine are shaded faintly, and a label says that they and the skin together"
            " hold only a few per cent. A box to the side reads total bacterial mass about 0.2 kilograms. The"
            " picture shows that almost all the bacteria you carry live in one organ, the colon, and that they"
            " weigh only about two hundred grams in all.")
def passengers(c):
    # the unit of the canvas is one inch
    x, y, pale = 0.6, 0.1, tint("ink", 0.88)
    trunk(c, x, y)
    c.polygon([(x - 0.09, y + 1.66), (x + 0.09, y + 1.66), (x + 0.05, y + 1.6), (x - 0.05, y + 1.6)], color="ink",
              width=0.7, fill=pale)                                                     # the mouth
    c.spline([(x - 0.02, y + 1.24), (x + 0.14, y + 1.24), (x + 0.2, y + 1.06), (x + 0.06, y + 0.93), (x - 0.12, y + 0.96),
              (x - 0.02, y + 1.06)], closed=True, color="ink", width=0.7, fill=pale)    # the stomach
    c.spline([(x - 0.13, y + 0.62), (x + 0.13, y + 0.62), (x + 0.13, y + 0.53), (x - 0.13, y + 0.52), (x - 0.13, y + 0.43),
              (x + 0.11, y + 0.42), (x + 0.02, y + 0.34)], color=tint("ink", 0.7), width=3.0)     # the small intestine
    # the colon, with its label
    c.segment((x + 0.33, y + 0.7), (1.42, y + 1.72), color="muted", width=0.7)
    c.text((1.48, y + 1.78), "\\strut colon: about 38 trillion bacteria", pos="right", size="footnotesize", gap=0)
    c.text((1.48, y + 1.59), "\\strut in about 0.4 litres of content", pos="right", size="footnotesize",
           color="mutedtext", gap=0)
    c.text((1.48, y + 1.13), "\\strut skin, mouth, stomach and", pos="right", size="footnotesize", color="mutedtext",
           gap=0)
    c.text((1.48, y + 0.94), "\\strut small intestine: a few per cent", pos="right", size="footnotesize",
           color="mutedtext", gap=0)
    c.rounded_rect(1.48, y + 0.1, 4.3, y + 0.5, 0.06, color="ink", width=1.0, fill=tint("ink", 0.95))
    c.text((2.89, y + 0.3), "\\strut total bacterial mass about 0.2 kg", pos="center", size="footnotesize")
