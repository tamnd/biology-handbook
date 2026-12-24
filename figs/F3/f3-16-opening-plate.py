"""F3, Chapter 16, fig:opening-plate. One unknown at the centre, four charts around it."""

from _f3_16 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A plate built around a small glass vial of colourless liquid at the centre, labelled only with a question"
       " mark. Four arrows run out to four charts. The first chart is a mass spectrum, a row of vertical lines on an"
       " axis marked mass over charge, with the tallest line and one far to the right ringed. The second is an"
       " infrared spectrum, a trace that dips at a few places on an axis marked wavenumber, with a sharp dip ringed"
       " and labelled a carbonyl. The third is a nuclear magnetic resonance spectrum, a few groups of peaks on an"
       " axis marked parts per million, with a triplet and a quartet ringed. The fourth is a thin column with"
       " coloured bands sliding down it, labelled a mixture separated. A caption reads four questions for an unknown:"
       " how heavy, which groups, what skeleton, and is it pure.")


def mini_ms(c, cx, cy):
    y = cy - 0.5
    c.path([(cx - 1.0, y), (cx + 1.0, y)], color="ink", width=0.6, arrow="->")
    heights = [(-0.7, 0.4), (-0.3, 0.7), (0.0, 1.0), (0.4, 0.45), (0.8, 0.3)]
    for dx, h in heights:
        c.segment((cx + dx, y), (cx + dx, y + h), color="ink", width=1.0)
    c.circle((cx, y + 1.0), 0.12, color="accent", width=0.8)
    c.circle((cx + 0.8, y + 0.3), 0.12, color="accent", width=0.8)
    c.label((cx + 1.0, y), r"m/z", pos="below right", size="scriptsize", gap=2)
    c.text((cx, cy + 0.85), "mass", pos="center", size="scriptsize", color="ink")


def mini_ir(c, cx, cy):
    y = cy + 0.5
    c.path([(cx - 1.0, y), (cx + 1.0, y)], color="ink", width=0.9)
    c.path([(cx - 0.35, y), (cx - 0.1, y - 0.6), (cx + 0.1, y - 0.6), (cx + 0.35, y)], color="ink", width=0.9)
    c.path([(cx + 0.55, y), (cx + 0.65, y - 0.3), (cx + 0.75, y)], color="ink", width=0.9)
    c.circle((cx, y - 0.5), 0.2, color="accent", width=0.8)
    c.text((cx, y - 0.75), "carbonyl", pos="below", size="scriptsize", color="accent")
    c.label((cx + 1.0, y - 0.9), r"\text{wavenumber}", pos="below", size="scriptsize", gap=2)
    c.text((cx, cy + 0.9), "infrared", pos="center", size="scriptsize", color="ink")


def mini_nmr(c, cx, cy):
    y = cy - 0.5
    c.path([(cx - 1.0, y), (cx + 1.0, y)], color="ink", width=0.6, arrow="->")
    for dx in (-0.7, -0.6, -0.5):
        c.segment((cx + dx, y), (cx + dx, y + 0.8), color="ink", width=0.9)
    for dx in (0.4, 0.5, 0.6, 0.7):
        c.segment((cx + dx, y), (cx + dx, y + 0.9), color="ink", width=0.9)
    c.circle((cx - 0.6, y + 0.4), 0.28, color="accent", width=0.8)
    c.circle((cx + 0.55, y + 0.45), 0.3, color="accent", width=0.8)
    c.label((cx + 1.0, y), r"\mathrm{ppm}", pos="below right", size="scriptsize", gap=2)
    c.text((cx, cy + 0.85), "nuclear magnetic resonance", pos="center", size="scriptsize", color="ink")


def mini_column(c, cx, cy):
    c.path([(cx - 0.3, cy + 0.6), (cx - 0.3, cy - 0.6), (cx + 0.3, cy - 0.6), (cx + 0.3, cy + 0.6)],
           color="muted", width=1.0)
    for dy, col in ((0.3, "plastid"), (0.0, "rna"), (-0.3, "accent")):
        c.region([(cx - 0.3, cy + dy - 0.06), (cx + 0.3, cy + dy - 0.06),
                  (cx + 0.3, cy + dy + 0.06), (cx - 0.3, cy + dy + 0.06)], color=col, k=0.6)
    c.text((cx, cy + 0.85), "a mixture separated", pos="center", size="scriptsize", color="ink")


@figure("f3-16-opening-plate", size=(w(1), 3.4), aspect="auto", alt=ALT)
def opening_plate(c):
    # the vial at the centre
    c.rounded_rect(4.78, 2.5, 5.22, 3.4, 0.1, color="ink", width=1.1)
    c.segment((4.86, 3.4), (4.86, 3.55), color="ink", width=1.1)
    c.segment((5.14, 3.4), (5.14, 3.55), color="ink", width=1.1)
    c.region([(4.78, 2.5), (5.22, 2.5), (5.22, 3.0), (4.78, 3.0)], color="water", k=0.7)
    c.text((5.0, 2.95), "?", pos="center", size="normalsize", color="accent")
    # four arrows from the vial to the four charts
    c.arrow((4.6, 3.3), (3.1, 4.3), color="muted", width=0.8)
    c.arrow((5.4, 3.3), (6.9, 4.3), color="muted", width=0.8)
    c.arrow((4.6, 2.6), (3.1, 1.7), color="muted", width=0.8)
    c.arrow((5.4, 2.6), (6.9, 1.7), color="muted", width=0.8)
    mini_ms(c, 1.9, 4.6)
    mini_ir(c, 8.1, 4.6)
    mini_nmr(c, 1.9, 1.4)
    mini_column(c, 8.1, 1.4)
    c.text((5.0, 0.12),
           "four questions for an unknown: how heavy, which groups, what skeleton, and is it pure",
           pos="center", size="footnotesize", color="ink")
