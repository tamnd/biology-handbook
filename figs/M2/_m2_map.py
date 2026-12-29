"""The shared map of metabolism of Volume M2, and the shapes of the carriers. Every chapter draws its map from here.

One unit of the canvas is one inch on paper. Call `inch(c)` of this file (or of your own helper) first.

    from _m2_map import inch, metabolic_map, coin, square, diamond, hexa

    metabolic_map(c)                                        # the whole map with its words, 5.25 in by 3.5 in
    metabolic_map(c, lit=11, at=(3.9, 0.1), width=1.35)     # the small map with the part of Chapter 11 lit
    metabolic_map(c, lit=["glycolysis", "cycle"], at=(0, 0), width=1.35, tone="accent")

metabolic_map(c, lit="all", at=(0, 0), width=5.25, words=None, carriers=None, tone=None) -> places

    lit       what is in colour; the rest is grey. "all", None (all grey), the number of a chapter (see CHAPTERS), the
              name of a part (see PARTS), or a list of names of parts.
    at        the lower left corner of the map.
    width     the width in inches. The height is width / 1.5 (HEIGHT / WIDTH). A chapter map takes 1.2 to 1.6.
    words     the names of the substances. None: with words when the width is 4.8 or more, else none. Words print at
              9 pt at each width, so they fit only on the large map. The small map has dots in the places of the names.
    carriers  the coins of ATP and the squares of NADH. None: as `words`. lit=2 and lit=3 show them on a small map too.
    tone      None: each part has its own colour (sugar series1, acetyl-CoA and the citric acid cycle series2, fat
              series3, nitrogen series4, the respiratory chain series5). "accent", "ink" or another colour name: all
              lit parts have this one colour. The library stops when one figure has the accent and a series colour,
              so in a figure that uses the accent write tone="accent".
    places    a dict: the name of each substance (see NODES) -> its point on your canvas, so that you can put a mark, a
              number or a line of your own there: places["pyruvate"]. places["cycle"] and places["calvin"] are the
              middles of the rings, places["chain"] the middle of the membrane.

A full arrow is a path that breaks down, a dashed arrow a path that builds, in the same colour. On the map all arrows
have one head: the double arrow for a step near equilibrium belongs to the strips of single steps. The map shows paths
and not single steps, so most arrows stand for several enzymes. The small map
has one line for each pair of substances and no heads.

The carriers have one shape in the whole volume, and always their letters:

    coin(c, p, n=3)                     ATP; n=2 is ADP, n=1 is AMP: a disc with n dots (colour family `energy`)
    square(c, p, full=True)             NADH; full=False is NAD, an open square
    square(c, p, full=True, cut=True)   NADPH; full=False is NADP: the upper right corner is cut
    diamond(c, p, full=True)            FADH2; full=False is FAD
    hexa(c, p)                          CoA: a hexagon with S

    Each takes r= (half of its width in inches, 0.075 by default), color=, and word=: the side of the letters ("right",
    "left", "above", "below") or None for no letters. name= changes the letters (TeX in math mode). The letters are
    formulas and need no entry in the Vietnamese map of the figure.

The Vietnamese words of the large map are in i18n/vi/figs/M2/m2-01-map.yaml. Copy those lines into the map of your
figure when you draw the map with words. The small map has no words and needs none.

Keep this file stable: a change of it draws the figures of all chapters again."""

import math

import numpy as np
from bhb.figlib import tint

WIDTH, HEIGHT = 5.25, 3.5
GREY, PALE = "#B3B9C2", "#F4F5F7"
SUGAR, ACETYL, FAT, NITROGEN, CHAIN = (f"series{k}" for k in range(1, 6))
FRONT = 6  # a layer above the lines of the map


def inch(c):
    """Fix the scale of the canvas: one unit is one inch."""
    c.scale_for = lambda width, height: (2.54, 2.54)
    return c


# ------------------------------------------------------------------------------------------------ carriers
def _letters(c, p, name, word, r, color):
    if word:
        c.label(p, r"\mathrm{" + name + "}", pos=word, color=color, gap=r * 72.27 + 1.8)


def coin(c, p, n=3, r=0.075, color="energy", word="right", name=None):
    """ATP as a coin with three dots, ADP with two, AMP with one."""
    x, y = p
    c.circle((x, y), r, fill=tint(color, 0.8), color=color, width=0.9)
    for k in range(n):
        dx = (k - (n - 1) / 2) * 0.52 * r
        c.circle((x + dx, y), 0.17 * r, n=16, fill=color, color=color, width=0.2)
    _letters(c, p, name or {3: "ATP", 2: "ADP", 1: "AMP"}[n], word, r, "ink" if color == "energy" else color)


def square(c, p, full=True, cut=False, r=0.065, color="ink", word="right", name=None):
    """NADH as a full square and NAD as an open one; with a cut corner NADPH and NADP."""
    x, y = p
    k = 0.8 * r
    if cut:
        pts = [(x - r, y - r), (x + r, y - r), (x + r, y + r - k), (x + r - k, y + r), (x - r, y + r)]
    else:
        pts = [(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)]
    c.path(pts, closed=True, fill=color if full else "white", color=color, width=0.9)
    letters = {(True, False): "NADH", (False, False): "NAD^{+}", (True, True): "NADPH", (False, True): "NADP^{+}"}
    _letters(c, p, name or letters[full, cut], word, r, color)


def diamond(c, p, full=True, r=0.085, color="ink", word="right", name=None):
    """FADH2 as a full diamond, FAD as an open one."""
    x, y = p
    c.path([(x - r, y), (x, y - r), (x + r, y), (x, y + r)], closed=True, fill=color if full else "white", color=color, width=0.9)
    _letters(c, p, name or ("FADH_{2}" if full else "FAD"), word, r, color)


def hexa(c, p, r=0.1, color="ink", word="right", name=None):
    """Coenzyme A as a hexagon with the S of its thiol group."""
    x, y = p
    pts = [(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)]
    c.path(pts, closed=True, fill="white", color=color, width=0.9)
    c.label(p, r"\smash{\mathrm{S}}\vphantom{H}", pos="center", color=color)
    _letters(c, p, name or "CoA", word, r, color)


# ------------------------------------------------------------------------------------------------ the map
PARTS = {
    "glycolysis": "glucose to pyruvate",
    "fermentation": "pyruvate to lactate or ethanol",
    "pyruvate-to-acetyl": "pyruvate to acetyl-CoA",
    "cycle": "the citric acid cycle",
    "chain": "the respiratory chain, with the electrons that come to it",
    "calvin": "the Calvin cycle, and the way from it to the sugars",
    "gluconeogenesis": "pyruvate back to glucose",
    "glycogen": "glycogen, made and cut",
    "pentose": "the pentose phosphate path",
    "fat-burning": "fat to fatty acids to acetyl-CoA",
    "fat-building": "acetyl-CoA to fatty acids to fat",
    "glycerol": "the glycerol of a fat, from and to the triose phosphates",
    "ketone": "ketone bodies",
    "cholesterol": "acetyl-CoA to cholesterol",
    "protein": "protein, made and cut",
    "amino-breaking": "amino acids to pyruvate and to the cycle",
    "amino-building": "amino acids made from pyruvate and from the cycle",
    "urea": "the nitrogen that leaves",
    "nucleotides": "nucleotides, from ribose and amino acids",
    "atp": "the coins of ATP",
    "electrons": "the squares of NADH",
}
CHAPTERS = {
    1: list(PARTS),
    2: ["atp"],
    3: ["electrons"],
    4: ["glycolysis"],
    5: ["fermentation"],
    6: ["pyruvate-to-acetyl", "cycle"],
    7: ["chain"],
    8: ["calvin"],
    9: ["gluconeogenesis", "glycogen"],
    10: ["pentose"],
    11: ["fat-burning", "ketone"],
    12: ["fat-building", "cholesterol"],
    13: ["protein", "amino-breaking", "urea"],
    14: ["amino-building", "nucleotides"],
    15: ["glycolysis", "gluconeogenesis", "glycogen", "fat-burning", "fat-building", "glycerol", "ketone", "protein"],
    16: list(PARTS),
}
# name: (x, y, half of the width of its box, words, colour)
NODES = {
    "glucose": (2.72, 3.37, 0.33, "glucose", SUGAR),
    "glucose 6-phosphate": (2.72, 2.97, 0.63, "glucose 6-phosphate", SUGAR),
    "triose phosphates": (2.72, 2.42, 0.56, "triose phosphates", SUGAR),
    "pyruvate": (2.72, 1.90, 0.35, "pyruvate", SUGAR),
    "acetyl-CoA": (2.72, 1.43, 0.40, "acetyl-CoA", ACETYL),
    "glycogen": (1.36, 3.37, 0.36, "glycogen", SUGAR),
    "pentose phosphates": (1.52, 2.69, 0.38, r"pentose\\phosphates", SUGAR),
    "lactate, ethanol": (3.92, 1.90, 0.50, "lactate, ethanol", SUGAR),
    "nucleotides": (0.47, 2.69, 0.44, "nucleotides", NITROGEN),
    "protein": (0.37, 2.13, 0.31, "protein", NITROGEN),
    "amino acids": (1.22, 1.68, 0.45, "amino acids", NITROGEN),
    "urea": (0.42, 1.10, 0.25, "urea", NITROGEN),
    "fat": (4.92, 1.98, 0.30, "fat", FAT),
    "fatty acids": (4.30, 1.43, 0.40, "fatty acids", FAT),
    "ketone bodies": (4.40, 1.02, 0.48, "ketone bodies", FAT),
    "cholesterol": (4.40, 0.66, 0.44, "cholesterol", FAT),
}
CYCLE, RING = (2.72, 0.80), 0.37
CALVIN = (4.28, 2.97)
BAND = (1.78, 3.62, 0.03, 0.27)  # the membrane of the respiratory chain: x0, x1, y0, y1
# part, colour, dashed, points of the way (the last one has the head), from and to
EDGES = [
    ("glycolysis", SUGAR, False, [(2.77, 3.27), (2.77, 3.07)], ("glucose", "glucose 6-phosphate")),
    ("glycolysis", SUGAR, False, [(2.77, 2.87), (2.77, 2.52)], ("glucose 6-phosphate", "triose phosphates")),
    ("glycolysis", SUGAR, False, [(2.77, 2.32), (2.77, 2.00)], ("triose phosphates", "pyruvate")),
    ("gluconeogenesis", SUGAR, True, [(2.63, 3.07), (2.63, 3.27)], ("glucose 6-phosphate", "glucose")),
    ("gluconeogenesis", SUGAR, True, [(2.63, 2.52), (2.63, 2.87)], ("triose phosphates", "glucose 6-phosphate")),
    ("gluconeogenesis", SUGAR, True, [(2.63, 2.00), (2.63, 2.32)], ("pyruvate", "triose phosphates")),
    ("glycogen", SUGAR, False, [(1.66, 3.27), (2.12, 3.07)], ("glycogen", "glucose 6-phosphate")),
    ("glycogen", SUGAR, True, [(2.30, 3.07), (1.72, 3.32)], ("glucose 6-phosphate", "glycogen")),
    ("pentose", SUGAR, False, [(2.09, 2.92), (1.90, 2.80)], ("glucose 6-phosphate", "pentose phosphates")),
    ("pentose", SUGAR, False, [(1.90, 2.58), (2.16, 2.47)], ("pentose phosphates", "triose phosphates")),
    ("fermentation", SUGAR, False, [(3.07, 1.90), (3.42, 1.90)], ("pyruvate", "lactate, ethanol")),
    ("pyruvate-to-acetyl", ACETYL, False, [(2.72, 1.80), (2.72, 1.53)], ("pyruvate", "acetyl-CoA")),
    ("cycle", ACETYL, False, [(2.72, 1.33), (2.72, 1.19)], ("acetyl-CoA", "cycle")),
    ("fat-burning", FAT, False, [(4.80, 1.88), (4.52, 1.53)], ("fat", "fatty acids")),
    ("fat-building", FAT, True, [(4.66, 1.53), (4.94, 1.88)], ("fatty acids", "fat")),
    ("fat-burning", FAT, False, [(3.90, 1.48), (3.12, 1.48)], ("fatty acids", "acetyl-CoA")),
    ("fat-building", FAT, True, [(3.12, 1.39), (3.90, 1.39)], ("acetyl-CoA", "fatty acids")),
    ("glycerol", FAT, False, [(4.62, 2.03), (3.28, 2.36)], ("fat", "triose phosphates")),
    ("glycerol", FAT, True, [(3.28, 2.45), (4.70, 2.10)], ("triose phosphates", "fat")),
    ("ketone", FAT, True, [(3.12, 1.35), (3.92, 1.07)], ("acetyl-CoA", "ketone bodies")),
    ("cholesterol", FAT, True, [(3.05, 1.33), (3.95, 0.71)], ("acetyl-CoA", "cholesterol")),
    ("protein", NITROGEN, False, [(0.50, 2.03), (0.86, 1.78)], ("protein", "amino acids")),
    ("protein", NITROGEN, True, [(1.00, 1.78), (0.64, 2.03)], ("amino acids", "protein")),
    ("amino-breaking", NITROGEN, False, [(1.67, 1.77), (2.36, 1.91)], ("amino acids", "pyruvate")),
    ("amino-building", NITROGEN, True, [(2.36, 1.83), (1.67, 1.69)], ("pyruvate", "amino acids")),
    ("amino-breaking", NITROGEN, False, [(1.57, 1.58), (2.36, 0.99)], ("amino acids", "cycle")),
    ("amino-building", NITROGEN, True, [(2.33, 0.90), (1.44, 1.57)], ("cycle", "amino acids")),
    ("urea", NITROGEN, False, [(1.03, 1.58), (0.58, 1.20)], ("amino acids", "urea")),
    ("nucleotides", NITROGEN, True, [(1.14, 2.69), (0.91, 2.69)], ("pentose phosphates", "nucleotides")),
    ("nucleotides", NITROGEN, True, [(1.17, 1.78), (0.68, 2.59)], ("amino acids", "nucleotides")),
    ("calvin", SUGAR, True, [(3.98, 2.76), (3.28, 2.50)], ("calvin", "triose phosphates")),
    ("chain", CHAIN, False, [(2.72, 0.42), (2.72, 0.28)], ("cycle", "chain")),
]


def _names(lit):
    if lit is None:
        return set()
    if isinstance(lit, str):
        lit = list(PARTS) if lit == "all" else [lit]
    elif isinstance(lit, int):
        lit = CHAPTERS[lit]
    wrong = set(lit) - set(PARTS)
    if wrong:
        raise ValueError(f"not a part of the map: {sorted(wrong)}")
    return set(lit)


def metabolic_map(c, lit="all", at=(0.0, 0.0), width=WIDTH, words=None, carriers=None, tone=None):
    """Draw the map of metabolism with the parts `lit` in colour. See the head of this file."""
    s = width / WIDTH
    big = words if words is not None else width >= 4.8
    on = _names(lit)
    show = big if carriers is None else carriers
    at = np.asarray(at, float)

    def T(p):
        return tuple(at + s * np.asarray(p, float))

    def hue(part, colour):
        return (tone or colour) if part in on else GREY

    thin, thick = (0.9, 1.3) if big else (0.6, 1.5)
    rings = {"cycle": (ACETYL, CYCLE, False), "calvin": (SUGAR, CALVIN, True)}
    r = RING if big else 0.75 * RING
    dash = {True: "densely dashed", False: "solid"}

    # the ways: arrows from box to box on the large map, one line from dot to dot for each pair on the small one
    if big:
        for part, colour, dashed, pts, _ in EDGES:
            c.path([T(p) for p in pts], color=hue(part, colour), width=thick if part in on else thin, dash=dash[dashed],
                   arrow="->", layer=3 if part in on else 2)
    else:
        spot = {n: v[:2] for n, v in NODES.items()} | {n: v[1] for n, v in rings.items()} | {"chain": (CYCLE[0], BAND[3])}
        pairs = {}
        for part, colour, dashed, _, ends in EDGES:
            old = pairs.get(frozenset(ends))
            if old is None or (part in on and (not old[0] or old[2])):
                pairs[frozenset(ends)] = (part in on, hue(part, colour), dashed and part in on, ends)
        for lit_now, col, dashed, ends in pairs.values():
            p, q = (np.asarray(spot[n], float) for n in ends)
            u = (q - p) / np.hypot(*(q - p))
            p, q = p + u * r * (ends[0] in rings), q - u * r * (ends[1] in rings)
            c.path([T(p), T(q)], color=col, width=thick if lit_now else thin, dash=dash[dashed], layer=3 if lit_now else 2)

    # the two rings turn clockwise
    for part, (colour, (x, y), dashed) in rings.items():
        kw = {"color": hue(part, colour), "layer": 3 if part in on else 2}
        wide = thick if part in on else thin
        if big:
            for a in (80, 200, 320):
                t = np.radians(np.linspace(a, a - 100, 24))
                c.path([T((x + r * math.cos(v), y + r * math.sin(v))) for v in t], arrow="->", width=1.4 * wide,
                       dash=dash[dashed], **kw)
        else:
            c.circle(T((x, y)), r * s, n=48, fill="white", width=wide, **kw)

    # the membrane of the respiratory chain
    x0, x1, y0, y1 = BAND
    col, lit_now = hue("chain", CHAIN), "chain" in on
    c.rounded_rect(*T((x0, y0)), *T((x1, y1)), 0.05 * s, fill=tint(col, 0.86) if lit_now else PALE, color=col,
                   width=thick if lit_now else thin, layer=3)

    # the substances
    places = {"cycle": T(CYCLE), "calvin": T(CALVIN), "chain": T(((x0 + x1) / 2, (y0 + y1) / 2))}
    touched = {n: [p for p, _, _, _, ends in EDGES if n in ends and p in on] for n in NODES}
    for name, (x, y, half, say, colour) in NODES.items():
        places[name] = T((x, y))
        col = (tone or colour) if touched[name] else GREY
        if big:
            h = 0.185 if r"\\" in say else 0.1
            c.rounded_rect(*T((x - half, y - h)), *T((x + half, y + h)), 0.05, layer=4, color=col, width=0.9,
                           fill=tint(col, 0.86) if touched[name] else "white")
            size = {"size": "small,align=center", "box": (2 * half * 2.4, 0.85)} if r"\\" in say else {}
            c.text(T((x, y)), say, color="ink" if touched[name] else "mutedtext", **size)
        else:
            c.circle(T((x, y)), 0.034 if touched[name] else 0.022, n=24, fill=col, color=col, width=0.3, layer=5)

    if big:
        for part, p, say in (("cycle", CYCLE, r"citric\\acid cycle"), ("calvin", CALVIN, r"Calvin\\cycle")):
            c.text(T(p), say, size="small,align=center", box=(1.6, 0.85), color="ink" if part in on else "mutedtext")
        c.text(places["chain"], "respiratory chain", color="ink" if "chain" in on else "mutedtext")
        gas = [("cycle", (3.12, 0.80), (3.30, 0.80), "CO_{2}", "right"),
               ("pyruvate-to-acetyl", (2.74, 1.66), (2.92, 1.66), "CO_{2}", "right"),
               ("calvin", (4.88, 2.97), (4.68, 2.97), "CO_{2}", None),
               ("chain", (1.58, 0.15), (1.76, 0.15), "O_{2}", None),
               ("chain", (3.64, 0.15), (3.82, 0.15), "H_{2}O", "right")]
        for part, p, q, name, end in gas:
            col = hue(part, {"calvin": SUGAR, "chain": CHAIN}.get(part, ACETYL))
            c.path([T(p), T(q)], color=col, width=0.9, arrow="->")
            c.label(T(q) if end else T(p), r"\mathrm{" + name + "}", pos=end or ("right" if part == "calvin" else "left"),
                    color="ink" if part in on else "mutedtext")

    if show or on == {"atp"}:
        col = (tone or "energy") if "atp" in on else GREY
        for p in ((2.92, 2.70), (2.92, 2.16), (4.32, 0.15)) if big else ((3.05, 2.70), (3.05, 2.16), (3.98, 0.15)):
            coin(c, T(p), 3, r=0.065 if big else 0.048, color=col, word="right" if big else None)
    if show or on == {"electrons"}:
        col = (tone or "ink") if "electrons" in on else GREY
        for p, side in (((2.49, 2.16), "left"), ((2.60, 1.66), "left"), ((2.86, 0.36), "right")):
            q = p if big else (p[0] + (0.2 if side == "right" else -0.1), p[1] + 0.04 * (side == "right"))
            square(c, T(q), r=0.05 if big else 0.034, color=col, word=side if big else None)
    return places
