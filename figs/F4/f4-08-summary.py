"""F4, Chapter 8, fig:summary. One plate that holds the chapter: spread of singles against spread of means, the

standard error as that smaller spread, and the confidence interval drawn from it.
"""

from _f4_08 import CODE, bell, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three stacked panels. The top panel shows a wide low bell curve labelled spread of the singles, standard"
       " deviation. The middle panel shows a narrow tall bell curve on the same baseline labelled spread of the"
       " sample means, standard error, with the formula standard error equals s over root n. The bottom panel shows"
       " a short horizontal bar with a centre dot and two end caps, labelled estimate plus or minus t times the"
       " standard error, the confidence interval.")

CX = 5.0


@figure("f4-08-summary", size=(w(0.95), 3.5), aspect="auto", panels=3, cols=1, alt=ALT)
def summary(top, mid, bot):
    # panel 1: wide spread of singles
    top.segment((1.2, 0.4), (8.8, 0.4), color="mutedtext", width=0.8)
    top.curve(bell(CX, amp=1.7, sigma=1.9, base=0.4, x0=1.4, x1=8.6, n=48), color="ink", width=1.2)
    top.text((CX, 2.5), "spread of the singles", pos="center", size="footnotesize")
    top.text((CX, 0.1), "standard deviation", pos="center", size="scriptsize", color="mutedtext")

    # panel 2: narrow spread of means
    mid.segment((1.2, 0.4), (8.8, 0.4), color="mutedtext", width=0.8)
    mid.curve(bell(CX, amp=2.6, sigma=0.75, base=0.4, x0=3.0, x1=7.0, n=48), color="accent", width=1.3)
    mid.text((CX, 3.1), "spread of the sample means", pos="center", size="footnotesize")
    mid.text((7.3, 1.7), r"$\mathrm{SE}=s/\sqrt{n}$", pos="right", size="scriptsize", color="accent")
    mid.text((CX, 0.1), "standard error", pos="center", size="scriptsize", color="mutedtext")

    # panel 3: the interval
    y = 1.3
    lo, hi = 3.4, 6.6
    bot.segment((lo, y), (hi, y), color="ink", width=1.3)
    bot.segment((lo, y - 0.18), (lo, y + 0.18), color="ink", width=1.0)
    bot.segment((hi, y - 0.18), (hi, y + 0.18), color="ink", width=1.0)
    bot.point((CX, y), color="accent", r=2.2)
    bot.text((CX, y + 0.5), r"estimate $\pm\ t\,\mathrm{SE}$", pos="center", size="footnotesize")
    bot.text((CX, 0.2), "the confidence interval", pos="center", size="scriptsize", color="mutedtext")
