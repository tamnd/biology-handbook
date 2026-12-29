---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives no numbers for the cell, take $g = 0.5$ per hour, $K_\mathrm{half} = 100$ copies and the exponent 2. All such numbers are made up. A pocket calculator is enough.

::: exercise exr:f5-07-name-the-sign {level=1 kind=context}
Give the sign of each loop, and say in one sentence what a small push does.

1. Protein A blocks the gene of B, B blocks the gene of C, and C blocks the gene of A.
2. Ice reflects sunlight. Less light warms the ground less, and cold ground keeps more ice.
3. A full stomach stops hunger, and hunger makes you eat.
:::

::: exercise exr:f5-07-mean-of-two {level=1 kind=computation}
A flask has bacteria of two kinds. A full one has 5,000 units of an enzyme and an empty one has 10. A quarter of the bacteria are full.

1. What is the mean?
2. How many bacteria of 100 have an amount near this mean?
:::

::: exercise exr:f5-07-table-to-states {level=1 kind=data}
For a new cell without a signal, somebody has calculated this table.

| Copies | 20 | 50 | 100 | 200 | 300 |
| --- | --- | --- | --- | --- | --- |
| Made in an hour | 5.8 | 30 | 75 | 120 | 135 |
| Lost in an hour | 10 | 25 | 50 | 100 | 150 |

1. Between which columns do the states of rest lie? Which one is stable?
2. Is there one more state of rest that the table does not show?
:::

::: exercise exr:f5-07-one-in-a-thousand {level=1 kind=estimation}
A bacterium has 10,000 copies of a protein that is never broken down. It stops making the protein and divides ten times. About how many of the first copies does one descendant have? After how many divisions is there about one?
:::

::: exercise exr:f5-07-follow-the-history {level=1 kind=context}
A cell with the weak loop of @sec:the-way-up-is-not-the-way-down goes on at a signal of 7.2 and off at 2.4. It starts off, and it rests at each signal. The signals are 1, 5, 8, 5, 2, 5, in this order. Write *on* or *off* below each. Which signal appears with both answers?
:::

::: exercise exr:f5-07-induced-lose {level=2 kind=data}
At the maintenance concentration, full bacteria need 2.38 hours for a doubling. Empty bacteria without TMG need 2.17 hours [@novick1957].

1. In 2.17 hours the empty ones double. By which factor do the full ones grow in this time?
2. A flask starts with both kinds. By how many percent does the ratio of full to empty fall in 2.17 hours?
3. The authors found that the enzyme of a mixed flask fell by about 7 percent per generation. After 14 generations 37 percent of the first level was left. Do these two numbers agree? Did any bacterium go off?
:::

::: exercise exr:f5-07-steep-start {level=2 kind=data}
With little TMG the enzyme of a flask of empty bacteria rose along a straight line. The slopes, as a share of the full level per generation, were as follows [@novick1957].

| TMG in micromoles per litre | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- |
| Slope per generation | 0.0051 | 0.0143 | 0.0437 | 0.0874 |

1. By which factor does the slope grow from 7 to 10, and by which factor the TMG?
2. What does the slope count, if each bacterium is full or empty?
3. Is a slope that grows so fast a proof that single bacteria jump?
:::

::: exercise exr:f5-07-ceiling-145 {level=2 kind=computation}
A cell has the ceiling $k = 145$ copies per hour and no signal.

1. Calculate $q$ and the states of rest. Which are stable?
2. Check the largest one in the equation of the model.
3. A signal lifts an empty cell to 45 copies and stops. Where does the cell end? Would a cell with $k = 125$ end in the same way?
:::

::: exercise exr:f5-07-faster-growth {level=2 kind=estimation}
A cell with $k = 125$ copies per hour is on. The only loss of the protein is by growth, so $g = \ln 2$ divided by the time of a doubling.

1. Which time of a doubling belongs to $g = 0.5$ per hour?
2. Better food comes, and the cell doubles in 50 minutes. All other numbers stay. Does it keep its memory?
3. Which assumption in this problem would you check first in a real cell?
:::

::: exercise exr:f5-07-hour-by-hour {level=2 kind=computation}
Take the cell with $k = 125$ copies per hour, without a signal. Go in steps of one hour: new number = old number + making less loss, with the rates at the old number. Make three steps from 40 copies and three from 60. Round to one decimal place. What do the two rows show, and why does one hour count as a coarse step?
:::

::: exercise exr:f5-07-test-for-memory {level=2 kind=context}
A paper reports that cells of the liver go on making an enzyme for two days after a drug has been taken away. Design a test that tells a memory held by a loop from a slow fading of the drug or of the enzyme. Say what you measure, what your control is, and which result would speak against a loop.
:::

::: exercise exr:f5-07-where-the-fold-starts {level=3 kind=derivation}
In the text the curve of the signal against the copies has a fold only if $q$ is above 1.54. Write $s = g\,K_\mathrm{half}\,\bigl(u - q\,u^2/(1 + u^2)\bigr)$.

1. Take the derivative by $u$. Which condition on $q$ makes it negative somewhere?
2. Find the $u$ at which $2u/(1 + u^2)^2$ is greatest, and get the number.
:::

::: exercise exr:f5-07-sharper-bend {level=3 kind=derivation}
Replace the exponent 2 by a number $n > 1$. Show that a cell without a signal has an on state only if $q \ge n/(n - 1)^{(n - 1)/n}$. Test $n = 2$. Calculate the bound for $n = 4$. What happens as $n$ comes close to 1, and how does this fit the table for single copies?
:::

::: exercise exr:f5-07-unequal-sides {level=3 kind=computation}
In the toggle switch, leave the ceiling of protein 1 so that $q_1 = 2.5$, and raise the one of protein 2. In half points the lines are $u = q_1/(1 + v^2)$ and $v = q_2/(1 + u^2)$. Draw both lines on squared paper for $q_2 = 2.5$ and for $q_2 = 4$, with ten points each. Count the crossings. What has become of the state in which protein 1 leads, and what has this to do with the sixth version of Gardner and co-workers?
:::

::: exercise exr:f5-07-sort-the-eggs {level=3 kind=data}
You have a tank of eggs that ripen, and a cheap test that says for one egg "on" or "off". You may use 200 eggs.

1. Plan how to find out how much the thresholds of the eggs differ from one another.
2. Your test takes the life of the egg. Why can you never find the threshold of a single egg with it?
3. A colleague fits the exponent of the Hill curve to the group and gets 1.2, and says that the eggs are not switches. Write an answer of three sentences.
:::
