"""M1, Chapter 15, fig:m1-15-phosphorylase-tail. The two chains of glycogen phosphorylase from the coordinates: the b
form (1GPB, whose second chain the crystal gives by a half turn) and the a form (1GPA) with its tail and phosphate."""

import numpy as np
from _m1_15 import ENZ, PRO, A, by_number, facing, fit, load, outline, phosphate
from bhb.figlib import BACK, MARK, bio, figure, tint


@figure("m1-15-phosphorylase-tail", size=(5.29, 2.9), panels=2, share=True, ratios=(1, 1),
        alt="Two outlines of a pair of large chains at one scale, one chain plum and the other pale plum. In a, form b,"
            " no tail is drawn. In b, form a, a thick orange line lies on each chain near the middle, where the chains"
            " meet, with a disc marked P on it. A bar marks two nanometres.")
def draw(b_form, a_form):
    _, (one,) = load("1GPB")
    first = by_number(one)
    second = {n: np.array([p[1], p[0], 116.3 - p[2]]) for n, p in first.items()}
    atoms, chains = load("1GPA")
    a1, a2 = (by_number(ch) for ch in chains)
    # 1GPA is laid on 1GPB by the two chains together
    both = [(p[n], q[n]) for p, q in ((a1, first), (a2, second)) for n in p if n in q]
    r, t = fit([p for p, _ in both], [q for _, q in both])
    r2, t2 = fit([p[n] for p, q in ((a1, second), (a2, first)) for n in p if n in q],
                 [q[n] for p, q in ((a1, second), (a2, first)) for n in p if n in q])
    if np.linalg.norm(np.array(a1[400]) @ r2.T + t2 - second[400]) < np.linalg.norm(a1[400] @ r.T + t - first[400]):
        r, t = r2, t2
    whole = np.array([*first.values(), *second.values()])
    middle = whole.mean(axis=0)
    # the page: the half turn axis of the pair (x = y, z = 58.15) points at you, the chains lie side by side
    axis = np.array([1.0, 1.0, 0.0]) / np.sqrt(2)
    tails = [atoms[n, 14, "P"] @ r.T + t for n in "AB"]
    if (np.mean(tails, axis=0) - middle) @ axis < 0:
        axis = -axis
    apart = np.mean(list(first.values()), axis=0) - middle
    turn = facing(np.zeros(3), axis, np.cross(axis, apart))

    def page(p):
        return ((np.asarray(p) - middle) @ turn.T) * A

    for c, pair in ((b_form, (first, second)), (a_form, tuple({n: p @ r.T + t for n, p in q.items()} for q in (a1, a2)))):
        shown = [page([p for n, p in q.items() if n > 23 or c is b_form]) for q in pair]
        for q, k in zip(shown[::-1], (0.72, 0.4), strict=True):
            c.shapes([(g * A).tolist() for g in outline(q / A)], color=ENZ, width=0.9, fill=tint(ENZ, k), layer=BACK,
                     spline=True, closed=True)
        c.circle((0, -60 * A), 0.1 * A, color="white", width=0.1, layer=BACK)  # one field for both panels
        if c is a_form:
            for q, p in zip(pair, tails, strict=True):
                way = page([q[n] for n in range(10, 24) if n in q])[:, :2].tolist()
                c.spline(way, color="white", width=5.4, cap="round", layer=MARK)
                c.spline(way, color=PRO, width=3.4, cap="round", layer=MARK)
            for p in tails:
                phosphate(c, page(p)[:2], 4.2 * A)
    bio.scale_bar(b_form, (25 * A, -54 * A), 20 * A)
    b_form.caption = "form b, at rest"
    a_form.caption = "form a, with phosphate"
