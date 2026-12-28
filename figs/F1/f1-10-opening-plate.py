"""F1, Chapter 10, fig:opening-plate. A resting person gives off heat at about 100 watts, the same power as a bright
bulb, and a few small organs, led by the brain and the liver, spend most of it.
"""

from _f1_10 import CODE, bulb, person, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-10-opening-plate", size=(w(1), 2.35), aspect="equal",
        alt="On the left a person sits at rest with a soft glow, labelled about one hundred watts. On the right a"
            " bulb glows with the same label, and the words same power sit between them. Below, a small cut-away of"
            " the body shades the brain and the liver darkest, each about twenty watts, with a note that the brain is"
            " about one fiftieth of the body weight. A resting person gives off heat like a bright bulb, and a few"
            " small organs spend most of it.")
def opening_plate(c):
    # the unit of the canvas is one inch; first a person and a bulb, equal in power
    for x, name, power in ((0.72, "a resting person", "about 100 W"), (2.62, "a bright bulb", "100 W")):
        c.circle((x, 1.62), 0.66, color="muted", width=0.5)
        c.text((x, 0.76), "\\strut " + name, pos="center", size="footnotesize")
        c.text((x, 0.57), "\\strut " + power, pos="center", size="footnotesize", color="mutedtext")
    person(c, 0.72, 1.62, s=0.36)
    bulb(c, 2.62, 1.68, s=0.32, glow=False)
    c.text((1.67, 1.62), "$=$", pos="center", size="Large")
    c.text((1.67, 1.3), "\\strut same", pos="center", size="footnotesize")
    c.text((1.67, 1.12), "\\strut power", pos="center", size="footnotesize")
    # then a cut-away of the body with the costly organs shaded
    x, y, dark, pale = 4.05, 1.3, tint("ink", 0.45), tint("ink", 0.75)
    c.circle((x, y + 0.77), 0.24, color="ink", width=1.0, fill="white")
    c.rounded_rect(x - 0.36, y - 0.55, x + 0.36, y + 0.48, 0.16, color="ink", width=1.0, fill="white")
    c.circle((x, y + 0.8), 0.13, color="ink", width=0.8, fill=dark)               # brain
    c.circle((x + 0.13, y + 0.02), 0.15, color="ink", width=0.8, fill=dark)       # liver
    c.circle((x - 0.1, y + 0.29), 0.1, color="ink", width=0.8, fill=pale)         # heart
    for side in (-1, 1):
        c.circle((x + 0.12 * side, y - 0.3), 0.08, color="ink", width=0.8, fill=pale)     # kidneys
    for part, name in ((0.8, "brain"), (0.02, "liver")):
        c.segment((x + (0.13 if part > 0.5 else 0.28), y + part), (x + 0.5, y + part), color="muted", width=0.6)
        c.text((x + 0.53, y + part + 0.09), "\\strut " + name, pos="right", size="footnotesize", gap=0)
        c.text((x + 0.53, y + part - 0.09), "\\strut about 20 W", pos="right", size="footnotesize", gap=0)
    c.text((x, 0.57), "\\strut brain is 1/50 of the weight", pos="center", size="footnotesize", color="mutedtext")
