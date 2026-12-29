---
title: A feedback loop has a sign
---

A concert ends and one person claps. Others hear it and clap too, and that brings in still more. A room gets too warm, and you open the window. The room cools. In both stories a change comes back to its start by way of something else. In the hall it comes back as a push onward, in the room as a push against the change.

::: definition def:f5-07-feedback-loop (Feedback loop) {lean="none: a definition in words; no formal statement is made"}
A **feedback loop** is a closed chain of influences: a change of one thing changes a second, and so on, until the last one changes the first. The loop is positive when it adds to the first change, and negative when it works against it.
:::

The words are signs, as in arithmetic. They say nothing about good or bad.

## Boxes and arrows for the milk sugar

Follow the parts of the bacterium one at a time. Four facts are enough.

1. The gene for the permease and the gene for the enzyme lie side by side, and they are read together. Whatever makes more of one makes more of the other.
2. A protein called the repressor sits on the DNA in front of these genes and blocks the reading.
3. The inducer, here TMG, binds to the repressor. Then the repressor lets go of the DNA.
4. The permease carries the inducer into the cell. With the permease at its full level, Novick and Weiner give about 100 times as much TMG inside as outside [@novick1957].

Now draw an influence as a dashed arrow with a sign. A plus says: more of this gives more of that. A minus says: more of this gives less of that. More permease, more inducer inside: plus. More inducer, less active repressor: minus. More repressor, less making: minus. More making, more permease: plus. Panel (a) of @fig:f5-07-two-loops shows the circle.

::: figure fig:f5-07-two-loops {fig=f5-07-two-loops width=1 alt="Two loops of rounded boxes joined by dashed arrows with signs. Loop a: permease to inducer inside, plus; inducer inside to active repressor, minus; active repressor to permease, minus. It is marked two minuses, positive. Loop b: gene at work to repressor, plus; repressor to gene at work, minus. It is marked one minus, negative."}
Two loops, with the influences as dashed arrows. (a) The loop of the milk-sugar genes. The making is left out here, so the repressor acts straight on the permease. (b) A repressor that blocks its own gene.
:::

Give the loop a small push and walk round. A little more permease. So a little more inducer. So a little less repressor. So more permease. The push comes back with the same sign, so the loop is positive. Two minuses were on the way, and the second turned the first round again.

**The rule of signs.** *Count the minuses on the way round. An even number, zero included, makes the loop positive. An odd number makes it negative.* It is the rule for the product of signed numbers, and it has the same reason: each minus turns the direction round once.

| Loop | Minuses | Sign |
| --- | --- | --- |
| a protein helps to make itself | 0 | positive |
| a repressor blocks its own gene | 1 | negative |
| two repressors, each blocks the gene of the other | 2 | positive |
| three repressors in a ring, each blocks the next | 3 | negative |

The third one comes in @sec:a-switch-of-two-repressors. The fourth can make a rhythm, and Chapter 8, Rhythms, builds it.

## What a negative loop does

Chapter 3, Rates of change, has the equation of a protein that is made at a constant rate $k$ and lost at the rate $g$ for each copy: $dx/dt = k - g\,x$. It has one state of rest, at $k/g$. Now let the making depend on the number of copies $x$. Write $f(x)$ for the making in copies per hour:
$$ \frac{dx}{dt} = f(x) - g\,x. $$ {#eq:f5-07-general}
In words: the number changes by *what is made in an hour less what is lost in an hour*.

In a negative loop, more copies give less making, so $f$ goes down as $x$ goes up. The making is a falling line and the loss is a rising one. They can cross only once.

::: remark rem:f5-07-one-zero (One zero)
*From your calculus course.* A continuous function that is above zero at one place and below zero at another has a zero between them. If it falls all the way, it has only one zero.
:::

::: proposition prop:f5-07-one-rest (A negative loop has one state of rest) {lean="none: a short use of the intermediate value theorem, written out in the proof"}
Let $f$ be continuous for $x \ge 0$, with $f(0) > 0$ and $f(x) \ge 0$, and let $f$ never rise as $x$ grows. Let $g$ be above zero. Then @eq:f5-07-general has exactly one state of rest with $x \ge 0$, and it is stable.
:::

::: proof
Put $h(x) = f(x) - g\,x$. The first part never rises and the second part, $-g\,x$, falls. So $h$ falls all the way.

*There is a zero.* At $x = 0$ we have $h(0) = f(0) > 0$. Take any $x$ above $f(0)/g$. Then $g\,x > f(0) \ge f(x)$, so $h(x) < 0$. A continuous function that goes from above zero to below zero is zero somewhere between.

*There is only one, and it is stable.* Because $h$ falls all the way, it is above zero before this place and below zero after it. So the number of copies grows below the state of rest and shrinks above it. From both sides it moves towards the state of rest.
:::

So a cell with such a loop has one level for each strength of the signal, whatever happened before. If you take the signal away and wait, the past is gone. A negative loop holds a level, and Volume A2 shows how a body uses such loops, under the name [[negative-feedback>]]. The proof covers one box whose loop works at once. A loop with a long way round or a delay can do more, as Chapter 8 shows.

For a memory we need two states of rest at the same signal. So in a model with one box, the making must rise with the number of copies somewhere. The loop must be positive. The sign says only that two states are possible. Whether they are there is a matter of numbers.

::: check chk:f5-07-sign-of-heat
You are cold and shiver. Shivering makes heat, and heat makes the shivering stop. Write the chain with its signs. Which kind of loop is it?
:::

::: check chk:f5-07-one-way
The gene for the enzyme beta-galactosidase is read together with the gene for the permease. TMG is not split by the enzyme. Is the enzyme a part of the loop, when the signal is TMG? Use the arrows.
:::
