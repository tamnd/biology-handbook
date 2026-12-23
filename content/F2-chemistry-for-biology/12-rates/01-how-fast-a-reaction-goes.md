---
title: How fast a reaction goes
---

To talk about speed you must first say what you mean by it. A car's speed is the distance it covers in each second. A reaction's speed is much the same: it is how much of the reaction happens in each second. You measure that by the change in an amount. As a reaction runs, the reactants are used up and the products build up, so the concentration of any one substance changes with time. The rate is how fast that concentration changes.

::: definition def:f2-12-reaction-rate (Reaction rate) {lean="none: a term of chemistry, not a statement of mathematics"}
The **reaction rate** is the change in the concentration of a reactant or a product, divided by the time in which the change happens. For a reactant A used up over a time $\Delta t$,
$$ \text{rate} = -\frac{\Delta [\mathrm{A}]}{\Delta t}, $$
where $[\mathrm{A}]$ is the concentration of A. The minus sign makes the rate positive, because a reactant falls as the reaction runs. Concentration is in mol/L and time in seconds, so a rate is in mol/L per second, written mol/(L s).
:::

The square brackets are the usual short way to write a concentration: $[\mathrm{A}]$ means the concentration of A in mol/L, building on [[concentration]] from Chapter 7. For a product, which builds up, you drop the minus sign, because the product rises. If you follow a reactant you get the same number with a sign that says it is going down; if you follow a product you get it going up.

::: example ex:f2-12-average-rate (An average rate from two readings)
A reactant starts at \qty{0.100}{mol/L}. After \qty{40}{s} its concentration has fallen to \qty{0.060}{mol/L}. The average rate over that time is
$$ \text{rate} = -\frac{\qty{0.060}{mol/L} - \qty{0.100}{mol/L}}{\qty{40}{s}} = \frac{\qty{0.040}{mol/L}}{\qty{40}{s}} = \qty{0.0010}{mol/(L.s)}. $$
So on average the concentration fell by \qty{0.001}{mol/L} in each second. This is an average over the forty seconds, not the rate at any one instant.
:::

## The rate changes as the reaction runs

Watch a reaction carefully and you find that it is fastest at the start and slows as it goes. @fig:f2-12-rate-curve shows why. Plot the concentration of a reactant against time and you get a curve that falls steeply at first and then flattens. The steeper the curve, the faster the reaction. Because the curve flattens, the reaction slows down. The reason is simple: as the reactant is used up, there is less of it left to react, so each second fewer reactions happen. A reaction that starts fast ends slow.

::: figure fig:f2-12-rate-curve {fig=f2-12-rate-curve width=0.85 alt="A curve of the concentration of a reactant against time. The vertical axis is concentration in moles per litre, the horizontal axis is time in seconds. The curve starts high on the left and falls, steeply at first and then more gently, flattening towards a low value. A straight tangent line touches the curve at the start, where it is steep; a second, shallower tangent touches it later. A note says the slope of the tangent is the rate at that instant, so the rate is large at the start and small later."}
The concentration of a reactant falling with time. The reaction is fast where the curve is steep and slow where it is gentle. The rate at an instant is the slope of the tangent to the curve at that moment, drawn here at the start and at a later time. The tangent at the start is the steepest, so the reaction is fastest at the start.
:::

Because the rate keeps changing, a single average rate hides much. The useful rate is the rate at one instant, the slope of the tangent to the curve at that moment. At the start, before the reactant has fallen much, the tangent is steepest, and its slope is the initial rate. The initial rate is the cleanest rate to measure, because at the start you know exactly how much of each reactant is there. Most of the work in this chapter uses initial rates.

::: estimate est:f2-12-initial-rate (The initial rate from the first reading)
A quick way to the initial rate is to measure a small change near the start, where the curve is still close to straight. Take the reaction of @ex:f2-12-average-rate but read it after only \qty{5}{s}, when it has fallen from \qty{0.100}{mol/L} to \qty{0.093}{mol/L}:
$$ \text{rate} \approx \frac{\qty{0.100}{mol/L} - \qty{0.093}{mol/L}}{\qty{5}{s}} = \qty{0.0014}{mol/(L.s)}. $$
This is larger than the \qty{0.0010}{mol/(L.s)} average over forty seconds, as it should be: the reaction was faster at the start than later on. The shorter the first interval, the closer this comes to the true initial slope.
:::

## Watch a rate at home

You can see a rate, and see it slow, with safe kitchen things. Dried yeast holds an enzyme, catalase, that breaks hydrogen peroxide down into water and oxygen. The oxygen comes off as a foam, and the faster the reaction, the faster the foam rises. This is the central lab of the chapter, and you can return to it at every stage.

::: lab lab:f2-12-peroxide-yeast (The fizz of yeast in peroxide) {kind=home kit=kitchen adult=true hazard=2 minutes=30 replicates=3 control="peroxide with no yeast added, which should barely fizz" people=none}
You need 3 per cent hydrogen peroxide from a pharmacy, dried baker's yeast, warm water, a tall narrow glass or a clear bottle, and a ruler. Wear goggles. Mix a teaspoon of yeast into a little warm water and leave it for ten minutes. Pour a measured depth of peroxide into the glass, add the yeast mix, and start a timer. The foam rises; read its height every ten seconds and write it down. The height of the foam against time is your concentration-time curve upside down: it climbs fast at first and then slows, because the peroxide is used up. Do it three times. Then repeat with the peroxide watered down by half, and again by a quarter, and compare the first rates. You will find the first rate falls as the peroxide is diluted, which is the subject of @sec:the-rate-law.

::: safety
Use only 3 per cent peroxide, the strength sold for the skin; stronger peroxide burns and is not for home use. Wear goggles, because the foam can splash. Keep the vessel open, never sealed, so the oxygen escapes freely. Do not drink any of it. Never mix peroxide with any other cleaning product. Wash your hands and the glass after.
:::
:::

::: check chk:f2-12-sign
A reaction makes a gas. You follow the amount of the gas, a product, as it builds up with time. Does the rate written as the change in the gas carry a minus sign or not? Say why.
:::

::: check chk:f2-12-why-slows
A reaction with one reactant starts fast and slows down as it runs, with no change in temperature. Give the reason in one sentence.
:::

::: check chk:f2-12-initial-best
Why is the initial rate, at the start, the easiest rate to connect to the amounts you put in?
:::
