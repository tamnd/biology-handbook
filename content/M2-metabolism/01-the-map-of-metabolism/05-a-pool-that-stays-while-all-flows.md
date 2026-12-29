---
title: A pool that stays while all flows
---

Turn on the tap of a bath and pull out the plug a little. After a while the water stands at one level, and it may stand there all afternoon. Is it the same water? You know that it is not. The level tells you nothing about the flow. To learn about the flow, you could put a drop of ink in and watch how long the colour lasts.

The glucose of your blood is such a bath. It is measured in millions of people each day, and in a healthy person it stays within narrow limits for hours. From this one might think that the glucose lies there and waits. So let us ask how long one molecule stays.

The amount of a metabolite in a cell, in the blood or in the whole body is called its *pool*. When as much flows in as flows out, the pool keeps its size, and we say that it is steady. The *turnover time* of a steady pool is its size divided by the flow through it.
$$ \text{turnover time} = \frac{\text{size of the pool}}{\text{flow through the pool}} $$

::: example ex:m2-01-glucose-in-the-blood (How long does glucose stay in the blood?)
*The pool.* The blood of a person of 70 kilograms holds about 4 grams of glucose [@wasserman2009]. That is one teaspoon.

*The flow.* In twelve healthy volunteers who had not eaten for twelve hours, the liver and the kidneys together put out 2.42 milligrams of glucose per minute for each kilogram of body [@reinauer1990]. The same amount left the blood, for the level stayed as it was. For 70 kilograms this makes $70 \times 2.42 \approx 169$ milligrams a minute, or about 10 grams an hour.

*The time.* $4000/169 \approx 24$ minutes.

*Read it back.* While you sit and read for 24 minutes, four grams go in and four grams go out. The level has not moved, and most of the molecules are others.

*A limit of the sum.* Glucose also slips out between the cells of the tissues and comes back. If we count that water too, the pool is several times larger, and the time is longer by the same factor. The flow is not changed by this.
:::

That answers the second question of your prediction: some minutes, and not hours or days.

## Not a queue but a bowl

If the molecules stood in a queue, the marked ones would all leave together after 24 minutes. They do not. The blood is stirred, and each molecule has the same chance to be the next one out, whether it came in a minute ago or an hour ago. @fig:m2-01-pool shows what follows.

::: figure fig:m2-01-pool {fig=m2-01-pool width=1 alt="Three basins with the same height of water, at the start, after 24 minutes and after 48 minutes. An arrow goes in at the upper left of each, marked 10 grams an hour, and an arrow of the same size goes out at the lower right. Each basin holds 20 discs. At the start all 20 are full, after 24 minutes 7 are full and 13 open, after 48 minutes 3 are full and 17 open."}
One pool at three times. The full discs are the glucose molecules that were there at the start. The number of discs stays at 20, and the full ones get fewer. After one turnover time about 37 percent of them are left, and after two about 14 percent.
:::

From a mixed pool a fixed share leaves in each minute. That is the rule of the [[half-life]] of Volume F2. When the turnover time is $T$, the share of the first molecules that is left after a time $t$ is
$$ \frac{N(t)}{N(0)} = e^{-t/T}. $$

At $t = T$ this is $e^{-1} \approx 0.37$. Half is gone earlier, at $t_{1/2} = 0.693\,T$. For the glucose of the blood that is about 16 minutes. Keep the two times apart when you read a paper, for some authors print one and some the other.

::: check chk:m2-01-two-times
A pool has a half-life of 10 hours. What is its turnover time? What share of the first molecules is left after 20 hours?
:::

::: estimate est:m2-01-atp-turnover (How long does one ATP last?)
*The pool.* Volume C1 gives about 50 grams of ATP for a whole body.

*The flow.* Tens of kilograms are made and used in a day, more or less the mass of the body. Take 65 kilograms, the number in Volume C1 [@rich2003]. Chapter 2, ATP pays for work, calculates it anew and finds a smaller one with other assumptions.

*The time.* A day has 1,440 minutes. The flow is $65000/1440 \approx 45$ grams a minute, so the pool turns over in $50/45 \approx 1.1$ minutes. With half the flow it would be a little more than two.

*What this says.* The answer is "a minute or two", and no better. It is enough to see that ATP is no store. Without new ATP the pool would be empty before you had read this page.
:::

## The size of a pool hides its flow

Two bathtubs with the same level can have a trickle or a torrent running through them. In the same way two people can have the same blood glucose, one asleep and one on a bicycle. In the working legs much more glucose flows, and the liver sends out more. If the two rise together, the level stays.

From this comes a rule for reading data. A blood test shows a pool. A high level can mean that more comes in, or that less goes out, and the number does not tell which. To find out, somebody must measure a flow.

A pool also does not stay by itself. If the inflow of glucose were 10 percent larger than the outflow, the 4 grams would double in about four hours. That they do not is the work of controls, which Volume A2 calls [[homeostasis>]]. Chapter 15, One body, many organs, shows them at work.

::: check chk:m2-01-level-and-flow
The level of a metabolite in a cell doubles after a medicine is given. A newspaper writes: "The medicine makes the cell produce twice as much." Give another explanation, and say what must be measured.
:::

But how does anyone know that 2.42 milligrams flow, when the level stands still and all glucose molecules are the same? One would need ink that behaves in each way like glucose. In the 1930s such an ink was found.
