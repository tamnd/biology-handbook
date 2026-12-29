"""F6, Chapter 9, fig:f6-09-scales (08-read-quality-across-scales.md). The score that five copyists would get if we asked for the
chance of a wrong letter in one round of copying. HIV 3.4e-5 (Mansky 1995), phage lambda 1 in 300 genomes (Drake 1998), one
human generation 1.20e-8 (Kong 2012), E. coli 1.99e-10 (Lee 2012)."""

import math

import numpy as np

from _f6_09 import CASE, lead, machine, phage, put, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.00
Y = 0.98


def score(p):
    return -10 * math.log10(p)


def at(q):
    return 0.30 + (q - 20) * 0.0582


def person(c, x, y, tall):
    q = put(x, y, tall)
    body = [(-0.13, 0.80), (0.13, 0.80), (0.20, 0.44), (0.145, 0.43), (0.10, 0.64), (0.10, 0.0), (0.02, 0.0), (0.0, 0.40), (-0.02, 0.0), (-0.10, 0.0), (-0.10, 0.64), (-0.145, 0.43), (-0.20, 0.44)]
    c.polygon(q(body), fill=CASE, color="ink", width=0.9)
    c.circle((x, y + 0.91 * tall), 0.085 * tall, fill=CASE, color="ink", width=0.9)


def virus(c, x, y, r):
    """A round virus with knobs and a cone inside."""
    for k in range(14):
        a = 2 * math.pi * k / 14
        c.segment((x + r * math.cos(a), y + r * math.sin(a)), (x + 1.22 * r * math.cos(a), y + 1.22 * r * math.sin(a)), color="ink", width=0.9)
        c.circle((x + 1.25 * r * math.cos(a), y + 1.25 * r * math.sin(a)), 0.07 * r, n=12, fill="ink", color=None)
    c.circle((x, y), r, n=60, fill=tint("membrane", 0.70), color="ink", width=1.0)
    c.polygon(put(x, y, r)([(-0.42, 0.48), (0.42, 0.48), (0.14, -0.62), (-0.14, -0.62)]), fill=tint("dna", 0.70), color="ink", width=0.8)


def coli(c, x, y, long):
    q = put(x, y, long, 28)
    for k, dy in enumerate((0.10, 0.0, -0.10)):
        t = np.linspace(0, 1, 40)
        c.path(q(np.stack([-0.46 - 0.55 * t, dy + 0.05 * np.sin(4 * np.pi * t + k)], axis=1)), color="ink", width=0.6)
    c.polygon(q(sh.capsule(1.0, 0.40)), fill=tint("wall", 0.55), color="ink", width=1.0)
    c.polygon(q(sh.blob(0.30, 0.09, 0.12, sh.rng("nucleoid", 2), n=50)), fill=tint("dna", 0.55), color="dna", width=0.5)


@figure("f6-09-scales", size=(W, H), aspect="equal",
        alt="A ruler of Phred scores from 20 to 100. Under it the chance of a wrong letter, from 1 in 100 to 1 in 10 billion. Five things stand on it from left to right: a machine that reads DNA at 30, the round virus HIV at 45, phage lambda "
            "at 72, a human figure at 79 and the bacterium E. coli at 97.")
def scales(c):
    c.view(0, W, 0, H)
    c.arrow((at(20) - 0.12, Y), (W - 0.04, Y), width=0.9)
    for q in range(20, 101, 10):
        c.segment((at(q), Y - 0.045), (at(q), Y + 0.045), color="ink", width=0.8)
        say(c, at(q), Y - 0.17, str(q))
    for q, words in ((20, "$10^{-2}$"), (40, "$10^{-4}$"), (60, "$10^{-6}$"), (80, "$10^{-8}$"), (100, "$10^{-10}$")):
        say(c, at(q) - (0.06 if q == 100 else 0), 0.52, words, color="accent")
    say(c, W / 2, 0.20, "chance of a wrong letter, below its score", color="accent")
    spots = [("m", 30), ("h", score(3.4e-5)), ("l", score(1 / (300 * 48502))), ("p", score(1.20e-8)), ("e", score(1.99e-10))]
    assert [round(q) for _, q in spots] == [30, 45, 72, 79, 97]
    xs = {k: at(q) for k, q in spots}
    machine(c, xs["m"] - 0.42, 1.62, 0.84, 0.62)
    say(c, xs["m"], 2.46, "the machine")
    lead(c, (xs["m"], 1.60), (xs["m"], Y + 0.05))
    virus(c, xs["h"] + 0.10, 1.90, 0.25)
    say(c, xs["h"] + 0.10, 2.46, "HIV")
    lead(c, (xs["h"] + 0.10, 1.56), (xs["h"], Y + 0.05))
    phage(c, xs["l"] - 0.24, 2.02, 0.54)
    say(c, xs["l"] - 0.34, 2.46, "phage lambda")
    lead(c, (xs["l"] - 0.24, 1.36), (xs["l"], Y + 0.05))
    person(c, xs["p"] + 0.10, 1.26, 1.16)
    say(c, xs["p"] + 0.10, 2.70, "a human")
    lead(c, (xs["p"] + 0.10, 1.24), (xs["p"], Y + 0.05))
    coli(c, xs["e"] - 0.02, 1.90, 0.58)
    say(c, xs["e"] - 0.08, 2.46, r"\textit{E. coli}")
    lead(c, (xs["e"], 1.60), (xs["e"], Y + 0.05))
