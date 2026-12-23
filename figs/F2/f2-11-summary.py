"""F2, Chapter 11, fig:summary. The chapter in one picture: entropy, free energy, coupling."""

from _f2_11 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-11-summary", size=(w(0.95), 2.7), aspect="auto",
        alt="Three panels. The left panel, entropy, shows a box split in two with dots spread across both halves and"
            " the relation S equals k log W. The middle panel, free energy, shows a downward arrow marked delta G"
            " equals delta H minus T delta S, negative, runs by itself. The right panel, coupling, shows a short"
            " upward arrow and a longer downward arrow joining into a single net downward arrow, marked ATP pays for"
            " the uphill step.")
def summary(c):
    # panel 1: entropy
    c.text((1.0, 2.55), "entropy", pos="center", size="footnotesize", color="ink")
    c.rounded_rect(0.45, 1.1, 1.55, 2.0, 0.04, color="ink", width=0.9, fill="light")
    c.segment((1.0, 1.1), (1.0, 2.0), color="muted", width=0.6, dash="dashed")
    for fx, fy in [(0.68, 1.75), (0.72, 1.35), (1.28, 1.7), (1.32, 1.4), (0.9, 1.55)]:
        c.point((fx, fy), color="ink", r=1.8)
    c.label((1.0, 0.65), r"S = k \ln W", pos="center", size="footnotesize", color="ink")

    # panel 2: free energy
    c.text((2.85, 2.55), "free energy", pos="center", size="footnotesize", color="ink")
    c.path([(2.4, 1.9), (3.3, 1.9)], color="ink", width=0.9)
    c.path([(2.4, 1.1), (3.3, 1.1)], color="ink", width=0.9)
    c.arrow((2.85, 1.9), (2.85, 1.1), color="accent", width=1.0)
    c.label((2.85, 0.65), r"\Delta G = \Delta H - T\Delta S", pos="center", size="footnotesize", color="ink")
    c.text((2.85, 0.33), "negative: runs", pos="center", size="footnotesize", color="mutedtext")

    # panel 3: coupling
    c.text((4.7, 2.55), "coupling", pos="center", size="footnotesize", color="ink")
    base = 1.5
    c.arrow((4.3, base), (4.3, base + 0.55), color="muted", width=0.9)       # uphill
    c.arrow((4.75, base + 0.3), (4.75, base - 0.75), color="accent", width=0.9)   # downhill ATP
    c.arrow((5.2, base), (5.2, base - 0.4), color="ink", width=1.0)          # net
    c.text((4.3, base + 0.75), "uphill", pos="center", size="footnotesize", color="mutedtext")
    c.text((4.75, base - 0.95), "ATP", pos="center", size="footnotesize", color="accent")
    c.text((5.2, base - 0.6), "net", pos="center", size="footnotesize", color="ink")
    c.text((4.7, 0.33), "ATP pays the step", pos="center", size="footnotesize", color="mutedtext")
