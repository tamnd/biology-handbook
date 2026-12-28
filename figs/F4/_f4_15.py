"""Helpers shared by the figures of F4, Chapter 15, "How many"."""

import math
from functools import lru_cache

CODE = "F4"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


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


@lru_cache(maxsize=None)
def _scale(df):
    """Weights of s, the standard deviation found over the true one, on a grid: s*s*df is chi-square with df degrees
    of freedom. For the integral of the t test."""
    log_c = math.log(2) + df / 2 * math.log(df / 2) - math.lgamma(df / 2)
    step = 0.005
    grid = [step * (i + 0.5) for i in range(800)]
    return [(s, step * math.exp(log_c + (df - 1) * math.log(s) - df * s * s / 2)) for s in grid]


def _reject(df, crit, shift):
    """The chance that a t statistic falls outside -crit to crit when the true gap is shift standard errors."""
    return sum(p * (Phi(shift - crit * s) + Phi(-shift - crit * s)) for s, p in _scale(df))


@lru_cache(maxsize=None)
def t_crit(df, level=0.05):
    """The two-sided cut of the t test at the level, by bisection."""
    lo, hi = 1.0, 20.0
    for _ in range(40):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if _reject(df, mid, 0.0) > level else (lo, mid)
    return (lo + hi) / 2


@lru_cache(maxsize=None)
def power(n, delta):
    """The power of a two-sided t test of two groups at the five-in-a-hundred level, for n units in each group and
    an effect size delta: the t statistic is centred on delta*sqrt(n/2)."""
    df = 2 * n - 2
    return _reject(df, t_crit(df), delta * math.sqrt(n / 2))


def errbar(c, f, x, mean, half, color="ink", cap=0.06):
    """A mean with a bar of the length half on each side, in the units of the frame f. The cap is in inches."""
    for end in (mean - half, mean + half):
        c.segment(f(x, mean), f(x, end), color=color, width=1.3)
        c.segment(f(x, end) + (-cap, 0), f(x, end) + (cap, 0), color=color, width=1.3)
    c.point(f(x, mean), color=color, r=2.2)
