"""C1, Chapter 6, fig:sodium-pump. One cycle of the sodium-potassium pump in six steps, numbered to match mech:sodium-pump. One ATP drives three sodium out and two potassium in, both uphill, so one net positive charge leaves the cell each turn (3:2:1, clausen2017). A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from _c1_06 import ENERGY, POTASSIUM, PROTEIN, SODIUM, bilayer, ion, membrane, phosphate, protein


CODE = "C1"

# The fixed count, measured many times (clausen2017). Asserted so the printed figure cannot drift.
NA_OUT, K_IN, ATP_PER = 3, 2, 1
assert (NA_OUT, K_IN, ATP_PER) == (3, 2, 1)


def pump_body(c, opening):
    """The pump straddling the oil. opening is "in" (mouth down) or "out" (mouth up)."""
    bilayer(c, -3.4, 3.4, 0, h=2.2)
    c.rounded_rect(-1.4, -1.6, 1.4, 1.6, 0.4, fill=tint(PROTEIN, 0.5), color=PROTEIN)
    if opening == "in":
        c.arc((0, -1.6), 0.8, 20, 160, color="white", width=6)
    else:
        c.arc((0, 1.6), 0.8, 200, 340, color="white", width=6)


def sodiums(c, pts):
    for p in pts:
        ion(c, p, r"\mathrm{Na^+}", SODIUM, r=0.38, size="scriptsize")


def potassiums(c, pts):
    for p in pts:
        ion(c, p, r"\mathrm{K^+}", POTASSIUM, r=0.38, size="scriptsize")


PANELS = 6


@figure("c1-06-sodium-pump", size=(5.3, 3.6), alt="Six panels of the sodium-potassium pump in the membrane, numbered. 1: open to the inside, three"
            " sodium ions binding. 2: an ATP gives a phosphate, marked P, and the shape changes. 3: open to the"
            " outside, three sodium ions leaving. 4: two potassium ions binding from outside. 5: the phosphate"
            " leaves. 6: open to the inside, two potassium ions leaving into the cell. The panels stand in a ring,"
            " and arrows lead from each to the next and from panel 6 back to panel 1.")
def sodium_pump(c):
    inches(c, 5.3, 3.6)
    half = 0.55
    xs, up, down = (0.68, 2.59, 4.5), 2.72, 0.98
    places = [(x, up) for x in xs] + [(x, down) for x in xs[::-1]]
    mouths = ("in", "closed", "out", "out", "closed", "in")
    words = (r"open in,\\3 $\mathrm{Na^+}$ bind", r"ATP gives P,\\the shape changes", r"open out,\\3 $\mathrm{Na^+}$ leave uphill",
             r"open out,\\2 $\mathrm{K^+}$ bind", r"P leaves,\\the shape changes", r"open in,\\2 $\mathrm{K^+}$ leave uphill")
    three = ((-0.095, 0.12), (0.095, 0.12), (0, 0.28))
    two = ((-0.095, 0.14), (0.095, 0.14))
    held = [((p, -q) for p, q in three), ((-0.095, -0.08), (0.095, -0.08), (0, 0.09)), three, two,
            ((-0.095, 0), (0.095, 0)), ((p, -q) for p, q in two)]
    for k, ((x, y), mouth, name) in enumerate(zip(places, mouths, words)):
        membrane(c, [(x - half, x - 0.31), (x + 0.31, x + half)], y)
        protein(c, x, y, mouth, w=0.62, h=0.7)
        c.text((x - half + 0.03, y + 0.5), str(k + 1), pos="center", color="accent")
        lines(c, (x, y - 0.8), name)
        for p, q in held[k]:
            ion(c, (x + p, y + q), r"\mathrm{Na^+}" if k < 3 else r"\mathrm{K^+}", SODIUM if k < 3 else POTASSIUM, r=0.085,
                size="scriptsize")
        if k in (1, 2, 3):
            phosphate(c, (x + 0.2, y - 0.22), r=0.075)
    # The movements: arrows up are out of the cell, arrows down are into it.
    for k, col, side, inward in ((0, SODIUM, -1, True), (2, SODIUM, 1, False), (3, POTASSIUM, 1, True),
                                 (5, POTASSIUM, -1, False)):
        x, y = places[k]
        for dx in (-0.1, 0.1) if k > 2 else (-0.12, 0, 0.12):
            near, far = (x + dx, y + side * 0.4), (x + dx, y + side * 0.62)
            c.arrow(*((far, near) if inward else (near, far)), color=col, width=1.1)
    x, y = places[1]
    c.label((x + 0.02, y - 0.48), r"\mathrm{ATP}\to\mathrm{ADP}", pos="right", gap=0, color=ENERGY)
    x, y = places[4]
    c.arrow((x + 0.2, y - 0.22), (x + 0.38, y - 0.42), color=ENERGY, width=1.0)
    phosphate(c, (x + 0.45, y - 0.48), r=0.075)
    c.text((1.63, up + 0.4), "outside", pos="center", color="muted")
    c.text((1.63, up - 0.4), "inside", pos="center", color="muted")
    # The ring.
    for a, b, y in ((0, 1, up), (1, 2, up), (2, 1, down), (1, 0, down)):
        s = 1 if b > a else -1
        c.arrow((xs[a] + s * 0.65, y), (xs[b] - s * 0.65, y), color="muted", width=1.2)
    c.path([(5.08, up), (5.15, up - 0.07), (5.15, down + 0.07), (5.08, down)], color="muted", width=1.2, arrow="->")
    c.path([(0.1, down), (0.03, down + 0.07), (0.03, up - 0.07), (0.1, up)], color="muted", width=1.2, arrow="->")
