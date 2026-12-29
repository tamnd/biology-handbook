---
title: How long water stays in a pond
---

The village pond that you know from Chapter 1 lies between a rice field and a row of houses. A ditch runs into it at one end. At the other end the water leaves through a pipe. Day after day the pond looks the same. Is it the same water?

Suppose that you could stain all the water of today red. How much red water would be left tomorrow, in a week, in a month? For an answer you need only two numbers. The pond holds 200 tonnes of water. The ditch brings 10 tonnes a day, and 10 tonnes a day leave. These are made-up numbers for our example, and they fit a pond the size of a tennis court.

On the first day 10 of the 200 tonnes leave, and all of it is red. That is one twentieth of the pond. In its place come 10 tonnes of clear water, and the pond mixes. The next day again one twentieth leaves, but now only 190 of the 200 tonnes are red. So 9.5 tonnes of red water go, and 0.5 tonnes of clear water with them. Fill in the empty places of the table before you look at @fig:l1-16-pond-pool.

| Day | Red water at the start of the day, tonnes | Red water that leaves on this day, tonnes |
| --- | --- | --- |
| 0 | 200.0 | 10.0 |
| 1 | 190.0 | 9.5 |
| 2 | 180.5 | 9.0 |
| 3 | 171.5 | 8.6 |
| 4 | ? | ? |
| 5 | ? | 7.7 |

::: figure fig:l1-16-pond-pool {fig=l1-16-pond-pool width=1 alt="Panel a, a pond in a cut: a ditch brings 10 tonnes a day, a pipe takes 10 tonnes away, and the pond holds 200 tonnes. Panel b, the red water left against the days from 0 to 80: dots fall from 200 to about 100 near day 14 and 72 at day 20. A dashed line marks 20 days."}
(a) A pond as a pool with one flow in and one flow out, drawn with made-up numbers. (b) The red water that is left, one dot for every second day, worked out line by line as in the table. Half of it is gone after two weeks, and the mean stay is 20 days.
:::

The missing numbers are 162.9 and 8.1 for day 4, and 154.8 for day 5. The red water goes fast at first and then ever more slowly. After 14 days half of it is left, and after 60 days still 9 tonnes. Some water leaves within the hour, and some goes round in a corner for months.

What is the mean of all these stays? There is a short way to it. In 20 days, 200 tonnes run through the pipe, which is as much as the pond holds. So on average each tonne stays 20 days. If you add up all the stays in the table to the end, you get the same number.

## The tool

Three words are enough for the rest of the chapter. A *pool* is a place that holds some amount of a substance, such as the water in a pond or the carbon in a buffalo. A *flow* is what enters or leaves the pool in a given time. And the mean time in the pool has a name.

::: definition def:l1-16-residence-time (Residence time) {lean="none: a definition of bookkeeping; the mean over all stays needs a model of the mixing"}
The **residence time** is the mean time that an atom or a molecule spends in a pool. In a steady pool, where as much comes in as goes out, it is the amount $M$ in the pool divided by the flow $F$ through it:
$$ \tau = \frac{M}{F}. $$ {#eq:l1-16-tau}
:::

::: example ex:l1-16-pond (The pond of the village)
The pond holds $M = \qty{2.0e5}{kg}$ of water, and the flow is $F = \qty{1.0e4}{kg/d}$. So $\tau = M/F = \qty{20}{d}$. Two limits to check. If the flow doubles and the pond stays as it is, the water stays half as long. If almost nothing flows, $F$ is close to zero and $\tau$ grows without end: a pond with no way out keeps its water.
:::

The formula asks for a steady pool, and it does not care how well the pool is mixed. The curve in panel (b) does care. It holds only if each tonne has the same chance to leave, whether it came today or last month. In a long narrow ditch the water moves like people in a queue, and nearly every drop stays equally long.

You can test this without paint. Add a known mass of salt to a small tank with a steady flow, and measure it each day. If it does not fall as in panel (b), the pool is not mixed, or not steady, or you forgot a flow.

## Where was your carbon last year?

Now you can make a first estimate for the question of this chapter. You are a pool of carbon too. It comes in as food and leaves mostly as breath.

::: estimate est:l1-16-your-carbon (The carbon of a person)
A body of 70 kg holds about $M = \qty{16}{kg}$ of carbon [@crcbody]. All people together breathe out about 0.6 billion tonnes of carbon a year [@prairie2007]. At the time of that count there were 6.7 billion people [@worldbankpop]. For each person this is
$$ F = \frac{\qty{6.0e11}{kg/a}}{6.7 \times 10^{9}} = \qty{90}{kg/a}, $$
or a quarter of a kilogram a day. The residence time is $\tau = M/F = \qty{0.18}{a}$, which is about two months.
:::

Two months! By this estimate, most of the carbon in you was not in you a year ago. It was in rice, in beans or in a fish. A year or two before that, nearly all of it was carbon dioxide in the air.

But the estimate treats you as one well-mixed pond, and you are not one. The sugar in your blood is used within hours. Only about one tenth of the fat cells of an adult is replaced each year [@spalding2008]. One mean over such different parts tells you little about any of them. We need the same care in each pool that follows.

::: check chk:l1-16-two-tanks
A tank of 1,000 litres and a tank of 50 litres each get 25 litres an hour and lose as much. How long does the water stay in each? Which one is clean again sooner after somebody drops ink into it?
:::

A pond is small, and you can measure its pipe. The next pool hangs above the whole planet, and yet the same division works.
