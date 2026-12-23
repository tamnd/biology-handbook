"""F2, Chapter 11, fig:second-law. The entropy of system and surroundings, and the total that must rise."""

from _f2_11 import CODE, heat_wave, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-11-second-law", size=(w(0.9), 3.0), aspect="auto",
        alt="A large box marked surroundings holds a smaller box marked system. Wavy heat arrows cross from the"
            " system into the surroundings, marked heat, minus delta H. On the system box a label reads change in"
            " system entropy, delta S system, which may be plus or minus. On the surroundings box a label reads"
            " change in surroundings entropy equals minus delta H over T. At the bottom a wide upward arrow is"
            " marked the total, delta S system plus delta S surroundings, must be greater than zero for a"
            " spontaneous change.")
def second_law(c):
    # surroundings box
    c.rounded_rect(0.8, 0.95, 6.6, 3.3, 0.12, color="ink", width=1.0)
    c.text((1.0, 3.1), "surroundings", pos="right", size="footnotesize", color="ink")
    # system box inside
    c.rounded_rect(1.6, 1.5, 3.4, 2.75, 0.1, color="ink", width=0.9, fill="light")
    c.text((2.5, 2.5), "system", pos="center", size="footnotesize", color="ink")
    c.label((2.5, 2.05), r"\Delta S_\mathrm{system}", pos="center", size="footnotesize", color="ink")
    c.text((2.5, 1.72), "up or down", pos="center", size="footnotesize", color="mutedtext")
    # heat out of system into surroundings
    heat_wave(c, 3.4, 2.3, 4.4, 2.3, color="accent", amp=0.06)
    c.label((4.6, 2.5), r"-\Delta H", pos="right", size="footnotesize", color="accent")
    c.text((4.7, 2.15), "heat out", pos="right", size="footnotesize", color="accent")
    c.label((5.2, 1.4), r"\Delta S_\mathrm{surr} = -\dfrac{\Delta H}{T}", pos="center",
            size="footnotesize", color="ink")
    # total arrow below, pointing up: the total entropy rises
    c.arrow((3.5, 0.2), (3.5, 0.75), color="accent", width=1.0)
    c.label((3.7, 0.5), r"\Delta S_\mathrm{total} > 0", pos="right", size="footnotesize", color="accent")
    c.text((1.9, 0.45), "the total", pos="center", size="footnotesize", color="ink")
