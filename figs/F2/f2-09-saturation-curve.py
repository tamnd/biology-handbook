"""F2, Chapter 9, fig:saturation-curve. The oxygen-haemoglobin saturation curve, computed from the Severinghaus
equation. An S-shaped rise: near full and flat at high partial pressure, steep in the middle."""

from _f2_09 import CODE, sat_kpa, w  # noqa: F401
from bhb.figlib import figure

SEA = 13.33      # kPa, sea-level alveolar oxygen partial pressure
SUMMIT = 4.0     # kPa, Everest summit alveolar value
P50 = 3.57       # kPa, the half-saturation point


@figure("f2-09-saturation-curve", size=(w(0.85), 2.9), aspect="auto",
        alt="An S-shaped curve. The horizontal axis is oxygen partial pressure in kilopascals from 0 to 16. The"
            " vertical axis is oxygen saturation in per cent from 0 to 100. The curve rises steeply, passes 50 per"
            " cent near 3.6 kilopascals, then flattens near 98 per cent above about 8 kilopascals. A dotted line at"
            " about 4 kilopascals meets the curve near 57 per cent, the summit value; one at about 13 kilopascals"
            " meets it near 98 per cent, the sea-level value. A brace marks the large drop between them.")
def saturation_curve(c):
    c.axes(0, 16, 0, 100, xlabel=r"p_{\mathrm{O}_2}/\mathrm{kPa}", ylabel=r"\text{saturation}/\%")
    c.function(sat_kpa, 0.2, 16, n=200, color="accent", width=1.4)
    for xp, lab, col in ((SUMMIT, "summit", "ink"), (SEA, "sea level", "ink")):
        s = sat_kpa(xp)
        c.segment((xp, 0), (xp, s), color=col, width=0.6, dash="dotted")
        c.segment((0, s), (xp, s), color=col, width=0.6, dash="dotted")
        c.point((xp, s), color="accent", r=2.0)
        c.text((xp, -4), lab, pos="below", size="footnotesize", color=col)
    c.point((P50, 50), color="muted", r=1.8)
    c.text((P50 + 0.4, 50), "P50", pos="right", size="footnotesize", color="mutedtext")
    c.brace((15.2, sat_kpa(SUMMIT)), (15.2, sat_kpa(SEA)), label=r"\text{the drop}", color="mutedtext", math=True)
