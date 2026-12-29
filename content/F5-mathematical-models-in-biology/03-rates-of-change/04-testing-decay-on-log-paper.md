---
title: Testing decay on log paper
---

Alcohol and caffeine often stand on the same table, and both leave the blood in the end. Do they leave by the same law? You need a test in which the wrong law looks wrong.

## Equal shares or equal amounts

Compare two rules with made-up numbers. Both start at 8 units. Under the first, half of what is there goes in each two hours. Under the second, two units go in each two hours, whatever is there.

| Hour | 0 | 2 | 4 | 6 | 8 |
|---|---|---|---|---|---|
| Equal shares | 8 | 4 | 2 | 1 | 0.5 |
| Equal amounts | 8 | 6 | 4 | 2 | 0 |

The first row falls by the same factor in each step, the second by the same difference. The rate of change is $-g\,c$ in the first and $-m$ in the second.

Now use step 3 of the derivation in @sec:caffeine-fades-in-equal-shares. Under equal shares, $\ln(c/c_0) = -g\,t$. This is a straight line in $t$ with the slope $-g$. So plot the logarithm of the concentration against time, or use paper with a logarithmic scale on its upright axis. On such paper equal shares give a straight line, and equal amounts give a line that bends down (@fig:f5-03-two-rules). On ordinary paper it is the other way round.

::: figure fig:f5-03-two-rules {fig=f5-03-two-rules width=1 alt="Two graphs of the same made-up numbers against hours. Panel a, ordinary axis: equal amounts is a straight dashed line from 8 at the start to 0 at 8 hours; equal shares is a solid curve through 8, 4, 2, 1 and 0.5 that flattens. Panel b, logarithmic axis: equal shares is a straight solid line; equal amounts is a dashed curve that bends down and falls off the graph near 8 hours."}
Two rules on two kinds of paper, with made-up numbers. (a) On an ordinary axis, equal amounts give the straight line. (b) On a logarithmic axis, equal shares give it.
:::

::: example ex:f5-03-read-the-slope (Read the rate from two points)
On logarithmic paper the concentrations of a substance lie on a straight line. You read $c_1 = \qty{3.0}{mg/L}$ at $t_1 = \qty{2.0}{h}$ and $c_2 = \qty{1.0}{mg/L}$ at $t_2 = \qty{8.0}{h}$. The rate is the fall of the logarithm over the time between the points:
$$ g = \frac{\ln (c_1 / c_2)}{t_2 - t_1} = \qty{0.183}{1/h}. $$
The half-life is $t_{1/2} = \ln 2/g = \qty{3.79}{h}$.

*A check.* Six hours are a little more than one and a half half-lives. One half-life takes 3.0 to 1.5, two take it to 0.75, and 1.0 lies between.
:::

## A second test: change the start

The law of equal shares makes another prediction. In @eq:f5-03-decay-solution, a double start doubles each later value. So take curves from different starts and divide each by its start. They must fall on one another. Under equal amounts they do not: a double start takes twice as long.

::: evidence ev:f5-03-caffeine-scales (Does the body remove caffeine by equal shares?)
*Question.* Is the rate of loss of caffeine the same for each molecule, whatever amount is in the blood?

*Method.* R. Newton and co-workers gave caffeine to six healthy volunteers, on different days, in four amounts. The largest was 15 times the smallest. They measured the concentration in the blood plasma and in saliva over time [@newton1981].

*Control.* Each person was compared with the same person at another amount.

*Result.* When each curve was divided by its amount, the curves lay on one another. The authors conclude that the body handles caffeine by equal shares in this range.

*Rules out.* A loss of equal amounts is ruled out for this range. It would make the large amounts last many times longer than the small ones.

*Open.* The fit is not perfect. The mean rate of loss went from 0.163 per hour at the smallest amount to 0.098 per hour at the largest. So the single number $g$ is a good first description and not the whole truth.
:::

Alcohol is the other case. The enzyme that breaks it down is full after a small amount, and then it works at its full speed whether much waits or little. In most people the concentration falls by 10 to 20 milligrams in 100 millilitres in each hour, nearly the same amount from hour to hour. Only at the end, below about 20 milligrams in 100 millilitres, does the fall go over into equal shares [@jones2010]. Chapter 6, Binding and enzymes, has one equation that holds both ends and the bend between them.

## What a straight line does not prove

A straight line on logarithmic paper says that the fall goes by equal shares over the time that you measured. It does not say why.

A line that is not straight tells you where the story is too simple. If the first points lie below the line, the substance was still coming in. If the line is steep at first and then flatter, the substance probably sits in two places. Then you draw two boxes. And do not trust the last points too much: when only a little is left, a small error of the instrument jumps far from the line.

::: check chk:f5-03-which-paper
Someone shows you a straight falling line on ordinary paper. Is this decay by equal shares or by equal amounts? What will the line look like on logarithmic paper?
:::
