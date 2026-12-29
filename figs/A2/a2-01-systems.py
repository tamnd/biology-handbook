"""A2, Chapter 1, fig:a2-01-systems (Section 5). Eleven systems as eleven small bodies."""

import numpy as np

from _a2_01 import BONES, closed, oval, placed, say, w
from _a2_body import TONE, Body
from bhb.figlib import figure, tint

W, H = w(1), 3.6
S = 1.42 / 1719
NAMES = ("skin", "skeleton", "muscles", "nerves", "hormones", "blood vessels", "lymph", "breathing", "digestion", "urine", "reproduction")


def spots(c, b, r, *pts, fill=TONE["gland"]):
    for p in pts:
        c.circle(b.p(*p), r, fill=fill, color="ink", width=0.6)


def nerves(c, b):
    for m in (-1, 1):
        for path in ([(8 * m, 1470), (90 * m, 1400), (175 * m, 1330), (225 * m, 1120), (270 * m, 900), (285 * m, 800)], [(5 * m, 1110), (60 * m, 940), (85 * m, 700), (75 * m, 430), (90 * m, 80)]):
            c.spline([b.p(*p) for p in path], color=tint("wall", 0.2), width=1.1)
    b.draw("nerves/spinal-cord", "nerves/brain", "nerves/cerebellum", fill=TONE["nerve"], width=0.5)


def lymph(c, b):
    green = tint("protein", 0.2)
    for m in (-1, 1):
        c.spline([b.p(*p) for p in [(265 * m, 830), (215 * m, 1120), (165 * m, 1340), (60 * m, 1410), (12 * m, 1395)]], color=green, width=0.9)
        c.spline([b.p(*p) for p in [(95 * m, 90), (80 * m, 480), (75 * m, 880), (15 * m, 1060)]], color=green, width=0.9)
        spots(c, b, 0.022, (150 * m, 1350), (165 * m, 1310), (70 * m, 890), (85 * m, 850), (45 * m, 1480), (50 * m, 1440), (78 * m, 460), fill=TONE["filter"])
    c.spline([b.p(*p) for p in [(0, 1060), (8, 1200), (4, 1330), (14, 1400)]], color=green, width=0.9)
    b.draw("chest/thymus", "belly/spleen", fill=TONE["filter"], width=0.6)


def reproduction(c, x, y):
    """Two cut diagrams in the manner of a school book, without a body."""
    v = y + 1.02
    for m in (-1, 1):
        c.spline(placed([(0.10 * m, 0.17), (0.22 * m, 0.22), (0.31 * m, 0.14), (0.30 * m, 0.04)], x, v), color="ink", width=1.6)
        c.polygon(oval(x + 0.25 * m, v - 0.02, 0.075, 0.05), fill=TONE["gland"], color="ink", width=0.8)
    c.polygon(placed(closed([(-0.12, 0.20), (0, 0.22), (0.12, 0.20), (0.13, 0.08), (0.06, -0.10), (0.05, -0.24), (-0.05, -0.24), (-0.06, -0.10), (-0.13, 0.08)]), x, v), fill=TONE["meat"], color="ink", width=0.9)
    c.polygon(placed(closed([(-0.05, 0.12), (0, 0.13), (0.05, 0.12), (0.012, -0.02), (0, -0.16), (-0.012, -0.02)]), x, v), fill="white", color="ink", width=0.5)
    v = y + 0.36
    for m in (-1, 1):
        c.spline(placed([(0.20 * m, -0.12), (0.26 * m, 0.10), (0.15 * m, 0.30), (0.03 * m, 0.17)], x, v), color="ink", width=1.2)
        c.polygon(oval(x + 0.15 * m, v - 0.14, 0.075, 0.115), fill=TONE["gland"], color="ink", width=0.8)
    c.polygon(oval(x, v + 0.13, 0.09, 0.07), fill=TONE["meat"], color="ink", width=0.8)


@figure("a2-01-systems", size=(W, H), aspect="equal", alt="Eleven small drawings with names: skin, skeleton, muscles, nerves, hormones, blood vessels, lymph, breathing, digestion, urine and reproduction. The last one shows simple cut diagrams of the organs of a woman and of a man without a body.")
def systems(c):
    c.view(0, W, 0, H)
    for k, name in enumerate(NAMES):
        row, col, n = (0, k, 6) if k < 6 else (1, k - 6, 5)
        x, y = W * (col + 0.5) / n, (2.08, 0.26)[row]
        say(c, x, y - 0.13, name)
        if name == "reproduction":
            reproduction(c, x, y)
            continue
        b = Body(c, at=(x, y), s=S)
        b.draw("surface/skin", fill=TONE["meat"] if name == "skin" else "white", color="ink" if name == "skin" else "muted", width=1.0 if name == "skin" else 0.6)
        if name == "skeleton":
            b.draw(*BONES, fill=TONE["bone"], width=0.35)
        if name == "muscles":
            b.draw("muscles/trapezius", "muscles/external-oblique", "muscles/pectoralis-major", "muscles/deltoid", "muscles/biceps", "muscles/brachialis", "muscles/forearm-flexors", "muscles/adductors", "muscles/quadriceps", "muscles/sartorius", "muscles/gastrocnemius", "muscles/tibialis-anterior", "muscles/sternocleidomastoid", fill=TONE["meat"], width=0.35)
        if name == "nerves":
            nerves(c, b)
        if name == "hormones":
            b.draw("belly/pancreas", "throat/thyroid-gland", "urinary/adrenal-gland", fill=TONE["gland"], width=0.6)
            spots(c, b, 0.024, (0, 1608))
        if name == "blood vessels":
            b.draw("veins/inferior-vena-cava", "veins/arm-veins", "veins/leg-veins", "veins/head-veins", fill=TONE["return"], color=tint("dna", 0.2), width=0.4)
            b.draw("arteries/aorta", "arteries/arm-arteries", "arteries/leg-arteries", "arteries/head-arteries", fill=TONE["blood"], color=tint("energy", 0.1), width=0.4)
            b.draw("chest/heart", fill=TONE["blood"], width=0.7)
        if name == "lymph":
            lymph(c, b)
        if name == "breathing":
            b.draw("chest/lung", "chest/trachea", "throat/larynx", fill=TONE["air"], width=0.6)
        if name == "digestion":
            b.draw("chest/oesophagus", "belly/small-intestine", "belly/large-intestine", "belly/stomach", fill=TONE["gut"], width=0.5)
            b.draw("belly/liver", fill=TONE["liver"], width=0.5)
        if name == "urine":
            b.draw("urinary/ureter", "urinary/kidney", "urinary/bladder", fill=TONE["filter"], width=0.6)
