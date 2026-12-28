"""Shared parts for the figures of C1, chapter 5, The skin of the cell.

One drawing of a lipid serves the whole chapter: a round head with two wavy tails. The colours keep one meaning
across the chapter and never stand alone, so each part has a shape or a label too:

    HEAD    the water-loving head of a lipid (the lipid family, brown)
    TAIL    the water-fearing tails of a lipid (a lighter brown)
    WATER   water (light blue)
    PROTEIN a protein (plum)
    MOUSE   the mouse-protein label of Frye and Edidin 1970 (green)
    HUMAN   the human-protein label (red)

The rust-red accent of the site marks the one key thing of each figure and nothing else. The unit of the canvas is
one nanometre in a figure with a scale bar across the bilayer; a schematic with no scale uses the same shape at any
size.
"""

from __future__ import annotations

import numpy as np

CODE = "C1"

HEAD = "membrane"      # the water-loving head; the lipid and membrane family of the palette
TAIL = "#A98B3A"       # the water-fearing tails; a lighter brown of the same family
TAIL_FILL = "#D4C59C"  # TAIL mixed half with white, for a fill (tint() cannot mix a hex colour)
WATER = "water"        # water
PROTEIN = "protein"    # a protein
SUGAR = "wall"         # a sugar chain (the carbohydrate family)
MOUSE = "series3"      # the mouse-protein label (green) of Frye and Edidin 1970
HUMAN = "series5"      # the human-protein label (red)

HR = 0.2               # the head radius as a share of the lipid length (a head about 0.8 nm wide at length 2)


def lipid(c, at, angle=-90.0, length=2.0, head=HEAD, tail=TAIL, width=1.1, head_r=None, tail_len=None, waves=3,
          head_fill=None):
    """One membrane lipid: a round head with two wavy tails. `at` is the centre of the head. `angle` is the
    direction the tails point, in degrees (default straight down, head up). `length` is the head top to the tail
    tip. head_r and tail_len override the shape for a drawing to scale. head_fill lightens the head so a mark
    inside it can be read."""
    at = np.asarray(at, dtype=float)
    a = np.radians(angle)
    along = np.array([np.cos(a), np.sin(a)])         # from the head towards the tail tips
    perp = np.array([-along[1], along[0]])
    r = HR * length if head_r is None else head_r
    tl = (length - 2 * r) if tail_len is None else tail_len
    centre = at + along * r                          # head top is at `at`; centre is r along the tails
    c.circle(centre, r, color=head, width=width, fill=head if head_fill is None else head_fill)
    base = centre + along * r
    for side in (-1.0, 1.0):
        pts = []
        n = 18
        for i in range(n + 1):
            t = i / n
            swing = 0.11 * length * np.sin(waves * np.pi * t)
            p = base + along * (tl * t) + perp * (side * 0.10 * length + swing)
            pts.append(p)
        c.spline(pts, color=tail, width=width)
    tip = base + along * tl
    return {"head": centre, "tip": tip, "r": r, "along": along}


def bilayer(c, x0, x1, ymid, spacing, length, head_r=None, tail_len=None, skip=(), **kw):
    """A strip of bilayer seen edge on, from x0 to x1, centred on y = ymid. Two rows of lipids, heads out and tails
    to the dry middle. `skip` holds (x, half width) of the proteins: no lipid is drawn there. Returns the x of the lipids and the y of the two head lines (top, bottom)."""
    n = max(2, int(round((x1 - x0) / spacing)) + 1)
    xs = np.linspace(x0, x1, n)
    r = HR * length if head_r is None else head_r
    for x in xs:
        if any(abs(x - at) < wide for at, wide in skip):
            continue
        lipid(c, (x, ymid + length), angle=-90, length=length, head_r=head_r, tail_len=tail_len, **kw)
        lipid(c, (x, ymid - length), angle=+90, length=length, head_r=head_r, tail_len=tail_len, **kw)
    return xs, (ymid + length, ymid - length)


def water_marks(c, pts, color=WATER, r=0.12, width=0.8):
    """Small open rings for water molecules at the given points."""
    for p in pts:
        c.circle(p, r, color=color, width=width)


def ring(centre, radius, n):
    """n points evenly on a circle: a tidy cage of water."""
    centre = np.asarray(centre, dtype=float)
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return [centre + radius * np.array([np.cos(t), np.sin(t)]) for t in a]


def scatter(rng, box, n, keep_out=None, margin=0.0):
    """n random points in the box (x0, y0, x1, y1), away from the keep_out circles [(centre, radius), ...]."""
    x0, y0, x1, y1 = box
    out = []
    while len(out) < n:
        p = np.array([rng.uniform(x0, x1), rng.uniform(y0, y1)])
        ok = True
        for cc, rr in keep_out or []:
            if np.hypot(*(p - np.asarray(cc, float))) < rr + margin:
                ok = False
                break
        if ok:
            out.append(p)
    return out


def crooked_arrow(c, p, q, color="ink", width=1.0, wiggle=0.12, n=5):
    """A thin crooked arrow: the sign of sideways drift (diffusion). From p to q with a few kinks."""
    p, q = np.asarray(p, dtype=float), np.asarray(q, dtype=float)
    d = q - p
    perp = np.array([-d[1], d[0]])
    perp = perp / (np.hypot(*perp) or 1.0)
    pts = []
    for i in range(n + 1):
        t = i / n
        s = wiggle * (1 if i % 2 else -1) * (0 < i < n)
        pts.append(p + d * t + perp * s)
    c.path(pts, color=color, width=width, arrow="->")


def blocked_arrow(c, p, q, color="ink", width=2.6, cross="accent"):
    """A thick arrow with a cross on it: a rare or blocked move (flip-flop)."""
    p, q = np.asarray(p, dtype=float), np.asarray(q, dtype=float)
    c.arrow(p, q, color=color, width=width)
    m = (p + q) / 2
    d = q - p
    s = 0.12 * np.hypot(*d)
    u = d / (np.hypot(*d) or 1.0)
    v = np.array([-u[1], u[0]])
    for a, b in (((u + v), (-(u + v))), ((u - v), (-(u - v)))):
        c.segment(m + s * np.asarray(a), m + s * np.asarray(b), color=cross, width=width)


def protein_blob(c, at, w, h, color=PROTEIN, r=None, k=0.5, width=1.1):
    """A rounded protein set in the sheet. Filled with a tint of the protein colour and outlined in it."""
    from bhb.figlib import tint
    at = np.asarray(at, dtype=float)
    r = min(w, h) / 2.2 if r is None else r
    x0, y0, x1, y1 = at[0] - w / 2, at[1] - h / 2, at[0] + w / 2, at[1] + h / 2
    c.rounded_rect(x0, y0, x1, y1, r, color=color, width=width, fill=tint(color, k))
    return at
