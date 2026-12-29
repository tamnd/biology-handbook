---
title: Two-year cycles and chaos
---

The common whitlowgrass (*Erophila verna*) is a small plant with white flowers that lives for less than a year. Ewa Symonides and co-workers counted it in the field for seven years. The numbers ran in a cycle of two years: many, few, many, few. The authors traced this to the crowd: a full year was followed by a thin one [@symonides1986].

The crowded rule does the same. For $\lambda = 3.3$ the cobweb of @fig:f5-02-cobweb-repels ended on a closed box. Check it with a calculator: $688 + 2.3 \times 688 \times 0.312 = 1182$, and $1182 - 2.3 \times 1182 \times 0.182 = 687$. No weather makes this cycle. The crowd of one year makes the emptiness of the next.

## Turn one knob

Raise $\lambda$ further and look at the numbers after a long run (@fig:f5-02-route-to-chaos).

- Up to $\lambda = 3$ the number settles at $K$.
- From 3 to about 3.45 it runs in a cycle of two years.
- Then comes a cycle of four years, at $\lambda = 3.5$ with the values 1,225, 536, 1,158 and 701. Cycles of eight, sixteen and more follow at ever smaller steps of $\lambda$.
- At about 3.57 the doubling has come to its end [@may1976]. For most values above it that you try, the numbers never repeat. Between them lie narrow windows with cycles again.

::: figure fig:f5-02-route-to-chaos {fig=f5-02-route-to-chaos width=1 alt="Four graphs of the number of plants against 30 years. Panel a, factor 2.6: the dots climb from 100 and settle at 1,000. Panel b, factor 3.3: they jump between two values. Panel c, factor 3.5: they repeat four values. Panel d, factor 3.9: they jump between about 130 and 1,310 with no pattern that repeats."}
One rule, four values of $\lambda$, each from 100 plants with $K = 1000$. Each dot is a year of the model. The thin lines only guide the eye.
:::

## Two starts, one plant apart

Take $\lambda = 3.9$ and run it twice, once from 500 plants and once from 501. The table gives the numbers of both runs, rounded to whole plants.

| Year | 0 | 2 | 4 | 6 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| First run | 500 | 426 | 692 | 132 | 1,185 | 550 | 1,268 | 283 |
| Second run | 501 | 422 | 704 | 138 | 1,209 | 478 | 1,201 | 500 |

For eight years the two runs look like one. In year 11 one meadow is thin and the other is not. The gap of one plant has grown to more than 200. No die was thrown, and the same start gives the same run each time.

::: definition def:f5-02-deterministic-chaos (Deterministic chaos) {lean="none: a description for this book; the volume of Mathematics 3.0 on dynamical systems gives an exact one"}
**Deterministic chaos** is a behaviour of a rule that has no chance in it. Its numbers stay between bounds, never settle into a cycle, and move apart from two starts that are as close as you like.
:::

*Deterministic* means that the state now fixes the next state. *Between bounds* shuts out plain growth, where two starts also move apart. Math 3.0, Volume N10, treats this family with proofs.

No count is exact. With $\lambda = 3.9$ a small error grows on average by a factor of about 1.6 in a year. If you count ten times better, you win about five more years of forecast. May drew two lessons from this. A row of counts that looks wild need not come from wild weather or bad counting. And even when a rule is known exactly, a forecast for a far year may be impossible [@may1976].

## Is it out there?

Do populations do it? May's paper has a graph of 28 populations of insects. The 24 from the field tend to lie where a population settles, and the 4 from laboratories tend to swing or worse [@may1976]. A later study took 172 series of counts from nature. It found evidence of chaos in more than 30 percent, most often in plankton and insects and least in birds and mammals. With models of one number, such as ours, it found chaos in fewer than 10 percent [@rogers2022]. So the answer depends on the species and on the tool too.

::: lab lab:f5-02-cobweb-by-hand (Two cobwebs with a pocket calculator) {kind=activity kit=kitchen hazard=0 minutes=60 days=1 replicates=2 people=none control="the same two starts with a growth factor of 2.6, for which the gap should shrink"}
*Question.* After how many years do two runs from 500 and 501 plants differ by more than 100?

*Your prediction.* Write down how many years you expect for $\lambda = 2.6$ and for $\lambda = 3.8$, or "never".

*You need.* Kit 0, the kitchen: a pocket calculator, squared paper, a ruler and two pencils.

*Steps.*

1. Let $K = 1000$. Compute next year's number for $\lambda = 3.8$ from 0, 200, 400, 600, 800, 1,000, 1,200 and 1,357 plants. Draw the curve and the diagonal.
2. Walk ten steps on the cobweb from 500, with the ruler only. Read the numbers from the axis.
3. Now compute 15 steps from 500 with the calculator. Keep all digits. Do the same from 501.
4. Write the gap between the two runs for each year in a third column.
5. *Control.* Do steps 3 and 4 again with $\lambda = 2.6$.

*From numbers to a graph.* Plot the size of the gap against the year for both $\lambda$. Mark the first year with a gap above 100. In our own run with $\lambda = 3.8$ it was year 14.

*What could be wrong.* The ruler makes a small error in each step, and for $\lambda = 3.8$ the web enlarges it. In which year does step 2 leave step 3?
:::

::: check chk:f5-02-chaos-or-chance
Two students run the same rule from 500 plants and get different numbers in year 40. One of them says that chaos has chance in it. What else can explain the difference?
:::
