---
title: Exercises
---

A pocket calculator is enough for all problems. Version `1.0` of the sunflower is the model of @tbl:f5-16-parameters, and version `2.0` is the model of @tbl:f5-16-sheet.

::: exercise exr:f5-16-what-is-missing {level=1 kind=context}
A made-up paper on duckweed says: "The number of fronds follows $\mathrm{d}N/\mathrm{d}t = rN(1 - N/K)$ with $r = 0.3$ and $K = 2000$. We solved the equation on a computer. The figure shows the result." The figure has a curve and no numbers on its axes.

1. List what a stranger needs and does not find.
2. Which one of these would you ask for first, and why?
:::

::: exercise exr:f5-16-day-fifty-six {level=1 kind=computation}
Take the curve of 1919 with $H = 254.5$ centimetres, $K = 0.0421$ per day and $t_{1/2} = 34.2$ days.

1. Work out the height on day 56 from @eq:f5-16-paper-curve, step by step.
2. Compare it with the printed 227.01 and with the measured 228.30 centimetres. Which of the two comparisons tests your work, and which one tests the model?
3. Do it once more with the power of e in place of the power of 10. By how much is the height wrong?
:::

::: exercise exr:f5-16-shares-of-455 {level=1 kind=data}
Of 455 models 233 ran as printed, 40 after a repair, 13 with help from the authors, and 169 not at all [@tiwari2021].

1. Check the sum, and work out the four shares in percent.
2. Which share of the models could be run in the end?
3. Among the 169, a parameter was missing in 52, a start value in 44, and the equations did not fit in 36. In 29 models exactly two of these faults came together, and in 2 all three. In how many models did at least one of them occur? Compare with the 70 models without a known reason.
:::

::: exercise exr:f5-16-change-the-unit {level=1 kind=computation}
The growth rate of the sunflower is $r = 0.0969$ per day.

1. Write it per hour.
2. While the plant is small, it grows almost by $\mathrm{d}h/\mathrm{d}t = r h$. How many days does it need to double its height? Use $\ln 2 = 0.693$.
3. Work out the same time from $K = 0.0421$ per day and $\log_{10} 2 = 0.301$. What does the agreement tell you?
:::

::: exercise exr:f5-16-may-i {level=1 kind=context}
Say for each case whether you may do it, and what you must do. Use @tbl:f5-16-licences.

1. You find a program on a web page with no licence. You want to change two lines and publish it.
2. You find a figure under CC BY. You want to translate its labels and print it in a book that is sold.
3. You find a model under CC0. You want to put it into your own larger model.
4. You find a program under a copyleft licence. You want to change it and sell the result without showing the source.
:::

::: exercise exr:f5-16-half-the-week {level=2 kind=computation}
Take version `1.0` of the sunflower: 8.92 centimetres at the start, $r = 0.0969$ per day, $H = 254.5$ centimetres.

1. Go to day 14 in two straight steps of 7 days.
2. Go to day 14 in four straight steps of 3.5 days.
3. The closed formula gives 31.46 centimetres. How large are the two errors, and by which factor did half the step make the error smaller?
4. A stranger reports 24.2 centimetres on day 14. What do you ask?
:::

::: exercise exr:f5-16-near-zero {level=2 kind=derivation}
Let $f(z) = z/(\mathrm{e}^z - 1)$ for $z$ different from zero.

1. Show that $f(-z) = f(z) + z$. Multiply the top and the bottom by $\mathrm{e}^z$.
2. Work out $f(1)$ and $f(-1)$, and check the rule of part 1 with them.
3. A calculator keeps three decimals of $\mathrm{e}^z$. What does it give for $f(0.02)$, and what is the true value to three decimals? How could the rule of part 1 have warned you?
:::

::: exercise exr:f5-16-no-k-on-day-84 {level=2 kind=data}
Reed and Holland found $K$ by solving @eq:f5-16-paper-line for $K$ on each day, with $H = 254.5$ centimetres and $t_{1/2} = 34.2$ days. Then they took the mean of the results, 0.0421 per day [@reed1919].

1. Work out $K$ from the measured heights 36.36 centimetres on day 14, 98.10 on day 28 and 228.30 on day 56.
2. The model says that $K$ is one number. What do you say about your three?
3. The paper has no value for day 84, when the mean height was 254.50 centimetres. Why not?
:::

::: exercise exr:f5-16-four-strangers {level=2 kind=data}
Four strangers run version `2.0` of the sunflower. Each has made one mistake. They report these heights in centimetres.

| Stranger | Day 7 | Day 28 | Day 56 |
| --- | --- | --- | --- |
| your sheet | 20.6 | 94.5 | 228.6 |
| A | 14.8 | 31.3 | 75.6 |
| B | 18.2 | 86.4 | 224.5 |
| C | 20.6 | 93.7 | 223.6 |
| D | 20.2 | 90.0 | 227.3 |

1. Find for each one the mistake. The candidates are: a start at 10 centimetres, the old final height 254.5, straight steps of one day, and a rate that was divided by 2.303.
2. Which day tells the four apart best?
:::

::: exercise exr:f5-16-values-for-duckweed {level=2 kind=computation}
You hand over a made-up model of duckweed: $\mathrm{d}N/\mathrm{d}t = rN(1 - N/K)$ with 20 fronds at the start, $r = 0.3$ per day and $K = 2{,}000$ fronds. The solution is $N(t) = K / \bigl( 1 + 99 \, \mathrm{e}^{-rt} \bigr)$.

1. Work out the rate of change at the start and the number of fronds on days 5, 15 and 40.
2. A stranger uses 0.3 per day for a common logarithm, so that the true $r$ is 0.691. Another uses $K = 2{,}200$. Which of your three days shows which mistake?
3. Choose three check values, and give a reason for each.
:::

::: exercise exr:f5-16-one-figure-enough {level=2 kind=context}
Krishna Tiwari and co-workers counted a model as repeated when one figure of its paper came out [@tiwari2021]. Some papers have six figures from their model.

1. Give a reason for this rule and a reason against it.
2. Write a rule that you would find fair, in one sentence, so that two people would count the same.
:::

::: exercise exr:f5-16-a-week-or-an-afternoon {level=2 kind=estimation}
The team needed about a week for each of the 455 models. Suppose that an author needs one afternoon of four hours to write a sheet with check values.

1. How many years of work are 455 weeks, for one person who works 46 weeks a year?
2. How many weeks of 40 hours are 455 afternoons?
3. By which factor is it cheaper when the authors do it? Which number in your estimate is the least certain?
4. Suppose that ten strangers want to use one model that has no sheet. How does the factor change?
:::

::: exercise exr:f5-16-a-cold-week {level=3 kind=estimation}
Plan the test of @fig:f5-16-one-curve-two-stories. One group of sunflowers gets a cold week that stops the growth, and another group does not. The heights of single plants scatter with a standard deviation of about 44 centimetres at the end of the summer.

1. What is the difference between the two groups at the end, in the story of the size and in the story of the clock, when the pause begins on day 35?
2. The standard error of a difference between two means of $n$ plants each is $44 \sqrt{2/n}$ centimetres. How many plants for each group do you need, if 59 centimetres shall be three standard errors?
3. Work out the loss in the story of the clock for a pause that begins on day 14 and on day 56. Use the heights of version `2.0`: 36.2, 60.6, 228.6 and 242.7 centimetres on days 14, 21, 56 and 63.
4. An early week seems best. Name one reason against it.
5. What do you measure so that a stopped clock does not fool you?
:::

::: exercise exr:f5-16-another-pair {level=3 kind=derivation}
The curve of Gompertz is another S. For the height it reads $h(t) = H \, \mathrm{e}^{-u}$ with $u = \mathrm{e}^{-c\,(t - m)}$, where $c$ and $m$ are constants.

1. Show that $\mathrm{d}u/\mathrm{d}t = -c\,u$, and from this that $\mathrm{d}h/\mathrm{d}t = c\,u\,h$.
2. Put in $u$ as a function of time. Which story is this, size or clock?
3. Show that $u = \ln(H/h)$, and write the rate of change without the time. Which story is this one?
4. With $H = 275.9$ centimetres, $c = 0.0541$ per day and $m = 27.87$ days, the curve has 139.8 centimetres on day 35 and 173.2 on day 42. What do the two stories forecast after a pause from day 35 to day 42?
5. What have you learned about S-curves in general?
:::

::: exercise exr:f5-16-hand-over-your-own {level=3 kind=context}
Take the model that you drew in Chapter 1, What a model is for, or another small one of your own.

1. Fill in the seven lines of @tbl:f5-16-sheet for it.
2. Choose two check values such that each of three likely mistakes changes at least one of them by more than 5 percent. Test it.
3. Give the sheet to somebody who has not seen the model. Stay silent, and write down each question that you hear.
4. Mend the sheet. Which version number does it get?
:::
