"""F2, Chapter 10, fig:peanut-burn. The home calorimeter for a peanut."""

from _f2_10 import CODE, flame, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-10-peanut-burn", size=(w(0.75), 3.2), aspect="auto",
        alt="The set-up for burning a peanut. An empty drinks can hangs by a wire from a stand, with a measured mass"
            " of water inside and a thermometer dipping in from the top. Below the can, a peanut is held on a bent"
            " pin stuck in a cork on a metal tray. The peanut burns with a flame that reaches up to the base of the"
            " can. An adult hand with a long lighter is shown to one side, marked adult lights the flame.")
def peanut_burn(c):
    # the stand
    c.segment((0.6, 0.3), (0.6, 4.2), color="ink", width=1.0)
    c.segment((0.3, 0.3), (1.6, 0.3), color="ink", width=1.0)
    c.segment((0.6, 4.2), (2.4, 4.2), color="ink", width=0.9)
    # the hanging can
    c.segment((2.4, 4.2), (2.4, 3.3), color="muted", width=0.7)
    c.rounded_rect(1.7, 1.9, 3.1, 3.3, 0.1, color="ink", width=1.0)
    c.region([(1.8, 2.0), (3.0, 2.0), (3.0, 3.0), (1.8, 3.0)], color="muted", k=0.72)
    # thermometer
    c.segment((2.6, 3.9), (2.6, 2.2), color="ink", width=0.8)
    c.point((2.6, 2.2), color="accent", r=2.0)
    # the peanut on a pin in a cork on a tray
    c.segment((2.4, 0.5), (2.4, 1.1), color="ink", width=0.8)
    c.circle((2.4, 1.2), 0.1, color="ink", width=0.9, fill="muted")
    flame(c, 2.4, 1.3, s=0.3)
    c.rounded_rect(2.1, 0.35, 2.7, 0.5, 0.04, color="ink", width=0.7, fill="muted")
    c.path([(1.4, 0.3), (3.4, 0.3)], color="ink", width=1.2)
    c.text((3.7, 2.5), "water", pos="right", size="footnotesize", color="mutedtext")
    c.text((2.4, 0.08), "adult lights the flame", pos="center", size="footnotesize", color="ink")
