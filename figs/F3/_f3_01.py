"""Helpers of the figures of F3, Chapter 1, "Carbon"."""

import math

import numpy as np
from _f3_kit import Mol
from bhb.figlib import tint

COS30 = math.cos(math.pi / 6)
METHANE = [(0, 0, 0), (0.8165, 0.5774, 0), (-0.8165, 0.5774, 0), (0, -0.5774, 0.8165), (0, -0.5774, -0.8165)]


def zigzag(c, at, n, b=0.3, color="ink", width=1.2):
    """A chain of n carbon atoms from the point `at`, which lies in the middle of its height."""
    x, y = at
    c.polyline([(x + i * b * COS30, y + (b / 4 if i % 2 else -b / 4)) for i in range(n)], color=color, width=width)


def leaf(c, at, angle, size):
    """A leaf of mint with its middle rib."""
    a = math.radians(angle)
    u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    at = np.asarray(at, float)
    t = np.linspace(0, 1, 9)
    half = 0.26 * size * np.sin(np.pi * t**0.8)
    up = [at + s * size * u + h * v for s, h in zip(t, half, strict=True)]
    low = [at + s * size * u - h * v for s, h in zip(t, half, strict=True)][::-1]
    c.path(up + low, color="plastid", width=0.7, fill=tint("plastid", 0.6), closed=True)
    c.segment(at, at + 0.85 * size * u, color="plastid", width=0.6)


def seed(c, at, angle, size=0.3):
    """A curved seed of caraway with its ribs."""
    a = math.radians(angle)
    u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    at = np.asarray(at, float)
    t = np.linspace(-1, 1, 11)

    def edge(k):
        return [
            at + s * size / 2 * u + (0.034 * k * math.cos(s * math.pi / 2) ** 0.7 + 0.035 * (1 - s * s)) * v for s in t
        ]

    c.path(edge(1) + edge(-1)[::-1], color="ink", width=0.7, fill=tint("wall", 0.5), closed=True)
    for k in (-0.35, 0.35):
        c.curve(edge(k), color="ink", width=0.5)


def padlock(c, at):
    """A small closed lock."""
    x, y = at
    c.path(
        [(x - 0.045, y)]
        + [(x + 0.045 * math.cos(t), y + 0.05 + 0.045 * math.sin(t)) for t in np.linspace(math.pi, 0, 9)]
        + [(x + 0.045, y)],
        color="accent",
        width=1.2,
    )
    c.polygon(
        [(x - 0.07, y - 0.1), (x + 0.07, y - 0.1), (x + 0.07, y + 0.01), (x - 0.07, y + 0.01)],
        fill="accent",
        color="accent",
        width=0.6,
    )


def glucose_ring(c, at, b):
    """Glucose as a small skeletal drawing in the accent colour."""
    return Mol(
        c, at, "C1 0.866,-0.5; O5 C1 90; C5 O5 150; C4 C5 -150; C3 C4 -90; C2 C3 -30", "C2-C1", b=b, base="accent"
    )
