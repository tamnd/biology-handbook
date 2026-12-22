"""Helpers shared by the figures of C1, Chapter 14, "Halving the set" (meiosis).

The drawings are our own and schematic, not to scale, except the two karyotypes, which keep the relative lengths of
the human chromosomes. One colour keeps one meaning across the chapter: the mother's chromosome is blue, the father's
is teal. These two shades, with the rust accent, stay apart for colour-blind readers (style.check_series passes for
["1D4ED8", "0D9488", "A1381B"]). The rust accent (A1381B) is never a chromosome colour; it marks only the one thing
the reader must find in each figure. Colour is never the only sign: each chromosome also carries a label or a shape.
A chromosome before the copy is one rod; after the copy it is two sister chromatids, drawn as two parallel rods joined
at a dark centromere. This form is the same in every figure.
"""

import math

CODE = "C1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

MOTHER = "#1D4ED8"         # the mother's chromosomes, blue
FATHER = "#0D9488"         # the father's chromosomes, teal

HW = 0.23                  # half the width of one chromatid, in schematic units
D = 0.17                   # half the gap between the two sister chromatids of one dyad
FILL = 0.6                 # the share of white in the tint that fills a chromatid


def pale(hexcol: str, k: float = FILL) -> str:
    """A light fill: the hex colour mixed with white, where k is the share of white. The tikz backend cannot mix a
    raw hex colour (`#1D4ED8!40` overflows xcolor), so we blend in Python and give back a hex colour."""
    h = hexcol.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    r, g, b = (round(v + (255 - v) * k) for v in (r, g, b))
    return f"#{r:02X}{g:02X}{b:02X}"


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007). A smaller width would shrink the labels below 9 point."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def chromatid(c, cx, y0, y1, color, hw=HW, swap_to=None, swap_frac=0.5, bands=()):
    """One chromatid: a vertical capsule from y0 (bottom) to y1 (top), filled with a tint of `color` and outlined in
    `color`. With `swap_to` the piece below `swap_frac` of the length is repainted in that colour: a crossed-over
    piece, so the chromatid is part mother and part father. `bands` are y values of faint grey cross bands."""
    c.rounded_rect(cx - hw, y0, cx + hw, y1, hw, fill=pale(color, FILL), color=color, width=1.0)
    if swap_to is not None:
        ycross = y0 + swap_frac * (y1 - y0)
        c.rounded_rect(cx - hw, y0, cx + hw, ycross, hw, fill=pale(swap_to, FILL), color=swap_to, width=1.0)
    for yb in bands:
        c.segment((cx - 0.85 * hw, yb), (cx + 0.85 * hw, yb), color="muted", width=0.7)


def patchwork(c, cx, y0, y1, pieces, hw=HW):
    """One chromatid drawn as a stack of coloured pieces from the bottom up. `pieces` is a list of (fraction, colour)
    that sum to 1, so one chromatid can be a patchwork of mother and father after several swaps."""
    c.rounded_rect(cx - hw, y0, cx + hw, y1, hw, color="ink", width=1.0)
    yb = y0
    total = y1 - y0
    for frac, col in pieces:
        yt = yb + frac * total
        lo = max(yb, y0 + hw * 0.0)
        c.rounded_rect(cx - hw, yb, cx + hw, yt + (hw if yt < y1 - 1e-9 else 0), hw,
                       fill=pale(col, FILL), color=col, width=1.0)
        yb = yt
    c.rounded_rect(cx - hw, y0, cx + hw, y1, hw, color="ink", width=1.0)


def centromere(c, cx, cy, r=0.17):
    """The centromere: a small dark disc where the two sister chromatids join."""
    c.circle((cx, cy), r, fill="ink", color="ink")


def rod(c, cx, cy, length, color, p=0.5, label=None, lpos="below", bands=()):
    """A single chromosome before the copy: one rod with a centromere disc. cx, cy is the centromere; `length` is the
    whole length and `p` the share of it below the centromere."""
    y0, y1 = cy - p * length, cy + (1 - p) * length
    chromatid(c, cx, y0, y1, color, bands=bands)
    centromere(c, cx, cy, r=0.13)
    if label is not None:
        c.label((cx, y1 if lpos == "above" else y0), label, pos=lpos)
    return y0, y1


def dyad(c, cx, cy, length, color, p=0.5, label=None, lpos="below", swap=None, bands=()):
    """A replicated chromosome: two sister chromatids as parallel rods joined at the centromere. cx, cy is the
    centromere, `length` the whole length, `p` the share below the centromere. `swap`=(side, other, frac) repaints
    the lower `frac` of one chromatid ("left" or "right") in `other`, a crossed-over piece."""
    y0, y1 = cy - p * length, cy + (1 - p) * length
    for side, x in (("left", cx - D - HW), ("right", cx + D + HW)):
        sw = None
        if swap and swap[0] == side:
            sw = swap[1]
        chromatid(c, x, y0, y1, color, swap_to=sw, swap_frac=(swap[2] if swap else 0.5), bands=bands)
    centromere(c, cx, cy, r=D + HW * 0.7)
    if label is not None:
        c.label((cx, y1 if lpos == "above" else y0), label, pos=lpos)
    return y0, y1


def cell(c, cx, cy, rx, ry, color="muted"):
    """A cell as a soft oval outline (the plasma membrane)."""
    pts = [(cx + rx * math.cos(t), cy + ry * math.sin(t)) for t in
           [i * 2 * math.pi / 72 for i in range(72)]]
    c.polygon(pts, color=color, width=1.1)


def legend(c, x, y, items, dy=0.62):
    """A small key: a coloured swatch and a word for each of `items` = [(colour, word), ...]."""
    for i, (col, word) in enumerate(items):
        yy = y - i * dy
        c.rounded_rect(x, yy - 0.16, x + 0.46, yy + 0.16, 0.08, fill=pale(col, FILL), color=col, width=1.0)
        c.text((x + 0.6, yy), word, pos="right")


def person(c, cx, cy, h, color="ink"):
    """A simple standing person, height `h`, centred side to side on cx and standing on cy. Our own icon, not to
    scale: the opening plate puts people beside schematic cells."""
    head = h * 0.17
    hy = cy + h - head
    c.circle((cx, hy), head, color=color, width=1.2)
    neck = hy - head
    hip = cy + h * 0.42
    c.segment((cx, neck), (cx, hip), color=color, width=1.4)             # trunk
    arm = h * 0.22
    c.segment((cx, neck - head * 0.3), (cx - arm, hip + h * 0.02), color=color, width=1.2)
    c.segment((cx, neck - head * 0.3), (cx + arm, hip + h * 0.02), color=color, width=1.2)
    leg = h * 0.2
    c.segment((cx, hip), (cx - leg, cy), color=color, width=1.2)
    c.segment((cx, hip), (cx + leg, cy), color=color, width=1.2)


# The relative lengths of the 23 human chromosomes, the number of base pairs in millions (GRCh38, Ensembl). A
# karyotype keeps these relative lengths. The real human number is 23 pairs, 46 in all (tjio1956).
CHROM_MBP = {
    1: 249, 2: 242, 3: 198, 4: 190, 5: 182, 6: 171, 7: 159, 8: 145, 9: 138, 10: 134,
    11: 135, 12: 133, 13: 114, 14: 107, 15: 102, 16: 90, 17: 83, 18: 80, 19: 59, 20: 64,
    21: 47, 22: 51, "X": 156, "Y": 57,
}
# The share of each chromosome below the centromere (the short arm up), rounded from the cytogenetic maps. Used only
# to place the centromere; the lengths above are what the karyotype draws to scale.
CHROM_P = {
    1: 0.5, 2: 0.38, 3: 0.46, 4: 0.26, 5: 0.27, 6: 0.36, 7: 0.37, 8: 0.31, 9: 0.35, 10: 0.31,
    11: 0.4, 12: 0.27, 13: 0.17, 14: 0.18, 15: 0.19, 16: 0.44, 17: 0.29, 18: 0.24, 19: 0.47, 20: 0.44,
    21: 0.27, 22: 0.28, "X": 0.4, "Y": 0.22,
}

KARYO_ORDER = list(range(1, 23)) + ["X", "Y"]
LMAX = 2.8                 # the length in units of the longest chromosome (chr 1); the rest are to scale
KSCALE = LMAX / CHROM_MBP[1]
KHW, KD = 0.08, 0.05       # the thin chromatids of a karyotype
PITCH, ROWH = 2.0, 3.8     # the spacing of the slots and the height of a row


def _homologue(c, cx, ytop, length, color, p, bands):
    """One homologue of a karyotype: two thin sister chromatids joined at the centromere, hung from `ytop`."""
    y0, y1 = ytop - length, ytop
    cy = y0 + p * length
    for x in (cx - KD - KHW, cx + KD + KHW):
        chromatid(c, x, y0, y1, color, hw=KHW, bands=[y0 + f * length for f in bands])
    centromere(c, cx, cy, r=KD + KHW * 0.7)


def karyotype(c, trisomy21=False):
    """A human karyotype: 22 numbered pairs and the sex pair, sorted by length, each a pair of homologues (mother's
    blue, father's teal). The lengths are to scale (CHROM_MBP). With `trisomy21` position 21 holds three chromosomes.
    The real human number is 23 pairs, 46 in all (tjio1956). The homologues of a row hang from a common top line, and
    the row's number labels sit just below the longest chromosome of that row, so the rows pack with no large gap."""
    rows = [KARYO_ORDER[i:i + 8] for i in range(0, len(KARYO_ORDER), 8)]
    row_top = 0.0
    circle21 = None
    for names in rows:
        rowmax = max(CHROM_MBP[n] for n in names) * KSCALE
        label_y = row_top - rowmax - 0.4
        for col, name in enumerate(names):
            cx = 1.0 + col * PITCH
            length = CHROM_MBP[name] * KSCALE
            p = CHROM_P[name]
            bands = (0.3, 0.62) if length > 1.0 else (0.5,)
            n = 3 if (trisomy21 and name == 21) else 2
            shades = [MOTHER, FATHER, MOTHER][:n]
            for k in range(n):
                hx = cx + (k - (n - 1) / 2) * (0.66 if n == 2 else 0.62)
                _homologue(c, hx, row_top, length, shades[k], p, bands)
            c.label((cx, label_y), str(name), pos="below")
            if trisomy21 and name == 21:
                circle21 = (cx, row_top - length / 2, length)
        row_top = label_y - 0.9
    if circle21:
        cx, cy, h = circle21
        c.circle((cx, cy), h / 2 + 0.35, color="accent", width=1.6)
