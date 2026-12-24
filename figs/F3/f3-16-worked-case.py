"""F3, Chapter 16, fig:worked-case. Four charts around the structure of the unknown, acetic acid."""

from _f3_16 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Four small charts around a single drawn structure. Top left, a chromatogram showing one band, labelled pure,"
       " one compound. Top right, a mass spectrum with a molecular ion at 60 and a base peak at 43, the gap of 17"
       " labelled lost O-H. Bottom left, an infrared spectrum with a sharp dip at 1715 labelled C=O and a broad hill"
       " near 3000 labelled acid O-H. Bottom right, a nuclear magnetic resonance spectrum with a singlet near 11"
       " labelled O-H, area 1, and a singlet near 2.1 labelled CH3, area 3. In the centre the structure of acetic"
       " acid, CH3-COOH, with an arrow from each chart pointing to the part it named. A caption reads the four charts"
       " together name the unknown as acetic acid.")


def chromatogram(c, cx, cy):
    y = cy - 0.4
    c.path([(cx - 0.9, y), (cx + 0.9, y)], color="ink", width=0.6, arrow="->")
    c.spline([(cx - 0.3, y), (cx, y + 0.8), (cx + 0.3, y)], color="ink", width=1.0)
    c.text((cx, cy + 0.7), "pure, one compound", pos="center", size="scriptsize", color="ink")


def ms(c, cx, cy):
    y = cy - 0.4
    c.path([(cx - 0.9, y), (cx + 0.9, y)], color="ink", width=0.6, arrow="->")
    c.segment((cx - 0.3, y), (cx - 0.3, y + 0.9), color="ink", width=1.0)
    c.text((cx - 0.3, y + 0.9), "43", pos="above", size="scriptsize", color="ink")
    c.segment((cx + 0.6, y), (cx + 0.6, y + 0.4), color="ink", width=1.0)
    c.circle((cx + 0.6, y + 0.4), 0.12, color="accent", width=0.8)
    c.text((cx + 0.6, y + 0.4), "60", pos="above", size="scriptsize", color="accent")
    c.text((cx, cy + 0.7), "gap 17, lost O-H", pos="center", size="scriptsize", color="mutedtext")


def ir(c, cx, cy):
    y = cy + 0.45
    c.path([(cx - 0.9, y), (cx + 0.9, y)], color="ink", width=0.9)
    c.spline([(cx - 0.8, y), (cx - 0.5, y - 0.4), (cx - 0.2, y - 0.4), (cx + 0.1, y)], color="ink", width=0.9)
    c.text((cx - 0.5, y - 0.45), "acid O-H", pos="below", size="scriptsize", color="accent")
    c.path([(cx + 0.35, y), (cx + 0.45, y - 0.6), (cx + 0.55, y)], color="ink", width=0.9)
    c.circle((cx + 0.45, y - 0.5), 0.16, color="accent", width=0.8)
    c.text((cx + 0.6, y - 0.5), "C=O", pos="right", size="scriptsize", color="accent")
    c.text((cx, cy + 0.7), "infrared", pos="center", size="scriptsize", color="ink")


def nmr(c, cx, cy):
    y = cy - 0.4
    c.path([(cx - 0.9, y), (cx + 0.9, y)], color="ink", width=0.6, arrow="->")
    c.segment((cx - 0.6, y), (cx - 0.6, y + 0.5), color="ink", width=1.0)
    c.text((cx - 0.6, y + 0.5), "O-H, 1", pos="above", size="scriptsize", color="ink")
    c.segment((cx + 0.5, y), (cx + 0.5, y + 0.9), color="ink", width=1.0)
    c.text((cx + 0.5, y + 0.9), "CH3, 3", pos="above", size="scriptsize", color="ink")
    c.text((cx, cy + 0.7), "nuclear magnetic resonance", pos="center", size="scriptsize", color="ink")


@figure("f3-16-worked-case", size=(w(1), 3.5), aspect="auto", alt=ALT)
def worked_case(c):
    # the structure at the centre
    c.label((5.0, 3.0), r"\mathrm{CH_3{-}COOH}", pos="center", size="footnotesize", color="accent")
    c.text((5.0, 2.6), "acetic acid", pos="center", size="scriptsize", color="accent")
    # arrows from each chart to the centre
    for p in ((2.6, 4.2), (7.4, 4.2), (2.6, 1.7), (7.4, 1.7)):
        c.arrow(p, (5.0, 3.0), color="light", width=0.6)
    chromatogram(c, 1.9, 4.6)
    ms(c, 8.1, 4.6)
    ir(c, 1.9, 1.4)
    nmr(c, 8.1, 1.4)
    c.text((5.0, 0.12), "the four charts together name the unknown as acetic acid",
           pos="center", size="footnotesize", color="ink")
