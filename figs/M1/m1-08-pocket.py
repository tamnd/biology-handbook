"""M1, Chapter 8, fig:m1-08-pocket (section 2). Myoglobin with oxygen, and its pocket, from the coordinates of entry 1MBO."""

import importlib

import numpy as np

from _m1_08 import rows, say
from bhb.figlib import figure, tint

mp = importlib.import_module("bhb.figlib.mol.protein")
W, H = 5.29, 3.5
TILT = 24.0                                 # the pocket is seen from a little above the ring
LABELS = [
    (0.45, 7.1, "histidine 64", "ink"), (1.15, 3.75, "0.28", "ink"), (-2.45, 2.25, "0.18", "ink"),
    (0.55, -1.8, "0.21", "ink"), (1.5, -3.9, "histidine 93", "ink"), (-5.1, 4.6, "valine 68", "muted"),
    (3.2, 2.95, "phenylalanine 43", "muted"), (4.5, 0.0, "haem", "energy"), (1.4, 2.1, "oxygen", "accent"),
    (-2.5, -2.0, "iron", "energy"),
]
A = 1e-4                                    # one angstrom in the micrometres of the ribbon
BONDS = {"PHE": ["CB CG", "CG CD1", "CG CD2", "CD1 CE1", "CD2 CE2", "CE1 CZ", "CE2 CZ"],
         "HIS": ["CB CG", "CG ND1", "CG CD2", "ND1 CE1", "CD2 NE2", "CE1 NE2"],
         "VAL": ["CB CG1", "CB CG2"]}


def unit(v):
    return v / np.linalg.norm(v)


def molecule():
    """The chain and the small molecules in angstroms, seen along the ring with the free side of the iron up."""
    chain, atoms, helix = {}, {}, {}
    for r in rows("oxymyoglobin"):
        p = 10 * np.array([float(r[k]) for k in ("x_nm", "y_nm", "z_nm")])
        if r["part"] == "chain":
            chain.setdefault(int(r["number"]), {})[r["atom"]] = p
            helix[int(r["number"])] = r["helix"]
        else:
            atoms[r["residue"] + r["number"], r["atom"]] = (p, r["element"])
    fe = atoms["HEM155", "FE"][0]
    ring = np.array([atoms["HEM155", k][0] for k in ("NA", "NB", "NC", "ND")])
    up = np.linalg.svd(ring - ring.mean(axis=0))[2][2]
    up = up if (atoms["OXY555", "O1"][0] - fe) @ up > 0 else -up
    a = unit((ring[0] - ring[2]) - (ring[0] - ring[2]) @ up * up)
    t = np.radians(214)
    x = np.cos(t) * a + np.sin(t) * np.cross(up, a)
    rot = np.array([x, up, np.cross(x, up)])
    return chain, helix, {k: (rot @ (p - fe), e) for k, (p, e) in atoms.items()}, rot, fe


def ribbon(c):
    chain, helix, atoms, rot, fe = molecule()
    nums = sorted(chain)
    d = {"title": "myoglobin", "source": "1MBO",
         "chains": [{"name": "A", "first": nums[0], "kind": "".join("C" if helix[n] == "-" else "H" for n in nums),
                     "ca": [list(rot @ (chain[n]["CA"] - fe)) for n in nums],
                     "co": [list(unit(rot @ (chain[n]["O"] - chain[n]["C"]))) for n in nums]}],
         "small": []}
    mp.ribbon(c, d, at=(0, 0), level=2)
    ca = np.array(d["chains"][0]["ca"])
    lo, hi = ca.min(axis=0), ca.max(axis=0)
    mid = (lo + hi) / 2
    c.view((mid[0] - 23.5) * A, (mid[0] + 23.5) * A, (mid[1] - 26) * A, (mid[1] + 26) * A)
    ring = np.array([p for (r, k), (p, _) in atoms.items() if r == "HEM155" and k[:2] in ("C1", "C2", "C3", "C4", "CH", "NA", "NB", "NC", "ND")])
    h = ring[:, 0]
    c.path([(h.min() * A, 0), (h.max() * A, 0)], color="ink", width=5.4)
    c.path([(h.min() * A, 0), (h.max() * A, 0)], color=tint("energy", 0.35), width=4.0)
    c.circle((0, 0), 1.0 * A, fill="energy", color="ink", width=0.6)
    for k in ("O1", "O2"):
        c.circle(atoms["OXY555", k][0][:2] * A, 1.15 * A, fill="white", color="accent", width=1.5)


def pocket(c):
    chain, _, atoms, rot, fe = molecule()
    t = np.radians(TILT)
    tilt = np.array([[1, 0, 0], [0, np.cos(t), -np.sin(t)], [0, np.sin(t), np.cos(t)]])
    at = {k: tilt @ p for k, (p, _) in atoms.items()}
    for n, res in ((43, "PHE43"), (64, "HIS64"), (68, "VAL68"), (93, "HIS93")):
        at[res, "CA"] = tilt @ (rot @ (chain[n]["CA"] - fe))
    at = {k: p[:2] for k, p in at.items()}
    c.view(-5.8, 8.6, -7.4, 8.2)

    def haem(names):
        return [at["HEM155", k] for k in names.split()]

    c.path(haem("C2A C3A C4A CHB C1B C2B C3B C4B CHC C1C C2C C3C C4C CHD C1D C2D C3D C4D CHA C1A"), closed=True, fill=tint("energy", 0.78), color="energy", width=1.6)
    for four in ("C1A NA C4A", "C1B NB C4B", "C1C NC C4C", "C1D ND C4D"):
        c.path(haem(four), color="energy", width=1.6)
    for k in ("NA", "NB", "NC", "ND"):
        c.path([(0, 0), at["HEM155", k]], color="ink", width=1.0)
        c.circle(at["HEM155", k], 0.20, fill="ink", color="ink", width=0.6)
    c.path([at["OXY555", "O2"], at["HIS64", "NE2"]], color="accent", width=1.5, dash="dashed")
    c.path([(0, 0), at["HIS93", "NE2"]], color="ink", width=1.4)
    for res in ("PHE43", "HIS64", "VAL68", "HIS93"):
        grey = tint("ink", 0.15) if res.startswith("HIS") else tint("muted", 0.10)
        for b in ["CA CB", *BONDS[res[:3]]]:
            p, q = b.split()
            c.path([at[res, p], at[res, q]], color=grey, width=2.2)
        for k, (_, e) in atoms.items():
            if k[0] == res and e == "N":
                c.circle(at[k], 0.27, fill="ink", color="ink", width=0.8)
    c.path([(0, 0), at["OXY555", "O1"], at["OXY555", "O2"]], color="accent", width=2.2)
    c.circle((0, 0), 0.52, fill="energy", color="ink", width=0.8)
    for k in ("O1", "O2"):
        c.circle(at["OXY555", k], 0.36, fill="white", color="accent", width=1.6)
    for x, y, words, colour in LABELS:
        say(c, x, y, words, pos="right", gap=0, color=colour)


@figure("m1-08-pocket", size=(W, H), panels=2, cols=2, share=False, ratios=(1.0, 1.12),
        alt="Left, a ribbon drawing of myoglobin: eight helices round a flat ring seen from its edge, with an oxygen molecule on it. Right, the pocket enlarged. "
            "Histidine 93 holds the iron from below at 0.21 nanometres. Two oxygen atoms stand on the iron at a slant, the nearer at 0.18. A dashed line of 0.28 "
            "joins the outer oxygen to histidine 64. Valine 68 and phenylalanine 43 stand close by.")
def both(a, b):
    ribbon(a)
    a.caption = "the whole chain"
    pocket(b)
    b.caption = "the pocket"
