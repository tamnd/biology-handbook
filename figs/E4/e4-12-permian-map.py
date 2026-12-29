"""E4, Chapter 12, fig:e4-12-permian-map (01-the-permian-world.md). The coasts of today, moved to where they lay 252 million years
ago in the plate model of merdith2021 (data/E4/permian-coastlines), on an oval map with true areas (Mollweide). A sketch."""

import numpy as np

from _e4_12 import table, lead, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.85
MID = 20.0                                         # the meridian in the middle of the map
S = 0.93
CX, CY = W / 2, H / 2


def place(lon, lat):
    """The Mollweide projection, in inches on the page."""
    lat = np.radians(np.asarray(lat, float))
    lon = np.radians((np.asarray(lon, float) - MID + 180) % 360 - 180)
    t = lat.copy()
    for _ in range(60):
        t = t - (2 * t + np.sin(2 * t) - np.pi * np.sin(lat)) / (2 + 2 * np.cos(2 * t) + 1e-9) * 0.9
    return np.stack([CX + S * 2 * np.sqrt(2) / np.pi * lon * np.cos(t), CY + S * np.sqrt(2) * np.sin(t)], axis=-1)


@figure("e4-12-permian-map", size=(W, H), aspect="equal",
        alt="An oval map of the world 252 million years ago. The present lands lie together in one mass from the far south to the far north, bent round "
            "a sea at the east side. Four dots mark Siberia, Meishan, the Karoo and Antarctica. A line marks the equator.")
def permian_map(c):
    c.view(0, W, 0, H)
    a = np.linspace(0, 2 * np.pi, 160)
    c.polygon(np.stack([CX + S * 2 * np.sqrt(2) * np.cos(a), CY + S * np.sqrt(2) * np.sin(a)], axis=1), fill=tint("water", 0.86), color="ink", width=1.0)
    lands = {}
    for r in table("permian-coastlines", "coastlines.csv"):
        lands.setdefault(r["outline"], []).append((float(r["lon"]), float(r["lat"])))
    shapes = []
    for pts in lands.values():
        p = np.array(pts)
        q = place(p[:, 0], p[:, 1])
        if len(q) < 4 or np.ptp(q[:, 0]) * np.ptp(q[:, 1]) < 0.0012:
            continue
        jump = np.abs(np.diff((p[:, 0] - MID + 180) % 360 - 180)).max()
        if jump > 180:                             # cut by the edge of the map
            continue
        shapes.append(q)
    for q in shapes:                               # first the coasts, then the lands over them, so that the borders of plates vanish
        c.path(q, closed=True, color="membrane", width=1.3)
    for q in shapes:
        c.polygon(q, fill=tint("membrane", 0.62), color=tint("membrane", 0.62), width=0.35)
    for lat, dash in ((0, "solid"), (30, "dotted"), (60, "dotted"), (-30, "dotted"), (-60, "dotted")):
        lon = np.linspace(MID - 179.9, MID + 179.9, 60)
        c.path(place(lon, np.full(60, float(lat))), color="ink" if lat == 0 else "muted", width=0.8 if lat == 0 else 0.5, dash=dash)
    say(c, 0.42, CY + 0.12, "equator", pos="right")
    say(c, 4.3, CY - 0.45, ["warm eastern", "sea"], color="water")
    say(c, 0.95, CY + 0.62, ["one great", "ocean"], color="water")
    spots = {r["place"].split()[0]: place(float(r["lon"]), float(r["lat"])) for r in table("permian-coastlines", "places.csv")}
    for name, words, at, pos in (("Siberian", ["Siberia:", "the lavas"], (4.42, 2.68), "right"), ("Meishan", "Meishan", (3.96, 1.77), "right"),
                                 ("Karoo", "Karoo", (1.68, 0.62), "left"), ("Fremouw", "Antarctica", (4.42, 0.17), "right")):
        p = spots[name]
        if name != "Meishan":
            lead(c, p, (at[0] - (0.03 if pos == "right" else -0.03), at[1]))
        c.point(p, color="accent", r=2.6)
        say(c, at[0], at[1], words, pos=pos)
