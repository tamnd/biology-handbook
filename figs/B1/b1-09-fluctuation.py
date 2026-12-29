"""B1, Chapter 9, fig:b1-09-fluctuation (section 2). Counts of Luria and Delbrück (1943), experiments 16 and 10a."""

from _b1_09 import FAINT, GREY, oval, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.1
SEPARATE = [1, 0, 3, 0, 0, 5, 0, 5, 0, 6, 107, 0, 0, 0, 1, 0, 0, 64, 0, 35]
ONE = [14, 15, 13, 21, 15, 14, 26, 16, 20, 13]


@figure("b1-09-fluctuation", size=(W, H), aspect="auto", panels=2, ratios=(2, 1.12), share=False,
        alt="Two bar charts with the same scale from 0 to 110 resistant colonies. Panel a: twenty samples, each from a culture of its own. Eleven bars are zero, six are "
            "between 1 and 6, and three stand out with 35, 64 and 107. Panel b: ten samples from one culture, with bars between 13 and 26.")
def fluctuation(a, b):
    for c, v in ((a, SEPARATE), (b, ONE)):
        n = len(v)
        c.view(-0.16 * n if c is b else -0.085 * n, n + 0.4, -6, 124)
        c.axes(0, n + 0.3, 0, 112, xlabel="", ylabel="", xticks=(), yticks=[20, 40, 60, 80, 100], over=0.0)
        for k, q in enumerate(v):
            if q:
                c.polygon([(k + 0.2, 0), (k + 0.88, 0), (k + 0.88, q), (k + 0.2, q)], fill=tint("accent", 0.35) if c is a else GREY, color="ink", width=0.5)
            else:
                c.segment((k + 0.2, 0), (k + 0.88, 0), color="ink", width=2.0)
            if q > 30:
                c.text((k + 0.54, q + 5), f"${q}$")
        c.text((0.3, 120), r"\strut colonies", pos="right")
    a.caption = "twenty cultures, one sample each"
    b.caption = "one culture, ten samples"
