"""F3, Chapter 14, fig:chain-strip. The four steps of a lipid radical chain, one panel each."""

from _f3_14 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Four panels left to right, one for each step of a radical chain in a membrane fat. Panel one, initiation:"
       " a fatty acid L-H loses a hydrogen to a starting radical and becomes a carbon radical L with a dot, labelled"
       " pulls off a hydrogen. Panel two, propagation: the carbon radical L with a dot meets oxygen O 2 and becomes"
       " a peroxyl radical L O O with a dot, labelled adds oxygen. Panel three, propagation: the peroxyl radical"
       " becomes L O O H and hands the chain on, labelled makes a new radical. Panel four, termination: two radicals"
       " L with a dot join into one bond L-L, labelled two join, chain ends.")


@figure("f3-14-chain-strip", size=(w(1), 2.4), aspect="auto", alt=ALT)
def chain_strip(c):
    panels = [
        (0.75, "initiation", r"\mathrm{L{-}H}", r"\mathrm{L{\cdot}}", "pulls off a hydrogen"),
        (2.05, "propagation", r"\mathrm{L{\cdot} + O_2}", r"\mathrm{LOO{\cdot}}", "adds oxygen"),
        (3.35, "propagation", r"\mathrm{LOO{\cdot}}", r"\mathrm{LOOH}", "makes a new radical"),
        (4.65, "termination", r"\mathrm{L{\cdot} + L{\cdot}}", r"\mathrm{L{-}L}", "two join, chain ends"),
    ]
    for i, (cx, title, top, bottom, note) in enumerate(panels):
        c.text((cx, 2.15), title, pos="center", size="footnotesize", color="ink")
        c.label((cx, 1.55), top, pos="center", size="scriptsize", color="ink")
        c.arrow((cx, 1.32), (cx, 1.0), color="accent", width=0.8)
        c.label((cx, 0.72), bottom, pos="center", size="scriptsize", color="ink")
        c.text((cx, 0.3), note, pos="center", size="scriptsize", color="mutedtext")
        if i < len(panels) - 1:
            sx = (cx + panels[i + 1][0]) / 2
            c.segment((sx, 0.2), (sx, 2.1), color="light", width=0.6)
