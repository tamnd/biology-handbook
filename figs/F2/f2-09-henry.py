"""F2, Chapter 9, fig:henry. Henry's law as a straight line: the amount of a gas dissolved rises in step with its
partial pressure. Carbon dioxide has a steep slope, oxygen a shallow one."""

from _f2_09 import CODE, w  # noqa: F401
from bhb.figlib import figure

# slopes in mmol per litre per kPa, from k_H / 101.325, with k_H in mol/(L atm)
K_CO2 = 3.4e-2 / 101.325 * 1000.0   # about 0.336 mmol/(L kPa)
K_O2 = 1.3e-3 / 101.325 * 1000.0    # about 0.0128 mmol/(L kPa)
PO2_AIR = 21.0                       # kPa, oxygen partial pressure in air at the sea
XMAX, YMAX = 25.0, 8.0


@figure("f2-09-henry", size=(w(0.85), 2.8), aspect="auto",
        alt="A graph. The horizontal axis is the partial pressure of a gas in kilopascals; the vertical axis is the"
            " amount dissolved in each litre, in millimoles. Two straight lines rise from the origin. A steep line,"
            " marked carbon dioxide, rises fast. A shallow line, marked oxygen, rises slowly and stays low. A dotted"
            " vertical line at the oxygen partial pressure of air at sea level meets the oxygen line at a small"
            " amount dissolved.")
def henry(c):
    c.axes(0, XMAX, 0, YMAX, xlabel=r"\text{partial pressure}/\mathrm{kPa}",
           ylabel=r"\text{dissolved}/(\mathrm{mmol/L})")
    xco2 = YMAX / K_CO2
    c.segment((0, 0), (xco2, YMAX), color="accent", width=1.4)
    c.text((xco2 - 1.5, YMAX - 0.3), "carbon dioxide", pos="left", size="footnotesize", color="accent")
    c.segment((0, 0), (XMAX, K_O2 * XMAX), color="ink", width=1.4)
    c.text((XMAX, K_O2 * XMAX + 0.5), "oxygen", pos="left", size="footnotesize", color="ink")
    yo2 = K_O2 * PO2_AIR
    c.segment((PO2_AIR, 0), (PO2_AIR, yo2), color="muted", width=0.6, dash="dotted")
    c.point((PO2_AIR, yo2), color="ink", r=2.0)
    c.text((PO2_AIR, -0.4), "oxygen in air", pos="below", size="footnotesize", color="mutedtext")
