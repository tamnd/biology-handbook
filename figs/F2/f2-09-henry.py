"""F2, Chapter 9, fig:henry. Henry's law as a straight line: the amount of a gas dissolved rises in step with its
partial pressure. Carbon dioxide has a steep slope, oxygen a shallow one."""

from _f2_09 import CODE, w
from bhb.figlib import figure

# slopes in mmol per litre per kPa, from k_H / 101.325, with k_H in mol/(L atm)
K_CO2 = 3.4e-2 / 101.325 * 1000.0   # about 0.336 mmol/(L kPa)
K_O2 = 1.3e-3 / 101.325 * 1000.0    # about 0.0128 mmol/(L kPa)
PO2_AIR = 21.0                       # kPa, oxygen partial pressure in air at the sea
SX, SY = 0.142, 0.25                 # inches for 1 kPa and for 1 mmol/L


@figure("f2-09-henry", size=(w(0.85), 2.8),
        alt="A graph with the partial pressure of a gas on the horizontal axis and the amount dissolved in each litre"
            " on the vertical axis. Two straight lines rise from the origin. A steep line, marked carbon dioxide,"
            " rises fast: much dissolves for a little pressure. A shallow line, marked oxygen, rises slowly: little"
            " dissolves even at a high pressure. A dotted vertical line marks the partial pressure of oxygen in air"
            " at sea level, where it meets the oxygen line at a low amount dissolved.")
def henry(c):
    at = lambda p, s: (p * SX, s * SY)
    c.arrow((0, 0), at(26.5, 0), width=0.9)
    c.arrow((0, 0), at(0, 8.6), width=0.9)
    for p in (0, 5, 10, 15, 20, 25):
        c.tick(at(p, 0))
        c.text((p * SX, -0.05), str(p), pos="below")
    for s in (2, 4, 6, 8):
        c.tick(at(0, s), (1, 0))
        c.text((-0.05, s * SY), str(s), pos="left")
    c.text((13 * SX, -0.26), "partial pressure (kPa)", pos="below")
    c.text((-0.1, 8.8 * SY), "dissolved (mmol/L)", pos="above")
    c.curve([(0, 0), at(8 / K_CO2, 8)], width=1.5)
    c.text((16.5 * SX, 16.5 * K_CO2 * SY + 0.1), "carbon dioxide", pos="left", color="accent")
    c.curve([(0, 0), at(25.5, 25.5 * K_O2)], color="ink", width=1.5)
    c.text((11 * SX, 0.06), "oxygen", pos="above")
    c.segment(at(PO2_AIR, 0), at(PO2_AIR, 2.2), color="muted", width=1.0, dash="dotted")
    c.point(at(PO2_AIR, PO2_AIR * K_O2), r=2.2)
    c.text(at(PO2_AIR, 2.25), "oxygen in air", pos="above")
