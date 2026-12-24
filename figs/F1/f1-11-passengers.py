"""F1, Chapter 11, fig:passengers. Where the bacteria live. Almost all of them, about 38 trillion, are packed into

the colon; the skin, mouth, stomach and small intestine together hold only a few per cent. All of them weigh about
0.2 kilograms. Counts and mass from Sender, Fuchs and Milo [senderfuchs2016].
"""

from _f1_11 import CODE, body, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-11-passengers", size=(w(0.85), 2.6), aspect="auto",
        alt="A human body in outline with the gut inside. The large intestine, the colon, is shaded dark and"
            " labelled about thirty-eight trillion bacteria in about four tenths of a litre. The skin, mouth,"
            " stomach and small intestine are shaded faintly and labelled together only a few per cent. A box to the"
            " side reads total bacterial mass about zero point two kilograms. Almost all your bacteria live in one"
            " organ, the colon, and they weigh only about two hundred grams in all.")
def passengers(c):
    cx, cy = 22, 20
    body(c, cx, cy, s=6.0)

    # faint sites: mouth, stomach, small intestine
    c.circle((cx, cy + 10.5), 1.2, color="ink", width=0.7, fill=tint("ink", 0.92))      # mouth
    c.circle((cx - 1.6, cy + 3.5), 1.6, color="ink", width=0.7, fill=tint("ink", 0.92))  # stomach
    c.circle((cx + 0.5, cy - 0.5), 1.8, color="ink", width=0.7, fill=tint("ink", 0.92))  # small intestine

    # the colon, a dark inverted-U frame around the lower trunk
    c.path([(cx - 3.3, cy - 1.5), (cx - 3.3, cy + 1.8), (cx + 3.3, cy + 1.8), (cx + 3.3, cy - 1.5)],
           color="ink", width=3.4, closed=False)
    c.path([(cx - 3.3, cy - 1.5), (cx - 1.4, cy - 4.2)], color="ink", width=3.4)
    c.text((cx + 6, cy - 0.5), "colon", pos="right", size="footnotesize")

    c.text((40, cy + 8), "about 38 trillion bacteria", pos="right", size="footnotesize")
    c.text((40, cy + 4), "in about 0.4 litres of content", pos="right", size="footnotesize", color="mutedtext")
    c.text((40, cy - 2), "skin, mouth, stomach and", pos="right", size="footnotesize", color="mutedtext")
    c.text((40, cy - 5.5), "small intestine: a few per cent", pos="right", size="footnotesize", color="mutedtext")

    c.rounded_rect(40, cy - 15, 86, cy - 9, 0.8, color="ink", width=1.0, fill=tint("ink", 0.95))
    c.text((63, cy - 12), "total bacterial mass about 0.2 kg", pos="center", size="footnotesize")
