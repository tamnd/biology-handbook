"""C1, Chapter 3. Shared colours and parts for the figures of "Two plans of cells".

One colour means one thing in the whole chapter: the membrane, the living cytoplasm, the DNA, the ribosomes and the
store (the vacuole). The three domains keep one colour each where a tree or a ruler shows them. The rust-red accent
marks the one thing the reader must find, almost always the nucleus. The rest is drawn in ink and grey. No part is told
by its colour alone: each has a shape and a label too. The cells are our own drawings, built from simple shapes; they
are models, not any one real cell.
"""

import numpy as np

# The shared-part colours (names of the biology palette of bhb.figlib).
MEMBRANE = "membrane"   # the skin, a brown double line
DNA = "dna"             # the DNA thread and the free loop, blue
RIBO = "rna"            # grains of ribosomes, orange
STORE = "water"         # the vacuole, a pale blue bag
WALL = "wall"           # the cell wall, olive
CHLORO = "plastid"      # chloroplasts, green
NUCLEUS = "accent"      # the nucleus, the rust-red accent
CYTO = "#ECE5D4"        # the living cytoplasm, a pale warm fill

# The three domains, one colour each, used only where no accent appears (the tree and the ruler).
BACTERIA = "series1"
ARCHAEA = "series2"
EUKARYA = "series3"


def blob(centre, rx, ry, seed, wobble=0.12, n=72, modes=(2, 3, 5)):
    """A closed organic outline about `centre`, roughly an ellipse of half-widths rx and ry, with a gentle wobble."""
    rng = np.random.default_rng(seed)
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    r = np.ones(n)
    for m in modes:
        r += wobble * rng.uniform(0.4, 1.0) * np.sin(m * a + rng.uniform(0, 2 * np.pi)) / m
    x = centre[0] + rx * r * np.cos(a)
    y = centre[1] + ry * r * np.sin(a)
    return np.stack([x, y], axis=1)


def coil(centre, rx, ry, seed, turns=5.0, n=260):
    """A wandering thread that stays inside an ellipse: the coiled DNA. Open for a thread, used closed for a loop."""
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 1, n)
    ang = turns * 2 * np.pi * t + 0.6 * np.sin(7 * np.pi * t)
    rad = 0.30 + 0.62 * np.abs(np.sin(3.3 * np.pi * t + rng.uniform(0, 1)))
    x = centre[0] + rx * rad * np.cos(ang)
    y = centre[1] + ry * rad * np.sin(ang)
    return np.stack([x, y], axis=1)


def loop(centre, rx, ry, seed, n=200, wobble=0.22):
    """A closed, folded loop of DNA, as the single chromosome of a prokaryote."""
    rng = np.random.default_rng(seed)
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    r = 1 + wobble * (np.sin(5 * a + rng.uniform(0, 2)) + 0.6 * np.sin(9 * a + rng.uniform(0, 2)))
    x = centre[0] + rx * r * np.cos(a)
    y = centre[1] + ry * r * np.sin(a)
    return np.stack([x, y], axis=1)


def scatter(poly, seed, k, r):
    """`k` points inside the polygon `poly`, no nearer than `r` to each other: places for grains of ribosomes."""
    rng = np.random.default_rng(seed)
    x0, y0 = poly.min(0)
    x1, y1 = poly.max(0)
    out = []
    for _ in range(4000):
        if len(out) >= k:
            break
        p = np.array([rng.uniform(x0, x1), rng.uniform(y0, y1)])
        if _inside(poly, p) and all(np.hypot(*(p - q)) > r for q in out):
            out.append(p)
    return np.array(out) if out else np.empty((0, 2))


def _inside(poly, p):
    x, y = p
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            inside = not inside
        j = i
    return inside


def grains(c, pts, r, color=RIBO):
    """Round grains of radius `r` (units of the canvas) at `pts`: ribosomes, drawn larger than true so they show."""
    for p in pts:
        c.circle(p, r, fill=color, color=color, width=0.3)


def membrane_circle(c, centre, r, gap, color=MEMBRANE, fill=None):
    """A round cell edge as a double line (the membrane), with an optional cytoplasm fill inside."""
    if fill is not None:
        c.circle(centre, r, fill=fill, color=None)
    c.circle(centre, r, color=color, width=1.1)
    c.circle(centre, r - gap, color=color, width=0.6)


def sausage(c, centre, long, wide, angle, seed, color="ink"):
    """A mitochondrion: a rounded capsule with a folded inner line."""
    rng = np.random.default_rng(seed)
    out = blob(centre, long / 2, wide / 2, seed, wobble=0.05, n=48)
    ca, sa = np.cos(np.radians(angle)), np.sin(np.radians(angle))
    rot = np.array([[ca, -sa], [sa, ca]])
    out = (out - centre) @ rot.T + centre
    c.path(out, color=color, width=0.7, closed=True, fill="#FBF6EC")
    t = np.linspace(0.12, 0.88, 7)
    x = centre[0] + (t - 0.5) * long
    y = centre[1] + 0.20 * wide * np.sin(np.linspace(0, 4 * np.pi, 7) + rng.uniform(0, 1))
    inner = np.stack([x, y], axis=1)
    c.path((inner - centre) @ rot.T + centre, color=color, width=0.5)


def flagellum(c, start, direction, length, seed, color="ink"):
    """A wavy tail that drives a cell through water."""
    rng = np.random.default_rng(seed)
    s = np.linspace(0, 1, 60)
    along = np.array(direction, float)
    along = along / np.hypot(*along)
    perp = np.array([-along[1], along[0]])
    amp = 0.18 * length * np.clip(s * 6, 0, 1)
    wave = amp * np.sin(2 * np.pi * 3.0 * s + rng.uniform(0, 2))
    pts = np.array(start) + np.outer(s * length, along) + np.outer(wave, perp)
    c.path(pts, color=color, width=0.7)


def draw_bacterium(c, centre, length, width, seed=1, flagella=0, tail_len=None):
    """A rod-shaped prokaryote: a wall, a membrane, a free loop of DNA and grains of ribosomes. Returns label spots."""
    cx, cy = centre
    half, r = length / 2, width / 2
    tail_len = tail_len if tail_len is not None else 1.3 * length
    for i in range(flagella):
        ang = 180 + (i - (flagella - 1) / 2) * 22
        d = (np.cos(np.radians(ang)), np.sin(np.radians(ang)))
        flagellum(c, (cx - half + 0.05, cy + (i - (flagella - 1) / 2) * 0.18 * width), d, tail_len, seed + i)
    c.rounded_rect(cx - half, cy - r, cx + half, cy + r, r, fill=CYTO, color=None)
    c.rounded_rect(cx - half, cy - r, cx + half, cy + r, r, color=WALL, width=1.1)
    g = 0.14 * width
    c.rounded_rect(cx - half + g, cy - r + g, cx + half - g, cy + r - g, r - g, color=MEMBRANE, width=0.7)
    body = blob(centre, half * 0.98, r * 0.98, seed, wobble=0.02, n=60)
    lp = loop(centre, 0.42 * length, 0.30 * width, seed + 3)
    c.path(lp, color=DNA, width=1.0, closed=True)
    pts = scatter(body * 0.82 + np.array(centre) * 0.18, seed + 5, 11, 0.20 * width)
    grains(c, pts, 0.07 * width)
    return {"wall": (cx + half * 0.5, cy + r), "DNA": (cx, cy), "ribosome": tuple(pts[0]) if len(pts) else centre,
            "membrane": (cx - half * 0.5, cy - r),
            "flagellum": (cx - half - 0.4 * tail_len, cy) if flagella else None}


def draw_animal(c, centre, radius, seed=2, accent_nucleus=True, rooms=True):
    """A round eukaryote: a membrane, a nucleus, mitochondria, rough ER, Golgi, lysosomes and grains of ribosomes."""
    cx, cy = centre
    membrane_circle(c, centre, radius, 0.06 * radius, fill=CYTO)
    npos = (cx - 0.18 * radius, cy + 0.12 * radius)
    nr = 0.34 * radius
    ncol = NUCLEUS if accent_nucleus else DNA
    c.circle(npos, nr, fill=ncol, color=ncol, width=1.0)
    c.circle(npos, nr, color="#5A1E10" if accent_nucleus else "ink", width=0.8)
    rng = np.random.default_rng(seed)
    for i in range(4):          # chromosomes as pale squiggles inside the nucleus
        a = 2 * np.pi * i / 4 + 0.3
        s = np.linspace(0, 1, 18)
        x = npos[0] + nr * 0.5 * np.cos(a) + nr * 0.33 * np.sin(5 * np.pi * s + i)
        y = npos[1] + nr * 0.5 * np.sin(a) + nr * 0.33 * (s - 0.5)
        c.path(np.stack([x, y], axis=1), color="white", width=0.5)
    if rooms:
        for i, ang in enumerate((300, 20, 70, 340)):
            p = (cx + 0.62 * radius * np.cos(np.radians(ang)), cy + 0.62 * radius * np.sin(np.radians(ang)))
            sausage(c, p, 0.42 * radius, 0.17 * radius, ang + 90, seed + 10 + i)
        _er(c, (npos[0] + nr + 0.10 * radius, npos[1] - 0.2 * radius), 0.5 * radius, seed)
        _golgi(c, (cx + 0.12 * radius, cy - 0.52 * radius), 0.42 * radius)
        for i, ang in enumerate((150, 210, 110)):
            p = (cx + 0.78 * radius * np.cos(np.radians(ang)), cy + 0.78 * radius * np.sin(np.radians(ang)))
            c.circle(p, 0.07 * radius, color="ink", width=0.6, fill="#F0F0F0")
    body = blob(centre, radius * 0.9, radius * 0.9, seed, wobble=0.0, n=60)
    pts = scatter(body, seed + 30, 26, 0.12 * radius)
    pts = [p for p in pts if np.hypot(*(p - np.array(npos))) > nr + 0.1 * radius]
    grains(c, np.array(pts), 0.035 * radius)
    return {"nucleus": npos, "mitochondrion": (cx + 0.62 * radius, cy - 0.3 * radius),
            "membrane": (cx, cy + radius), "ribosome": tuple(pts[0]) if pts else centre}


def _er(c, at, size, seed):
    """A folded sheet of rough endoplasmic reticulum with grains on it."""
    rng = np.random.default_rng(seed + 7)
    s = np.linspace(0, 1, 40)
    for k in range(3):
        y = at[1] + (k - 1) * 0.22 * size
        x = at[0] + (s - 0.5) * size
        yy = y + 0.05 * size * np.sin(2 * np.pi * 2 * s + k)
        c.path(np.stack([x, yy], axis=1), color="ink", width=0.6)
        for xi, yi in zip(x[::7], yy[::7]):
            c.circle((xi, yi + 0.03 * size), 0.018 * size, fill=RIBO, color=RIBO, width=0.2)


def _golgi(c, at, size):
    """A stack of flat sacs: the Golgi apparatus."""
    for k in range(4):
        y = at[1] + (k - 1.5) * 0.12 * size
        bend = 0.08 * size * (1 - 2 * abs(k - 1.5) / 3)
        s = np.linspace(-0.5, 0.5, 20)
        x = at[0] + s * size
        yy = y + bend * (1 - (2 * s) ** 2)
        c.path(np.stack([x, yy], axis=1), color="ink", width=0.6)


def draw_plant(c, centre, half_w, half_h, seed=4, accent_nucleus=True, rooms=True):
    """A box-shaped plant cell: a thick wall, a membrane, a big vacuole, a nucleus, mitochondria and chloroplasts."""
    cx, cy = centre
    x0, y0, x1, y1 = cx - half_w, cy - half_h, cx + half_w, cy + half_h
    rr = 0.14 * min(half_w, half_h)
    c.rounded_rect(x0, y0, x1, y1, rr, fill=CYTO, color=None)
    c.rounded_rect(x0, y0, x1, y1, rr, color=WALL, width=1.6)
    t = 0.10 * min(half_w, half_h)
    c.rounded_rect(x0 + t, y0 + t, x1 - t, y1 - t, rr, color=MEMBRANE, width=0.7)
    vac = blob(centre, half_w * 0.74, half_h * 0.72, seed + 1, wobble=0.05, n=60)
    c.path(vac, color=STORE, width=0.9, closed=True, fill="#E6F2F6")
    npos = (cx - half_w * 0.56, cy + half_h * 0.5)
    nr = 0.22 * min(half_w, half_h)
    ncol = NUCLEUS if accent_nucleus else DNA
    c.circle(npos, nr, fill=ncol, color=ncol, width=1.0)
    c.circle(npos, nr, color="#5A1E10" if accent_nucleus else "ink", width=0.8)
    if not rooms:
        return {"nucleus": npos, "cell wall": (cx + half_w, cy),
                "vacuole": (cx + half_w * 0.2, cy - half_h * 0.1)}
    for i, ang in enumerate((210, 150, 30, 330)):
        p = (cx + 0.80 * half_w * np.cos(np.radians(ang)), cy + 0.80 * half_h * np.sin(np.radians(ang)))
        _chloroplast(c, p, 0.26 * min(half_w, half_h), ang + 90, seed + 20 + i)
    for i, ang in enumerate((255, 285)):
        p = (cx + 0.5 * half_w * np.cos(np.radians(ang)), cy + 0.8 * half_h * np.sin(np.radians(ang)))
        sausage(c, p, 0.34 * min(half_w, half_h), 0.13 * min(half_w, half_h), ang, seed + 40 + i)
    return {"nucleus": npos, "cell wall": (cx + half_w, cy),
            "vacuole": (cx + half_w * 0.2, cy - half_h * 0.1),
            "chloroplast": (cx + 0.80 * half_w * np.cos(np.radians(30)), cy + 0.80 * half_h * np.sin(np.radians(30)))}


def _chloroplast(c, at, size, angle, seed):
    """A green oval with a few stacks of discs (grana)."""
    out = blob(at, size, 0.55 * size, seed, wobble=0.04, n=40)
    ca, sa = np.cos(np.radians(angle)), np.sin(np.radians(angle))
    rot = np.array([[ca, -sa], [sa, ca]])
    out = (out - at) @ rot.T + at
    c.path(out, color=CHLORO, width=0.8, closed=True, fill="#DDEBDD")
    for k in range(3):
        p = np.array(at) + (rot @ np.array([(k - 1) * 0.42 * size, 0]))
        for j in range(3):
            c.segment(p + rot @ np.array([0, (j - 1) * 0.14 * size]) - rot @ np.array([0.12 * size, 0]),
                      p + rot @ np.array([0, (j - 1) * 0.14 * size]) + rot @ np.array([0.12 * size, 0]),
                      color=CHLORO, width=0.5)
