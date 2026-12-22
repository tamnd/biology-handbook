"""C1, Chapter 16. Shared colours and parts for the figures of "Many kinds of cells".

One colour keeps one meaning across the whole chapter. Genes and DNA are blue. A gene that is switched on is lit (a
gold bar with a glow and a tick); a gene that is switched off is grey. A stem cell is green, a committed or
differentiating cell is orange, and a mature working cell is plum. The rust-red accent marks the one thing the reader
must find in each figure, and never sits on a gene or a cell colour. No part is told by its colour alone: each has a
shape, a tick, a glow or a label too. Differentiation is always an arrow that points down or out; self-renewal is a
loop arrow back onto the same cell; reprogramming is a dashed arrow that points up or back. The cells are our own
drawings, built from simple shapes; they are models, not any one real cell.
"""

import numpy as np

from bhb.figlib import tint

# The meaning colours (names of the biology palette of bhb.figlib, or a hex colour).
GENE = "dna"          # DNA and genes, blue
LIT = "#C98A1B"       # a gene switched on, gold, always with a glow and a tick as well
OFF = "grey"          # a gene switched off, grey
STEM = "plastid"      # a stem cell, green
COMMIT = "rna"        # a committed or differentiating cell, orange
MATURE = "protein"    # a mature working cell, plum
INK = "ink"


def pale(colour, k=0.5):
    """A lighter shade of a colour, mixed with the share k of white. tint() cannot mix a hex colour (it loops in the
    renderer), so for a hex we lighten the channels here; a palette name still goes through tint()."""
    if isinstance(colour, str) and colour.startswith("#"):
        r, g, b = (int(colour[i:i + 2], 16) for i in (1, 3, 5))
        r, g, b = (int(round(v + (255 - v) * k)) for v in (r, g, b))
        return f"#{r:02X}{g:02X}{b:02X}"
    return tint(colour, k)


def blob(centre, rx, ry, seed, wobble=0.10, n=60, modes=(2, 3, 5)):
    """A closed organic outline about `centre`, roughly an ellipse of half-widths rx and ry, with a gentle wobble."""
    rng = np.random.default_rng(seed)
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    r = np.ones(n)
    for m in modes:
        r += wobble * rng.uniform(0.4, 1.0) * np.sin(m * a + rng.uniform(0, 2 * np.pi)) / m
    return np.stack([centre[0] + rx * r * np.cos(a), centre[1] + ry * r * np.sin(a)], axis=1)


def cell(c, at, r, kind=STEM, seed=1, nucleus=True, wobble=0.07, label_colour=None):
    """A round-ish cell: an organic outline in the kind colour over a pale fill, with a small blue nucleus. Returns
    the centre."""
    out = blob(at, r, r, seed, wobble=wobble, n=48)
    c.path(out, color=kind, width=1.0, closed=True, fill=tint(kind, 0.86))
    if nucleus:
        nr = 0.34 * r
        np_ = (at[0] - 0.12 * r, at[1] + 0.08 * r)
        c.circle(np_, nr, color=GENE, width=0.0, fill=tint(GENE, 0.35))
    return at


def egg(c, at, r, seed=1):
    """One large, plain fertilised egg cell: a round cell in the accent with a clear nucleus. The one key thing."""
    c.circle(at, r, color="accent", width=1.4, fill=tint("accent", 0.9))
    c.circle((at[0] - 0.1 * r, at[1] + 0.08 * r), 0.3 * r, color="accent", width=1.0, fill=tint("accent", 0.6))
    return at


def gene_bar(c, x, y, w, h, state="plain"):
    """A gene drawn as a rounded bar at (x, y) of width w and height h. state is "on" (lit: a gold bar with a pale
    glow behind it and a tick above), "off" (grey) or "plain" (blue)."""
    if state == "on":
        c.rounded_rect(x - 0.28 * w, y - 0.7 * h, x + 1.28 * w, y + 1.7 * h, 0.3 * h,
                       color=None, fill=pale(LIT, 0.72))      # the glow
        c.rounded_rect(x, y, x + w, y + h, 0.3 * h, color=LIT, width=1.1, fill=pale(LIT, 0.35))
        tick(c, (x + 0.5 * w, y + h + 0.9 * h))
    elif state == "off":
        c.rounded_rect(x, y, x + w, y + h, 0.3 * h, color=OFF, width=0.8, fill=tint(OFF, 0.8))
    else:
        c.rounded_rect(x, y, x + w, y + h, 0.3 * h, color=GENE, width=0.9, fill=tint(GENE, 0.6))


def tick(c, at, s=None):
    """A small tick mark (a check), the sign that a gene is lit, drawn in the accent."""
    s = s if s is not None else 0.5
    x, y = at
    c.polyline([(x - 0.45 * s, y), (x - 0.1 * s, y - 0.4 * s), (x + 0.5 * s, y + 0.45 * s)],
               color="accent", width=1.4)


def strand(c, x0, x1, y, w=1.1):
    """A short stretch of DNA drawn as a double line (the backbone), blue."""
    c.segment((x0, y + 0.09), (x1, y + 0.09), color=GENE, width=w)
    c.segment((x0, y - 0.09), (x1, y - 0.09), color=GENE, width=w)
    for x in np.linspace(x0 + 0.15, x1 - 0.15, int((x1 - x0) / 0.3)):
        c.segment((x, y - 0.09), (x, y + 0.09), color=GENE, width=0.5)


def loop_arrow(c, at, r, color=STEM, start=200, end=-20):
    """A loop arrow that curves back onto a cell: the sign of self-renewal."""
    c.arc(at, r, start, end, color=color, width=1.1, arrow="->")


def diff_arrow(c, p, q, color=INK, label=None, pos="right"):
    """A differentiation arrow: a solid arrow that points down or out, from less to more specialised."""
    c.arrow(p, q, color=color, width=1.0, label=label, pos=pos)


def reprog_arrow(c, p, q, color="muted"):
    """A reprogramming arrow: a faint dashed arrow that points up or back."""
    c.arrow(p, q, color=color, width=0.9, dash="dashed")


def note(c, at, words, pos="below", color="muted"):
    """A small grey note on a figure."""
    c.text(at, words, pos=pos, color=color)
