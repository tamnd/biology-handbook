---
title: When the jar leaks
---

On Macquarie Island, far south of Tasmania, a team put two tags into the hind flippers of young southern elephant seals, *Mirounga leonina*. Each pup also got a brand on its flank, which stays for life.

Tags fall out. A seal that had lost both looked like one that nobody had ever marked. Only the brand gave it away. So the team could work out the number of seals twice. For the year 2000 the tags gave 4,973 seals and the brands 3,238 [@malcolmwhite2020]. Lost marks had added more than half to the number.

A living place breaks the rules of a jar.

## Four things that the method takes for granted

::: model mod:l5-13-closed-jar (A place like a jar) {lean="none: a list of assumptions in words; the exact statement is the proposition of Chapman"}
*Assumptions.*

1. *Marks stay.* No animal loses its mark, and nobody overlooks one.
2. *Each animal is equally likely to be caught*, whether it is bold or shy.
3. *The first catch changes nothing.* A marked animal is as easy to catch as before.
4. *The place is closed.* Between the two catches nobody is born or dies, comes or goes.

*Result.* The share of marked animals in the second catch is, on average, their share in the place.

*Where it fails.* Nearly everywhere. Ask which assumption fails here, and to which side it pushes the number.
:::

To find the direction you need one sentence. **Too few marked animals in the second catch make the estimate too high, and too many make it too low.** Their number $R$ stands at the bottom of the fraction.

## One push at a time

Take a pond with 200 fish, 40 of them marked. The true share is $40 / 200 = 0.20$. We use the simple rule with the share that you expect, so there is no luck below, only the push. All numbers are made up.

::: example ex:l5-13-marks-lost (One mark in five is lost)
*What is left.* Of 40 marked fish 32 still carry their mark. The share in the pond is $32 / 200 = 0.16$.

*What you reckon.* You believe that 40 are marked, so you work out $40 / 0.16 = 250$. The estimate is 50 too high. This answers the second prediction.
:::

::: example ex:l5-13-trap-habit (They come back, or they stay away)
*The trap has food in it.* The marked fish come twice as easily as the others. Then 40 marked fish count like 80, against 160 others. Their share in the catch is $80 / 240 = 0.333$, and the estimate is $40 / 0.333 = 120$, far too low.

*The trap gave them a fright.* Now they come half as easily and count like 20. The share is $20 / 180 = 0.111$, and the estimate is $40 / 0.111 = 360$, far too high.
:::

People call such animals *trap-happy* and *trap-shy*. The words do not say what an animal feels.

Even without any habit, animals differ. Let half of the 200 fish be bold and three times as easy to net as the shy half. Of the 40 fish in the first catch, 30 are bold and 10 shy. In the second catch bold fish are again too many, and so are the marks. The share comes out at 0.25, and the estimate at $40 / 0.25 = 160$, too low.

When the pond is open, you must say *for which day* the number stands.

- *Some die, marked and unmarked alike.* A quarter of all fish die. Of 150 fish 30 are marked, and the share is still 0.20. The estimate is 200: right for the first day, too high for the second.
- *New ones come.* Fifty young fish arrive. Of 250 fish 40 are marked, and the share is 0.16. The estimate is 250: right for the second day, too high for the first.
- *Some leave and others come.* Fifty fish leave, ten of them marked, and fifty others arrive. Of 200 fish 30 are marked, and the share is 0.15. The estimate is 267, too high for both days.

@fig:l5-13-leaks puts the pushes on one scale.

::: figure fig:l5-13-leaks {fig=l5-13-leaks width=1 alt="Seven rows on one scale of fish, with an upright line at the true number, 200. An arrow in each row goes from there to the estimate. Fear of the trap: 360. Some leave, others come: 267. Marks lost: 250. Newcomers: 250. Deaths, equal for both: 200, a point with no arrow. Bold and shy fish: 160. A taste for the trap: 120. The arrows to the right are solid, those to the left are dashed."}
How a broken assumption pushes the estimate for a pond with 200 fish on the first day, 40 of them marked. Arrows to the right mean too high, and arrows to the left mean too low. Made-up numbers.
:::

Luck gets smaller when you mark and catch more. A push does not.

## What you can do about it

| What may fail | What helps |
| --- | --- |
| Marks are lost | Give each animal two marks, and count those that come back with one |
| Animals like or avoid the trap | Make the second catch in another way, for example by eye |
| Bold and shy animals | Catch in many places; estimate the young and the old apart |
| Births, deaths, journeys | Keep the time between the catches short, but long enough to mix |

No waiting time is right for all animals. Write down the time that you chose, and why.

*Ten minutes on paper.* Choose an animal that you can see from your window: the pigeons of a market street, the egrets of a rice field or the bees at a garden shrub. Pretend that twenty of them are marked. Write the four assumptions in four lines, and behind each one: what would break it here, and to which side would it push?

::: check chk:l5-13-bigger-net
A team knows that its marked rats avoid the traps. "Then we set ten times as many traps," says one of them. Does this repair the estimate?
:::

Here we knew the true number, because we made it up. Has anybody tested the method where the truth could be counted?
