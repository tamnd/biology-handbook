"""F3, Chapter 8, fig:inversion. One carbon turned inside out, drawn as an umbrella in the wind."""

from _f3_08 import CODE, umbrella, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Five panels in a row showing one carbon turning inside out, like an umbrella. Panel 1: a carbon with three"
       " bonds drawn as an open umbrella pointing left, and a leaving group L on a handle to the right; a nucleophile"
       " Nu sits far to the left. Panel 2: the Nu moves in from the left and the three ribs begin to flatten. Panel 3:"
       " the carbon is flat, its three bonds in a straight vertical line, Nu part bonded on the left and L part bonded"
       " on the right by dashed lines, labelled the flat transition state. Panel 4: the three ribs swing through to"
       " the right and L leaves. Panel 5: the umbrella is now open to the right, with Nu on the handle where L used to"
       " be, labelled the carbon is turned over. A note under the strip reads the cartoon shows the shape change, not"
       " the electrons; the two arrows are in the earlier figure.")

XS = [1.2, 3.1, 5.0, 6.9, 8.8]
CY = 1.65


@figure("f3-08-inversion", size=(w(1), 2.5), aspect="auto", alt=ALT)
def inversion(c):
    for x in XS[1:]:
        c.path([(x - 0.95, 0.55), (x - 0.95, 2.35)], color="light", width=0.6)

    # panel 1: open left, handle (L) right, Nu far left
    x = XS[0]
    umbrella(c, x, CY, direction=1)
    c.segment((x, CY), (x + 0.5, CY), color="ink", width=1.0)
    c.label((x + 0.62, CY), r"\mathrm{L}", pos="right", size="footnotesize", color="ink")
    c.label((x - 0.95, CY), r"\mathrm{Nu}", pos="left", size="footnotesize", color="accent")

    # panel 2: Nu moving in, ribs flattening
    x = XS[1]
    umbrella(c, x, CY, direction=1)
    c.segment((x, CY), (x + 0.5, CY), color="ink", width=1.0)
    c.label((x + 0.62, CY), r"\mathrm{L}", pos="right", size="footnotesize", color="ink")
    c.arrow((x - 0.9, CY), (x - 0.5, CY), color="accent", width=0.9)
    c.label((x - 0.95, CY + 0.35), r"\mathrm{Nu}", pos="center", size="footnotesize", color="accent")

    # panel 3: flat transition state
    x = XS[2]
    umbrella(c, x, CY, flat=True)
    c.segment((x - 0.55, CY), (x - 0.12, CY), color="accent", width=0.9, dash="dashed")
    c.segment((x + 0.12, CY), (x + 0.55, CY), color="ink", width=0.9, dash="dashed")
    c.label((x - 0.68, CY), r"\mathrm{Nu}", pos="left", size="footnotesize", color="accent")
    c.label((x + 0.62, CY), r"\mathrm{L}", pos="right", size="footnotesize", color="ink")
    c.text((x, CY - 0.85), "the flat transition state", pos="center", size="scriptsize", color="ink")

    # panel 4: ribs swung to the right, L leaving
    x = XS[3]
    umbrella(c, x, CY, direction=-1)
    c.label((x + 0.75, CY + 0.05), r"\mathrm{L^-}", pos="right", size="footnotesize", color="ink")
    c.arrow((x + 0.45, CY), (x + 0.75, CY + 0.3), color="mutedtext", width=0.8)

    # panel 5: open right, Nu on the handle where L was
    x = XS[4]
    umbrella(c, x, CY, direction=-1)
    c.segment((x, CY), (x - 0.5, CY), color="accent", width=1.0)
    c.label((x - 0.62, CY), r"\mathrm{Nu}", pos="left", size="footnotesize", color="accent")
    c.text((x, CY - 0.85), "the carbon is turned over", pos="center", size="scriptsize", color="accent")

    c.text((5.0, 0.35), "the cartoon shows the shape change, not the electrons",
           pos="center", size="footnotesize", color="mutedtext")
