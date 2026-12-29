---
title: A good fit and a wrong forecast
---

A model with three boxes makes a hump-shaped curve. Real outbreaks make hump-shaped curves too. How much does it mean when the two agree? Two outbreaks give the answer, one sad and one mild.

In the winter of 1905 to 1906 there was plague in Bombay, as in each winter for years. Week by week the city counted its dead. Kermack and McKendrick took these counts, laid a smooth curve from a simplified form of their equations over them, and the curve followed the weeks closely [@kermack1927]. The picture has been in textbooks ever since. But plague in Bombay came back each year in the same season, from 1897 to at least 1911, and it lived in rats and their fleas as well as in people. In 2012 Nicolas Bacaër showed that the fit needs values that make no sense for the city. The wave ended each year with the season, and not because the people who could catch the disease had run low [@bacaer2012]. The curve was right and the reason was wrong.

## The school

Now to the 763 boys. We have the number of boys in bed on each of 14 days [@outbreaks2019]. Take $N = 763$. Let the computer turn $\beta$ and $\gamma$ until the curve for $I$ passes as near to the dots as it can. @fig:f5-10-school-fit (a) shows the result.

::: figure fig:f5-10-school-fit {fig=f5-10-school-fit width=1 alt="Panel a: boys in bed on 14 days as dots: 3, 8, 26, 76, 225, 298, 258, 233, 189, 128, 68, 29, 14, 4. A curve of the model runs close to them, with a top of about 300 on day 5 to 6. Panel b: two bars for boys ever ill. The count is 512 of 763 and the model gives 747."}
(a) Boys in bed (dots, read from a printed graph) and the best curve of the model (line). (b) The number of boys who were ever ill: the count, and what the same curve says.
:::

On a typical day the curve is 16 boys away from the count: a good fit. The best values are $\beta = \qty{1.8}{d^{-1}}$ and $\gamma = \qty{0.46}{d^{-1}}$, so $R_0 = 3.9$, and a boy is ill for 2.2 days. Others who fitted the same dots found values not far away, for example an $R_0$ of 3.2, with a range from 2.7 to 3.9 [@grinsztajn2021].

It would be easy to stop here. But we have a second number, one that the fit has not seen: 512 boys were ill. What does the model say?

::: example ex:f5-10-school-size (The same model, asked a second question)
For $R_0 = 3.9$ the equation $z = 1 - e^{-R_0 z}$ gives $z = 0.979$. That is $0.979 \times 763 = 747$ boys. The school counted 512, a share of $512/763 = 0.67$.

Now turn the question round. Which $R_0$ belongs to a share of 0.67? From $1 - z = e^{-R_0 z}$ follows $R_0 = -\ln(1 - z)/z$, and with the share of the school this is

$$ -\frac{\ln(1 - 0.671)}{0.671} = 1.66. $$

With 1.66 and the same $\gamma$, the peak would come on day 17 with 71 boys in bed. In the school it came on day 5 with 298.
:::

So the bed curve needs $R_0$ near 4, and the final count needs 1.66. No single value does both: a good fit, and a wrong forecast.

## What is wrong?

Go back to the assumptions, one by one.

*The dots do not show the box $I$.* The model counts boys who can infect others. The dots count boys in bed. A boy may infect others before he goes to bed, and in bed he meets nearly nobody. The 512 boys filled 1,559 bed days in all, which is three days for each boy, and not 2.2.

*Some boys may have been safe.* If a part of the school was immune before the term began, there were fewer boys to infect, and the rest could go down fast. A study of 2024 took both ideas in. It gave the disease a silent stage, let the boys go to bed after they had begun to infect others, and allowed some immunity at the start. Then curve and count agree, with about 249 boys immune at the start. The authors also show that a model without this step always comes out near 100 percent [@avilov2024].

It is a better guess, and still a guess. The 249 were not measured. They come out of a fit, like the 2.2 days before. A blood test of the boys in the first week of January could have settled it, and nobody took one.

::: lab lab:f5-10-school-ledger (The ledger of the school) {kind=data data=school-influenza-1978 minutes=45}
*Question.* What can you learn from two columns of counts, and what not? You need a pocket calculator.

*Your prediction.* The second column counts boys who were up but not yet well. On which day do you expect its top, compared with the top of the first?

| Day | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| In bed | 3 | 8 | 26 | 76 | 225 | 298 | 258 | 233 | 189 | 128 | 68 | 29 | 14 | 4 |
| Convalescent | 0 | 0 | 0 | 0 | 9 | 17 | 105 | 162 | 176 | 166 | 150 | 85 | 47 | 20 |

1. Divide each number in bed by the one before, from day 1 to day 5. Are the factors equal, as in a steady doubling?
2. Add up the row of the boys in bed. Divide by 512. What does the result mean?
3. Take the last six days, from day 8 on, and divide each number by the one before. Without new cases the model would give the same factor each day. Does it?
4. Compare your factors of step 3 with $e^{-0.46} = 0.63$, the factor of the fitted $\gamma$ without new cases.

*What could be wrong.* The counts were read from a printed graph, so each can be off by a few boys. A boy counts on each day in bed, so the sum of the row does not count boys.

*Next.* Name one measurement that you would add, and what each result of it would tell you.
:::

::: check chk:f5-10-lab-days
Give your results for steps 2 and 3 of @lab:f5-10-school-ledger. Which of the two speaks against the simple model?
:::

::: check chk:f5-10-second-number
Why is the count of 512 a harder test for the model than one more day of boys in bed?
:::
