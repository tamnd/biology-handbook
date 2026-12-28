"""Helpers shared by the figures of F2, Chapter 13, "Equilibrium". All drawings are in inches."""

import math

import numpy as np

from bhb.figlib import tint

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)

A, B = tint("water", 0.35), tint("energy", 0.4)
SKIN, BLOOD, WALL, CELL = "#e9c9ae", "#f2d0cb", "#a8574a", "#cf6a5e"
OVAL = [(math.cos(math.tau * i / 24), math.sin(math.tau * i / 24)) for i in range(24)]


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


def flask(c, x, y, r, full=0.1, fill=tint("water", 0.6), color="ink", width=1.1):
    """A flask with a round body of radius r with its middle at (x, y), and with a liquid up to the height full * r
    over the middle."""
    a = math.degrees(math.asin(full))
    c.polygon([(x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t)))
               for t in np.linspace(180 - a, 360 + a, 50)], fill=fill, color=None)
    half, top = 0.32 * r, y + 1.9 * r
    open_ = math.degrees(math.acos(0.32))
    body = [(x + r * math.cos(math.radians(t)), y + r * math.sin(math.radians(t)))
            for t in np.linspace(180 - open_, 360 + open_, 70)]
    c.path([(x - half - 0.08 * r, top), (x - half, top - 0.08 * r)] + body +
           [(x + half, top - 0.08 * r), (x + half + 0.08 * r, top)], color=color, width=width)


def balance(c, x, y, half, dip, hang=0.4, foot=0.85, plate=0.3, color="ink"):
    """A balance with its pivot at (x, y) and a beam of the half length `half`. The left pan sinks by `dip` and the
    right one rises by it. Returns the middles of the two pans."""
    c.polygon([(x - 0.045, y - foot), (x - 0.02, y), (x + 0.02, y), (x + 0.045, y - foot)], fill=tint("ink", 0.7),
              color=color, width=0.7)
    c.segment((x - 0.24, y - foot), (x + 0.24, y - foot), color=color, width=1.4)
    run = math.sqrt(half * half - dip * dip)
    pans = []
    c.segment((x - run, y - dip), (x + run, y + dip), color=color, width=1.4)
    for k in (-1, 1):
        px, py = x + k * run, y + k * dip
        c.path([(px - plate, py - hang), (px, py), (px + plate, py - hang)], color="muted", width=0.7)
        c.segment((px - plate - 0.03, py - hang), (px + plate + 0.03, py - hang), color=color, width=1.6)
        pans.append((px, py - hang))
    c.point((x, y), color=color, r=2.0)
    return pans


def hand(c, x, y, s=1.0):
    """A hand that comes from the left; its fingers point down and end at (x, y)."""
    pts = [(-0.4, 0.36), (-0.16, 0.38), (0.02, 0.3), (0.09, 0.14), (0.07, 0.0), (0.01, 0.0), (0.0, 0.12),
           (-0.05, 0.17), (-0.07, 0.03), (-0.13, 0.03), (-0.14, 0.18), (-0.22, 0.22), (-0.4, 0.2)]
    c.spline([(x + s * a, y + s * b) for a, b in pts], closed=True, fill=SKIN, width=0.9)
    c.polygon([(x + s * a, y + s * b) for a, b in ((-0.62, 0.42), (-0.36, 0.4), (-0.36, 0.16), (-0.62, 0.16))],
              fill=tint("ink", 0.55), width=0.9)


def one(c, p, kind, r=0.1, letter=False):
    """A molecule: A, B, or C, which is one A joined to one B."""
    x, y = p
    if kind == "C":
        one(c, (x - 0.85 * r, y), "A", r)
        one(c, (x + 0.85 * r, y), "B", r)
        return
    c.circle(p, r, fill=A if kind == "A" else B, width=0.8)
    if letter:
        c.text(p, kind)


def muscle(c, x, y, s=1.0):
    """A muscle with its middle at (x, y)."""
    top = [(-0.85, 0.0), (-0.6, 0.05), (-0.3, 0.2), (0.0, 0.25), (0.3, 0.2), (0.6, 0.05), (0.85, 0.0)]
    pts = top + [(a, -b - 0.01) for a, b in top[::-1]]
    c.spline([(x + s * a, y + s * b) for a, b in pts], closed=True, fill="#dd9a8c", width=1.0)
    for k in (-0.1, 0.0, 0.1):
        c.spline([(x - 0.5 * s, y + 0.45 * k * s), (x, y + 1.15 * k * s), (x + 0.5 * s, y + 0.45 * k * s)], color=WALL,
                 width=0.6)


def lungs(c, x, y, s=1.0):
    """The two lungs with the windpipe, with their middle at (x, y)."""
    for k in (-1, 1):
        pts = [(0.07, 0.12), (0.16, 0.27), (0.3, 0.2), (0.41, -0.05), (0.43, -0.27), (0.25, -0.24), (0.08, -0.16)]
        c.spline([(x + k * s * a, y + s * b) for a, b in pts], closed=True, fill="#eab9b0", width=1.0)
        c.path([(x, y + 0.14 * s), (x + k * 0.18 * s, y + 0.02 * s), (x + k * 0.28 * s, y - 0.12 * s)], color="muted",
               width=1.0)
    c.segment((x, y + 0.42 * s), (x, y + 0.14 * s), color="muted", width=2.4)


def blood_icon(c, color):
    """A red blood cell between a lung and a muscle, for a stop of a chapter map."""
    for k in (-1, 1):
        pts = [(0.03, 0.12), (0.08, 0.3), (0.2, 0.26), (0.3, 0.02), (0.31, -0.24), (0.18, -0.24), (0.04, -0.14)]
        c.spline([(-0.6 + k * a, 0.05 + b) for a, b in pts], closed=True, fill="#eab9b0", width=0.8)
    c.circle((0, 0), 0.24, fill="#cf6a5e", width=0.8)
    c.circle((0, 0), 0.1, fill="#e09a90", color=None)
    top = [(0.3, 0.0), (0.42, 0.03), (0.6, 0.18), (0.78, 0.03), (0.92, 0.0)]
    c.spline([(a, b) for a, b in top] + [(a, -b - 0.01) for a, b in top[::-1]], closed=True, fill="#dd9a8c", width=0.8)
