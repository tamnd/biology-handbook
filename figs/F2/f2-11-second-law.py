"""F2, Chapter 11, fig:second-law. The entropy of system and surroundings, and the total that must rise."""

from _f2_11 import CODE, heat_wave, w
from _f2_kit import lines
from bhb.figlib import figure, tint


@figure("f2-11-second-law", size=(w(0.9), 3.1),
        alt="A large box marked surroundings holds a smaller box marked system. Wavy heat arrows cross from the"
            " system into the surroundings, marked heat, minus delta H. On the system box a label reads change in"
            " system entropy, delta S system, which may be plus or minus. On the surroundings box a label reads"
            " change in surroundings entropy equals minus delta H over T. At the bottom a wide upward arrow is"
            " marked the total, delta S system plus delta S surroundings, must be greater than zero for a"
            " spontaneous change.")
def second_law(c):
    c.rounded_rect(0, 0, 4.6, 1.85, 0.08, width=1.1, fill=tint("energy", 0.9))
    c.text((0.12, 1.7), "surroundings", pos="right")
    c.rounded_rect(0.3, 0.28, 1.85, 1.4, 0.07, width=1.1, fill="white")
    c.text((1.075, 1.22), "system")
    c.label((1.075, 0.87), r"\Delta S_\mathrm{system}", pos="center")
    c.text((1.075, 0.55), "plus or minus", color="muted")
    for y in (1.12, 0.84, 0.56):
        heat_wave(c, (1.91, y), (2.55, y))
    c.text((2.65, 1.12), r"heat, $-\Delta H$", pos="right", color="energy")
    c.label((2.65, 0.62), r"\Delta S_\mathrm{surroundings} = -\frac{\Delta H}{T}", pos="right")
    c.polygon([(0.98, -0.7), (0.98, -0.34), (0.86, -0.34), (1.075, -0.08), (1.29, -0.34), (1.17, -0.34), (1.17, -0.7)],
              fill=tint("accent", 0.6), color="accent", width=1.0)
    c.text((1.45, -0.27), "the total must go up for a spontaneous change:", pos="right", color="accent")
    c.label((1.45, -0.55), r"\Delta S_\mathrm{system} + \Delta S_\mathrm{surroundings} > 0", pos="right", color="accent")
