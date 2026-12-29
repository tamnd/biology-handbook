"""Helpers of the figures of M2, Chapter 2, "ATP pays for work". One unit of a drawing is one inch on the page.

The first half is a copy of the parts of figs/F3/_f3_kit.py that this chapter needs: Mol draws a structure from a short
text, adenosine draws AMP, ADP and ATP, push is the curved arrow of a pair of electrons. The second half has the shapes
of this chapter: the disc of a phosphate, a round molecule, a card with words."""

import math
import re

import numpy as np
from _m2_map import coin, inch
from bhb.figlib import tint

CODE = "M2"
GREY = tint("ink", 0.42)
PALE = tint("muted", 0.80)
FAINT = tint("muted", 0.90)
WET = tint("water", 0.80)
RT37, RT25 = 8.314462618e-3 * 310.15, 8.314462618e-3 * 298.15  # kJ/mol
STANDARD = -30.5  # kJ/mol, ATP with water at pH 7
PT = 1 / 72.27  # inches in a point
BOND = 0.22  # the length of a bond, in inches
LINE = 0.9  # the width of a bond, in points
HALF_WIDTH = {
    "C": 3.0,
    "O": 3.1,
    "N": 3.1,
    "S": 2.3,
    "P": 2.7,
    "H": 3.3,
    "R": 3.0,
    "X": 2.9,
    "I": 1.6,
    "F": 2.6,
    "Br": 4.6,
    "Cl": 4.4,
    "Nu": 5.6,
    "B": 2.8,
    "L": 2.7,
    "A": 3.0,
    "D": 3.2,
    "E": 2.7,
    "Z": 2.8,
    "W": 4.2,
    "Y": 2.8,
}


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar, and its translation may have another number of lines."""
    rows = words.split("|")
    words = "\\\\".join(rows)
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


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
                self.c.label(p, _tex("^" + sign if False else sign), pos="right", color=col, gap=half - 1.2)
            return
        if pre:
            self.c.label(p, _tex(pre), pos="left", color=col, gap=half - (1.6 if pre[-1].isdigit() else 1.2))
        if post:
            self.c.label(p, _tex(post), pos="right", color=col, gap=half - 1.2)

    def lone(self, n, *angles, r=None, color="ink", single=False):
        """A lone pair on the atom n at each angle (one dot if single); gives back the place of the last one."""
        out = None
        for angle in angles:
            a = math.radians(angle)
            d = np.array([math.cos(a), math.sin(a)])
            out = self[n] + (r or self._reach(n, d) + 0.025) * d
            dots(self.c, out, angle, color, single)
        return out

    def patch(self, names, color="accent", k=0.78, r=0.12, wide=None):
        """A tint behind the atoms of a group. An atom with letters gets room for them."""
        spots = []
        for n in names.split():
            spots.append(self[n])
            if self.word[n] and not self.side.get(n):
                pre, _, post = _split(self.word[n])
                spots += [self[n] - ((_wide(pre)) * PT, 0), self[n] + ((_wide(post)) * PT, 0)]
            elif self.side.get(n):
                spots.append(self[n] + (0, 0.13 if self.side[n] == "above" else -0.13))
        return patch(self.c, spots, color, k, r)

    def number(self, n, text, angle, r=0.13, **kw):
        """A small number or a Greek letter beside an atom."""
        self.c.label(self.off(n, angle, r), text, pos="center", **kw)


def _turn(u, v):
    return u[0] * v[1] - u[1] * v[0]


def patch(c, spots, color="accent", k=0.78, r=0.12):
    """The hull of round spots, filled with a tint."""
    from bhb.figlib import BACK

    q = np.vstack(
        [
            np.asarray(p) + r * np.array([[math.cos(t), math.sin(t)] for t in np.linspace(0, 2 * math.pi, 24)])
            for p in spots
        ]
    )
    q = q[np.lexsort((q[:, 1], q[:, 0]))]
    hull = []
    for run in (q, q[::-1]):
        part = []
        for p in run:
            while len(part) > 1 and _turn(part[-1] - part[-2], p - part[-2]) <= 1e-12:
                part.pop()
            part.append(p)
        hull += part[:-1]
    c.path(hull, color=None, fill=tint(color, k), closed=True, layer=BACK)


def dots(c, p, angle=90.0, color="ink", single=False, r=1.25):
    """The two dots of a lone pair at p, seen from its atom at `angle`."""
    a = math.radians(angle + 90)
    d = 0.026 * np.array([math.cos(a), math.sin(a)])
    for q in [p] if single else [np.asarray(p) - d, np.asarray(p) + d]:
        c.point(q, color=color, r=r)


def _bow(p, q, bend, n=None):
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    far = np.linalg.norm(d)
    m = (p + q) / 2 + 2 * bend * np.array([-d[1], d[0]]) / far
    n = n or max(3, min(12, int((far + 1.5 * abs(bend)) / 0.12)))
    t = np.linspace(0, 1, n + 1)[:, None]
    return (1 - t) ** 2 * p + 2 * t * (1 - t) * m + t**2 * q


def push(c, p, q, bend=0.15, color="accent", width=1.0, **kw):
    """The curved arrow of a pair of electrons from p to q. It bows by `bend` inches to the left of its way."""
    c.spline(_bow(p, q, bend), color=color, width=width, arrow="->", **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.07, **kw):
    """A box with round corners."""
    from bhb.figlib import BACK

    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or tint("ink", 0.96), color=color, width=width, **{"layer": BACK, **kw})


PURINE = {
    "C6": (0, 1),
    "N1": (-0.866, 0.5),
    "C2": (-0.866, -0.5),
    "N3": (0, -1),
    "C4": (0.866, -0.5),
    "C5": (0.866, 0.5),
    "N7": (1.817, 0.809),
    "C8": (2.405, 0),
    "N9": (1.817, -0.809),
}


def adenosine(c, at, n=0, b=BOND, deoxy=False, end="HO", extra="", charges=True, **kw):
    """Adenosine with a chain of n phosphate groups to the left (n=1 is AMP, 3 is ATP). The base stands over the sugar.
    `at` is the middle of its six-membered ring. The sugar has the atoms CA1 to CA5 and O4, the phosphates PA, PB, PG.
    charges=False leaves the minus signs out: the figure draws them as discs. With n=0, `end` is the group on the fifth carbon (atom O5), and `extra` adds more atoms to the drawing."""
    spec = "; ".join(f"{k} {x},{y}" for k, (x, y) in PURINE.items())
    spec += (
        "; N6:NH2 C6 90; CA1 N9 -80 0; O4 CA1 144; CA4 O4 216; CA3 CA4 288; CA2 CA3 0; CA5 CA4 195 >; O3:HO CA3 -120 /"
    )
    spec += "" if deoxy else "; O2:OH CA2 -60 /"
    rings = "C6=N1 N1-C2 C2=N3 N3-C4 C4=C5 C5-C6 C5-N7 N7=C8 C8-N9 N9-C4 CA2-CA1 CA1>N9"
    ps = "ABG"[:n]
    spec += f"; O5{'' if n else ':' + end} CA5 150"
    last, minus = "O5", "-" if charges else ""
    for i, k in enumerate(ps):
        spec += f"; P{k} {last} 180; O{k}1 P{k} 90 =; O{k}2:O{minus} P{k} -90"
        last = f"O{k}3"
        spec += f"; {last}{':-O' if i == n - 1 and charges else ''} P{k} 180"
    spec = spec.replace(":-O", ":O-") + (f"; {extra}" if extra else "")
    return Mol(c, at, spec, rings, b=b, **kw)


# ------------------------------------------------------------------------------------------------ this chapter
def w(frac):
    """The print width in inches for a figure block of `width=frac`."""
    return round(frac * 5.35 - 0.06, 2)


def say(c, x, y, words, pos="center", color="ink", **kw):
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", color="ink"):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, color=color)


def lead(c, *pts):
    """A thin line from a label to its part."""
    c.path(list(pts), color="ink", width=0.6)


def phosphate(c, p, r=0.1, color="accent", letter=True, fill=None):
    """The phosphate that is handed over: a small disc with P."""
    c.circle(p, r, fill=fill or tint(color, 0.72), color=color, width=1.0)
    if letter:
        c.label(p, r"\smash{\mathrm{P}}\vphantom{H}", pos="center")


def minus(c, p, r=0.062, color="accent"):
    """A negative charge as a disc with a bar."""
    x, y = p
    c.circle((x, y), r, fill=color, color=color, width=0.6)
    c.path([(x - 0.55 * r, y), (x + 0.55 * r, y)], color="white", width=1.3)


def molecule(c, p, r, fill="muted", k=0.72, color="ink"):
    """A molecule as a plain round body."""
    c.circle(p, r, fill=tint(fill, k), color=color, width=0.9)


def water(c, p, turn=0.0, s=1.0):
    """A water molecule: an oxygen with two small hydrogens; `turn` is the direction of the hydrogens in degrees."""
    x, y = p
    for d in (-52, 52):
        a = math.radians(turn + d)
        c.circle((x + 0.085 * s * math.cos(a), y + 0.085 * s * math.sin(a)), 0.045 * s, fill="white", color="ink", width=0.7)
    c.circle((x, y), 0.075 * s, fill=tint("water", 0.45), color="ink", width=0.7)


class Plot:
    """A graph inside a drawing in inches: P(x, y) gives the place of a data point."""

    def __init__(self, box, xr, yr):
        self.box, self.xr, self.yr = box, xr, yr

    def __call__(self, x, y):
        (a, b, d, e), (x0, x1), (y0, y1) = self.box, self.xr, self.yr
        return (a + (d - a) * (x - x0) / (x1 - x0), b + (e - b) * (y - y0) / (y1 - y0))


__all__ = [n for n in dir() if not n.startswith("_")]
