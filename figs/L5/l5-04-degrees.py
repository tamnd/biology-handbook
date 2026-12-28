"""L5, Chapter 4, fig:l5-04-degrees (05-where-was-that.md). (a) A globe with two meridians that meet at the pole. (b) The length
of one degree of longitude at six latitudes, worked out on the WGS84 ellipsoid."""

import numpy as np

from _l5_04 import SKY, SOFT, w
from bhb.figlib import figure, tint

W, H = w(1), 2.95
A, F = 6378.137, 1 / 298.257223563
ROWS = [(0, r"0\textdegree"), (21, r"21\textdegree{} Hà Nội"), (51.5, r"51.5\textdegree{} London"), (60, r"60\textdegree"), (75, r"75\textdegree"), (90, r"90\textdegree")]


def one_degree(lat):
    e2 = F * (2 - F)
    p = np.radians(lat)
    return np.pi / 180 * A * np.cos(p) / np.sqrt(1 - e2 * np.sin(p) ** 2)


def seen(lat, lon, tilt=22.0):
    """A point of the globe in the plane of the drawing, and whether it lies on the near side."""
    p, q, t = np.radians(lat), np.radians(lon), np.radians(tilt)
    x, y, z = np.cos(p) * np.sin(q), np.sin(p), np.cos(p) * np.cos(q)
    return np.stack([x * np.ones_like(y), y * np.cos(t) - z * np.sin(t)], axis=-1), (y * np.sin(t) + z * np.cos(t)) >= -1e-9


@figure("l5-04-degrees", size=(W, H), aspect="equal",
        alt="Two panels. (a) A globe with meridians that come together at the pole and circles of latitude at 0, 21, 51.5 and"
            " 75 degrees; two meridians are red, and between them a thick red piece of each circle grows shorter towards the"
            " pole. (b) Bars for the length of one degree of longitude: 111 kilometres at 0 degrees, 104 at 21, Hà Nội, 69"
            " at 51.5, London, 56 at 60, 29 at 75, 0 at 90. A grey dashed line at 111 shows one degree of latitude.")
def degrees(c):
    c.view(0, W, 0, H)
    o, r = np.array([1.12, 1.66]), 1.04
    c.circle(o, r, color="ink", width=1.0, fill=tint(SKY, 0.88), n=120)

    def draw(lat, lon, **kw):
        p, near = seen(lat, lon)
        run = [o + r * q for q, n in zip(p, near) if n]
        if len(run) > 1:
            c.path(run, **kw)
    up = np.linspace(-89.9, 90, 120)
    for lon in range(-165, 181, 30):
        if abs(lon) != 15 and abs(lon) < 100:
            draw(up, np.full_like(up, lon), color="muted", width=0.6)
    for lat in (0, 21, 51.5, 75):
        run = np.linspace(-100, 100, 160)
        draw(np.full_like(run, lat), run, color="muted", width=0.8)
        bit = np.linspace(-15, 15, 30)
        draw(np.full_like(bit, lat), bit, color="accent", width=2.8)
    for lon in (-15, 15):
        draw(up, np.full_like(up, lon), color="accent", width=1.0)
    x0, per = 3.42, 1.45 / 111.32
    top = 2.5
    c.segment((x0 + 111.32 * per, 0.62), (x0 + 111.32 * per, top + 0.2), color="mutedtext", width=0.9, dash="dashed")
    c.segment((x0, 0.62), (x0, top + 0.17), color="ink", width=0.8)
    for k, (lat, name) in enumerate(ROWS):
        y = 0.82 + (top - 0.82) * k / 5
        long = one_degree(lat)
        if long > 1:
            c.polygon([(x0, y - 0.09), (x0 + long * per, y - 0.09), (x0 + long * per, y + 0.09), (x0, y + 0.09)], fill="accent", color=None)
        c.text((x0 - 0.07, y), r"\strut " + name, pos="left")
        if lat < 30:
            c.text((x0 + long * per - 0.05, y), rf"\strut {long:.0f}", pos="left", color="white")
        else:
            c.text((x0 + long * per + 0.05, y), rf"\strut {abs(long):.0f}", pos="right")
    c.text((4.15, 0.44), r"\strut kilometres", color="mutedtext")
    c.text((1.12, 0.14), r"\strut (a)~between two meridians")
    c.text((3.95, 0.14), r"\strut (b)~one degree of longitude")
