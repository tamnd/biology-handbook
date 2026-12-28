---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For each one, ask: is this a question about the spread of the data or the spread of the mean, and does the sample size change the answer?

::: exercise exr:f4-08-spread-or-mean {level=1 kind=context}
For each question, say whether the standard deviation or the standard error answers it.

1. How much do the individual beetles vary in length?
2. How far is my sample mean likely to sit from the true mean?
3. Will measuring more beetles make this number smaller?
:::

::: exercise exr:f4-08-compute-se {level=1 kind=computation}
A sample of 64 seeds has a mean mass of \qty{25}{mg} and a standard deviation of \qty{8}{mg}.

1. Work out the standard error of the mean.
2. How large a sample would halve the standard error?
3. Give the 95 percent confidence interval for the mean, using a multiplier of 2.0.
:::

::: exercise exr:f4-08-root-n {level=1 kind=computation}
A study has a standard error of \qty{4}{g} from a sample of 25.

1. What is the standard deviation of the data?
2. What would the standard error be from a sample of 100 of the same data?
3. By what factor must the sample grow to cut the standard error from \qty{4}{g} to \qty{1}{g}?
:::

::: exercise exr:f4-08-read-interval {level=2 kind=context}
A paper reports a mean leaf area of \qty{30}{cm^2}, 95 percent confidence interval \qty{28}{cm^2} to \qty{32}{cm^2}.

1. State, in correct words, what the interval claims.
2. A reader says there is a 95 percent chance the true mean is between \qty{28}{cm^2} and \qty{32}{cm^2}. Explain what is wrong.
3. Another reader says a repeat study is 95 percent sure to give a mean between \qty{28}{cm^2} and \qty{32}{cm^2}. Explain what is wrong with this one too.
:::

::: exercise exr:f4-08-widen-narrow {level=2 kind=context}
A 95 percent confidence interval for a mean comes out wider than you hoped.

1. Name three things that each make the interval wider, and for each say which part of the formula it acts through.
2. Which of the three can you change after the data are in, and which only before?
3. A colleague suggests reporting a 90 percent interval instead to make it narrower. Is this honest? Say why or why not.
:::

::: exercise exr:f4-08-name-the-bar {level=2 kind=data}
A figure shows two groups, control and treated, each a dot with a bar, and the caption says only mean plus or minus error.

1. List the three things the bar could be.
2. For the treated group, the dot is at \qty{50}{} and the bar reaches to \qty{54}{}. Give the length of the bar, and say why that one number is not enough to judge how sure the result is.
3. Rewrite the caption so a reader can read the figure, inventing the one missing fact.
:::

::: exercise exr:f4-08-pseudo-se {level=2 kind=context}
A team measures the same hormone in the blood of 3 mice, taking 100 readings from each mouse, and reports a standard error worked out from all 300 readings.

1. What is the number of independent units here, and what did the team use instead?
2. Explain why their standard error is far too small.
3. Describe how they should have worked out the standard error of the mean hormone level across mice.
:::

::: exercise exr:f4-08-two-studies {level=3 kind=data}
Two studies measure the mean nitrogen content of leaves on a hill. Study A measures 16 leaves and reports a mean of 2.0 percent with a standard deviation of 0.8 percent. Study B measures 400 leaves and reports a mean of 2.1 percent with a standard deviation of 0.8 percent.

1. Work out the standard error and the 95 percent confidence interval for each study, using a multiplier of 2.0.
2. The two means differ by 0.1 percent. Using the intervals, say whether the two studies disagree about the true mean.
3. A reader says Study B found more varied leaves because it has a longer standard deviation bar. Is that right? Explain what the equal standard deviations and the unequal standard errors each tell you.
:::

::: exercise exr:f4-08-design-interval {level=3 kind=context}
You plan to measure the mean height of a kind of grass in a field and want the 95 percent confidence interval to reach no more than \qty{1}{cm} either side of the mean. A pilot of 10 plants gives a standard deviation of \qty{5}{cm}.

1. Using a multiplier of 2.0, work out the standard error you need, then the sample size that gives it.
2. Say what you have had to assume about the pilot standard deviation, and how a larger true spread would change your answer.
3. Describe one practical limit that might stop you reaching the sample size, and what you would report if you could not.
:::
