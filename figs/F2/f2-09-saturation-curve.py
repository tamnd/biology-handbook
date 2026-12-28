"""F2, Chapter 9, fig:saturation-curve. The oxygen-haemoglobin saturation curve, computed from the Severinghaus
equation. An S-shaped rise: near full and flat at high partial pressure, steep in the middle."""

import numpy as np

from _f2_09 import CODE, SEA, SUMMIT, sat_kpa, w
from bhb.figlib import figure

P50 = 3.57       # kPa, the half-saturation point
SX, SY = 0.205, 0.021      # inches for 1 kPa and for 1 per cent


@figure("f2-09-saturation-curve", size=(w(0.85), 2.9),
        alt="An S-shaped curve. The horizontal axis is oxygen partial pressure in kilopascals from 0 to 16. The"
            " vertical axis is the oxygen saturation of haemoglobin in per cent from 0 to 100. The curve rises"
            " steeply from the origin, passes through 50 per cent at about 3.6 kilopascals, then bends over and"
            " flattens near 98 per cent above about 8 kilopascals. Two vertical dotted lines are marked: one at about"
            " 13 kilopascals, the sea-level alveolar value, meeting the curve near 98 per cent; one at about 4"
            " kilopascals, the Everest summit value, meeting the curve near 57 per cent. A bracket shows the large"
            " drop in saturation between the two.")
def saturation_curve(c):
    at = lambda p, s: (p * SX, s * SY)
    c.arrow((0, 0), at(17, 0), width=0.9)
    c.arrow((0, 0), at(0, 108), width=0.9)
    for p in (0, 5, 10, 15):
        c.tick(at(p, 0))
        c.text((p * SX, -0.05), str(p), pos="below")
    for s in (20, 40, 60, 80, 100):
        c.tick(at(0, s), (1, 0))
        c.text((-0.05, s * SY), str(s), pos="left")
    c.text((-0.1, 2.3), "saturation (%)".replace("%", "\\%"), pos="above")
    c.label((8.7 * SX, -0.24), r"p_{\mathrm{O}_2}\ (\mathrm{kPa})", pos="below")
    c.curve([at(p, sat_kpa(p)) for p in np.linspace(0, 16.3, 160)], width=1.5)
    for p, words in ((SUMMIT, "summit"), (SEA, "sea level")):
        s = sat_kpa(p)
        c.segment(at(p, 0), at(p, s), color="muted", width=0.9, dash="dotted")
        c.segment(at(0, s), at(16.6, s), color="muted", width=0.9, dash="dotted")
        c.point(at(p, s), color="accent", r=2.2)
        c.text((p * SX, -0.24), words, pos="below")
    c.point(at(P50, 50), r=1.8)
    c.label((P50 * SX - 0.02, 50 * SY + 0.03), "P_{50}", pos="left")
    c.brace(at(16.8, sat_kpa(SEA)), at(16.8, sat_kpa(SUMMIT)))
    c.text((16.8 * SX + 0.12, (sat_kpa(SEA) + sat_kpa(SUMMIT)) / 2 * SY), "the drop", pos="right")
