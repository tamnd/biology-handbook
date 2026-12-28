"""L5, Chapter 4, fig:l5-04-year-rings (02-a-year-of-dates.md). The year as a ring for a temperate and a tropical city: bars
for the rain of each month, an outer band for the mean highest temperature of the days. World Meteorological Organization,
London 1981 to 2010, Ho Chi Minh City 1991 to 2020 (refs wmolondon, wmohcmc)."""

import numpy as np

from _l5_04 import DARK, SKY, w
from bhb.figlib import figure, tint

W, H = w(1), 3.35
CITY = [
    ("(a)~London", [41.6, 36.3, 40.3, 40.1, 44.9, 47.4, 34.6, 54.3, 51.0, 61.1, 57.5, 48.4],
     [8.1, 8.6, 11.6, 14.6, 18.1, 21.0, 23.4, 23.1, 20.0, 15.5, 11.3, 8.4]),
    ("(b)~Ho Chi Minh City", [12, 8, 18, 57, 202, 224, 231, 219, 273, 240, 128, 41],
     [32.0, 32.7, 33.6, 34.5, 34.9, 33.5, 33.0, 32.9, 32.6, 32.3, 32.4, 31.6]),
]
R0, PER, RB, RO = 0.17, 0.70 / 300, 0.94, 1.08


def shade(t):
    """From pale at 5 degrees to full at 35 degrees."""
    return tint("accent", float(np.clip(0.95 - 0.95 * (t - 5) / 30, 0.0, 0.95)))


def sector(x, y, r0, r1, a0, a1):
    t = np.radians(np.linspace(a0, a1, 14))
    return [(x + r0 * np.cos(a), y + r0 * np.sin(a)) for a in t] + [(x + r1 * np.cos(a), y + r1 * np.sin(a)) for a in t[::-1]]


@figure("l5-04-year-rings", size=(W, H), aspect="equal",
        alt="Two rings of twelve months, numbered from 1, January, at the top. Blue bars show the rain of each month on one"
            " scale, and the outer red band shows the mean highest temperature of the day, darker for warmer. (a) London:"
            " twelve short bars of about the same length, and a band that is pale in winter and darker in summer. (b) Ho Chi"
            " Minh City: almost no rain from January to March, long bars from May to November, and a band that is dark all"
            " year. Below, a key: a bar of 200 millimetres, and four shades for 5, 15, 25 and 35 degrees.")
def rings(c):
    c.view(0, W, 0, H)
    y = 1.98
    for k, (name, rain, warm) in enumerate(CITY):
        x = 1.33 + 2.62 * k
        assert len(rain) == len(warm) == 12
        c.circle((x, y), R0, color="muted", width=0.6, n=40)
        c.circle((x, y), R0 + PER * 200, color="light", width=0.6, n=100)
        for m in range(12):
            a = 90 - 30 * m
            c.polygon(sector(x, y, RB, RO, a - 15, a + 15), fill=shade(warm[m]), color="white", width=0.6)
            c.polygon(sector(x, y, R0, R0 + PER * rain[m], a - 11, a + 11), fill=tint(SKY, 0.1), color=None)
            c.text((x + 1.2 * np.cos(np.radians(a)), y + 1.2 * np.sin(np.radians(a))), str(m + 1))
        c.circle((x, y), RO, color=DARK, width=0.7, n=120)
        c.circle((x, y), RB, color=DARK, width=0.5, n=120)
        c.text((x, 0.56), r"\strut " + name)
    c.segment((0.42, 0.16), (0.42 + PER * 200, 0.16), color=tint(SKY, 0.1), width=5.0)
    c.text((0.98, 0.16), r"\strut 200~mm of rain", pos="right")
    for k, t in enumerate((5, 15, 25, 35)):
        x = 2.78 + 0.62 * k
        c.polygon([(x, 0.09), (x + 0.16, 0.09), (x + 0.16, 0.24), (x, 0.24)], fill=shade(t), color=DARK, width=0.5)
        c.text((x + 0.18, 0.16), r"\strut " + (r"35~\textdegree C" if t == 35 else str(t)), pos="right")
