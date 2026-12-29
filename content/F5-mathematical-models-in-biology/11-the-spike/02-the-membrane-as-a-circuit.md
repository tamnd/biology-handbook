---
title: The membrane as a circuit
---

Take two sheets of metal foil and put a sheet of cling film between them. Join them to a battery. No current passes the film, but charge collects on both sides of it: plus on one foil, minus on the other. Such a thing is a capacitor. The [[lipid-bilayer>]] is the film, and the salt water inside and outside is the foil.

## How much charge

The *capacitance* $C$ says how much charge the film holds for each volt. For the membrane of the squid axon it is close to $\qty{1}{\micro F/cm^2}$ [@hodgkin1952].

::: estimate est:f5-11-ions (How many ions make one spike?)
The voltage rises by $V = \qty{0.105}{V}$, and each square centimetre holds $C = \qty{1e-6}{F/cm^2}$. The charge that must move is $C\,V = \qty{1.05e-7}{C/cm^2}$. One mole of ions with one charge each carries $\const{F}$, the Faraday constant. So the amount is
$$ \frac{C\,V}{\const{F}} = \qty{1.1e-12}{mol/cm^2}. $$
This is the least amount of sodium that must come in, about one picomole for each square centimetre. The measured amount was 3 to 4 picomoles, because sodium still enters when potassium already leaves [@hodgkin1952]. Is that much? Under one square centimetre of an axon 0.5 mm thick lie $\qty{0.0125}{cm^3}$ of its contents, with about 4 micromoles of potassium. One spike takes about a millionth of it.
:::

A spike does not empty the nerve and does not fill it.

## A leak for one kind of ion

Now make a hole that only potassium can pass. Two things push the ions: the voltage, and the difference in concentration. They cancel at the voltage $E_\mathrm{K}$ of potassium. So what counts is the *distance from* $E_\mathrm{K}$. The current grows in proportion to it, at least in a small range.

::: definition def:f5-11-conductance (Membrane conductance) {lean="none: a measured ratio of two physical quantities"}
The **membrane conductance** for one kind of ion is the current of this ion through one unit of area, divided by the distance of the voltage from the point where this current stops:
$$ g_\mathrm{K} = \frac{I_\mathrm{K}}{V - E_\mathrm{K}}. $$
Its unit is the siemens for each unit of area.
:::

Read it as a rule for the current: $I_\mathrm{K} = g_\mathrm{K}(V - E_\mathrm{K})$. *The current is the openness times the push.* A current that carries positive charge out of the cell counts as positive.

In this chapter $V$ is counted *from rest*. At rest $V = 0$, and $V = 100$ mV means that the inside has gone up by 100 mV. (The paper of 1952 counts in the other direction, so its spikes go down. We have turned the sign round.)

There are three ways through the membrane: one for sodium, one for potassium, and a small *leak* for all the rest. @tbl:f5-11-constants gives the numbers of the paper.

| Way | Its current stops at, from rest | Greatest conductance, mS/cm² |
|---|---|---|
| Sodium | +115 mV | 120 |
| Potassium | -12 mV | 36 |
| Leak | +10.6 mV | 0.3 |

: The three ways through the membrane, with the values of the paper of 1952 [@hodgkin1952]. {#tbl:f5-11-constants}

At rest the first two are almost shut. Openness times push gives the currents.

| Way | Conductance, mS/cm² | Push $V - E$, mV | Current, µA/cm² |
|---|---|---|---|
| Sodium | 0.0106 | -115 | -1.2 |
| Potassium | 0.367 | 12 | 4.4 |
| Leak | 0.3 | -10.6 | -3.2 |
| Sum | | | 0.0 |

The sum is zero. Rest is not a state without currents. Potassium leaks out, sodium and other ions leak in, and the charges balance. (Over hours a pump puts the ions back.)

## The equation of the voltage

When the sum is not zero, charge collects on the film, and the voltage changes. @fig:f5-11-circuit shows the two pictures side by side: the membrane, and the circuit that stands for it.

::: figure fig:f5-11-circuit {fig=f5-11-circuit width=1 alt="Left, a membrane of lipids with three channels: sodium goes in, potassium goes out, and a small third one is marked leak. Right, a circuit: a wire for the outside at the top and one for the inside at the bottom, joined by four branches: a capacitor C, and three resistors with a battery each. The batteries of sodium and potassium point in opposite directions."}
One membrane, two pictures. Each kind of channel is a resistor whose value can change, in line with a battery that never changes. The battery stands for the difference in concentration. In 1952 only the right half could be drawn.
:::

::: remark rem:f5-11-derivative (The calculus that you need)
The derivative $dV/dt$ is the speed of the voltage. A current is charge for each second. The charge on the film is $C\,V$ and $C$ is constant. So the current that flows onto the film is $C\,dV/dt$.
:::

Charge does not get lost. What an electrode puts in, $I_\mathrm{s}$, goes onto the film or out through the three ways:

::: law law:f5-11-voltage (The equation of the voltage) {evidence=lab:f5-11-run-the-squid lean="none: the conservation of charge, a law of physics, with measured conductances"}
$$ C\,\frac{dV}{dt} = I_\mathrm{s} - g_\mathrm{Na}(V - E_\mathrm{Na}) - g_\mathrm{K}(V - E_\mathrm{K}) - g_\mathrm{L}(V - E_\mathrm{L}). $$ {#eq:f5-11-voltage}
The membrane has the same voltage everywhere, and all currents are for one unit of area.
:::

In words: *the voltage rises when more positive charge comes in than goes out.* This is a [[rate-equation]], an equation for the speed of a change, as in Chapter 3. Where does it rest, if the conductances stay as they are?

::: derivation der:f5-11-pull (Three pulls on one voltage) {lean="none: three lines of algebra that are written out here"}
*Step 1.* Take no electrode current, $I_\mathrm{s} = 0$, and set the right side to zero.

*Step 2.* Put all terms with $V$ on one side, and divide by the sum of the conductances:
$$ V_\mathrm{rest} = \frac{g_\mathrm{Na}E_\mathrm{Na} + g_\mathrm{K}E_\mathrm{K} + g_\mathrm{L}E_\mathrm{L}}{g_\mathrm{Na} + g_\mathrm{K} + g_\mathrm{L}}. $$ {#eq:f5-11-pull}

*Step 3.* The distance to this level decays by equal shares, as in Chapter 3. Its time constant $\tau$ is $C$ divided by the sum of the conductances.
:::

The level is a mean. *Each ion pulls the voltage towards its own point, and the most open way pulls hardest.* If only potassium is open, $V$ goes to $E_\mathrm{K}$. If only sodium is open, it goes to $E_\mathrm{Na}$.

::: example ex:f5-11-top (Where does the top of the spike lie?)
Near the top the conductances are $g_\mathrm{Na} = \qty{33.2}{mS/cm^2}$, $g_\mathrm{K} = \qty{3.1}{mS/cm^2}$ and $g_\mathrm{L} = \qty{0.3}{mS/cm^2}$. Together they make $\qty{36.6}{mS/cm^2}$. The three pulls give, in millivolts,
$$ \frac{33.2 \times 115 - 3.1 \times 12 + 0.3 \times 10.6}{36.6} = 103.4. $$
So the voltage is drawn to 103 mV, near the point of sodium and below it. The time constant is $1/36.6 = 0.027$ ms. At rest it is $1/0.68 = 1.5$ ms, so in the spike the voltage follows its pulls more than fifty times as fast.
:::

At rest and in the spike the conductances are not the same. What changes them?

::: check chk:f5-11-pull-by-hand
Suppose that the conductances for sodium, potassium and leak were 1, 1 and 0. Where would the voltage rest? And with 0, 12 and 0.3?
:::
