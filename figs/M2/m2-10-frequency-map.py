"""M2, Chapter 10, fig:m2-10-frequency-map. How common the deficiency variants of G6PD are, in 30 countries with malaria."""

import math

from _m2_10 import inch
from _m2_10_coast import RINGS
from bhb.figlib import BACK, figure, tint

LAND, SEA = "#e6e2d8", "#ffffff"
# the middle estimate for the country, in percent of all copies of the gene, Table S1 of [@howes2012], at (lon, lat)
WORLD = {"Mexico": (-102, 23, 1.0), "Colombia": (-73, 4, 4.9), "Venezuela": (-65, 8, 8.6), "Peru": (-75, -9, 0.2), "Brazil": (-52, -10, 4.8),
         "Mali": (-3, 17, 12.2), "Ghana": (-1, 7.5, 19.6), "Nigeria": (8.5, 9.5, 16.9), "DR Congo": (23, -3, 19.2), "Angola": (17.5, -12.5, 15.3),
         "Ethiopia": (39.5, 9, 1.0), "Kenya": (38, 0, 11.3), "South Africa": (24, -30, 3.3), "Sudan": (30, 15, 15.3), "Saudi Arabia": (45, 24, 12.4),
         "Iran": (54, 32.5, 11.8), "Pakistan": (69, 29.5, 15.0), "India": (79, 21, 8.0), "China": (104, 33, 4.7), "Korea": (128, 36.5, 0.2)}
NEAR = {"Myanmar": (95.6, 21.8, 6.1), "Thailand": (100.6, 15.6, 13.6), "Laos": (102.6, 19.8, 15.6), "Cambodia": (104.8, 12.2, 14.3),
        "Viet Nam": (108.0, 14.8, 8.9), "Malaysia": (102.4, 4.4, 8.0), "Philippines": (125.0, 7.8, 2.5), "Indonesia": (113.6, -1.0, 7.1),
        "Papua New Guinea": (144.0, -6.2, 7.4), "Solomon Islands": (159.0, -8.6, 22.3)}
VARIANT = "protein"


def cut(ring, x0, x1, y0, y1):
    """The part of a ring inside a rectangle (Sutherland and Hodgman)."""
    for axis, lim, keep in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
        out = []
        for p, q in zip(ring, ring[1:] + ring[:1]):
            a, b = keep * (p[axis] - lim), keep * (q[axis] - lim)
            if a >= 0:
                out.append(p)
            if a * b < 0:
                t = a / (a - b)
                out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
        ring = out
        if not ring:
            break
    return ring


def land(c, place, box):
    for ring in RINGS:
        q = cut([tuple(p) for p in ring], *box)
        if len(q) > 2:
            c.path([place(*p) for p in q], closed=True, color=None, fill=LAND, layer=BACK)


def spot(c, p, v, k):
    c.circle(p, max(k * math.sqrt(v), 0.014), fill=tint(VARIANT, 0.45), color=VARIANT, width=0.8)


@figure("m2-10-frequency-map", size=(5.29, 3.6),
        alt="A map of the land from America to the Pacific without borders. Circles stand for the share of G6PD copies that are"
            " deficiency variants, in single countries. They are largest in West and Central Africa, Laos, Cambodia, Thailand"
            " and the Solomon Islands, and smallest in Korea, Peru and Ethiopia. Viet Nam is marked with 9 percent.")
def draw(c):
    inch(c)
    s, k = 5.2 / 276, 0.024

    def far(lon, lat):
        return (lon + 118) * s, 1.76 + (lat + 36) * s

    land(c, far, (-118, 158, -36, 58))
    for lon, lat, v in WORLD.values():
        spot(c, far(lon, lat), v, k)
    box = (91, 163, -12, 26)
    (x0, y0), (x1, y1) = far(box[0], box[2]), far(158, box[3])
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="ink", width=0.9)
    # Southeast Asia and the western Pacific, larger
    z, left, low = 0.0405, 2.28, 0.0

    def near(lon, lat):
        return left + (lon - box[0]) * z, low + (lat - box[2]) * z

    (a0, b0), (a1, b1) = near(box[0], box[2]), near(box[1], box[3])
    c.path([(a0, b0), (a1, b0), (a1, b1), (a0, b1)], closed=True, color=None, fill=SEA, layer=BACK)
    land(c, near, box)
    c.path([(a0, b0), (a1, b0), (a1, b1), (a0, b1)], closed=True, color="ink", width=0.9)
    c.path([(x0, y0), (a0, b1)], color="muted", width=0.7, dash="dashed")
    c.path([(x1, y0), (a1, b1)], color="muted", width=0.7, dash="dashed")
    for lon, lat, v in NEAR.values():
        spot(c, near(lon, lat), v, 1.1 * k)
    c.circle(near(108.0, 14.8), 1.1 * k * math.sqrt(8.9), fill=VARIANT, color="ink", width=0.9)
    c.text(near(109.8, 15.6), "Viet Nam 9 \\%", pos="right", gap=2)
    c.text(near(104.6, 22.6), "Laos 16 \\%", pos="right", gap=2)
    c.text(near(161.8, -1.4), "Solomon Islands 22 \\%", pos="left", gap=0)
    # the key
    c.text((0.0, 1.10), "share of all copies", pos="right", gap=0)
    for x, v in ((0.12, 1), (0.62, 5), (1.22, 20)):
        spot(c, (x, 0.78), v, k)
        c.text((x + k * math.sqrt(v), 0.78), f"{v} \\%", pos="right", gap=2)
