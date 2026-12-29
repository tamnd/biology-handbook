"""L1, Chapter 6, fig:l1-06-crowding. The growth of a mat of Lemna minor for each gram of it, against the density of the mat,
at two strengths of light. The lines are calculated from equation 17 of von Salzen et al. (2025) with its constants; no
measured value is drawn."""

import math

from _l1_06 import CODE, frame, w  # noqa: F401
from bhb.figlib import figure

E_MAX, R_PHOT, R_RESP, EPS, K_LIGHT = 0.5833, 0.6965, 0.0583, 0.1209, 17.264


def growth(d, light):
    """Growth per gram and day at the density d (g of dry mass per square metre) under light (micromol/m2/s)."""
    x = EPS * d
    f = light / (K_LIGHT + light) if x < 1e-9 else (
        math.log(K_LIGHT + light) - math.log(K_LIGHT + light * math.exp(-x))) / x
    return E_MAX * R_PHOT * f - R_RESP


def limit(light):
    lo, hi = 1.0, 400.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if growth(mid, light) > 0 else (lo, mid)
    return lo


@figure("l1-06-crowding", size=(w(0.92), 2.7), aspect="auto",
        alt="A graph of growth per gram and day, from minus 0.05 to 0.35, against the density of the mat, from 0 to 160"
            " grams of dry mass for each square metre. Two curves fall from the left, steeply at first and then slowly."
            " The curve for bright light starts at 0.31 and crosses zero near 136. The curve for dim light starts at"
            " 0.23 and crosses zero near 72. Beyond the crossing each curve lies below zero, where the mat shrinks.")
def crowding(c):
    frame(c, (0, 160), (-0.05, 0.35), "dry mass of the mat, grams per square metre", "growth per gram and day",
          xticks=(0, 40, 80, 120, 160), yticks=(0, 0.1, 0.2, 0.3))
    c.segment((0, 0), (160, 0), color="muted", width=0.6, dash="dashed")
    for light, color in ((166.2, "accent"), (42.7, "ink")):
        c.path([(d, growth(d, light)) for d in range(161)], color=color, width=1.4)
        c.point((limit(light), 0), color=color, r=2.4)
    c.text((26, 0.235), "bright light", pos="right", gap=0, color="accent", size="footnotesize")
    c.text((2.5, 0.045), "dim light", pos="right", gap=0, size="footnotesize")
