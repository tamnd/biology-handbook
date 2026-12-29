"""F9, Chapter 11, fig:f9-11-centres-map (Section 1). The eight centres of 1935 on today's coast lines."""

from _f9_11 import LAND, SEA, w
from bhb.figlib import figure, tint

# Rough patches drawn by eye from the names of the regions (Loskutov, 1999, p. 87): (label, place of the label, convex
# pieces). The program keeps the part of each piece that lies on land.
PATCHES = [
    ("1", (110, 31), [[(100, 27), (104, 21), (114, 20), (123, 26), (123, 35), (117, 40), (108, 39), (101, 34)]]),
    ("2", (79, 22), [[(68, 24), (72, 15), (76, 6), (82, 6), (93, 21), (95, 28), (76, 32)]]),
    ("2a", (106, -15), [[(94, 7), (110, 8), (119, 8), (128, 2), (128, -4), (116, -10), (104, -9), (95, 0)],
                       [(117, 8), (119, 19), (123, 19), (127, 9), (126, 6)]]),
    ("3", (68, 46), [[(62, 38), (69, 41), (75, 41), (79, 37), (75, 32), (68, 31), (62, 34)]]),
    ("4", (47, 49), [[(26, 36), (26, 41.5), (36, 42.5), (45, 43), (45, 36)], [(45, 43), (57, 39), (56, 34), (46, 33), (45, 36)]]),
    ("5", (-15, 47), [[(-10, 30), (-10, 44), (4, 46), (15, 46), (26, 42), (26, 30)], [(26, 30), (26, 33), (34, 33), (34, 30)],
                      [(34, 30), (34, 36), (37, 36), (37, 31)]]),
    ("6", (54, 14), [[(36, 15), (40, 16), (44, 12), (47, 8), (42, 4), (36, 5), (34, 9)]]),
    ("7", (-109, 13), [[(-106, 20), (-98, 14), (-83, 7), (-81, 9), (-83, 16), (-87, 22), (-98, 23)]]),
    ("8", (-88, -10), [[(-82, 1), (-76, 1.5), (-74, -9), (-81, -8)], [(-81, -8), (-74, -9), (-64, -16), (-64, -21), (-71, -21)]]),
    ("8a", (-84, -40), [[(-76, -37), (-71, -37), (-72, -44), (-77, -44)]]),
    ("8b", (-39, -28), [[(-62, -20), (-58, -10), (-46, -7), (-42, -13), (-48, -23), (-56, -27)]]),
]


def inside(ring, clip):
    """The part of a ring that lies in a convex outline (Sutherland and Hodgman)."""
    turn = sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(clip, clip[1:] + clip[:1]))
    if turn < 0:
        clip = clip[::-1]
    for (ax, ay), (bx, by), (dx, dy) in zip(clip, clip[1:] + clip[:1], clip[2:] + clip[:2]):
        assert (bx - ax) * (dy - by) >= (by - ay) * (dx - bx), "the piece is not convex"
    p = list(ring)
    for (ax, ay), (bx, by) in zip(clip, clip[1:] + clip[:1]):
        def side(q):
            return (bx - ax) * (q[1] - ay) - (by - ay) * (q[0] - ax)
        out = []
        for u, v in zip(p, p[1:] + p[:1]):
            su, sv = side(u), side(v)
            if su >= 0:
                out.append(u)
            if su * sv < 0:
                t = su / (su - sv)
                out.append((u[0] + t * (v[0] - u[0]), u[1] + t * (v[1] - u[1])))
        p = out
    return p


@figure("f9-11-centres-map", size=(w(1), 2.65), aspect="equal",
        alt="A world map with eight numbered patches: 1 China, 2 India with 2a the Malay islands, 3 Central Asia, 4 Asia "
            "Minor, 5 the Mediterranean, 6 Abyssinia, 7 southern Mexico and Central America, 8 the Andes of Peru, Ecuador "
            "and Bolivia with 8a Chile and 8b Brazil and Paraguay. Dashed lines mark 20 and 40 degrees north.")
def centres_map(c):
    lo, hi, bo, to = -128, 158, -56, 82
    c.view(lo, hi, bo, to)
    c.polygon([(lo, bo), (hi, bo), (hi, to), (lo, to)], fill=tint(SEA, 0.82), color=tint(SEA, 0.82), width=0.1)

    frame = [(lo, bo), (hi, bo), (hi, to), (lo, to)]
    land = [q for q in (inside(ring, frame) for ring in LAND) if len(q) > 2]
    for q in land:
        c.polygon(q, fill="white", color="white", width=0.1)
    for _, _, pieces in PATCHES:
        for piece in pieces:
            for q in (inside(ring, piece) for ring in land):
                if len(q) > 2:
                    c.polygon(q, fill=tint("accent", 0.35), color=tint("accent", 0.35), width=0.1)
    for q in land:
        c.path(q, closed=True, color="muted", width=0.5)
    for lat in (20, 40):
        c.path([(lo, lat), (hi, lat)], color="ink", width=0.6, dash="dashed")
        c.text((-42, lat + 4.5), "\\strut " + str(lat) + "° N", pos="center", size="footnotesize", color="mutedtext")
    for name, at, _ in PATCHES:
        c.text(at, "\\strut \\textbf{" + name + "}", pos="center", size="footnotesize", color="ink")
