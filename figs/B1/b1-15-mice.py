"""B1, Chapter 15, fig:b1-15-mice (section 1). Two tests with streptococci from the table of Chain and co-workers, The Lancet, 24 August 1940."""

from _b1_15 import say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 2.95
# Days, mice alive. Test 1: 50 treated for 12 hours and 25 controls. Test 2: 25 treated for 45 hours and 25 controls.
TESTS = [
    ((50, [(0, 50), (2, 49), (3, 42), (5, 34), (6, 30), (7, 28), (9, 26), (10, 25)]), (25, [(0, 25), (0.5, 15), (1, 9), (2, 8), (3, 6), (5, 5), (7, 4), (10, 4)])),
    ((25, [(0, 25), (0.25, 24), (10, 24)]), (25, [(0, 25), (0.25, 24), (0.5, 3), (0.667, 0), (10, 0)])),
]


@figure("b1-15-mice", size=(W, H), panels=2, cols=2, aspect="equal",
        alt="Two graphs side by side. Each shows how many mice of every hundred are alive, against days from 0 to 10. Panel a, treatment for 12 hours: the line with penicillin "
            "stays near 98 until day 2 and then falls to 50 on day 10. The line without penicillin falls to 36 after one day and to 16 at the end. Panel b, treatment for "
            "about two days: the line with penicillin stays at 96 to the end. The line without penicillin falls to 0 within the first day.")
def mice(a, b):
    for c, (treated, control), at, cap in ((a, TESTS[0], ((3.7, 88), (4.2, 32)), "treated for 12 hours"), (b, TESTS[1], ((2.6, 83), (2.6, 12)), "treated for 45 hours")):
        c.view(0, 2.55, 0, 2.55)
        f = ph.Frame(c, (0, 10), (0, 100), box=(0.42, 0.50, 2.40, 2.20))
        f.axes(x="", y="", xticks=range(0, 11, 2), yticks=range(0, 101, 25), over=0.08)
        say(c, 2.46, 0.13, "days", pos="left")
        say(c, 0.02, 2.42, "alive of 100", pos="right")
        for (n, rows), hollow in ((treated, False), (control, True)):
            pts = [f(d, 100 * k / n) for d, k in rows]
            c.path(pts, color="ink", width=1.4, dash="dashed" if hollow else "solid")
            for p in pts:
                c.circle(p, 0.032, fill="white" if hollow else "ink", color="ink", width=1.0)
        say(c, *f(*at[0]), "penicillin", pos="right")
        say(c, *f(*at[1]), "no penicillin", pos="right")
        c.caption = cap
