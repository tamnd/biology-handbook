---
title: Reading an equation of change
---

Go back to the rice field. Beetles and worms come up from the wet soil, and the egrets have seen it. You sit on the bank and count. In each hour about 60 birds fly in. A bird that has eaten flies off again, and on average each one stays for two hours. (The numbers are made up, so that you can compute with them.)

How many birds stand on the field? The number goes up by those that arrive and down by those that leave. Nothing else can change it. This sentence is the parent of nearly every equation in the volume:

> change in each unit of time = what comes in $-$ what goes out.

## From the sentence to the terms

*What comes in.* In our story it does not matter how many are there already: 60 come in each hour. This is a constant. Write it $k$.

*What goes out.* Here it does matter how many are there. When 100 birds stand on the field, ten times as many leave in the next minute as when 10 stand there. Each bird has the same chance to leave, whoever stands beside it. A bird that stays two hours on average leaves at a rate of one half per hour. Write this rate $g$, and call the number of birds $x$. Then $g x$ birds leave in each hour. Together:

$$ \frac{dx}{dt} = k - g\,x. $$ {#eq:f5-03-make-lose}

::: definition def:f5-03-rate-equation (Rate equation) {lean="none: a name for a kind of model, not a statement of mathematics"}
A **rate equation** gives the rate of change of a [[state-variable]] at each moment. It is the sum of all flows in minus the sum of all flows out, each written with the state at that moment. A solution is a curve in time that obeys the equation at every moment and starts at a given value.
:::

The same model can be drawn, as in @fig:f5-03-boxes-and-arrows (a). The box is the state variable. A solid arrow is a flow, birds that move in or out. The dashed arrow with a plus is an influence: more birds in the box make the flow out larger. No dashed arrow goes to the flow in, because the number on the field does not change how many arrive. When words, boxes and equation disagree, one of them is wrong.

::: figure fig:f5-03-boxes-and-arrows {fig=f5-03-boxes-and-arrows width=1 alt="Four diagrams with rounded boxes, each with its equation under it. a: a box named birds with a solid arrow in marked k and a solid arrow out marked g x; a dashed arrow with a plus goes from the box to the arrow out. b: a box named plants with a solid arrow in marked r N; a dashed arrow with a plus goes from the box to the arrow in. c: a box named caffeine with one solid arrow out marked g c; a dashed arrow with a plus goes from the box to the arrow out. d: a box named water with one solid arrow out marked m and no dashed arrow."}
Four sentences as boxes and arrows. A solid arrow is a flow, a dashed arrow an influence, with its sign. (a) Egrets: a constant flow in, and a loss for each bird. (b) Water hyacinth: each plant makes new ones. (c) Caffeine: each molecule can be lost. (d) A tank with a pump.
:::

## Four kinds of terms

To read a term, ask two questions. Does it add or take away? And what does its size depend on?

| The story says | The term | It depends on |
|---|---|---|
| 60 egrets arrive in each hour | $+\,k$ | nothing in the box |
| Each plant makes $r$ new plants in a day | $+\,r N$ | how many are there |
| Each egret leaves at the rate $g$ | $-\,g x$ | how many are there |
| A pump takes $m$ litres in each hour | $-\,m$ | nothing in the box |

The words "for each one" are the sign of a term that is multiplied by the state. The words "in total" are the sign of a constant. Be careful with the last row. A constant loss goes on when the box is empty, and then the equation says that the number falls below zero. A real pump sucks air and stops.

## Let the equation run by hand

Take $k = 60$ per hour and $g = 0.5$ per hour. Make a table of what the equation says at different numbers of birds. Cover the last column and fill it in yourself.

| Birds on the field | Arrive per hour | Leave per hour | Change per hour |
|---|---|---|---|
| 0 | 60 | 0 | +60 |
| 40 | 60 | 20 | +40 |
| 100 | 60 | 50 | +10 |
| 120 | 60 | 60 | 0 |
| 160 | 60 | 80 | $-20$ |

This table has no time in it, and it already tells the story. With few birds the number goes up fast, and near 120 slowly. At 120 it stands still, though 60 birds arrive and 60 leave in each hour. And if a flock of 160 drops in, the number falls back.

Now let time run, with steps of one hour. In the first hour 60 arrive and none leave: 60 birds. In the second hour 60 arrive and 30 leave: 90 birds.

| Hours after noon | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Steps of one hour | 0 | 60 | 90 | 105 | 112.5 | 116.3 | 118.1 |
| The equation itself | 0 | 47.2 | 75.9 | 93.2 | 103.8 | 110.1 | 114.0 |

The second row comes from a formula of @sec:making-and-losing-at-once. The large step makes the early numbers too high, but it goes to the same level.

::: pitfall pit:f5-03-half-per-hour (A rate of one half per hour is not one half in an hour)
Suppose that no more birds arrive, and 100 are on the field. The rate of loss is 0.5 per hour for each bird. After one hour there are not 50 birds left but about 61. In the first minute the loss is 50 per hour. Half an hour later fewer birds are there, and the loss is only 39 per hour. A rate can even be larger than 1 per hour: when each bird stays for 20 minutes on average, it is 3 per hour.
:::

::: example ex:f5-03-story-to-equation (From a story to an equation)
*The story.* Rain brings 200 litres into a village tank in each day of the wet season. The families take 120 litres in each day. In each day a twentieth of the water that is in the tank seeps out through a crack.

*The equation.* The box is $w$, the water in the tank in litres. The rain comes in total: $+200$. The families take a total: $-120$. The crack depends on the water that is there: $-0.05\,w$. So the change of $w$ in each day is $80 - 0.05\,w$.

*Read it back.* With an empty tank the water rises by 80 litres per day. It stands still when $0.05\,w = 80$, that is at 1,600 litres.
:::

::: check chk:f5-03-read-aloud
Say in words what this equation tells about the number $x$ of snails in a pond: the rate of change of $x$ is $5 + 0.2\,x - 0.3\,x$, with time in weeks. Name the three flows.
:::
