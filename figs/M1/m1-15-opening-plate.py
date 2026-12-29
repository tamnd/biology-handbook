"""M1, Chapter 15, fig:m1-15-opening-plate. Pepsinogen (3PSG) and pepsin (4PEP) of the pig as ribbons at one scale and
from the same side. The 44 amino acids that are cut off are a tube, drawn in front of the body."""

import numpy as np
from _m1_15 import PRO, A, by_number, facing, fit, load
from bhb.figlib import BACK, LABEL, MARK, bio, figure, mol


@figure("m1-15-opening-plate", size=(5.29, 2.75), panels=2, share=True, ratios=(1, 1),
        alt="Two proteins drawn as ribbons at one scale and from the same side. Left, pepsinogen: a plum body with"
            " two halves, and a thick orange strand that comes down from the top and runs through the cleft"
            " between the halves. Right, pepsin: the same plum body with an open cleft and no orange strand. Two small dots in"
            " each cleft mark the two aspartates. A bar marks two nanometres.")
def draw(one, two):
    atoms, chains = load("3PSG")
    chain = {ch["name"]: ch for ch in chains}
    pro, first = chain["P"], chain["A"]
    atoms2, (second,) = load("4PEP")
    a, b = by_number(first), by_number(second)
    kinds = dict(zip(second["numbers"], second["kind"], strict=True))
    first["kind"] = "".join(kinds.get(n, k) if n > 12 else k
                            for n, k in zip(first["numbers"], first["kind"], strict=True))
    both = [n for n in a if n in b and n > 12]
    r, t = fit([b[n] for n in both], [a[n] for n in both])
    mid = np.array(first["ca"]).mean(axis=0)
    bottom = (atoms["A", 32, "CG"] + atoms["A", 215, "CG"]) / 2
    halves = [np.mean([p for n, p in a.items() if lo <= n <= hi], axis=0) for lo, hi in ((15, 170), (185, 320))]
    cleft = np.mean([p for n, p in by_number(pro).items() if 34 <= n <= 40], axis=0)
    side = halves[1] - halves[0]
    front = cleft - bottom
    turn = facing(np.zeros(3), front, np.cross(front, side))

    def put(p):
        return (turn @ (np.asarray(p) - mid))[:2] * A

    for c, ch, move in ((one, first, lambda p: np.asarray(p)), (two, second, lambda p: np.asarray(p) @ r.T + t)):
        ca = (move(ch["ca"]) - mid) @ turn.T
        co = np.asarray(ch["co"]) if ch is first else np.asarray(ch["co"]) @ r.T
        mol.ribbon(c, {"title": ch["name"], "source": "", "small": [], "chains": [
            {"name": "A", "first": ch["first"], "kind": ch["kind"], "ca": ca.tolist(), "co": (co @ turn.T).tolist()}]})
        for n in (32, 215):
            p = put(move((atoms if ch is first else atoms2)["A", n, "CG"]))
            c.circle(p, 1.5 * A, color="white", width=0.4, fill="white", layer=LABEL)
            c.circle(p, 1.05 * A, color="ink", width=0.4, fill="ink", layer=LABEL)
        for p in ((-31 * A, -26 * A), (31 * A, 30 * A)):  # both panels show the same field, so the bodies line up
            c.circle(p, 0.1 * A, color="white", width=0.1, layer=BACK)
    way = np.array([put(p) for p in pro["ca"]])
    for _ in range(2):  # the turns of the short helices are smoothed: the tube shows the way of the chain
        way[1:-1] = (way[:-2] + 2 * way[1:-1] + way[2:]) / 4
    one.spline(way.tolist(), color="white", width=6.6, cap="round", layer=MARK)
    one.spline(way.tolist(), color=PRO, width=4.4, cap="round", layer=MARK)
    bio.scale_bar(two, (13 * A, -27 * A), 20 * A)
    one.caption = "pepsinogen"
    two.caption = "pepsin"
