---
title: The spike
---

::: figure fig:f5-11-opening-plate {fig=f5-11-opening-plate width=1 alt="Left, a small squid with two thin lines along its body. Middle, a short length of its giant nerve fibre drawn large, with a wire in it. Right, two graphs from 0 to 6 milliseconds. Above, the voltage starts at 15, shoots up to 105 millivolts at 1.2 milliseconds, falls to minus 11 and creeps back. Below, the sodium conductance rises first, to 33, and falls; potassium rises later, to 13."}
A squid, a piece of its giant nerve fibre drawn much larger, and one spike. The two conductances under the spike are its cause: sodium first, then potassium. The curves are computed from the equations of this chapter, for a nerve at 6.3 °C.
:::

In 1951 the computer of the university in Cambridge was off for half a year, and Andrew Huxley had a problem that would not wait. There were four equations on the table. If they were right, they would draw the spike of a squid nerve: how high it goes, how long it lasts, how fast it runs. If they were wrong, years of work would have to start again. So Huxley worked them out on a mechanical calculator with a crank. One running spike took about three weeks of turning [@schwiening2012].

The curve that came out had the shape of the spike in the living nerve. The computed speed was 18.8 metres per second. The nerve itself had carried its spike at 21.2 [@hodgkin1952]. No number in the equations had been chosen to make this come out.

Alan Hodgkin and Andrew Huxley did not know what lets the sodium in. Nobody had seen a [[ion-channel>]], and their paper says that the thickness and the composition of the membrane are not known. How can four equations predict the shape and the speed of a nerve impulse before anyone has seen the thing that they describe? This chapter follows the answer. It ends with what the equations could *not* tell.

You need the equation of change from Chapter 3, Rates of change, and patience for one small table. You need no computer.

## Goals

After this chapter you can:

- draw a membrane as a circuit, and write its equation;
- say why holding the voltage still shows the conductances;
- run the equation of a gate by hand, and find its level and its pace;
- tell the spike as a chain of causes, and say why a small push fails;
- work out how the speed of a spike depends on the thickness of the nerve;
- say what a good fit shows about a mechanism, and what it leaves open.

## Are you ready?

Answer these questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f5-11-ready
1. What does an ion channel let through a membrane, and in which direction do the ions go? (Volume C1, Chapter 6.)
2. Which of the two ions, sodium or potassium, is more concentrated inside a cell? (Volume C1, Chapter 6.)
3. Things come into a box at the rate $k$, and each one is lost at the rate $g$. Write the equation for their number $x$ and find its level at rest. (Chapter 3, Rates of change.)
4. The distance of a thing from its level falls as $e^{-t/\tau}$ with $\tau = 2$ ms. What share of the distance is left after 2 ms, and after 4 ms? (Chapter 3, Rates of change.)
5. A resistor of 10 ohms lies across a battery of 5 volts. Which current flows? (School physics.)
:::

## The map of the chapter

@fig:f5-11-chapter-map shows the way. It starts at the animal and ends at the protein.

::: figure fig:f5-11-chapter-map {fig=f5-11-chapter-map width=0.9 alt="A path with seven stops in two rows: a squid, a circuit, a step of voltage, four gates of which one is shut, a spike, an axon with an arrow, and a channel in a membrane."}
Seven stops. The first three are about measuring, the next three about the equations, and the last one about the evidence that came later.
:::

## Predict

Write your answers on paper before you read on, and keep the paper.

1. You push the voltage of a resting nerve up by 6 mV, and later by 7 mV. Draw the two answers that you expect. Are they nearly the same, or unlike each other?
2. Two nerve fibres have the same membrane, but one is four times as thick as the other. Is its spike as fast, twice as fast, four times as fast or sixteen times as fast?

@sec:running-the-four-equations answers the first question, and @sec:how-fast-the-spike-runs answers the second.
