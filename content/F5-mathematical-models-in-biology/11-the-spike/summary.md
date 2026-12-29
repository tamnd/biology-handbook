---
title: Summary
---

@fig:f5-11-summary shows the loop that this chapter took apart and put together again.

::: figure fig:f5-11-summary {fig=f5-11-summary width=1 alt="A box for the voltage V and three boxes: m fast, h slow, n slow. Two dashed arrows join each of them to V. For m both have a plus. For h the arrow to it has a minus and the arrow back a plus. For n the arrow to it has a plus and the arrow back a minus. Beside them stands a spike with three marks: m opens, h shuts, n opens."}
The spike in one picture. A plus means that more of the first makes more of the second, and a minus that it makes less. Two equal signs drive the voltage on, and two unlike signs bring it back.
:::

The squid has a nerve fibre half a millimetre thick, and a wire fits into it. The inside goes above zero in a spike, and its rise depends on the sodium outside (@sec:a-squid-with-a-giant-nerve, @ev:f5-11-sodium).

A membrane is a circuit: a film that stores charge, and leaks for each ion with a push of their own (@fig:f5-11-circuit). The conductance is the openness of a leak (@def:f5-11-conductance). The voltage goes to the mean of the three pulls, weighted by their conductances (@eq:f5-11-voltage, @eq:f5-11-pull).

The voltage clamp cuts the circle of causes. At a held voltage, changes of the current are changes of the conductances (@mech:f5-11-clamp). Sodium rises early and falls again, potassium rises late and stays. The voltage opens the ways (@ev:f5-11-clamp).

A gating variable is the share of open gates (@def:f5-11-gate). Four gates in one door give the flat start of $n^4$, and three fast gates with one slow one give the short window of $m^3h$ (@fig:f5-11-gates, @fig:f5-11-rates).

The four equations together make the spike, the threshold, the dip and the waiting time, although none of these was put in (@mod:f5-11-spike, @mech:f5-11-spike, @fig:f5-11-threshold). A small push fails because the slow gates win the race.

Current along the inside makes the spike run. One number $K$ fits, and the speed is $\sqrt{Ka/(2\rho C)}$: 18.8 metres per second computed, 21.2 measured (@ex:f5-11-speed). Speed grows with the square root of the thickness (@sec:how-fast-the-spike-runs).

The equations could not say what the gates are. Single channels jump, and the powers are chances (@ev:f5-11-single-channel). Four subunits were found, but the independent gate $h$ was wrong (@sec:the-channels-came-later).

The same spike has another model at each size, and its cost differs from nerve to nerve (@tbl:f5-11-scales). The wrong ideas mix up the voltage with the concentrations, and the gates with the pump (@sec:the-spike-wrong-ideas).

## New terms

| Term | Section |
| --- | --- |
| membrane conductance | @sec:the-membrane-as-a-circuit |
| gating variable | @sec:the-gates-of-the-spike |

## Recall

::: check chk:f5-11-recall
Close the book and answer from memory.

1. Which part of the membrane acts as the capacitor?
2. What is a membrane conductance?
3. Why does the clamp hold the voltage still?
4. What does a gating variable stand for?
5. Give the level and the time constant of a gate with the rates $\alpha$ and $\beta$.
6. Why does $n^4$ start flat?
7. Which two events bring the voltage down after the top?
8. Why does a push below the threshold fail?
9. How does the speed of a spike grow with the thickness of the axon?
10. What does a good fit show, and what does it leave open?
:::
