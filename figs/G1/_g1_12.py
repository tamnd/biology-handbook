"""Helpers shared by the figures of G1, Chapter 12, "Changed chromosomes"."""

from bhb.figlib import tint

CODE = "G1"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def hbar(c, x0, x1, y, hw=0.12, colour="ink", fill=None, width=1.0):
    """A chromosome drawn as a horizontal capsule from x0 to x1, centred on the line y."""
    c.rounded_rect(x0, y - hw, x1, y + hw, hw, color=colour, width=width, fill=fill)


def bands(c, xs, y, hw=0.12, colour="ink", width=1.4):
    """Dark cross-bands on a horizontal chromosome: a short vertical stroke at each x in xs."""
    for x in xs:
        c.segment((x, y - hw + 0.015), (x, y + hw - 0.015), color=colour, width=width)


def centromere(c, x, y, colour="ink"):
    """The centromere of a chromosome: a small filled dot on the bar."""
    c.circle((x, y), 0.055, color=colour, width=0.8, fill="white")
    c.circle((x, y), 0.022, color=colour, width=0.8, fill=colour)


def gene_letters(c, pairs, y, pos="above", size="footnotesize", colour="ink"):
    """A row of gene letters: pairs is a list of (x, letter)."""
    dy = 0.2 if pos == "above" else -0.2
    for x, letter in pairs:
        c.text((x, y + dy), letter, pos=pos, size=size, color=colour)


def fly(c, x, y, eye="round", s=1.0):
    """A fruit fly seen from above. eye="round" draws a large round red eye; eye="slit" draws a narrow Bar eye."""
    c.spline([(x, y - 0.52 * s), (x + 0.17 * s, y - 0.22 * s), (x + 0.15 * s, y + 0.18 * s),
              (x, y + 0.32 * s), (x - 0.15 * s, y + 0.18 * s), (x - 0.17 * s, y - 0.22 * s)],
             color="ink", width=1.0, closed=True, fill=tint("ink", 0.72))
    c.spline([(x + 0.02 * s, y + 0.06 * s), (x + 0.42 * s, y + 0.14 * s), (x + 0.46 * s, y - 0.22 * s),
              (x + 0.1 * s, y - 0.14 * s)], color="muted", width=0.8, closed=True, fill="white")
    c.spline([(x - 0.02 * s, y + 0.06 * s), (x - 0.42 * s, y + 0.14 * s), (x - 0.46 * s, y - 0.22 * s),
              (x - 0.1 * s, y - 0.14 * s)], color="muted", width=0.8, closed=True, fill="white")
    c.circle((x, y + 0.42 * s), 0.13 * s, color="ink", width=1.0, fill="white")
    if eye == "slit":
        for dx in (-0.09 * s, 0.09 * s):
            c.rounded_rect(x + dx - 0.018 * s, y + 0.40 * s, x + dx + 0.018 * s, y + 0.52 * s,
                           0.018 * s, color="ink", width=0.8, fill="accent")
    else:
        c.circle((x - 0.09 * s, y + 0.46 * s), 0.07 * s, color="ink", width=0.8, fill="accent")
        c.circle((x + 0.09 * s, y + 0.46 * s), 0.07 * s, color="ink", width=0.8, fill="accent")


def tick(c, x, y, ok=True, s=0.12):
    """A tick (ok) or a cross (not ok) mark centred at (x, y)."""
    if ok:
        c.path([(x - s, y), (x - 0.3 * s, y - 0.7 * s), (x + s, y + 0.8 * s)], color="ink", width=1.3)
    else:
        c.segment((x - s, y - s), (x + s, y + s), color="ink", width=1.3)
        c.segment((x - s, y + s), (x + s, y - s), color="ink", width=1.3)
