"""M2, Chapter 11, fig:m2-11-four-steps. The four steps of beta oxidation, with carbon 3 to follow.

Each row shows carbons 1 to 3 of the chain with all their hydrogen and oxygen atoms; R is the rest of the chain. The
stereochemistry (trans double bond, L-3-hydroxy) is said in the text."""

from _m2_11 import bend, carbon, diamond, hexa, inch, lines, square
from bhb.figlib import figure

S, P = 0.42, 0.78  # step along the chain, distance between the rows


def bond(c, p, q, two=False, **kw):
    if not two:
        return c.segment(p, q, width=1.1, layer=2, **kw)
    (x0, y0), (x1, y1) = p, q
    dx, dy = (0.0, 0.03) if abs(x1 - x0) > abs(y1 - y0) else (0.03, 0.0)
    for s in (-1, 1):
        c.segment((x0 + s * dx, y0 + s * dy), (x1 + s * dx, y1 + s * dy), width=1.1, layer=2, **kw)


def group(c, p, up="", down=""):
    """What hangs on a carbon atom: "H", "OH" or "O" (double bond) above and below it."""
    x, y = p
    for s, w in ((1, up), (-1, down)):
        if w:
            q = (x, y + s * 0.2)
            bond(c, p, q, w == "O", color="ink")
            name = r"\mathrm{" + w + "}"
            c.label((x + (0.05 if w == "OH" else 0), y + s * 0.255), name, pos="center")


def chain(c, x, y, row, first=True, links=()):
    """row: (number, above, below) from the left to the right; carbon 3 is the one to follow. Ends with S-CoA."""
    if first:
        c.label((x - 0.36, y), r"\mathrm{R}", pos="center")
        bond(c, (x - 0.27, y), (x, y))
    for k, (n, up, down) in enumerate(row):
        p = (x + k * S, y)
        if k:
            bond(c, (p[0] - S, y), p, k in links)
        group(c, p, up, down)
        carbon(c, p, n, n == 3)
    x += len(row) * S
    bond(c, (x - S, y), (x - 0.02, y))
    hexa(c, (x + 0.02, y), r=0.11)
    return x


PANELS = 4  # four steps, one arrow for each


@figure(
    "m2-11-four-steps",
    size=(5.35, 3.6),
    alt=(
        "Five rows, one under the other, with four bent arrows between them. Each row shows three carbon atoms of a chain with a hexagon S,"
        " coenzyme A, at the right end; carbon 3 is full. Start: carbons 3 and 2 carry two hydrogen atoms each, carbon 1 a double-bonded"
        " oxygen. 1: FAD becomes FADH2, and carbons 3 and 2 have a double bond and one hydrogen each. 2: water comes in, and carbon 3 has"
        " an OH and a hydrogen. 3: NAD becomes NADH, and carbon 3 has a double-bonded oxygen. 4: coenzyme A comes in, and the chain is cut"
        " between carbons 3 and 2: carbon 3 is now the end of a shorter chain on coenzyme A, and carbons 2 and 1 are acetyl-CoA."
    ))
def steps(c):
    inch(c)
    x = 0.0
    rows = [
        ([(3, "H", "H"), (2, "H", "H"), (1, "O", "")], ()),
        ([(3, "H", ""), (2, "", "H"), (1, "O", "")], (1,)),
        ([(3, "OH", "H"), (2, "H", "H"), (1, "O", "")], ()),
        ([(3, "O", ""), (2, "H", "H"), (1, "O", "")], ()),
    ]
    for k, (row, links) in enumerate(rows):
        chain(c, x, -k * P, row, links=links)
    y = -4 * P
    chain(c, x, y, [(3, "O", "")])
    c.text((1.0, y), "+")
    q = (1.62, y)
    for s in (0.2, -0.2):
        c.segment(q, (q[0], y + s), width=1.1, layer=2)
        c.label((q[0], y + s * 1.28), r"\mathrm{H}", pos="center")
    c.label((q[0] - 0.27, y), r"\mathrm{H}", pos="center")
    c.segment((q[0] - 0.2, y), q, width=1.1, layer=2)
    chain(c, q[0], y, [(2, "", ""), (1, "O", "")], first=False)
    lines(c, (0.32, y - 0.28), "two carbons shorter")
    words = [("1", "a dehydrogenase takes|two hydrogen atoms"), ("2", "a hydratase|adds water"),
             ("3", "a dehydrogenase takes|two hydrogen atoms"), ("4", "a thiolase cuts|with coenzyme A")]
    for k, (n, say) in enumerate(words):
        a, b = (2.02, -k * P - 0.06), (2.02, -(k + 1) * P + 0.06)
        m = -(k + 0.5) * P
        if k == 3:
            a, b = (1.75, -k * P - 0.1), (1.75, -(k + 1) * P + 0.42)
            c.path([a, b], width=1.4, arrow="->")
        else:
            bend(c, a, b, up=0.12, width=1.4)
        c.text((2.34, m), r"\textbf{" + n + "}")
        lines(c, (3.12, m), say)
        z = 4.12
        if k == 0:
            diamond(c, (z, m + 0.17), full=False)
            diamond(c, (z, m - 0.17), full=True)
        elif k == 2:
            square(c, (z, m + 0.17), full=False)
            square(c, (z, m - 0.17), full=True, name="NADH + H^{+}")
        elif k == 1:
            c.label((z + 0.1, m), r"\mathrm{H_2O}", pos="right")
        else:
            hexa(c, (z, m), word="right", name="CoA")
        if k in (0, 2):
            bend(c, (z - 0.12, m + 0.17), (z - 0.12, m - 0.17), up=-0.07, width=0.9)
        else:
            c.arrow((z + (0.08 if k == 1 else -0.14), m), (z - 0.32, m), width=0.9)
