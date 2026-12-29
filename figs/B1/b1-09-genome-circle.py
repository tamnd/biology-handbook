"""B1, Chapter 9, fig:b1-09-genome-circle (section 1). The genome of E. coli K-12, each gene at its place, from the record U00096.3."""

import math

import numpy as np

from _b1_09 import GENOME, GREY, PALE, head, lead, rows, say, w
from bhb.figlib import figure

W, H = w(1), 3.55
R = 1.36
CX, CY = 1.86, H / 2
ZOOM = (361_000, 370_500)


def at(pos, r):
    a = math.pi / 2 - 2 * math.pi * pos / GENOME
    return CX + r * math.cos(a), CY + r * math.sin(a)


def block(p0, p1, r0, r1, least=0.0):
    p1 = max(p1, p0 + least)
    n = max(2, int((p1 - p0) / 20_000) + 2)
    t = np.linspace(p0, p1, n)
    return np.array([at(p, r1) for p in t] + [at(p, r0) for p in t[::-1]])


@figure("b1-09-genome-circle", size=(W, H), aspect="equal",
        alt="A circle drawn from the open record of the genome of Escherichia coli K-12. Two dense bands of fine marks show 4,318 protein genes, the outer band for "
            "one strand and the inner band for the other. Seven triangles inside show the groups of ribosomal RNA genes, four of them close together at the "
            "upper left. Twelve blocks outside show the remains of viruses. The point where copying starts is at the upper left and the opposite point at the "
            "lower right. The scale runs clockwise from 0 to 4.5 million base pairs. At the right one stretch of 9,500 base pairs is enlarged. The genes "
            "lacA, lacY, lacZ, lacI and mhpR are arrows to the left and mhpA is an arrow to the right, with little room between them.")
def genome_circle(c):
    c.view(0, W, 0, H)
    f = rows("features")
    for sign, r0, r1, col in (("+", R + 0.02, R + 0.15, "dna"), ("-", R - 0.15, R - 0.02, GREY)):
        c.shapes([block(int(d["start"]), int(d["end"]), r0, r1) for d in f if d["kind"] == "CDS" and d["strand"] == sign], fill=col, spline=False)
    c.circle((CX, CY), R, color="ink", width=0.6)
    for d in f:
        if d["kind"] == "prophage":
            c.polygon(block(int(d["start"]), int(d["end"]), R + 0.18, R + 0.27, 9_000), fill="accent", color="accent", width=0.4)
    rrna, groups = sorted(int(d["start"]) for d in f if d["kind"] == "rRNA"), []
    for p in rrna:
        if not groups or p - groups[-1][-1] > 20_000:
            groups.append([p])
        else:
            groups[-1].append(p)
    assert len(groups) == 7 and len(rrna) == 22
    for g in groups:
        p = sum(g) / len(g)
        c.polygon([at(p, R - 0.17), at(p - 17_000, R - 0.31), at(p + 17_000, R - 0.31)], fill="white", color="ink", width=0.9)
    for k in range(10):
        c.segment(at(k * 500_000, R + 0.28 if k == 0 else R - 0.36), at(k * 500_000, R - 0.36 if k == 0 else R - 0.41), color="muted" if k == 0 else "ink", width=0.5 if k == 0 else 0.7)
        x, y = at(k * 500_000, R - 0.53)
        c.text((x, y), "$0$" if k == 0 else f"${k / 2:.1f}$", size="footnotesize", tick=True)
    ori = next((int(d["start"]) + int(d["end"])) / 2 for d in f if d["kind"] == "origin")
    end = (ori + GENOME / 2) % GENOME
    for p, words, pos in ((ori, "start", "left"), (end, "end", "right")):
        a, b = at(p, R + 0.17), at(p, R + 0.36)
        c.arrow(b, a, color="ink", width=1.2)
        x, y = at(p, R + 0.38)
        say(c, x, y, words, pos=pos)
    say(c, CX, CY + 0.10, "4,641,652")
    say(c, CX, CY - 0.09, "base pairs")
    # the key
    x0, y = 3.72, 1.02
    for shape, words in (("dna", "genes, one strand"), (GREY, "genes, the other"), ("tri", "ribosomal RNA"), ("accent", "virus remains")):
        if shape == "tri":
            c.polygon([(x0 + 0.08, y + 0.07), (x0 + 0.01, y - 0.06), (x0 + 0.15, y - 0.06)], fill="white", color="ink", width=0.9)
        else:
            c.polygon([(x0, y - 0.05), (x0 + 0.16, y - 0.05), (x0 + 0.16, y + 0.05), (x0, y + 0.05)], fill=shape, color=None)
        say(c, x0 + 0.20, y, words, pos="right")
        y -= 0.225
    # one stretch enlarged
    zx0, zx1, zy = 3.62, W - 0.04, 2.92
    s = (zx1 - zx0) / (ZOOM[1] - ZOOM[0])
    X = lambda p: zx0 + (p - ZOOM[0]) * s
    lead(c, at((ZOOM[0] + ZOOM[1]) / 2, R + 0.17), (zx0, zy))
    c.segment((zx0, zy), (zx1, zy), color="ink", width=0.6)
    for d in f:
        a, b = int(d["start"]), int(d["end"])
        if d["kind"] != "CDS" or a < ZOOM[0] or b > ZOOM[1]:
            continue
        a, b, up = X(a), X(b), d["strand"] == "+"
        y0, y1 = (zy + 0.03, zy + 0.19) if up else (zy - 0.19, zy - 0.03)
        t = min(0.07, (b - a) * 0.4)
        pts = [(a, y0), (b - t, y0), (b, (y0 + y1) / 2), (b - t, y1), (a, y1)] if up else [(b, y0), (a + t, y0), (a, (y0 + y1) / 2), (a + t, y1), (b, y1)]
        c.polygon(pts, fill="dna" if up else PALE, color="ink", width=0.7)
        if d["name"] in ("lacZ", "lacY", "lacI", "mhpA", "lacA"):
            m = (a + b) / 2
            if up:
                say(c, m, zy + 0.32, r"\textit{" + d["name"] + "}")
            else:
                low = {"lacA": 0.52, "lacI": 0.33}.get(d["name"], 0.33)
                if d["name"] == "lacA":
                    lead(c, (m, zy - 0.21), (m, zy - 0.43))
                say(c, m, zy - low, r"\textit{" + d["name"] + "}")
    bx = zx1 - 1000 * s
    c.segment((bx, 1.98), (zx1, 1.98), color="ink", width=1.6)
    say(c, zx1 + 0.03, 1.83, "1,000 base pairs", pos="left")
