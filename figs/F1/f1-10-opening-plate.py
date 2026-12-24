"""F1, Chapter 10, fig:opening-plate. A resting person gives off heat at about 100 watts, the same power as a bright

bulb, and a few small organs, led by the brain and the liver, spend most of it.
"""

from _f1_10 import CODE, bulb, person, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-10-opening-plate", size=(w(1), 2.7), aspect="auto",
        alt="On the left a person sits at rest with a soft glow, labelled about one hundred watts. On the right a"
            " bulb glows with the same label, and the words same power sit between them. Below, a small cut-away of"
            " the body shades the brain and the liver darkest, each about twenty watts, with a note that the brain is"
            " about one fiftieth of the body weight. A resting person gives off heat like a bright bulb, and a few"
            " small organs spend most of it.")
def opening_plate(c):
    # Top band: person equals bulb in power.
    person(c, 2.0, 4.6, s=0.95, glow=True)
    c.text((2.0, 3.0), "a resting person", pos="below", size="footnotesize")
    c.text((2.0, 2.55), "about 100 W", pos="below", size="footnotesize", color="mutedtext")

    c.text((5.4, 4.7), "same power", pos="above", size="footnotesize")
    c.segment((4.1, 4.4), (6.7, 4.4), color="muted", width=1.0)
    c.text((5.4, 4.3), "=", pos="below", size="footnotesize", color="mutedtext")

    bulb(c, 8.4, 4.7, s=0.8, glow=True)
    c.text((8.4, 3.0), "a bright bulb", pos="below", size="footnotesize")
    c.text((8.4, 2.55), "100 W", pos="below", size="footnotesize", color="mutedtext")

    # Bottom band: cut-away of the body with the costly organs shaded.
    bx, by = 11.3, 3.3
    c.circle((bx, by + 1.35), 0.5, color="ink", width=1.0, fill="white")          # head
    c.rounded_rect(bx - 0.7, by - 1.5, bx + 0.7, by + 0.85, 0.4, color="ink", width=1.0, fill="white")  # trunk
    c.circle((bx, by + 1.4), 0.26, color="ink", width=0.8, fill=tint("ink", 0.45))  # brain, dark
    c.circle((bx + 0.28, by + 0.35), 0.3, color="ink", width=0.8, fill=tint("ink", 0.45))  # liver, dark
    c.circle((bx - 0.3, by + 0.45), 0.2, color="ink", width=0.8, fill=tint("ink", 0.7))   # heart
    c.circle((bx - 0.15, by - 0.55), 0.16, color="ink", width=0.8, fill=tint("ink", 0.7))  # kidney
    c.circle((bx + 0.2, by - 0.55), 0.16, color="ink", width=0.8, fill=tint("ink", 0.7))   # kidney
    c.text((bx, by - 1.75), "brain and liver,", pos="below", size="footnotesize")
    c.text((bx, by - 2.2), "about 20 W each", pos="below", size="footnotesize")
    c.text((bx, by - 2.75), "brain is 1/50 of the weight", pos="below", size="footnotesize",
           color="mutedtext")
