"""F3, Chapter 12, fig:carbon-building. Acetyl-CoA builds a fat and feeds the citric acid cycle."""

from _f3_12 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two paths from a central acetyl-CoA, drawn as a two-carbon unit on a coenzyme A block. The path to the left is"
       " labelled build a fat: the two-carbon unit joins a growing chain by a Claisen condensation, and a small loop"
       " shows the step repeating to give a long sixteen-carbon chain, palmitate. The path to the right is labelled"
       " burn the carbon: the two-carbon unit joins a four-carbon oxaloacetate by an aldol-type addition to make a"
       " six-carbon citrate, the first step of the citric acid cycle. A note reads one activated two-carbon unit,"
       " joined carbon to carbon, builds fats and feeds the citric acid cycle.")


def _unit(c, x, y, label, math=True):
    c.rounded_rect(x - 0.45, y - 0.22, x + 0.45, y + 0.22, 0.08, color="ink", width=0.8, fill="light")
    if math:
        c.label((x, y), label, pos="center", size="footnotesize", color="ink")
    else:
        c.text((x, y), label, pos="center", size="footnotesize", color="ink")


@figure("f3-12-carbon-building", size=(w(0.95), 2.8), aspect="auto", alt=ALT)
def carbon_building(c):
    # central acetyl-CoA
    cx, cy = 2.9, 1.9
    c.text((cx, cy + 0.6), "acetyl-CoA", pos="center", size="footnotesize", color="accent")
    c.text((cx, cy + 0.38), "a two-carbon unit", pos="center", size="scriptsize", color="mutedtext")
    _unit(c, cx, cy, r"\mathrm{C_2{-}CoA}")

    # left path: build a fat
    c.arrow((cx - 0.5, cy - 0.1), (1.3, 1.15), color="muted", width=0.8)
    c.text((1.6, 1.5), "build a fat", pos="center", size="footnotesize", color="ink")
    _unit(c, 1.1, 0.85, "Claisen", math=False)
    c.spline([(0.75, 0.6), (0.5, 0.85), (0.75, 1.1)], color="accent", width=0.8, arrow="->")
    c.text((0.75, 0.3), "again and again", pos="center", size="scriptsize", color="mutedtext")
    c.arrow((1.55, 0.85), (2.1, 0.85), color="muted", width=0.8)
    c.text((2.65, 0.85), "palmitate, 16 C", pos="left", size="footnotesize", color="ink")
    c.path([(2.1, 0.78), (3.0, 0.78)], color="ink", width=1.2)

    # right path: burn the carbon
    c.arrow((cx + 0.5, cy - 0.1), (4.5, 1.15), color="muted", width=0.8)
    c.text((4.4, 1.5), "burn the carbon", pos="center", size="footnotesize", color="ink")
    _unit(c, 4.7, 0.85, r"\mathrm{C_4}")
    c.text((4.7, 0.45), "oxaloacetate", pos="center", size="scriptsize", color="mutedtext")
    c.arrow((5.2, 0.85), (5.6, 0.85), color="muted", width=0.8)
    c.text((5.9, 0.85), "citrate, 6 C", pos="left", size="footnotesize", color="ink")
    c.text((5.6, 0.45), "citric acid cycle", pos="left", size="scriptsize", color="mutedtext")

    # note
    c.text((3.4, 0.0), "one activated two-carbon unit, joined carbon to carbon,", pos="center",
           size="footnotesize", color="ink")
    c.text((3.4, -0.22), "builds fats and feeds the citric acid cycle", pos="center", size="footnotesize",
           color="mutedtext")
