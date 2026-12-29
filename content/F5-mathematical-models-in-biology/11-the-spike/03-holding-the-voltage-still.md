---
title: Holding the voltage still
---

A spike is over in three thousandths of a second. The voltage opens ways through the membrane. The open ways let ions through. The ions change the voltage.

Such a circle of causes is a [[feedback-loop]]. To understand it, you have to cut it. In 1947 Kenneth Cole and George Marmont, in America, pushed a long metal wire into a squid axon, and Cole used it to hold the voltage [@hodgkin1964]. Hodgkin, Huxley and Katz built their own apparatus at Plymouth. The method is called the *voltage clamp* [@hodgkin1952clamp].

## Pay back each charge at once

The idea fits in one sentence. *Whatever charge comes through the membrane, take it away at once through a wire*. Then the voltage stands still, and the meter in the wire shows the current of the membrane.

Look at the equation of the voltage, @eq:f5-11-voltage, with $V$ held still. The left side is zero. What is left is
$$ I_\mathrm{s} = g_\mathrm{Na}(V - E_\mathrm{Na}) + g_\mathrm{K}(V - E_\mathrm{K}) + g_\mathrm{L}(V - E_\mathrm{L}). $$
The voltages are constants now. If the current still changes in time, only the conductances can be the reason. @fig:f5-11-clamp-strip follows one step.

::: mechanism mech:f5-11-clamp (A step under the clamp)
1. *Rest.* The amplifier compares the voltage inside with the voltage that you ask for. They are equal, and it sends no current.
2. *The step.* You ask for 56 mV more. In a few microseconds the amplifier puts charge on the film, until the inside is at 56 mV.
3. *Early.* Sodium comes in. The inside would go up, but the amplifier draws the same charge out. The meter shows a current *inward* that is over soon.
4. *Late.* Potassium goes out. The amplifier now puts charge in. The meter shows a current *outward* that stays as long as you hold.

::: figure fig:f5-11-clamp-strip {fig=f5-11-clamp-strip width=1 alt="Four panels, each with a piece of membrane and a small graph of the current up to that moment. 1: channels shut, no current. 2: the voltage is stepped to 56 millivolts, channels still shut. 3: sodium ions go in and the curve dips below zero. 4: potassium ions go out and the curve rises above zero and stays there."}
A step under the clamp. The small graphs show the current of the membrane from the start to the moment of the panel, computed from the equations of this chapter for a step of 56 mV; inward is down.
:::
:::

## Two currents in one trace

The trace is the sum of two currents. To take it apart, the authors changed the water. They replaced most of the sodium outside by choline, a large ion with one positive charge that does not pass. The early inward current was gone, and the late outward current had hardly changed. Then a subtraction gives the rest: *trace in sea water minus trace in choline water = current of sodium.*

There is a second test. Hold the voltage higher and higher. At $E_\mathrm{Na}$ the push on sodium must be zero, and above it sodium must run *out*. That is what they saw: the early current vanished at one voltage and turned round beyond it. With less sodium outside, the turning point lay lower, by about the right amount [@hodgkin1952].

## From a current to a conductance

With each current by itself, @def:f5-11-conductance gives the conductance.

::: example ex:f5-11-read-clamp (Read two conductances from one trace)
The nerve is held at $V = \qty{56}{mV}$. At 0.7 ms the sodium current is at its largest, $I_\mathrm{Na} = \qty{-1450}{\micro A/cm^2}$, where the minus means inward. The push is $56 - 115 = -59$ mV, so
$$ g_\mathrm{Na} = \frac{\qty{-1450}{\micro A/cm^2}}{\qty{-59}{mV}} = \qty{24.6}{mS/cm^2}. $$
At 8 ms the potassium current is $I_\mathrm{K} = \qty{1430}{\micro A/cm^2}$. Its push is $56 + 12 = 68$ mV, so
$$ g_\mathrm{K} = \frac{\qty{1430}{\micro A/cm^2}}{\qty{68}{mV}} = \qty{21.0}{mS/cm^2}. $$
The currents point in opposite directions, and both conductances are positive: a conductance says how open a way is.
:::

Hodgkin and Huxley did this for one voltage after another, and they found four facts.

- After a step up, the potassium conductance rises slowly, with a flat start, and it stays up as long as the voltage does.
- After a step back, it falls at once, with no flat start.
- The sodium conductance rises about ten times faster. Then it falls again, although the voltage is still held.
- The conductances follow the *voltage*. The current does not matter for them, as the next box shows.

::: evidence ev:f5-11-clamp (What opens the ways, the voltage or the current?)
*Question.* Do the conductances change because the voltage has changed, or because a current runs?

*Method.* The authors held the voltage of a squid axon at one step after another and recorded the current, in sea water and in water with choline in place of most of the sodium [@hodgkin1952].

*Control.* The same nerve was measured in both waters, one after the other, at the same held voltages.

*Result.* At the same voltage, the potassium current had almost the same course with and without the sodium current. When the voltage was put back to rest, both conductances went back to low values.

*Rules out.* This rules out that the potassium ways open because sodium has come in. The voltage is enough.

*Open.* The clamp shows the mean of a large area of membrane. It does not show if the ways open one by one, or if one way opens a little.
:::

The last point comes back in @sec:the-channels-came-later.

::: check chk:f5-11-why-clamp
A friend measures the current through the membrane during a free spike, to read the conductances from it. Which two things change at the same time, so that this is hard? Which one of them does the clamp take away?
:::

::: check chk:f5-11-turning-point
At a held voltage of 130 mV the early current runs outward. Explain this with the push on sodium. Has the sodium conductance become negative?
:::
