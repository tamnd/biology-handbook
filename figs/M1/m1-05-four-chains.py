"""M1, Chapter 5, fig:m1-05-four-chains (section 4). Myoglobin beside one beta chain, and the four chains of haemoglobin (entries 1MBN and 2DN2)."""

import numpy as np

from _m1_05 import atoms, axis_of, chain, fit, frame, haem, inch, myo_turn, ribbon, rot, say, w
from bhb.figlib import figure

W, H = w(1), 2.95
S = 0.0345
ALPHA, BETA, MYO = "series1", "series2", "series3"


def beta_on_myoglobin():
    """The turn that lays the beta chain on myoglobin: first haem on haem, then each alpha carbon on its nearest one."""
    b, m = chain("2DN2", "B")["ca"], chain("1MBN")["ca"]
    p, q = atoms("2DN2", "HEM", "B")[1], atoms("1MBN", "HEM")[1]
    r, t = fit(p, q)
    for _ in range(30):
        d = np.linalg.norm((b @ r.T + t)[:, None] - m, axis=2)
        near = d.argmin(1)
        ok = d.min(1) < 4
        r, t = fit(b[ok], m[near[ok]])
    return r


@figure("m1-05-four-chains", size=(W, H), aspect="equal",
        alt="Panel a: two ribbon drawings side by side, whale myoglobin on the left and one beta chain of human haemoglobin on the right, turned the same way. Both "
            "have the same helices in the same places round a dark haem. Panel b: the haemoglobin molecule with four chains round a small central gap. Two alpha "
            "chains in one colour and two beta chains in another colour lie crosswise. Each chain holds a dark haem. The letters alpha and beta stand beside the chains.")
def chains(c):
    inch(c, W, H)
    y = 1.68
    turn = myo_turn()
    ribbon(c, [(chain("1MBN"), MYO, 0.42)], turn, (0.70, y), S, small=[haem("1MBN", half=0.42)], edge=0.3)
    ribbon(c, [(chain("2DN2", "B"), BETA, 0.42)], turn @ beta_on_myoglobin(), (2.14, y), S, small=[haem("2DN2", "B", half=0.42)], edge=0.3)
    say(c, 0.70, 0.62, "myoglobin")
    say(c, 2.14, 0.62, "one $\\beta$ chain")
    say(c, 1.42, 0.24, "(a) two chains, one fold")
    four = {k: chain("2DN2", k) for k in "ABCD"}
    r, _ = fit(np.vstack([four["A"]["ca"], four["B"]["ca"]]), np.vstack([four["C"]["ca"], four["D"]["ca"]]))
    axis, _ = axis_of(r)
    right = np.cross(axis, [1, 0, 0])
    base = rot(180) @ frame(right, np.cross(axis, right))
    mid = np.vstack([q["ca"] for q in four.values()]).mean(0)
    q = base @ (four["A"]["ca"].mean(0) - mid)
    turn = rot(az=135 - np.degrees(np.arctan2(q[1], q[0]))) @ base
    x = 4.06
    ribbon(c, [(four[k], ALPHA if k in "AC" else BETA, 0.42) for k in "ABCD"], turn, (x, y), S, small=[haem("2DN2", k, half=0.42) for k in "ABCD"], edge=0.3)
    for dx, dy, s in ((-0.86, 1.02, "\\alpha"), (0.92, 1.02, "\\beta"), (-0.98, -0.92, "\\beta"), (0.98, -0.86, "\\alpha")):
        c.label((x + dx, y + dy), s, pos="center")
    say(c, x, 0.24, "(b) haemoglobin")
