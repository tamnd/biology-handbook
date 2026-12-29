---
title: A shower that answers late
---

You stand beside an old shower with your hand in the water. It is at 30 °C, and you would like 38 °C. You turn the tap towards hot, and nothing happens. So you turn it further. Then the water comes hot, far too hot, and you turn it back, and again nothing happens at first.

The boiler works well, and so does your hand. The trouble is the pipe. The water that you feel now left the tap some time ago, so your hand answers to a warmth that is already old.

## The same hand, three pipes

Make a rule out of this, plain enough for a table. Time goes in steps. In each step the hand looks at the gap between the water it feels and the 38 °C it wants. Then it takes away half of that gap at the tap. The start is 8 degrees too cold, a gap of $-8$.

With no pipe the hand feels the water of this step. With a short pipe it feels the water of one step ago, and with a long pipe the water of three steps ago. Before the start, the water was always 8 degrees too cold.

| Step | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| No delay | $-8$ | $-4$ | $-2$ | $-1$ | $-0.5$ | $-0.3$ | $-0.1$ | $-0.1$ | $0$ |
| One step late | $-8$ | $-4$ | $0$ | $+2$ | $+2$ | $+1$ | $0$ | $-0.5$ | $-0.5$ |
| Three steps late | $-8$ | $-4$ | $0$ | $+4$ | $+8$ | $+10$ | $+10$ | $+8$ | $+4$ |

Fill in the last line yourself, up to step 5. From step 0 to step 1 the hand feels $-8$ and adds 4. It does the same in the next three steps, because the water of the first moment is still in the pipe. So the gap goes $-4$, $0$, $+4$, $+8$. At step 2 the water is right, and the hand turns on, because it feels old cold water.

At step 4 it feels $-4$ and still adds 2. In the next step it feels 0 at last and rests, with water that is 10 degrees too hot. @fig:f5-08-late-tap draws the three pipes side by side.

::: figure fig:f5-08-late-tap {fig=f5-08-late-tap width=1 alt="Three graphs of the warmth of water against 16 steps, each from 30 degrees with a dashed line at 38 degrees. Panel a climbs to the line and stays. Panel b passes it once by 2 degrees and settles. Panel c swings above and below it, to 48 and then to 26 degrees."}
One rule for the hand, computed for three pipes. Dashed line: the warmth that is wanted. Without a delay the water settles. With a delay of three steps each swing is larger than the one before.
:::

The rule and the strength of the hand are the same in the three panels. Only the age of the news differs, and it decides between rest and a swing.

::: definition def:f5-08-time-delay (Time delay) {lean="none: a term for a feature of a model, with no statement to prove"}
A **time delay** is the time between a change in a system and the moment when the answer to that change takes effect. We write it as $\tau$, the Greek letter tau.
:::

## What must come together

The hand works against the gap: too cold makes warmer, too warm makes colder. Such a loop of effects, in which a surplus pushes itself down, is called [[negative-feedback>]]. Chapter 7, Switches, has the other kind, which pushes a surplus up and makes two states.

Negative feedback has a name for keeping things steady, and in the first panel it does. In the last panel the same feedback makes the swing. The push away from 38 °C is given by a correction that was right three steps ago.

Two things together decide: how strong the answer is, and how late it is. A careful hand that takes away only a tenth of the gap can live with the long pipe. Here is the test for paper and pencil.

::: lab lab:f5-08-late-tap (Steer a number that comes late) {kind=activity kit=kitchen hazard=0 minutes=30 days=1 replicates=3 people=others control="three rounds in which the partner reports the number at once"}
*Question.* How late may the news be before you can no longer hold a number at rest?

*Before you start.* Write down which delay you expect to be too long for you: 1, 3 or 5 rounds. No water is used. This lab was written for the book, and nobody has tried it yet, so its numbers are open.

*What you need.* Two people, paper, a pencil and a die. The partner agrees to take part and may stop at any time.

*Steps.*

1. The partner keeps a hidden number, the warmth. It starts at 30, and you want 38.
2. In each round you say a change, any whole number from $-10$ to $+10$. The partner adds it to the hidden number. Then the partner rolls the die: a 1 lowers the number by one more, a 6 raises it by one more.
3. The partner tells you a number, but an old one: from 0, 1, 3 or 5 rounds ago. You know the delay. In the first rounds the partner says 30.
4. Play 20 rounds for each delay, in an order drawn by lot. Play each delay three times.
5. Draw the hidden numbers against the round.

*Control.* The rounds with delay 0. They show how well you steer when only the die disturbs you.

*What you measure.* The largest gap from 38 in the rounds 11 to 20, for each game.

*What could go wrong.* You learn from game to game, so the order by lot matters. A person who knows the rule can add up the changes in the pipe and win. Ask your partner to play without telling them this, and tell them afterwards.
:::

A person can think ahead and wait. A population cannot, and neither can a protein. They answer to what reaches them.

::: check chk:f5-08-strength-of-the-hand
Take the long pipe, three steps late, and a hand that takes away only a tenth of the gap it feels. Fill in the gaps for steps 1 to 4 from $-8$. How far has the water come at step 4, and why is the danger of a swing smaller?
:::

::: check chk:f5-08-find-the-pipe
A baker looks at the sales of the day before yesterday. If the shelf was empty then, ten loaves more are baked than yesterday, and if much was left over, ten fewer. Name the state, the feedback and the delay. What do you expect in the shop when the number of customers rises once and then stays?
:::
