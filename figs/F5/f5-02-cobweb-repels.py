"""F5, Chapter 2, fig:f5-02-cobweb-repels (04-walking-on-a-cobweb.md). The cobweb of the same meadow for a factor of
3.3: the walk from 950 plants opens and ends on a closed box between 688 and 1,182 plants."""

from _f5_02 import CODE, K, axes, crowded, run, w, web  # noqa: F401
from bhb.figlib import figure

PANELS = 4
START, LAM, LOW, HIGH = 950, 3.3, 600, 1300


def rule(n):
    return crowded(n, LAM)


@figure("f5-02-cobweb-repels", size=(w(1), 3.55), panels=PANELS, cols=2,
        alt="Four copies of a graph with a dashed diagonal and a falling curve that crosses it at 1,000 plants. A walk"
            " from 950 opens round the crossing, an open circle, and ends on a box from 688 to 1,182.")
def repels(cs):
    end = run(rule, START, 400)[-1]
    box = min(end, rule(end))
    names = ["a start near the fixed point", "the web opens", "wider still", "a closed box"]
    for k, (c, name) in enumerate(zip(cs, names)):
        c.view(0, 2.55, 0, 1.6)
        xt = [(950, "950")] if k == 0 else [(K, "1,000")]
        yt = [(K, "1,000")]
        if k == 3:
            xt = [(688, "688"), (1182, "1,182")]
            yt = [(688, "688"), (1182, "1,182")]
        f = axes(c, (LOW, HIGH), (LOW, HIGH), (0.5, 0.4, 2.35, 1.32), xt, yt, "plants this year", "plants next year")
        c.segment(f(LOW, LOW), f(HIGH, HIGH), color="muted", width=0.6, dash="dashed")
        xs = [LOW + (HIGH - LOW) * i / 100 for i in range(101)]
        c.path([f(x, rule(x)) for x in xs if LOW <= rule(x) <= HIGH], color="accent", width=1.2)
        if k < 3:
            pts = web(rule, START, (1, 4, 10)[k], floor=LOW, half=k == 0)
            c.path([f(*p) for p in pts], color="ink", width=1.0, arrow="->")
        else:
            c.path([f(*p) for p in web(rule, START, 10, floor=LOW)], color="muted", width=0.5)
            hi = rule(box)
            c.path([f(box, box), f(box, hi), f(hi, hi), f(hi, box)], closed=True, color="ink", width=1.4)
        c.point(f(K, K), hollow=True, r=2.2)
        c.caption = name
