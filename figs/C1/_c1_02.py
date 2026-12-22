"""C1, Chapter 2, "Why cells are small": the helpers that the figure programs of the chapter share.

One colour keeps one meaning in the whole chapter, and colour is never the only sign.

    MEMBRANE   the skin of a cell          (brown)
    LIVING     the living cytoplasm        (green)
    STORE      a store: vacuole, yolk, fat (blue)
    DNA        the DNA                      (dark blue)
    KEY        the one key thing of a figure, the rust-red accent; often the wandering molecule
    FLOW       a flow or a motor            (pink)

Diffusion is always a thin crooked arrow (crooked); a flow or a motor is always a long smooth arrow (flow). One unit of
the canvas is one micrometre in a figure that has a scale bar. The diffusion coefficient of a protein is 10 micrometres
squared per second and of oxygen 2000. A time along one direction is L squared over 2 D; from the centre of a ball it is
r squared over 6 D.
"""

import numpy as np

from bhb.figlib import tint

CODE = "C1"

MEMBRANE = "membrane"
LIVING = "plastid"
STORE = "water"
DNA = "dna"
KEY = "accent"
FLOW = "signal"

D_PROTEIN = 10.0      # micrometres squared per second
D_OXYGEN = 2000.0


def time_dir(length, D):
    """The time to diffuse the length `length` (micrometres) along one direction, in seconds."""
    return length * length / (2 * D)


def time_ball(radius, D):
    """The time to diffuse from the centre of a ball of this radius to its surface, in seconds."""
    return radius * radius / (6 * D)


YEAR = 365.25 * 24 * 3600.0     # seconds in one year


def lg(x):
    """The base ten logarithm, so that a log-log plot is a Frame in the units of the exponent."""
    return np.log10(x)


def decade_grid(c, f, x_exps, y_exps):
    """A light grid at each power of ten, for a Frame f whose units are the exponents of a log-log plot."""
    x0, x1 = x_exps[0], x_exps[-1]
    y0, y1 = y_exps[0], y_exps[-1]
    for e in x_exps:
        c.path([f(e, y0), f(e, y1)], color="light", width=0.4, layer=0)
    for e in y_exps:
        c.path([f(x0, e), f(x1, e)], color="light", width=0.4, layer=0)


def log_line(c, f, p, q, color=KEY, width=1.2, dash="solid"):
    """A straight line on a log-log Frame f between the data points p and q, each a pair (x, y)."""
    return c.path([f(lg(p[0]), lg(p[1])), f(lg(q[0]), lg(q[1]))], color=color, width=width, dash=dash)


def crooked(c, p, q, color=KEY, width=0.9, steps=9, wobble=0.16, seed=0, arrow="->"):
    """A thin crooked arrow from p to q: the sign of diffusion, a random walk that drifts from p to q."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    length = float(np.hypot(*d)) or 1.0
    normal = np.array([-d[1], d[0]]) / length
    rng = np.random.default_rng(seed)
    t = np.linspace(0, 1, steps)
    off = rng.normal(0, 1, steps)
    off[0] = off[-1] = 0.0
    pts = p[None, :] + t[:, None] * d[None, :] + wobble * length * off[:, None] * normal[None, :]
    return c.path(pts, color=color, width=width, arrow=arrow)


def icon_flat(c, at, s):
    """A red cell seen from the side: a thin flat lens. The living distance across it is short."""
    x, y = at
    a = np.linspace(0, 2 * np.pi, 80)
    pts = np.stack([x + s * np.cos(a), y + 0.26 * s * np.sin(a)], axis=1)
    c.spline(pts, color="ink", width=0.9, closed=True, fill=tint("energy", 0.55))


def icon_long(c, at, s):
    """A nerve cell: a round body at the left and a long track with motors (a flow) to the right."""
    x, y = at
    c.circle((x - s, y), 0.3 * s, fill=tint("energy", 0.55), color="ink", width=0.9)
    c.path([(x - 0.7 * s, y), (x + s, y)], color="muted", width=0.8)
    for t in (-0.2, 0.3, 0.7):
        c.point((x + t * s, y), color="ink", r=1.2)
    flow(c, (x - 0.5 * s, y + 0.18 * s), (x + 0.9 * s, y + 0.18 * s), width=1.0)


def icon_stirred(c, at, s):
    """A tube with a stream that goes up one side and down the other: a flow that mixes the inside."""
    x, y = at
    c.rounded_rect(x - 0.5 * s, y - s, x + 0.5 * s, y + s, 0.25 * s, color="ink", width=0.9, fill=tint("water", 0.8))
    flow(c, (x - 0.25 * s, y - 0.7 * s), (x - 0.25 * s, y + 0.7 * s), width=1.0)
    flow(c, (x + 0.25 * s, y + 0.7 * s), (x + 0.25 * s, y - 0.7 * s), width=1.0)


def icon_folded(c, at, s):
    """A gut cell with a brush of thin fingers on top, which adds surface."""
    x, y = at
    c.polygon([(x - 0.7 * s, y - 0.7 * s), (x + 0.7 * s, y - 0.7 * s), (x + 0.7 * s, y + 0.2 * s),
               (x - 0.7 * s, y + 0.2 * s)], color="ink", width=0.9, fill=tint(MEMBRANE, 0.8))
    for i in range(9):
        fx = x - 0.6 * s + i * 0.15 * s
        c.path([(fx, y + 0.2 * s), (fx, y + 0.7 * s)], color=MEMBRANE, width=1.0)


def icon_empty(c, at, s):
    """A cell that is mostly a pale store, with a thin living layer round the edge."""
    x, y = at
    c.circle((x, y), s, fill=tint(LIVING, 0.7), color="ink", width=0.9)
    c.circle((x, y), 0.82 * s, fill=tint(STORE, 0.85), color=None)


ICONS = [("flat", icon_flat), ("long", icon_long), ("stirred", icon_stirred),
         ("folded", icon_folded), ("mostly empty", icon_empty)]


def flow(c, p, q, color=FLOW, width=1.4, bow=0.0, arrow="->"):
    """A long smooth arrow from p to q: the sign of a flow or a motor. `bow` bends it to one side."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    normal = np.array([-d[1], d[0]])
    mid = (p + q) / 2 + bow * normal
    return c.path([p, mid, q], color=color, width=width, smooth=True, arrow=arrow)
