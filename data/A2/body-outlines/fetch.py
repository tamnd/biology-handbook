"""Make the outlines of the human body in `extract/` from the meshes of BodyParts3D 4.0.

Source: BodyParts3D, The Database Center for Life Science, DOI 10.18908/lsdba.nbdc00837-000, licence CC BY 4.0. The program reads one archive, `isa_BP3D_4.0_obj_99.zip` (142,717,267 bytes, 2,234 meshes), and does not unpack it.

Axes. The archive has x to the left side of the body, y to the back and z up, in millimetres. The outlines move the origin: x = 0 is the middle plane, y = 0 is the frontal plane through the centres of the heads of the two femurs, z = 0 is the ground below the feet.

- front view, seen by a viewer who faces the body: u = x, v = z. The right side of the body is at the left of the picture.
- side view, seen from the left side of the body: u = y, v = z. The face looks to the left of the picture.
- cross-section, seen from below as a doctor looks at a scan: u = x, v = -y. The front of the body is at the top, and its right side is at the left of the picture.

Each file of `extract/` is one group of parts:

    parts.<name>.kind      "mesh" (projected from the archive), "derived" (made from other meshes) or "schematic" (placed by hand)
    parts.<name>.elements  the element files of the archive, for example FJ3259
    parts.<name>.front     {"right" | "left" | "mid": [shape, ...]}
    parts.<name>.side      the same; a paired part has only "left", if its two sides are mirror images

A shape is a list of rings, the outer edge first and then the holes. A ring is a flat list u1, v1, u2, v2, ... in millimetres. In the files cut-*.json each part has the key "cut" in the place of "front" and "side".

Run:

    python fetch.py --download DIR    # get the archive into DIR (143 MB)
    uv run --no-project --with numpy --with shapely python fetch.py --build DIR
    python fetch.py --check           # test the files against SHA256SUMS
"""

import hashlib
import json
import math
import re
import sys
import urllib.request
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "extract"
SUMS = HERE / "SHA256SUMS"
NAME = "isa_BP3D_4.0_obj_99.zip"
URL = "https://dbarchive.biosciencedbc.jp/data/bodyparts3d/LATEST/" + NAME
SHA = "ac7d9ab0b3d75b4c75445f0f39e3782f309bbb321d2191f449773107ae504793"

# The new origin in the axes of the archive, in mm.
Y0, Z0 = -78.0, -78.0


def ids(text):
    """'3199 3200-3202 1512M' -> ['FJ3199', 'FJ3200', ...]."""
    out = []
    for word in text.split():
        if "-" in word:
            a, b = word.split("-")
            out += [f"FJ{n}" for n in range(int(a), int(b) + 1)]
        else:
            out.append("FJ" + word)
    return out


def pair(left, right):
    return {"left": ids(left), "right": ids(right)}


def mirror(right):
    """Muscles: the left one has the number of the right one and the letter M."""
    return {"left": [i + "M" for i in ids(right)], "right": ids(right)}


def mid(text):
    return {"mid": ids(text)}


VERTEBRAE = "3176 3177 3161 3164 3167 3170 3172 3158 3160 3163 3166 3169 3171 3173 3174 3175 3154 3155 3156 3157 3159 3162 3165 3168"
DISKS = "3202 3213 3218-3224 3203-3210 3212 3214-3217"
RIBS_L = "3225-3236"
RIBS_R = "3330 3331 3332 3334 3336 3338 3340 3342 3344 3346 3347 3348"
CARTILAGE_L = "3239 3242 3245 3248 3251 3254 3255"
CARTILAGE_R = "3333 3335 3337 3339 3341 3343 3345"
LIVER = "1858 2409 2816 2818-2824"
HEART = "2428 2438 2439 2422-2425"

# Parts by group. "each" keeps one shape for each element file.
GROUPS = {
    "surface": {"skin": mid("2810 2811")},
    "skeleton": {
        "skull": mid("3199 3200 3309 3274 3380 3281 3386 3394 3269 3375 3287 3392 3272 3378 3265 3371 3273 3379 1261-1267 1275-1281"),
        "mandible": mid("3289 1254-1260 1268-1274"),
        "spine": mid(VERTEBRAE + " " + DISKS),
        "vertebrae": {"each": True, **mid(VERTEBRAE)},
        "disks": {"each": True, **mid(DISKS)},
        "sacrum": mid("3393"),
        "ribs": {"each": True, **pair(RIBS_L, RIBS_R)},
        "costal-cartilages": {"each": True, **pair(CARTILAGE_L, CARTILAGE_R)},
        "sternum": mid("3290 3178 3153"),
        "clavicle": pair("3237", "3362"),
        "scapula": pair("3279", "3384"),
        "hip-bone": pair("3288", "3152"),
        "humerus": pair("3262", "3368"),
        "radius": pair("3277", "3349"),
        "ulna": pair("3286", "3391"),
        "hand-bones": pair("@FMA9714 3257 3261 3268 3276 3278 3283 3284 3285", "@FMA9713 3361 3367 3374 3382 3383 3388 3389 3390"),
        "femur": pair("3259", "3365"),
        "patella": pair("3275", "3381"),
        "tibia": pair("3282", "3387"),
        "fibula": pair("3260", "3366"),
        "foot-bones": pair("@FMA11344", "@FMA11343"),
    },
    "nerves": {
        "brain": mid("@FMA50801"),
        "cerebellum": mid("1781 1830"),
        "brainstem": mid("1770 1817 1775 1822 1769 1831"),
        "brain-ventricles": mid("1730 1731 1738 1767 1814"),
        "pituitary": mid("1796"),
        "eye": pair("1317 1289", "1368 1340"),
    },
    "throat": {
        "tongue": mid("2761"),
        "larynx": mid("2808 2440"),
        "hyoid": mid("2772"),
        "epiglottis": mid("2770"),
    },
    "chest": {
        "trachea": mid("2541"),
        "main-bronchus": pair("2450", "2539"),
        "heart": mid(HEART),
        "left-ventricle": mid("2422"),
        "right-ventricle": mid("2423"),
        "right-atrium": mid("2424"),
        "left-atrium": mid("2425"),
        "thymus": mid("3150 3151"),
        "diaphragm": mid("3131"),
        "oesophagus": mid("2563"),
    },
    "belly": {
        "stomach": mid("2564"),
        "duodenum": mid("2573"),
        "small-intestine": mid("2574-2628"),
        "small-intestine-loops": {"each": True, **mid("2574-2628")},
        "large-intestine": mid("2566 2572 2567 2571"),
        "ascending-colon": mid("2566"),
        "transverse-colon": mid("2572"),
        "descending-colon": mid("2567"),
        "rectum": mid("2571"),
        "appendix": mid("2565"),
        "liver": mid(LIVER),
        "gall-bladder": mid("2817"),
        "pancreas": mid("1895 2629"),
        "spleen": mid("2561"),
    },
    "urinary": {
        "kidney": pair("3145", "3147"),
        "adrenal-gland": pair("3129", "3130"),
        "ureter": pair("3144", "3146"),
        "bladder": mid("3149"),
    },
    "arteries": {
        "aorta": mid("3413 3411 3427 1931 1932"),
        "pulmonary-artery": mid("2966 2924 3019"),
        "head-arteries": pair("3483", "3417 3564"),
        "arm-arteries": pair("3479 2216 2219 2242 2258", "3579 2268 2271 2294 2310"),
        "renal-artery": pair("3476", "3576"),
        "gut-arteries": mid("3421 3644"),
        "leg-arteries": pair("3464 3466 2074 2086 2065 2087", "3565 3567 2143 2170 2130 2172"),
    },
    "veins": {
        "superior-vena-cava": mid("3645"),
        "inferior-vena-cava": mid("3441 3659"),
        "head-veins": pair("3482 3485", "3583 3585"),
        "arm-veins": pair("3486 2217 2218 2220 2313", "3587 2269 2270 2272 2341"),
        "renal-vein": pair("3477 3478", "3577 3578"),
        "portal-vein": mid("3082 3102 3122 3647"),
        "leg-veins": pair("3465 3484 3522 2102 2117 2118", "3566 3568 2144 2171 2173"),
        "great-saphenous-vein": pair("2103", "2145"),
    },
    "muscles": {
        "deltoid": mirror("1467 1468 1513"),
        "biceps": mirror("1512 1478"),
        "triceps": mirror("1477 1479 1480"),
        "brachialis": mirror("1486"),
        "forearm-flexors": mirror("1473 1474 1475 1496 1497"),
        "forearm-extensors": mirror("1472 1487 1489 1490 1492"),
        "pectoralis-major": mirror("1446 1447 1464"),
        "trapezius": mirror("1520 1521 1554"),
        "external-oblique": mirror("1452"),
        "erector-spinae": mirror("1527 1528 1535"),
        "gluteus-maximus": mirror("1418"),
        "quadriceps": mirror("1433 1441 1442 1443"),
        "sartorius": mirror("1434"),
        "adductors": mirror("1401-1404 1421"),
        "hamstrings": mirror("1395 1444 1435 1436"),
        "gastrocnemius": mirror("1394 1397"),
        "soleus": mirror("1437"),
        "calcaneal-tendon": mirror("1405"),
        "tibialis-anterior": mirror("1439"),
    },
}
# Neck muscle: both sides are files of their own.
GROUPS["muscles"]["sternocleidomastoid"] = pair("1573", "1595")

# Paired parts of which the two sides differ: the side view keeps both.
BOTH_SIDES = {"kidney", "lung", "adrenal-gland"}

# Thin tubes: they get no rounding that would break them.
TUBES = {"arm-veins", "leg-veins", "arm-arteries", "leg-arteries", "head-arteries", "head-veins", "ureter", "renal-artery", "renal-vein", "gut-arteries", "portal-vein", "great-saphenous-vein", "hyoid", "epiglottis"}

# Parts with a rounding of their own, in mm.
ROUND = {"brain-ventricles": 2.5, "larynx": 2.5, "brain": 2.5, "cerebellum": 2.5, "trachea": 4.0, "heart": 6.0}

# The heights of the three cross-sections, in mm above the ground.
CUT_CHEST, CUT_BELLY, CUT_THIGH = 1300.0, 1118.0, 700.0


# ---------------------------------------------------------------- meshes


class Meshes:
    def __init__(self, folder):
        self.zip = zipfile.ZipFile(folder / NAME)
        self.stem = NAME.removesuffix(".zip")
        self.keep = folder / "cache"
        self.keep.mkdir(exist_ok=True)
        self.seen = {}
        self.compound = {}
        for line in (folder / "partof_element_parts.txt").read_text(encoding="utf-8").splitlines()[1:]:
            fma, _, element = line.split("\t")
            self.compound.setdefault(fma, []).append(element.strip())

    def expand(self, names):
        out = []
        for n in names:
            out += self.compound[n[3:]] if n.startswith("FJ@") else [n]
        return out

    def get(self, name):
        """Vertices in the axes of the outlines, and the triangles."""
        store = self.keep / f"{name}.npz"
        if name not in self.seen and store.exists():
            with np.load(store) as f:
                self.seen[name] = (f["v"], f["t"])
        if name not in self.seen:
            v, t = [], []
            for line in self.zip.read(f"{self.stem}/{name}.obj").decode("utf-8", "replace").splitlines():
                if line.startswith("v "):
                    v.append([float(a) for a in line.split()[1:4]])
                elif line.startswith("f "):
                    p = [int(a.split("/")[0]) - 1 for a in line.split()[1:]]
                    t += [(p[0], p[i], p[i + 1]) for i in range(1, len(p) - 1)]
            self.seen[name] = (np.array(v) - [0.0, Y0, Z0], np.array(t))
            np.savez(store, v=self.seen[name][0], t=self.seen[name][1])
        return self.seen[name]

    def shadow(self, name, axis):
        """The union of all triangles of a mesh, projected along y (axis 0) or along x (axis 1)."""
        store = self.keep / f"{name}-{axis}.wkb"
        if store.exists():
            return shapely.from_wkb(store.read_bytes())
        v, t = self.get(name)
        q = v[:, [axis, 2]][t]
        a = (q[:, 1, 0] - q[:, 0, 0]) * (q[:, 2, 1] - q[:, 0, 1]) - (q[:, 2, 0] - q[:, 0, 0]) * (q[:, 1, 1] - q[:, 0, 1])
        g = shapely.union_all(shapely.buffer(shapely.polygons(q[abs(a) > 1e-4]), 0.01, join_style="mitre"))
        store.write_bytes(shapely.to_wkb(g))
        return g

    def cut(self, names, z):
        """The filled section of the meshes at the height z, as x and y."""
        out = []
        for name in names:
            v, t = self.get(name)
            if not v[:, 2].min() < z < v[:, 2].max():
                continue
            q = v[t]
            up = q[:, :, 2] > z
            net = []
            for k in range(3):
                # The corner k is on one side of the plane and the other two corners are on the other side.
                a, b, c = k, (k + 1) % 3, (k + 2) % 3
                h = q[(up[:, a] != up[:, b]) & (up[:, a] != up[:, c])]
                f = ((z - h[:, a, 2]) / (h[:, b, 2] - h[:, a, 2]))[:, None]
                g = ((z - h[:, a, 2]) / (h[:, c, 2] - h[:, a, 2]))[:, None]
                net.append(np.stack([h[:, a, :2] + f * (h[:, b, :2] - h[:, a, :2]), h[:, a, :2] + g * (h[:, c, :2] - h[:, a, :2])], 1))
            net = np.round(np.concatenate(net), 3)
            net = net[(net[:, 0] != net[:, 1]).any(1)]
            if not len(net):
                continue
            net = shapely.union_all(shapely.linestrings(net))
            rings = shapely.build_area(net)
            # A mesh with an open edge gives a line that does not close: keep the line as a thin band.
            if rings.area < 0.02 * net.convex_hull.area:
                rings = rings.union(net.buffer(1.0))
            out.append(rings)
        return shapely.union_all(out) if out else Polygon()


# ---------------------------------------------------------------- outlines


def polygons(g):
    if g.is_empty:
        return []
    return [p for p in getattr(g, "geoms", [g]) if p.geom_type == "Polygon"]


def calm(g, r, tol, holes=0.01, least=0.01):
    """Close gaps, round the corners, drop small holes and small islands, and simplify."""
    g = g.buffer(r).buffer(-2 * r).buffer(r)
    parts = sorted(polygons(g), key=lambda p: -p.area)
    if not parts:
        return []
    big = parts[0].area
    out = []
    for p in parts:
        if p.area < least * big:
            continue
        p = Polygon(p.exterior, [h for h in p.interiors if Polygon(h).area > holes * big])
        out.append(Polygon(thin(p.exterior, tol), [thin(h, tol) for h in p.interiors]))
    return out


def thin(ring, tol):
    """Simplify a ring twice, with two starting points, so that no point stays only because the ring starts there."""
    for _ in range(2):
        pts = list(ring.simplify(tol).coords)[:-1]
        k = len(pts) // 2
        ring = LinearRing(pts[k:] + pts[:k])
    return ring


def shapes(parts, step):
    """Polygons -> lists of flat rings, rounded to `step` mm."""

    def ring(line):
        flat = []
        for a, b in list(line.coords)[:-1]:
            for value in (a, b):
                k = round(value / step) * step
                flat.append(int(k) if step >= 1 else round(k, 1))
        return flat

    return [[ring(p.exterior)] + [ring(h) for h in p.interiors] for p in parts]


def settings(g):
    x0, y0, x1, y1 = g.bounds
    size = max(x1 - x0, y1 - y0)
    tol = min(max(size / 350, 0.12), 1.2)
    return min(max(size / 90, 0.25), 3.0), tol, 1 if size > 250 else 0.1


def outline(g, **kw):
    r, tol, step = settings(g)
    return shapes(calm(g, kw.pop("r", r), tol, **kw), step)


def project(mesh, name, spec):
    """One part from the archive -> its record."""
    each = spec.get("each", False)
    record = {"kind": "mesh", "elements": []}
    for view, axis in (("front", 0), ("side", 1)):
        record[view] = {}
        for side in ("mid", "right", "left"):
            if side not in spec or (view == "side" and side == "right" and name not in BOTH_SIDES):
                continue
            names = mesh.expand(spec[side])
            if view == "front":
                record["elements"] += names
            shadows = [mesh.shadow(n, axis) for n in names]
            if each:
                record[view][side] = [s for g in shadows for s in shapes(calm(g, 1.0, 0.6, holes=1.0, least=0.2), 1)]
                continue
            g = shapely.union_all(shadows)
            if name == "skin" and view == "side":
                g = calm_trunk(g)
            if name in TUBES:
                record[view][side] = shapes(calm(g.buffer(0.5), 0.8, 0.5, least=0.004), 0.1)
            elif name in ROUND:
                record[view][side] = outline(g, r=ROUND[name])
            elif name == "skin":
                record[view][side] = shapes(calm(g, 3.0, 0.7), 1)
            elif name == "small-intestine":
                record[view][side] = outline(g, r=9.0, holes=0.2)
            else:
                record[view][side] = outline(g)
    return record


def calm_trunk(g):
    """Side view of the skin: a straight line joins the belly and the thigh in front of the hands and the groin."""
    top, low = 910.0, 670.0
    edge = lambda z: g.intersection(LineString([(-400, z), (400, z)])).bounds[0]
    a, b = edge(top), edge(low)
    g = g.union(Polygon([(a, top), (b, low), (b + 60, low), (a + 60, top)]))
    g = g.difference(Polygon([(a, top), (b, low), (-400, low), (-400, top)]))
    # Round the two ends of the line.
    band = shapely.box(-400, low - 60, 400, top + 60)
    return g.difference(band).union(g.buffer(40).buffer(-80).buffer(40).intersection(band))


# ---------------------------------------------------------------- derived parts


def lung_cut(mesh, z):
    """The two lungs at the height z: the space inside the ribs, above the diaphragm and beside the middle of the chest."""
    ribs = mesh.cut(ids(RIBS_L + " " + RIBS_R + " " + CARTILAGE_L + " " + CARTILAGE_R), z)
    if ribs.is_empty:
        return {}
    space = ribs.convex_hull.buffer(-4).difference(ribs.buffer(1.5)).difference(shapely.box(-4, -400, 4, 400))
    spine = mesh.cut(ids(VERTEBRAE + " " + DISKS), z)
    middle = [mesh.cut(ids(HEART + " 2966 3413 3411 3427 1931 3645 3441 3659 2541 2563 3150 3151 3290 3178 3417 3483 3564 3482 3583"), z), spine]
    space = space.difference(shapely.union_all(middle).buffer(16).buffer(-13))
    below = mesh.cut(ids("3131 " + LIVER + " 2564 2561"), z)
    for p in polygons(below.buffer(12).buffer(-11)):
        space = space.difference(Polygon(p.exterior))
    space = space.buffer(-4).buffer(4)
    out = {}
    for p in polygons(space):
        side = "left" if p.centroid.x > 0 else "right"
        if p.area > 300 and p.area > (out[side].area if side in out else 0):
            out[side] = p
    return out


def lungs(mesh):
    step = 4.0
    bands = {(v, s): [] for v in ("front", "side") for s in ("left", "right")}
    # The lower edge of the lung at rest lies at the level of the vertebra T10: stop at the disk below it.
    z = float(mesh.get("FJ3209")[0][:, 2].mean())
    while z < 1450:
        for side, p in lung_cut(mesh, z).items():
            x0, y0, x1, y1 = p.bounds
            bands["front", side].append(shapely.box(x0, z - step / 2 - 0.1, x1, z + step / 2 + 0.1))
            bands["side", side].append(shapely.box(y0, z - step / 2 - 0.1, y1, z + step / 2 + 0.1))
        z += step
    record = {"kind": "derived", "elements": [], "front": {}, "side": {}}
    for (view, side), boxes in bands.items():
        g = shapely.union_all(boxes)
        g = max(polygons(g), key=lambda p: p.area)
        record[view][side] = shapes(calm(g, 16.0, 0.8), 1)
    return record


def canal(mesh):
    """The middle of the vertebral canal at each vertebra: (x, y, z)."""
    out = []
    for name in ids(VERTEBRAE):
        v, _ = mesh.get(name)
        best = None
        for z in np.arange(v[:, 2].min() + 1, v[:, 2].max(), 1.5):
            for p in polygons(mesh.cut([name], z)):
                for h in p.interiors:
                    q = Polygon(h)
                    if q.area > 90 and (best is None or q.area < best[0]):
                        best = (q.area, q.centroid.x, q.centroid.y, z)
        if best:
            out.append(best[1:])
    return out


def cord(mesh):
    """The spinal cord: a band 10 mm wide in the middle of the canal, from the medulla to the disk between L1 and L2."""
    marrow = np.vstack([mesh.get(n)[0] for n in ids("1769 1831")])
    low = marrow[marrow[:, 2] < marrow[:, 2].min() + 3].mean(0)
    end = mesh.get("FJ3212")[0][:, 2].mean()
    points = sorted([tuple(low)] + [p for p in canal(mesh) if p[2] < low[2] - 8], key=lambda p: -p[2])
    zs = np.array([p[2] for p in points])[::-1]
    z = np.linspace(end, low[2], 60)
    record = {"kind": "derived", "elements": ["FJ3212"] + ids("1769 1831 " + VERTEBRAE), "front": {}, "side": {}}
    line = [np.interp(z, zs, np.array([p[k] for p in points])[::-1]) for k in (0, 1)]
    kernel = np.ones(7) / 7
    line = [np.convolve(np.pad(a, 3, mode="edge"), kernel, "valid") for a in line]
    record["length_mm"] = round(float(np.sum(np.sqrt(np.diff(line[0]) ** 2 + np.diff(line[1]) ** 2 + np.diff(z) ** 2))))
    for view, a in (("front", line[0]), ("side", line[1])):
        core = LineString(list(zip(a, z))).buffer(5.0, cap_style="flat")
        # The lower end is a cone.
        cone = Polygon([(a[6] - 5, z[6]), (a[0], z[0] - 4), (a[6] + 5, z[6])])
        core = core.difference(shapely.box(-400, 0, 400, z[6])).union(cone)
        record[view]["mid"] = shapes(calm(core, 0.5, 0.3), 0.1)
    return record


def thyroid(mesh):
    """A schematic thyroid gland: two lobes of 45 mm and an isthmus, at the place that the cartilages and the trachea give."""
    ring = mesh.get("FJ2440")[0]
    pipe = mesh.get("FJ2541")[0]
    pipe = pipe[pipe[:, 2] > pipe[:, 2].max() - 40]
    x, half = pipe[:, 0].mean(), (pipe[:, 0].max() - pipe[:, 0].min()) / 2
    y0 = pipe[:, 1].min()
    z = ring[:, 2].min()
    record = {"kind": "schematic", "elements": ["FJ2440", "FJ2541"], "front": {}, "side": {}}

    def oval(cx, cy, a, b, tilt):
        return shapely.affinity.rotate(shapely.affinity.scale(shapely.Point(cx, cy).buffer(1, quad_segs=12), a, b), tilt, origin=(cx, cy))

    wing = half + 4
    front = shapely.union_all([oval(x - wing, z - 4, 8, 22.5, -8), oval(x + wing, z - 4, 8, 22.5, 8), shapely.box(x - wing, z - 22, x + wing, z - 9)])
    # The pipe leans to the back as it goes down, and the gland leans with it.
    side = oval(y0 + 9, z - 4, 9, 22.5, 12)
    for view, g in (("front", front), ("side", side)):
        record[view]["mid"] = shapes(calm(g, 2.0, 0.15), 0.1)
    return record


# ---------------------------------------------------------------- cross-sections


def turned(g):
    return shapely.affinity.scale(g, 1, -1, origin=(0, 0))


def section(mesh, z, parts, extra=None, keep=None):
    """Parts of one cross-section. `keep` is the outline of the skin that limits all other parts."""
    out = {}
    skin = mesh.cut(["FJ2810"], z)
    body = max((p for p in (Polygon(q.exterior) for q in polygons(skin)) if keep(p)), key=lambda p: p.area)
    todo = {"body": (["FJ2810"], body), **{k: (mesh.expand(v), None) for k, v in parts.items()}}
    todo.update({k: ([], g) for k, g in (extra or {}).items()})
    for name, (names, g) in todo.items():
        each = name.endswith("*")
        gs = [g] if g is not None else ([mesh.cut([n], z) for n in names] if each else [mesh.cut(names, z)])
        used = [n for n in names if mesh.get(n)[0][:, 2].min() < z < mesh.get(n)[0][:, 2].max()]
        found = []
        for g in gs:
            g = g.intersection(body)
            if g.is_empty or g.area < (45 if name == "muscle*" else 6):
                continue
            r = 2.5 if name == "heart" else 1.0 if g.area < 2000 else 1.6
            thin = min(r, 0.18 * math.sqrt(g.area))
            g = g.buffer(0.2)
            found += shapes(calm(turned(g), thin, 0.3 if g.area < 5000 else 0.6, holes=0.004, least=0.02), 0.1 if g.area < 5000 else 1)
        if found:
            out[name.rstrip("*")] = {"kind": "derived" if name.startswith("lung") else "mesh", "elements": used, "cut": {"mid": found}}
    return out


def muscle_names(mesh, z):
    """All files of the muscle block of the archive that the plane z meets."""
    names = [n for n in mesh.zip.namelist() if re.search(r"/FJ1(39\d|4\d\d|5\d\d|60\d)M?\.obj$", n)]
    out = []
    for n in names:
        name = Path(n).stem
        v, _ = mesh.get(name)
        if v[:, 2].min() < z < v[:, 2].max():
            out.append(name)
        mesh.seen.pop(name, None)
    return out


def cuts(mesh):
    trunk = lambda p: abs(p.centroid.x) < 40
    plain = ids
    z = CUT_CHEST
    air = lung_cut(mesh, z)
    big = {
        "muscle*": muscle_names(mesh, z),
        "ribs*": plain(RIBS_L + " " + RIBS_R),
        "costal-cartilages*": plain(CARTILAGE_L + " " + CARTILAGE_R),
        "sternum": plain("3290 3178 3153"),
        "vertebra": plain(VERTEBRAE + " " + DISKS),
        "scapula": plain("3279 3384"),
        "humerus*": plain("3262 3368"),
        "heart": plain(HEART),
        "left-ventricle": plain("2422"),
        "right-ventricle": plain("2423"),
        "right-atrium": plain("2424"),
        "left-atrium": plain("2425"),
        "aorta": plain("3413 3411 3427 1931"),
        "oesophagus": plain("2563"),
        "inferior-vena-cava": plain("3441 3659"),
        "bronchi": plain("2450 2539"),
    }
    out = {"cut-chest": section(mesh, z, big, {"lung-right": air["right"], "lung-left": air["left"]}, trunk)}
    z = CUT_BELLY
    big = {
        "muscle*": muscle_names(mesh, z),
        "ribs*": plain(RIBS_L + " " + RIBS_R),
        "costal-cartilages*": plain(CARTILAGE_L + " " + CARTILAGE_R),
        "vertebra": plain(VERTEBRAE + " " + DISKS),
        "liver": plain(LIVER),
        "gall-bladder": plain("2817"),
        "stomach": plain("2564"),
        "duodenum": plain("2573"),
        "small-intestine*": plain("2574-2628"),
        "ascending-colon": plain("2566"),
        "transverse-colon": plain("2572"),
        "descending-colon": plain("2567"),
        "pancreas": plain("1895 2629"),
        "spleen": plain("2561"),
        "kidney-right": plain("3147"),
        "kidney-left": plain("3145"),
        "renal-artery": plain("3476 3576"),
        "renal-vein": plain("3477 3478 3577 3578"),
        "aorta": plain("1932"),
        "inferior-vena-cava": plain("3441 3659"),
    }
    out["cut-belly"] = section(mesh, z, big, None, trunk)
    z = CUT_THIGH
    m = lambda text: [n + "M" for n in ids(text)]
    big = {
        "rectus-femoris": m("1433"),
        "vastus-lateralis": m("1442"),
        "vastus-medialis": m("1443"),
        "vastus-intermedius": m("1441"),
        "sartorius": m("1434"),
        "gracilis": m("1421"),
        "adductors": m("1401-1404"),
        "biceps-femoris": m("1395 1444"),
        "semimembranosus": m("1435"),
        "semitendinosus": m("1436"),
        "femur": plain("3259"),
        "femoral-artery": plain("2074"),
        "femoral-vein": plain("2102"),
        "great-saphenous-vein": plain("2103"),
    }
    out["cut-thigh"] = section(mesh, z, big, None, lambda p: p.centroid.x > 20 and p.area > 8000)
    return out


# ---------------------------------------------------------------- program


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(name, parts, z=None):
    head = {"set": "body-outlines", "unit": "mm"}
    if z is not None:
        head["height_mm"] = z
    body = ",\n".join(f"  {json.dumps(k)}: {json.dumps(v, separators=(',', ':'))}" for k, v in parts.items())
    text = json.dumps(head)[:-1] + ', "parts": {\n' + body + "\n}}\n"
    json.loads(text)
    (OUT / f"{name}.json").write_text(text, encoding="utf-8")
    print(f"{name}.json", len(text), "bytes,", len(parts), "parts")


def build(folder):
    if digest(folder / NAME) != SHA:
        sys.exit("the archive is not the one that this program was written for")
    OUT.mkdir(exist_ok=True)
    mesh = Meshes(folder)
    for group, parts in GROUPS.items():
        made = {name: project(mesh, name, spec) for name, spec in parts.items()}
        if group == "nerves":
            made["spinal-cord"] = cord(mesh)
        if group == "throat":
            made["thyroid-gland"] = thyroid(mesh)
        if group == "chest":
            made["lung"] = lungs(mesh)
        write(group, made)
    heights = {"cut-chest": CUT_CHEST, "cut-belly": CUT_BELLY, "cut-thigh": CUT_THIGH}
    for group, parts in cuts(mesh).items():
        write(group, parts, heights[group])
    SUMS.write_text("".join(f"{digest(p)}  extract/{p.name}\n" for p in sorted(OUT.glob("*.json"))), encoding="utf-8")


def download(folder):
    folder.mkdir(parents=True, exist_ok=True)
    for name in (NAME, "partof_element_parts.txt"):
        with urllib.request.urlopen(URL.replace(NAME, name), timeout=600) as r, open(folder / name, "wb") as f:
            while block := r.read(1 << 20):
                f.write(block)


def check():
    bad = 0
    for line in SUMS.read_text(encoding="utf-8").splitlines():
        want, name = line.split("  ")
        good = digest(HERE / name) == want
        bad += not good
        print("ok " if good else "BAD", name)
    return bad


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--build":
        import numpy as np
        import shapely
        import shapely.affinity
        from shapely.geometry import LinearRing, LineString, Polygon

        build(Path(sys.argv[2]))
    elif len(sys.argv) == 3 and sys.argv[1] == "--download":
        download(Path(sys.argv[2]))
    elif sys.argv[1:] == ["--check"]:
        sys.exit(1 if check() else 0)
    else:
        sys.exit(__doc__)
