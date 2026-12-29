"""A2, Chapter 13, fig:a2-13-liver-first (section 6). The blood of the gut goes through the liver first. Flows of the reference man at rest (ICRP 89): 6.5 L/min, 19 % and 6.5 %."""

import numpy as np

from _a2_13 import BLOOD, GUT, LIVER, VEIN, curve, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.4
IN = 0.24          # inches of width for one litre a minute
PORTAL, ARTERY = 0.19 * 6.5, 0.065 * 6.5


def band(c, pts, flow, fill):
    """A band whose width follows the flow."""
    p = curve(pts, 120)
    c.path(p, color="ink", width=flow * IN * 72 + 2.0)
    c.path(p, color=fill, width=flow * IN * 72)


def tip(c, p, q, size=0.10, fill="white"):
    """An arrow head on a band at p that looks to q."""
    p, q = np.array(p, float), np.array(q, float)
    u = (q - p) / np.hypot(*(q - p))
    n = np.array([-u[1], u[0]])
    c.polygon([p + u * size, p - u * size * 0.7 + n * size * 0.8, p - u * size * 0.7 - n * size * 0.8], fill=fill, color="ink", width=0.8)


@figure("a2-13-liver-first", size=(W, H), aspect="equal",
        alt="A flow plan. From the heart one artery goes to the gut and a thinner one straight to the liver. From the gut the portal vein, drawn as the widest band, "
            "goes to the liver with 1.24 litres a minute. The thin artery brings 0.42 litres a minute. From the liver one vein goes to the heart with 1.66 litres a "
            "minute. A dashed line shows fat, which goes from the gut by a lymph vessel past the liver to a large vein near the heart.")
def plan(c):
    c.view(0, W, 0, H)
    # the bands first, the organs over their ends
    band(c, [(2.70, 2.86), (3.60, 2.86), (4.18, 2.60), (4.24, 1.70), (4.24, 0.80)], PORTAL, BLOOD)
    band(c, [(2.70, 2.62), (2.55, 2.10), (2.10, 1.86), (1.60, 1.74)], ARTERY, BLOOD)
    band(c, [(3.70, 0.62), (2.60, 0.62), (1.90, 0.70), (1.36, 1.06), (1.16, 1.36)], PORTAL, VEIN)
    band(c, [(0.86, 1.80), (0.86, 2.50), (1.10, 2.86), (1.60, 2.92), (2.50, 2.92)], PORTAL + ARTERY, VEIN)
    # fat goes round the liver
    p = curve([(3.95, 0.95), (3.45, 1.35), (3.10, 1.90), (2.72, 2.30), (2.16, 2.50), (1.94, 2.72)], 140)
    c.path(p, color="accent", width=1.8, dash="dashed")
    tip(c, (1.94, 2.72), (1.90, 2.86), size=0.09, fill="accent")
    # the heart
    heart = sh.spline([(2.62, 3.10), (2.40, 3.22), (2.24, 3.02), (2.30, 2.72), (2.62, 2.42), (2.98, 2.66), (3.06, 2.98), (2.86, 3.20)], 14, closed=True)
    c.polygon(heart, fill=tint("energy", 0.30), color="ink", width=1.2)
    # the liver
    liver = sh.spline([(0.24, 1.76), (0.70, 1.98), (1.30, 1.88), (1.86, 1.66), (1.74, 1.46), (1.30, 1.28), (0.90, 1.00), (0.42, 0.96), (0.18, 1.30)], 14, closed=True)
    c.polygon(liver, fill=LIVER, color="ink", width=1.2)
    # the gut: some loops
    path = curve([(3.70, 0.94), (4.78, 0.96), (4.98, 0.80), (4.78, 0.64), (3.80, 0.66), (3.58, 0.50), (3.80, 0.34), (4.86, 0.34)], 220)
    c.path(path, color="ink", width=17.5)
    c.path(path, color=GUT, width=15.5)
    # arrow heads on the bands
    tip(c, (4.24, 1.75), (4.24, 1.2))
    tip(c, (2.38, 1.97), (2.10, 1.86), size=0.07)
    tip(c, (2.70, 0.62), (2.3, 0.63))
    tip(c, (0.86, 2.24), (0.86, 2.6))
    # the words
    c.text((2.65, 2.88), r"\strut heart", color="white")
    say(c, 0.98, 1.46, "liver")
    say(c, 4.50, 1.24, "gut", pos="right")
    say(c, 0.02, 2.24, "1.66", pos="right")
    say(c, 2.02, 1.66, "0.42", pos="right")
    say(c, 2.62, 0.90, "1.24")
    say(c, 2.42, 0.32, "portal vein")
    say(c, 3.06, 1.52, "fat", pos="left", color="accent")
    say(c, 0.02, 0.32, r"numbers in L/min", pos="right")
