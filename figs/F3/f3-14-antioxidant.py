"""F3, Chapter 14, fig:f3-14-antioxidant. Vitamin E in a membrane stops the chain, and vitamin C restores it."""

import numpy as np
from _f3_14 import ring_places
from _f3_kit import CODE, Mol, f, inch, lines, push  # noqa: F401
from bhb.figlib import BACK, figure, tint


@figure("f3-14-antioxidant",
    size=(5.29, 3.5),
    alt="A side view of the upper half of a membrane, with fatty acid tails drawn as zigzag lines going down"
    " from a row of head groups next to the water. Among the tails stands vitamin E, drawn as two joined"
    " rings with an O H at the head near the water and a long tail reaching down among the fats. On the"
    " left a fatty acid carries a peroxyl radical, O O with a dot; an arrow marked 1 runs from the O H to"
    " it, and note 1 reads vitamin E gives a hydrogen to the peroxyl radical, the chain stops. Further"
    " right stands the same molecule without that hydrogen, marked 2 and labelled its radical, with a dot"
    " on its oxygen; note 2 reads its own radical is settled and will not carry the chain. In the water"
    " above it stands vitamin C, and an arrow marked 3 brings an H down to the radical; note 3 reads"
    " vitamin C restores vitamin E.")
def antioxidant(c):
    inch(c)
    top = 0.62
    c.path(
        [(0, top + 0.12), (3.5, top + 0.12), (3.5, 1.65), (0, 1.65)],
        color=None,
        fill=tint("water", 0.85),
        closed=True,
        layer=BACK,
    )
    c.text((0.08, 1.5), "water", pos="right", gap=0, color="water")

    def tail(x, y0, y1, n=9, **kw):
        ys = np.linspace(y0, y1, n)
        c.polyline(
            [(x + (0.045 if k % 2 else -0.045), y) for k, y in enumerate(ys)], **{"color": "muted", "width": 1.0, **kw}
        )

    for x in (0.12, 0.42, 2.2, 2.46, 3.4):
        c.circle((x, top), 0.1, fill=tint("membrane", 0.6), color="membrane", width=0.9)
        tail(x, top - 0.12, -1.15, 12)
    c.circle((0.72, top), 0.1, fill=tint("membrane", 0.6), color="membrane", width=0.9)
    tail(0.72, top - 0.12, -1.15, 12)
    v = np.array([0.765, 0.19])
    p = Mol(c, v, "C1 0,0; O1:O C1 20; O2:O O1 -20", b=0.25, width=1.2, hi="O1 O2 O1-O2 C1-O1")
    c.point(p["O2"] + (0.1, 0.02), color="accent", r=1.5)

    def vitamin(x, y, done):
        b = 0.2
        spec = ring_places(("C6", "C5", "C10", "C9", "C8", "C7"))
        spec += f"; O6:{'O' if done else 'OH'} C6 90; O1:O C9 -90; C2 O1 -30; C3 C2 30; C4 C3 90"
        m = Mol(
            c,
            (x, y),
            spec,
            "C6=C5 C5-C10 C10=C9 C9-C8 C8=C7 C7-C6 C4-C10",
            b=b,
            width=1.2,
            hi="O6" if done else "O6 C6-O6",
        )
        ys = np.linspace(m["C2"][1], -1.25, 8)
        c.polyline(
            [(m["C2"][0] + (0.0 if k == 0 else 0.05 if k % 2 else -0.05), yy) for k, yy in enumerate(ys)], width=1.2
        )
        return m

    a = vitamin(1.72, 0.3, False)
    z = vitamin(2.9, 0.3, True)
    c.point(z["O6"] + (0.0, 0.11), color="accent", r=1.5)
    push(c, a["O6"] + (-0.09, 0.03), p["O2"] + (0.12, 0.1), bend=-0.08)
    c.text((2.9, 1.45), "vitamin C", pos="center", color="dna")
    c.arrow((2.9, 1.33), (2.9, 0.93), color="dna", width=1.3)
    c.label((2.99, 1.13), r"\mathrm{H}", pos="right", gap=0, color="dna")

    def number(p, k, col="accent"):
        c.circle(p, 0.095, fill="white", color=col, width=1.0)
        c.text(p, str(k), pos="center", color=col)

    number((1.42, 0.93), 1)
    number((3.2, 0.92), 2)
    number((2.67, 1.13), 3, "dna")
    c.text((1.72, -1.42), "vitamin E", pos="center")
    c.text((2.9, -1.42), "its radical", pos="center")
    c.text((0.42, -1.42), "a fat", pos="center", color="muted")
    for y, k, words, col in (
        (1.25, 1, "vitamin E gives a|hydrogen to the|peroxyl radical:|the chain stops", "accent"),
        (0.25, 2, "its own radical is|settled and will not|carry the chain", "accent"),
        (-0.6, 3, "vitamin C|restores vitamin E", "dna"),
    ):
        number((3.72, y), k, col)
        lines(c, (3.88, y), words, pos="right", align="left", gap=0)
