"""E4, Chapter 8, fig:e4-08-loss-rate (06-a-loss-against-the-normal-rate.md). Loss of genera per million years in nine stages.

Data: data/E4/ordovician-genera/extract/stages.csv, counts of marine animal genera from the Paleobiology Database. The
share of a stage is the genera last seen in it, of all genera that were there when it began; the height of a bar is this share
divided by the length of the stage."""

from _e4_08 import rows, say
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

W, H = 5.29, 3.25
STAGES = ["Floian", "Dapingian", "Darriwilian", "Sandbian", "Katian", "Hirnantian", "Rhuddanian", "Aeronian", "Telychian"]


@figure("e4-08-loss-rate", size=(W, H), aspect="equal",
        alt="Nine bars of the loss of genera in percent per million years from 477 to 433 million years ago; the Hirnantian bar is the highest at 8.8 and narrow, the Katian bar beside it is wide and 6.1 high.")
def loss_rate(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (478, 432), (0, 10), box=(0.42, 0.42, W - 0.08, H - 0.56))
    ticks = [475, 465, 455, 445, 435]
    f.axes("", "", xticks=ticks, yticks=[0, 2, 4, 6, 8, 10], xticklabels=[str(t) for t in ticks], yticklabels=["0", "2", "4", "6", "8", "10"], over=(0.0, 0.08))
    say(c, W / 2 + 0.17, 0.12, "million years ago")
    say(c, 0.03, H - 0.12, "genera lost, percent per million years", pos="right")
    for r in rows("stages.csv"):
        if r["stage"] not in STAGES:
            continue
        a, b = float(r["start_ma"]), float(r["end_ma"])
        share = int(r["last_here"]) / (int(r["last_here"]) + int(r["range_through"]))
        v = 100 * share / (a - b)
        great = r["stage"] in ("Katian", "Hirnantian")
        c.polygon([f(a, 0), f(b, 0), f(b, v), f(a, v)], fill=tint("membrane", 0.25 if great else 0.68), color="ink", width=0.9)
        if great:
            x, y = f(a, v)
            say(c, x - 0.08, y - 0.13, f"{r['stage']} {v:.1f}", pos="left")
    x, y0 = f(443.1, 0)
    y1 = f(443.1, 10)[1]
    c.segment((x, y0), (x, y1 + 0.24), color="accent", width=1.1, dash="dashed")
    say(c, x - 0.62, y1 + 0.14, "Ordovician")
    say(c, x + 0.55, y1 + 0.14, "Silurian")
