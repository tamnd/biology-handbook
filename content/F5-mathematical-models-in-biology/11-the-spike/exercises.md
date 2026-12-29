---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Voltages are counted from rest. Unless a problem says something else, use the numbers of @tbl:f5-11-constants and a temperature of 6.3 °C.

::: exercise exr:f5-11-m-gate {level=1 kind=computation}
At 50 mV the rates of the fast gate are $\alpha_m = 2.72$ and $\beta_m = 0.249$ per millisecond.

1. Compute the level and the time constant of $m$.
2. The slow gate $n$ has a time constant of 2.1 ms at the same voltage. How many times faster is $m$?
:::

::: exercise exr:f5-11-dip {level=1 kind=computation}
Four milliseconds after a push of 15 mV, the conductances are 0.0 for sodium, 8.1 for potassium and 0.3 mS/cm² for the leak. Use @eq:f5-11-pull to compute where the voltage is pulled. Compare with the run table in @sec:running-the-four-equations.
:::

::: exercise exr:f5-11-one-centimetre {level=1 kind=estimation}
A piece of giant axon is 1 cm long and 0.5 mm thick. One spike brings in 14.5 picomoles of sodium for each square centimetre. How many moles come in, and how many ions is that?
:::

::: exercise exr:f5-11-poisoned {level=1 kind=context}
A nerve is treated with tetrodotoxin and then pushed by 30 mV. Predict the course of the voltage, and name the currents that still run. Does the voltage come back faster or more slowly than with a membrane that never changes?
:::

::: exercise exr:f5-11-read-axon-17 {level=2 kind=data}
In axon 17 the authors measured these levels and time constants of the gate $n$ [@hodgkin1952].

| Held voltage, mV | Level of $n$ | Time constant, ms |
|---|---|---|
| 26 | 0.728 | 3.8 |
| 109 | 0.961 | 1.05 |

1. Turn each row into the two rates $\alpha_n$ and $\beta_n$.
2. Compute the same rates from the formulas.
3. Which rate is met better, and why is the other one hard to measure?
:::

::: exercise exr:f5-11-sodium-rise {level=2 kind=data}
Take the speeds of the rise from the table in @sec:a-squid-with-a-giant-nerve [@hodgkin1949].

1. Plot them against the sodium outside. Is a straight line through zero a fair description?
2. With half the sodium outside, $E_\mathrm{Na}$ falls from 115 to 98 mV. By what share does the push on sodium change at 40 mV?
3. The nerve lost more speed than this. What else changes when the spike rises more slowly?
:::

::: exercise exr:f5-11-units-of-speed {level=2 kind=derivation}
Show that $\sqrt{Ka/(2\rho C)}$ is a speed. (One ohm is one volt for each ampere, and one farad is one coulomb for each volt.) Why does a larger resistivity make the spike slower?
:::

::: exercise exr:f5-11-foot {level=2 kind=derivation}
A door has four equal gates that are all shut at time zero. The voltage is stepped up and the rates are $\alpha$ and $\beta$.

1. Show from @eq:f5-11-gate-curve that $n$ is close to $\alpha t$ for short times.
2. So how does the share of open doors grow at the start?
3. Would a door with one gate show the same start, only slower?
:::

::: exercise exr:f5-11-escape {level=2 kind=estimation}
A squid must send a spike 20 cm along its mantle.

1. How long does this take at 20 metres per second?
2. A stronger animal needs the message in 5 ms. How thick must its axon be, if the membrane is the same? Start from the axon with a radius of 238 µm and a computed speed of 18.8 metres per second.
3. Give one reason why ten thin axons side by side do not help.
:::

::: exercise exr:f5-11-let-go {level=2 kind=context}
An electrode draws a small steady current out of the nerve, so that the voltage rests 3.3 mV *below* rest for a long time. Then the current is switched off. In the model a full spike follows, although nobody pushed the voltage up. Explain it with the levels of $h$, $n$ and $m$ below rest.
:::

::: exercise exr:f5-11-who-carries {level=2 kind=context}
You suspect that the *late* current is carried by potassium and by no other ion. Design a voltage clamp experiment that could show you wrong. What does each result mean?
:::

::: exercise exr:f5-11-brain-in-a-box {level=2 kind=context}
A news page writes: "A computer model of a brain cell with 200 free numbers was fitted to its recordings, and it matches them. So scientists now know how the cell works." Judge this sentence. Compare it with what was fitted and what was predicted in 1952.
:::

::: exercise exr:f5-11-dice {level=3 kind=computation}
Build one potassium channel from dice. Four dice are four gates, all shut. One round of throws is 0.4 ms at a held voltage. A shut gate opens if its die shows 1. An open gate shuts if its die shows 6 *and* a coin shows heads. The door is open while all four gates are open.

1. Play 20 rounds and draw the trace of your channel, open or shut.
2. Do it ten times, or with ten people, and add the traces. Compare one trace with the sum.
3. Compute the chance that the door is open after a long time, and compare.
:::

::: exercise exr:f5-11-weaken {level=3 kind=data}
Use the model file of the lab, or your own spreadsheet, with a push of 15 mV.

1. Lower $\bar g_\mathrm{Na}$ step by step from 120. Note the top of the spike each time. How does the top change, and where does the spike fail?
2. Now set the conductances back and give a steady current of 5, 7 and 20 µA/cm². Count the spikes in 60 ms.
3. Which result is a matter of more or less, and which one a matter of yes or no?
:::

::: exercise exr:f5-11-own-words {level=3 kind=context}
Take the list of what the equations of 1952 did not explain, from @sec:running-the-four-equations and @sec:the-channels-came-later. Choose one item. Write one page: what was seen, which part of the model is the cause, what a better model would need, and which measurement would test it. When would you stop adding parts?
:::
