"""Helpers of the figures of F7, Chapter 6, "Columns". One unit of a drawing is one inch on the page.

Green fluorescent protein is green, cytochrome c is brown red, albumin is grey and blue dextran is blue. Each has its
own shape or dash too. Mol draws a structure from a short text, as in Volumes F3 and M1."""

import math
import re

import numpy as np
from bhb.figlib import BACK, Canvas, tint  # noqa: F401

CODE = "F7"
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


def inch(c, w=None, h=None):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    if w:
        c.view(0, w, 0, h)
    return c


def lines(c, p, words, pos="center", align="center", size="small", **kw):
    """Words on several lines, one under the other: "the rate|law". The key in a sidecar has two backslashes in the
    place of the bar, and its translation may have another number of lines."""
    rows = words.split("|")
    words = "\\\\".join(rows)
    wide = max(len(r) for r in rows) * 0.165 + 0.1
    high = len(rows) * 0.388 + 0.1
    c.text(p, words, pos=pos, size=f"{size},align={align}", box=(wide, high), **kw)


def f(s):
    """A chemical formula in TeX: f("CH3-NH3+"), f("OPO3^2-"). A minus sign between two letters is a bond, at the
    end it is a charge."""
    s = s.replace("'", r"^{\prime}")
    s = re.sub(r"\^(\d[+-])$", r"^{\1}", s)
    s = re.sub(r"(?<![\^{\d])([+-])$", r"^{\1}", s)
    s = re.sub(r"(?<=[A-Za-z)])(\d+)([+-])$", r"_{\1}^{\2}", s)
    s = re.sub(r"(?<=[A-Za-z)])(\d+)", r"_{\1}", s)
    s = re.sub(r"(?<=[A-Za-z)}])-(?=[A-Z(])", "{-}", s)
    return r"\mathrm{" + s.replace("=", "{=}").replace("#", r"{\equiv}") + "}"


def _split(s):
    """A label of an atom as (what stands before the element, the element, what stands after it)."""
    m = re.match(r"^(-OO|O2(?=N)|\+?(?:H\d*)?)(Br|Cl|Nu|[A-GI-Z])(.*)$", s) or re.match(r"^()(H)(.*)$", s)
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


BLUE, RED, GREEN, GREY = "series1", "series2", "series3", "muted"
PALE = tint("muted", 0.86)
SHADE = tint("muted", 0.62)
WET = tint("water", 0.88)


def say(c, x, y, words, pos="center", color="ink", **kw):
    """Words at a place; a strut keeps the lines of a row at one height."""
    kw.setdefault("gap", 0 if pos in ("left", "right") else 2.2)
    c.text((x, y), r"\strut " + words, pos=pos, color=color, **kw)


def head(c, x, y, words, pos="center", **kw):
    c.text((x, y), r"\strut\textbf{" + words + "}", pos=pos, **kw)


def card(c, x0, y0, x1, y1, fill=None, color="muted", width=0.8, r=0.06):
    c.rounded_rect(x0, y0, x1, y1, r, fill=fill or "white", color=color, width=width, layer=BACK)


def blob(c, x, y, r, fill, color="ink", seed=0, bump=0.1, width=0.9, **kw):
    """A folded protein as a lumpy round shape."""
    rng = np.random.default_rng(seed)
    ph = rng.uniform(0, 6.28, 3)
    t = np.linspace(0, 2 * math.pi, 28, endpoint=False)
    rr = r * (1 + bump * (0.6 * np.sin(2 * t + ph[0]) + 0.5 * np.sin(3 * t + ph[1]) + 0.3 * np.sin(5 * t + ph[2])))
    c.spline(np.stack([x + rr * np.cos(t), y + rr * np.sin(t)], axis=1), closed=True, fill=fill, color=color, width=width, **kw)


def gfp(c, x, y, r=0.1):
    """Green fluorescent protein: a green barrel."""
    c.rounded_rect(x - 0.62 * r, y - r, x + 0.62 * r, y + r, 0.35 * r, fill=tint(GREEN, 0.45), color=GREEN, width=1.0)
    for d in (-0.35, 0.05, 0.45):
        c.segment((x - 0.6 * r, y + (d - 0.2) * r), (x + 0.6 * r, y + (d + 0.2) * r), color=GREEN, width=0.6)


def cytc(c, x, y, r=0.075):
    """Cytochrome c: a small brown red ball."""
    c.circle((x, y), r, fill=tint(RED, 0.45), color=RED, width=1.0)


def albumin(c, x, y, r=0.13):
    """Albumin: a grey heart-like lump with three corners."""
    pts = [(x + r * k * math.cos(a), y + r * k * math.sin(a)) for a, k in ((math.pi / 2, 1.15), (math.pi * 7 / 6, 1.15), (-math.pi / 6, 1.15))]
    mid = [((pts[i][0] + pts[i - 1][0]) / 2 * 1.0, (pts[i][1] + pts[i - 1][1]) / 2) for i in range(3)]
    ring = [pts[0], mid[1], pts[1], mid[2], pts[2], mid[0]]
    ring = [(x + (px - x) * (1.0 if k % 2 == 0 else 1.25), y + (py - y) * (1.0 if k % 2 == 0 else 1.25)) for k, (px, py) in enumerate(ring)]
    c.spline(ring, closed=True, fill=tint("muted", 0.55), color="ink", width=0.9)


def tube(c, x, y0, y1, w, tap=0.2, narrow=0.07, wet=None, open_top=0.14):
    """A glass column with its bed from y0 (below) to y1 (above) and the half width w."""
    for s in (-1, 1):
        c.path([(x + s * w, y1 + open_top), (x + s * w, y0), (x + s * narrow, y0 - 0.12), (x + s * narrow, y0 - 0.12 - tap)], width=1.3)
    top = y1 + open_top * 0.6 if wet is None else wet
    c.polygon([(x - w, top), (x - w, y0), (x - narrow, y0 - 0.12), (x - narrow, y0 - 0.12 - tap), (x + narrow, y0 - 0.12 - tap), (x + narrow, y0 - 0.12), (x + w, y0), (x + w, top)], fill=WET, color=None, layer=BACK)


def bed(c, x, y0, y1, w, r=0.05, seed=1):
    """The beads of a column in close rows, as outlines: a band of colour lies behind them."""
    dy, k, y = 1.74 * r, 0, y0 + r
    while y + r <= y1 + 1e-6:
        n = int((2 * w - (r if k % 2 else 0)) / (2 * r))
        x0 = x - n * r + r
        for i in range(n):
            c.circle((x0 + 2 * r * i, y), r, color="muted", width=0.45)
        y += dy
        k += 1


def band(c, x, w, ys, share, color):
    """A band of colour in a column: share (0 to 1) is how strong the colour is at each height of ys."""
    h = abs(ys[1] - ys[0]) / 2
    for y, q in zip(ys, share, strict=True):
        if q > 0.03:
            c.polygon([(x - w, y - h), (x + w, y - h), (x + w, y + h), (x - w, y + h)], fill=tint(color, 1 - 0.8 * min(1, q)), color=None, layer=BACK)


def bell(x, m, s):
    return np.exp(-0.5 * ((np.asarray(x, float) - m) / s) ** 2) / (s * math.sqrt(2 * math.pi))


class Plot:
    """Axes in a box of the page, in inches. An axis with log=True has steps of ten."""

    def __init__(self, c, box, xr, yr, log=False):
        self.c, self.box, self.xr, self.yr, self.log = c, box, xr, yr, log

    def __call__(self, x, y):
        x0, y0, x1, y1 = self.box
        a, b = self.xr
        t = (math.log10(x) - math.log10(a)) / (math.log10(b) - math.log10(a)) if self.log else (x - a) / (b - a)
        s = (y - self.yr[0]) / (self.yr[1] - self.yr[0])
        return x0 + t * (x1 - x0), y0 + s * (y1 - y0)

    def axes(self, xticks, yticks, xlabel, ylabel, xnames=None, ynames=None, drop=0.40):
        c, (x0, y0, x1, y1) = self.c, self.box
        c.arrow((x0, y0), (x1 + 0.10, y0), width=0.8)
        c.arrow((x0, y0), (x0, y1 + 0.12), width=0.8)
        for k, t in enumerate(xticks):
            x = self(t, self.yr[0])[0]
            c.segment((x, y0), (x, y0 - 0.04), width=0.7)
            c.label((x, y0 - 0.05), xnames[k] if xnames else f"{t:g}", pos="below", tick=True)
        for k, t in enumerate(yticks):
            y = self(self.xr[0], t)[1]
            c.segment((x0, y), (x0 - 0.04, y), width=0.7)
            c.label((x0 - 0.05, y), ynames[k] if ynames else f"{t:g}", pos="left", tick=True)
        say(c, (x0 + x1) / 2, y0 - drop, xlabel)
        if ylabel:
            say(c, x0 - 0.30, y1 + 0.27, ylabel, pos="right", gap=0)

    def curve(self, f, a, b, n=160, **kw):
        if self.log:
            xs = np.logspace(math.log10(a), math.log10(b), n)
        else:
            xs = a + (b - a) * np.linspace(0, 1, n) ** 1.6
        kw.setdefault("color", "protein")
        kw.setdefault("width", 1.7)
        self.c.path([self(x, f(x)) for x in xs], **kw)

    def dot(self, x, y, r=2.4, color="ink", **kw):
        self.c.point(self(x, y), color=color, r=r, **kw)

    def guide(self, *pts, color="mutedtext"):
        self.c.path([self(*p) for p in pts], color=color, width=0.7, dash="dashed")
