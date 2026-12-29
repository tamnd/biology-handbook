---
title: The gates of the spike
---

Picture a door with four bolts. Each bolt slides open and shut by itself, at random moments. The door lets you through only when all four are open. If each bolt is open half of the time, the door is open for one sixteenth of the time. Now somebody makes the bolts slide open more easily. The door does not swing open at once. The first bolt opens, then another, and you still stand outside.

This is the picture that Hodgkin and Huxley put behind the potassium conductance. They had seen a curve with a flat start, and not a bolt.

## One gate

Take a large number of equal gates, each open or shut. A share $n$ of them is open, so the share $1 - n$ is shut.

::: definition def:f5-11-gate (Gating variable) {lean="none: a definition of a quantity in a model of a membrane"}
A **gating variable** is a number between 0 and 1 that stands for the share of the gates of one kind that are open. It follows
$$ \frac{dn}{dt} = \alpha\,(1 - n) - \beta\,n, $$ {#eq:f5-11-gate}
where $\alpha$ is the rate at which a shut gate opens and $\beta$ the rate at which an open gate shuts. Both depend on the voltage, and only on the voltage.
:::

In words: *the share of open gates grows by the shut ones that open and falls by the open ones that shut.*

Take a step to 50 mV. There $\alpha = 0.41$ and $\beta = 0.067$ for each millisecond. At rest $n = 0.318$. Fill the table by hand with steps of half a millisecond.

| Time, ms | $n$ | Opens, $0.41(1-n)$ | Shuts, $0.067n$ | Change in 0.5 ms | Open doors, $n^4$ |
|---|---|---|---|---|---|
| 0 | 0.318 | 0.280 | 0.021 | +0.129 | 0.010 |
| 0.5 | 0.447 | 0.227 | 0.030 | +0.098 | 0.040 |
| 1.0 | 0.545 | 0.187 | 0.037 | +0.075 | 0.088 |
| 1.5 | 0.620 | 0.156 | 0.042 | +0.057 | 0.148 |
| 2.0 | 0.677 | 0.132 | 0.045 | +0.044 | 0.210 |

Look at the second column: $n$ rises fastest at the start. Now look at the last one. The share of open *doors* rises slowly at first, 0.030 in the first half millisecond, and then faster, 0.048, 0.060, 0.062. There is the flat start. It comes from the fourth power.

## Where a gate rests, and how fast it gets there

You have met @eq:f5-11-gate in Chapter 3, with other letters.

::: derivation der:f5-11-gate (Level and pace of a gate) {lean="none: the same linear equation as in Chapter 3, with the letters of a gate"}
*Step 1.* Sort by $n$: the right side is $\alpha - (\alpha + \beta)\,n$.

*Step 2.* When $n$ stands still, this is zero, so
$$ n_\infty = \frac{\alpha}{\alpha + \beta}, \qquad \tau = \frac{1}{\alpha + \beta}. $$ {#eq:f5-11-level}

*Step 3.* The distance to this level decays by equal shares. From the start $n_0$,
$$ n(t) = n_\infty - (n_\infty - n_0)\,e^{-t/\tau}. $$ {#eq:f5-11-gate-curve}
:::

At 50 mV this gives $n_\infty = 0.41/0.477 = 0.86$ and $\tau = 1/0.477 = 2.1$ ms. The exact value after 2 ms is 0.649, and the table has 0.677: its steps are a little coarse.

@fig:f5-11-gates shows one gate, four gates in one door, and what the fourth power does to the curve.

::: figure fig:f5-11-gates {fig=f5-11-gates width=1 alt="Panel a: two boxes, shut and open, with an arrow alpha to the right and an arrow beta to the left; under them a door with four bolts, one still shut. Panel b: a graph over 14 milliseconds, with the voltage at 50 millivolts until 8 milliseconds. The line for n rises steeply from 0.32 to 0.85 and then falls. The line for n to the fourth power starts flat, rises to about 0.51, and falls at once when the voltage goes back."}
From a gate to a conductance. (a) The two states of a gate, and a door with four of them that is still closed. (b) The gates $n$ and the open doors $n^4$, for a step to 50 mV that ends after 8 ms. The rise of $n^4$ has a flat start, and its fall has none. Computed from the equations.
:::

When the voltage goes back, the bolts begin to shut. *One* shut bolt is enough to close the door, so the doors close with no delay. That is the shape that the clamp had shown. A fifth or a sixth bolt would have fitted the flat start a little better, and the authors wrote that this was not worth the work [@hodgkin1952]. The number four was a choice.

So the conductance of potassium is $g_\mathrm{K} = 36\,n^4$ in mS/cm².

## Sodium needs two kinds of gates

The sodium conductance goes up and comes down again while the voltage is held. So there are two kinds of gates. Three gates $m$ are shut at rest and open fast. One gate $h$ is open at rest and shuts slowly. The way is free while all four are open, so $g_\mathrm{Na} = 120\,m^3h$.

In numbers, for the same step to 50 mV:

| Time, ms | $m$ | $h$ | $m^3h$ | $g_\mathrm{Na}$, mS/cm² |
|---|---|---|---|---|
| 0 | 0.05 | 0.60 | 0.000 | 0.0 |
| 0.25 | 0.51 | 0.48 | 0.062 | 7.4 |
| 0.75 | 0.82 | 0.31 | 0.173 | 20.8 |
| 2.0 | 0.91 | 0.11 | 0.081 | 9.8 |

For a moment the fast gates are already open and the slow gate is still open. It opens a window of about a millisecond, and then $h$ shuts it.

## The rates are measured

Each step of the clamp gives one curve. Fit the curve, and you have $n_\infty$ and $\tau$ at that voltage, and so $\alpha$ and $\beta$. Then the authors looked for short formulas that pass near the points. For $V$ in millivolts and rates per millisecond, at 6.3 °C, they are
$$ \begin{aligned} \alpha_n &= \frac{0.01\,(10 - V)}{e^{(10-V)/10} - 1}, & \beta_n &= 0.125\,e^{-V/80}, \\ \alpha_m &= \frac{0.1\,(25 - V)}{e^{(25-V)/10} - 1}, & \beta_m &= 4\,e^{-V/18}, \\ \alpha_h &= 0.07\,e^{-V/20}, & \beta_h &= \frac{1}{e^{(30-V)/10} + 1}. \end{aligned} $$

You need not learn them. Read only their direction: with a higher voltage, $\alpha_n$ and $\alpha_m$ grow and their $\beta$ fall, so $n$ and $m$ open. For $h$ it is the other way round.

The formula of $\alpha_n$ gives 0.298 per millisecond at 38 mV, and in axon 17 the authors measured 0.310. @fig:f5-11-rates sets the formulas beside the measured gates of axon 17.

::: figure fig:f5-11-rates {fig=f5-11-rates width=1 alt="Two graphs against the voltage, from 0 to 110 millivolts. Left, the levels: m rises along an S from 0.05 and n from 0.32, both to nearly 1; h falls from 0.6 to almost 0 at 30. Right, the time constants on a logarithmic axis: m between 0.13 and 0.6 milliseconds, h from 8 down to 1, n from 5 down to 1. Points lie near all lines; those for the level of n lie a little above between 10 and 40."}
Measured and fitted gates. Points: axon 17 at 6 to 7 °C, from the tables of the paper of 1952; an open ring is a value that the authors put in brackets because it was hard to measure. Lines: the formulas of the text. The axis of time is logarithmic: $m$ is about ten times as fast as $h$ and $n$.
:::

Take stock. *Measured*: the currents under the clamp, at a dozen voltages. *Chosen*: the form $n^4$ and $m^3h$, and the form of six short formulas. *Not used at all*: any record of a spike. That is why the next step is a real test.

::: check chk:f5-11-four-bolts
Each of the four gates of a door is open with the chance 0.5. What share of the doors is open?
:::

::: check chk:f5-11-window
Before a step the nerve is held for a long time at 30 mV. There $h$ rests at 0.03. What do you expect for the sodium current of the next step up, and why?
:::
