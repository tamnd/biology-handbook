"""Helpers of the figures of M2, Chapter 16, "When one step fails". One unit of a drawing is one inch on the page.

The class Mol and the functions that set its letters are copied from `figs/F3/_f3_kit.py`, so that a change of Volume F3
does not touch the figures here. The map and the carriers come from `_m2_map.py`."""

import math
import re

import numpy as np
from _m2_map import inch  # noqa: F401
from bhb.figlib import BACK, tint

GREY, PALE = "#B3B9C2", "#F4F5F7"
PAPER, BLOOD, DRY = "#FBF6EA", "#8E2A1E", "#6E1F16"
PT = 1 / 72.27  # inches in a point
BOND = 0.22  # the length of a bond, in inches
LINE = 0.9  # the width of a bond, in points
HALF_WIDTH = {"C": 3.0, "O": 3.1, "N": 3.1, "S": 2.3, "P": 2.7, "H": 3.3}


def _split(s):
    """A label of an atom as (what stands before the element, the element, what stands after it)."""
    m = re.match(r"^(-OO|\+?(?:H\d*)?)(Br|Cl|Nu|[A-GI-Z])(.*)$", s) or re.match(r"^()(H)(.*)$", s)
    return m.groups()


def _wide(s):
    """The width in points of the letters s of a formula at 9 pt."""
    return sum(
        3.4 if ch.isdigit() else 4.4 if ch in "+-" else 0 if ch in "^{}'" else 4.2 if ch.islower() else 6.3 for ch in s
    )


def _tex(s):
    s = re.sub(r"(?<=[A-Za-z)])(\d+)([+-])$", r"_{\1}^{\2}", s)
    s = re.sub(r"\^?(\d[+-])$", r"^{\1}", s) if "^" in s and "_" not in s else s
    s = re.sub(r"(?<!\^\{)(?<!\d)([+-])$", r"^{\1}", s)
    s = re.sub(r"(?<=[A-Za-z)])(\d+)", r"_{\1}", s)
    s = re.sub(r"^([+-])", r"{}^{\1}", s)
    return r"\smash{\mathrm{" + ("{}" if s.startswith("^") else "") + s + r"}}\vphantom{H}"


class Mol:
    """A structure. `spec` has one atom in each part: "C1 0,0; C2 C1 30; O:OH C2 -30 =". An atom has a name, a label
    after a colon (carbon has none, another atom its element), then its place in bonds or its parent with the angle of
    the bond, the kind of the bond and its length. The kinds are - = # and > (a solid wedge, wide at the new atom),
    / (a hashed wedge), ~ (a dashed part bond), 0 (no line). `rings` has the bonds that close rings: "C6-C1 C2=C3".
    `hi` has the atoms and bonds in the accent colour: "O C2=O"."""

    def __init__(
        self,
        c,
        at,
        spec,
        rings="",
        b=BOND,
        hi="",
        tone="accent",
        base="ink",
        side=None,
        turn=0.0,
        flip=False,
        width=LINE,
        centre="",
        bare=False,
    ):
        self.c, self.at, self.b, self.width = c, np.asarray(at, float), b, width
        self.xy, self.word, self.bonds = {}, {}, []
        self.side = side or {}
        self.centre = centre.split()
        for part in spec.split(";"):
            t = part.split()
            if not t:
                continue
            name, _, word = t[0].partition(":")
            el = re.match(r"[A-Z][a-z]?", name).group(0)
            self.word[name] = "" if bare else word or ("" if el == "C" else el)
            if "," in t[1]:
                self.xy[name] = np.array([float(v) for v in t[1].split(",")]) * b * (-1 if flip else 1, 1)
                continue
            angle = math.radians((180 - float(t[2]) if flip else float(t[2])) + turn)
            kind = t[3] if len(t) > 3 else "-"
            far = float(t[4]) if len(t) > 4 else 1.0
            self.xy[name] = self.xy[t[1]] + far * b * np.array([math.cos(angle), math.sin(angle)])
            if kind != "0":
                self.bonds.append((t[1], name, kind))
        for r in rings.split():
            p, kind, q = re.match(r"(\w+)([-=#>/~])(\w+)", r).groups()
            self.bonds.append((p, q, kind))
        lit = set(hi.split())
        self.color = {n: tone if n in lit else base for n in self.xy}
        self.bcolor = {}
        for p, q, _ in self.bonds:
            on = any(f"{u}{k}{v}" in lit for k in "-=#>/~" for u, v in ((p, q), (q, p)))
            self.bcolor[p, q] = tone if on else base
        self.shape = {(p, q): k for p, q, k in self.bonds}
        for p, q, kind in self.bonds:
            self._bond(p, q, kind)
        for n in self.xy:
            self._atom(n)

    def __getitem__(self, n):
        return self.at + self.xy[n]

    def mid(self, p, q, t=0.5):
        """The point at the fraction t of the bond from p to q."""
        return self[p] + t * (self[q] - self[p])

    def off(self, n, angle, r=0.13):
        """The point at the distance r (inches) from an atom."""
        a = math.radians(angle)
        return self[n] + r * np.array([math.cos(a), math.sin(a)])

    def _reach(self, n, d):
        """How far (inches) the letters of the atom n reach along the unit vector d, with a small gap."""
        if not self.word[n]:
            return 0.0
        pre, el, post = _split(self.word[n])
        half = HALF_WIDTH.get(el, 3.0)
        side = self.side.get(n)
        left = half + (_wide(pre) if not side else 0)
        right = half + (_wide(post) if not side else 0)
        up = 3.6 + (9.5 if side == "above" else 0)
        down = 3.6 + (9.5 if side == "below" else 0)
        tx = (right if d[0] > 0 else left) / max(abs(d[0]), 1e-6)
        ty = (up if d[1] > 0 else down) / max(abs(d[1]), 1e-6)
        return (min(tx, ty) + 2.0) * PT

    def _bond(self, p, q, kind):
        a, b = self[p], self[q]
        t = (b - a) / np.linalg.norm(b - a)
        n = np.array([-t[1], t[0]])
        a, b = a + self._reach(p, t) * t, b - self._reach(q, -t) * t
        col, w = self.bcolor[p, q], self.width

        def line(u, v, **kw):
            self.c.path([u, v], color=col, width=w, **kw)

        if kind == ">":
            self.c.path([a, b + 0.032 * n, b - 0.032 * n], color=col, width=0.4, fill=col, closed=True)
        elif kind == "/":
            k = max(4, round(np.linalg.norm(b - a) / 0.032))
            for s in np.linspace(0.08, 1, k):
                m = a + s * (b - a)
                line(m + 0.034 * s * n, m - 0.034 * s * n)
        elif kind == "~":
            line(a, b, dash="dashed")
        elif kind == "#":
            for s in (-0.036, 0, 0.036):
                line(a + s * n, b + s * n)
        elif kind == "=":
            gap = 0.042
            near = [self[v if u in (p, q) else u] for u, v, _ in self.bonds if ((u in (p, q)) != (v in (p, q)))]
            mid = (self[p] + self[q]) / 2
            lean = sum(np.sign(round(float((r - mid) @ n), 6)) for r in near)
            ends = [any({u, v} & {e} and {u, v} != {p, q} for u, v, _ in self.bonds) for e in (p, q)]
            if f"{p}={q}" in self.centre or not all(ends) or not lean and not near:
                line(a + gap / 2 * n, b + gap / 2 * n)
                line(a - gap / 2 * n, b - gap / 2 * n)
            else:
                s = np.sign(lean) or 1.0
                ring = self._ring(p, q)
                if ring is not None:
                    s = np.sign((ring - mid) @ n)
                cut_a, cut_b = (0 if self.word[e] else 0.035 for e in (p, q))
                line(a, b)
                line(a + s * gap * n + cut_a * t, b + s * gap * n - cut_b * t)
        else:
            line(a, b)

    def _ring(self, p, q):
        """The centre of the smallest ring with the bond p to q, or None."""
        near = {}
        for u, v, _ in self.bonds:
            near.setdefault(u, []).append(v)
            near.setdefault(v, []).append(u)
        paths = [[p]]
        while paths and len(paths[0]) < 8:
            new = []
            for way in paths:
                for v in near[way[-1]]:
                    if v == q and len(way) > 1:
                        return np.mean([self[x] for x in [*way, q]], axis=0)
                    if v not in way and v != q:
                        new.append([*way, v])
            paths = new
        return None

    def _atom(self, n):
        if not self.word[n]:
            return
        pre, el, post = _split(self.word[n])
        p, col, half = self[n], self.color[n], HALF_WIDTH.get(el, 3.0)
        side = self.side.get(n)
        self.c.label(p, _tex(el), pos="center", color=col)
        if side:
            rest = pre + post
            sign = rest[-1] if rest[-1:] in "+-" and len(rest) > 1 else ""
            rest = rest[:-1] if sign else rest
            self.c.label(p, _tex(rest), pos=side, color=col, gap=3.6)
            if sign:
                self.c.label(p, _tex(sign), pos="right", color=col, gap=half - 1.2)
            return
        if pre:
            self.c.label(p, _tex(pre), pos="left", color=col, gap=half - (1.6 if pre[-1].isdigit() else 1.2))
        if post:
            self.c.label(p, _tex(post), pos="right", color=col, gap=half - 1.2)



    def number(self, n, text, angle, r=0.13, **kw):
        """A small number or a Greek letter beside an atom."""
        self.c.label(self.off(n, angle, r), text, pos="center", **kw)


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the first|the second". The key in the Vietnamese map has two
    backslashes in the place of the bar."""
    rows = words.split("|")
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    c.text(p, "\\\\".join(rows), pos=pos, size=f"{size},align={align}", box=(wide, len(rows) * 0.388 + 0.1), **kw)


def card(c, x0, y0, x1, y1, fill="white", color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill, color=color, width=width, layer=BACK)


def carbon(c, p, n="", hot=False, r=0.095):
    """A carbon atom with its number; the one that the eye follows is full."""
    c.circle(p, r, n=32, fill="accent" if hot else "white", color="accent" if hot else "ink", width=0.9, layer=5)
    if n:
        c.label(p, f"{n}", pos="center", color="white" if hot else "ink")


def carbons(c, x, y, row, hot=(3,), step=0.24, r=0.095):
    """Carbon atoms in a row, joined by bonds. Gives back their places."""
    at = {n: (x + k * step, y) for k, n in enumerate(row)}
    c.segment((x, y), (x + (len(row) - 1) * step, y), width=1.1, layer=2)
    for n, p in at.items():
        carbon(c, p, n, n in hot, r)
    return at


def bend(c, p, q, up=0.2, **kw):
    """A bent arrow from p to q; `up` is how far its middle leaves the straight line, to the left of the way."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    m = (p + q) / 2 + up * np.array([-d[1], d[0]]) / np.hypot(*d) * 2
    t = np.linspace(0, 1, 24)[:, None]
    c.path((1 - t) ** 2 * p + 2 * t * (1 - t) * m + t**2 * q, arrow="->", **kw)


def hexagon(c, p, r=0.12, fill="white", color="ink", width=1.0):
    x, y = p
    pts = [(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)]
    c.path(pts, closed=True, fill=fill, color=color, width=width)


def pool(c, x, y, wide=0.9, high=0.55, level=0.62, fill=None):
    """A basin with its middle at x and its bottom at y. Gives back the height of the water."""
    a, top = wide / 2, y + level * high
    c.polygon([(x - a, y), (x + a, y), (x + a, top), (x - a, top)], fill=fill or tint("water", 0.75), color=None)
    c.segment((x - a, top), (x + a, top), color="water", width=1.0)
    c.path([(x - a, y + high), (x - a, y), (x + a, y), (x + a, y + high)], color="ink", width=1.4)
    return top


def turn(c, x, y, r, a0, a1, **kw):
    """An arrow round (x, y) from the angle a0 to a1 in degrees; a1 below a0 is clockwise."""
    t = np.radians(np.linspace(a0, a1, 30))
    c.path(np.stack([x + r * np.cos(t), y + r * np.sin(t)], axis=1), arrow="->", **kw)


def bar(c, p, angle=90, long=0.26, color="accent", width=2.6):
    """A bar across an arrow: this step is blocked. `angle` is the direction of the bar in degrees."""
    a = math.radians(angle)
    d = 0.5 * long * np.array([math.cos(a), math.sin(a)])
    c.segment(np.asarray(p, float) - d, np.asarray(p, float) + d, color=color, width=width, layer=6)


def drop(c, x, y, r=0.1, seed=1, color=BLOOD):
    """A spot of dried blood on paper, with an edge that is not quite round."""
    rs = np.random.RandomState(seed)
    t = np.linspace(0, 2 * np.pi, 14, endpoint=False)
    rr = r * (1 + rs.uniform(-0.07, 0.07, len(t)))
    c.spline(np.stack([x + rr * np.cos(t), y + rr * np.sin(t)], axis=1), closed=True, fill=color, color=DRY, width=0.7)


RING = "C1 0.866,0.5; C2 0,1; C3 -0.866,0.5; C4 -0.866,-0.5; C5 0,-1; C6 0.866,-0.5"
CLOSE = "C1-C2 C2=C3 C3-C4 C4=C5 C5-C6 C6=C1"
ACID = "O1:O C9 90 =; O2:O- C9 -30"
MOLECULES = {
    "phenylalanine": f"{RING}; C7 C1 30; C8 C7 -30; C9 C8 30; N:NH3+ C8 -90; {ACID}",
    "tyrosine": f"{RING}; O4:HO C4 210; C7 C1 30; C8 C7 -30; C9 C8 30; N:NH3+ C8 -90; {ACID}",
    "phenylpyruvate": f"{RING}; C7 C1 30; C8 C7 -30; C9 C8 30; O3:O C8 -90 =; {ACID}",
    "homogentisate": f"{RING}; O5:OH C2 90; O6:OH C5 -90; C7 C1 30; C9 C7 -30; O1:O C9 -90 =; O2:O- C9 30",
}


def molecule(c, at, name, b=0.19, **kw):
    """One of MOLECULES, with the middle of its ring at `at`. Wedges are not drawn."""
    return Mol(c, at, MOLECULES[name], CLOSE, b=b, **kw)


def leaf(c, x, y, s=1.0, angle=0.0):
    """A leaf with its veins, about 1 long, its stalk at (x, y)."""
    a = math.radians(angle)
    turned = np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])

    def at(pts):
        return np.array([x, y]) + s * np.asarray(pts, float) @ turned

    half = [(0.12, 0.0), (0.25, 0.13), (0.5, 0.21), (0.75, 0.15), (0.98, 0.0)]
    edge = half + [(u, -v) for u, v in half[::-1][1:-1]]
    c.spline(at(edge), closed=True, fill=tint("plastid", 0.7), color="plastid", width=1.1)
    c.path(at([(0, 0), (0.95, 0)]), color="plastid", width=1.2)
    for u in (0.3, 0.47, 0.64):
        for v in (1, -1):
            c.path(at([(u, 0), (u + 0.13, v * 0.12)]), color="plastid", width=0.7)


def growth(c, x, y, r, disc=0.055, spot=BLOOD):
    """A disc of blood on an agar plate, with a halo of bacteria of the radius r."""
    if r:
        c.circle((x, y), r, n=48, fill="#D9D3BE", color="#A79F80", width=0.7)
        rs = np.random.RandomState(int(1000 * x + 77 * y) % 9999)
        a, q = rs.uniform(0, 2 * np.pi, 40), np.sqrt(rs.uniform((disc / r) ** 2, 1, 40)) * r * 0.94
        c.stipple(np.stack([x + q * np.cos(a), y + q * np.sin(a)], axis=1), 0.012, color="#7C7454")
    c.circle((x, y), disc, n=24, fill=spot, color=DRY, width=0.5, layer=5)
