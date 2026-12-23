"""F3, Chapter 13, fig:stacking. The flat aromatic rings stack up the helix and pair across it."""

from _f3_13 import CODE, aromatic_ring, fused_bicyclic, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A side view of a short stretch of DNA. Flat bars lie across the middle of the helix, one above the next,"
       " drawn edge-on so each looks like a thin plate, labelled the flat rings stack face to face. Two sugar-"
       "phosphate backbones run up the two sides as ribbons, joined to the ends of the bars. A small inset shows"
       " two bars in one plane joined at the centre by short dashed lines, labelled a pair held by hydrogen bonds."
       " A caption reads the flat aromatic rings stack up the helix and pair across it.")


@figure("f3-13-stacking", size=(w(0.9), 3.1), aspect="auto", alt=ALT)
def stacking(c):
    # two backbones as gentle ribbons
    left = [(1.3, 0.6), (1.0, 1.3), (1.3, 2.0), (1.0, 2.7)]
    right = [(3.5, 0.6), (3.8, 1.3), (3.5, 2.0), (3.8, 2.7)]
    c.spline(left, color="muted", width=1.6)
    c.spline(right, color="muted", width=1.6)

    # stacked flat bars
    ys = [0.75, 1.1, 1.45, 1.8, 2.15, 2.5]
    for i, y in enumerate(ys):
        xl = 1.15 + 0.12 * (0 if i % 2 else 1)
        xr = 3.55 - 0.12 * (0 if i % 2 else 1)
        c.path([(xl, y), (xr, y)], color="ink", width=2.2)
    c.text((2.35, 2.85), "the flat rings stack face to face", pos="center", size="scriptsize", color="ink")

    # inset: a pair in plane
    c.polygon([(4.7, 0.9), (6.9, 0.9), (6.9, 1.9), (4.7, 1.9)], color="light", width=0.8)
    fused_bicyclic(c, 5.0, 1.4, 0.2, color="ink", width=0.8)
    aromatic_ring(c, 6.4, 1.4, 0.19, color="ink", width=0.8)
    for dy in (0.1, -0.1):
        c.path([(5.7, 1.4 + dy), (6.2, 1.4 + dy)], color="muted", width=0.6, dash="dashed")
    c.text((5.8, 2.05), "a pair held by hydrogen bonds", pos="center", size="scriptsize", color="accent")

    c.text((3.3, 0.3), "the flat aromatic rings stack up the helix and pair across it",
           pos="center", size="footnotesize", color="ink")
