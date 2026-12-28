"""Helpers shared by the figures of F4, Chapter 15, "How many"."""

import math

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

ZCRIT = 1.96               # the two-sided five-in-a-hundred cut on the standard normal scale


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def normal_pdf(mu=0.0, sigma=1.0):
    """The density of a normal distribution with the given mean and standard deviation."""
    def f(x):
        return math.exp(-0.5 * ((x - mu) / sigma) ** 2) / (sigma * math.sqrt(2 * math.pi))
    return f


def Phi(x):
    """The standard normal cumulative distribution, the area to the left of x."""
    return 0.5 * (1.0 + math.erf(x / math.sqrt(2)))


def power(n, delta, zcrit=ZCRIT):
    """The power of a two-sided two-group test at the five-in-a-hundred level, for n units in each group and a
    standardised effect size delta. The usual normal approximation, Phi(delta*sqrt(n/2) - zcrit)."""
    lam = delta * math.sqrt(n / 2.0)
    return Phi(lam - zcrit)


def errbar(c, x, mean, half, y0, vlo, scale, color="ink", r=2.0, cap=0.12):
    """Draw a point at a group mean with a vertical bar of half-width `half` in value units, on a scale that maps a
    value v up the page to y = y0 + (v - vlo) * scale."""
    def yof(v):
        return y0 + (v - vlo) * scale
    c.segment((x, yof(mean - half)), (x, yof(mean + half)), color=color, width=1.3)
    c.segment((x - cap, yof(mean - half)), (x + cap, yof(mean - half)), color=color, width=1.3)
    c.segment((x - cap, yof(mean + half)), (x + cap, yof(mean + half)), color=color, width=1.3)
    c.point((x, yof(mean)), color=color, r=r)
