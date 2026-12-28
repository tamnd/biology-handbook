---
title: Exercises
---

One star means a short problem, and three stars mean a small project. For each one, ask: what does the scatter plot look like, which number measures how tight the link is and which measures how large, and does the question stay inside the range of the data?

::: exercise exr:f4-14-read-scatter {level=1 kind=data}
For each pair of measurements, say whether the scatter plot climbs, falls, or shows no clear tilt, and give a rough strength in words.

1. The length and the mass of a set of fish of one species.
2. The air temperature and the time a person's home heating stays on each day.
3. The number tag painted on a cricket's back and the number of chirps it makes.
:::

::: exercise exr:f4-14-sign-of-r {level=1 kind=context}
Four scatter plots have correlations of $r = 0.95$, $r = -0.6$, $r = 0.1$ and $r = -1$.

1. Which plot has the points lying exactly on a falling straight line?
2. Which plot is closest to a shapeless cloud with no straight-line tilt?
3. Put the four in order from the tightest link to the loosest, ignoring the sign.
:::

::: exercise exr:f4-14-slope-meaning {level=1 kind=context}
A least-squares line of leaf mass in grams against leaf length in centimetres, fitted across one tree, has a slope of $0.4$ and an intercept of $-1$.

1. Say in one sentence what the slope of $0.4$ means in the units of the data.
2. Say what the line predicts for the mass of a leaf 10 centimetres long.
3. Say why the intercept of $-1$ gram is not a mass you could measure.
:::

::: exercise exr:f4-14-line-predict {level=1 kind=computation}
A regression line of a bird's mass in grams against the day of its life is $\hat{y} = 3 + 4 x$.

1. What mass does the line predict on day 2?
2. What mass does the line predict on day 5?
3. What mass does the line predict on day 10?
:::

::: exercise exr:f4-14-range {level=1 kind=context}
The cricket line $\hat{y} = -2 + 2 x$ was fitted to evenings from 14 to 22 degrees Celsius.

1. Which of these temperatures lie inside the range of the data: 15, 22, 5, 30?
2. Say which of the four predictions you would trust and which you would not.
3. Say in one sentence why the line gives an answer even at a temperature no one measured.
:::

::: exercise exr:f4-14-compute-r {level=2 kind=computation}
Five seedlings give these pairs of water in millilitres for each day and height in centimetres: (1, 4), (2, 7), (3, 8), (4, 12) and (5, 14).

1. Find the two means, then the deviations of each measurement from its mean.
2. Form the sum of the squared deviations of each measurement and the sum of the products of the paired deviations.
3. Work out the correlation coefficient, and say in one sentence what it tells you.
:::

::: exercise exr:f4-14-fit-line {level=2 kind=computation}
Use the same five seedlings as in the last problem: (1, 4), (2, 7), (3, 8), (4, 12) and (5, 14).

1. Work out the slope of the least-squares line from the sums you already formed.
2. Work out the intercept.
3. Write the line and say what the slope means in the units of the data.
:::

::: exercise exr:f4-14-residuals {level=2 kind=computation}
For the seedling line $\hat{y} = 1.5 + 2.5 x$ fitted to the pairs (1, 4), (2, 7), (3, 8), (4, 12) and (5, 14):

1. Work out the fitted value the line gives at each of the five water amounts.
2. Work out the gap between each measured height and the fitted value.
3. Add the five gaps, and say what their sum should be for a least-squares line.
:::

::: exercise exr:f4-14-estimate-slope {level=2 kind=estimation}
A scatter plot of a lizard's running speed in metres for each second against its body temperature in degrees Celsius shows a tight climbing cloud. At 20 degrees the cloud sits near 0.5 metres for each second, and at 35 degrees it sits near 2.0.

1. Estimate the slope of the line in metres for each second for each degree.
2. Estimate the intercept by reading the line back to 0 degrees.
3. Say whether you would trust the intercept as a real running speed, and why.
:::

::: exercise exr:f4-14-lurking {level=2 kind=context}
In a sample of people of all ages, the amount of grey hair goes together with the risk of a heart attack.

1. Name a lurking variable that could drive both.
2. Say why the correlation is no evidence that grey hair raises the risk.
3. Say what study would be needed to test whether anything about grey hair itself matters.
:::

::: exercise exr:f4-14-interpret-report {level=2 kind=context}
A news report says: people who drink more coffee live longer, so coffee lengthens life. The claim rests on a survey that measured coffee drinking and age at death, with nothing changed on purpose.

1. Say what the survey can and cannot show.
2. Name two lurking variables that could drive both coffee drinking and length of life.
3. Say what the report should have written in place of the word lengthens.
:::

::: exercise exr:f4-14-curve {level=2 kind=data}
An enzyme works slowly when cold, fastest at about 40 degrees, and slowly again when hot. A student measures its rate from 10 to 70 degrees, and the rate falls after the peak by about as much as it rose before it. The student computes the correlation across the whole range and gets $r$ near zero.

1. Say why the correlation is near zero even though rate and temperature are closely linked.
2. Say what the student should have drawn before computing $r$.
3. Say what a correlation near zero does and does not rule out.
:::

::: exercise exr:f4-14-slope-correlation {level=3 kind=derivation}
The slope of the least-squares line can be written two ways: $b = \sum (x_i - \bar{x})(y_i - \bar{y}) / \sum (x_i - \bar{x})^2$ and $b = r \, s_y / s_x$, where $s_x$ and $s_y$ are the two standard deviations.

1. Using the definition of $r$ and of the standard deviation from Chapter 7, show that the two forms agree.
2. From the second form, say why the slope and the correlation always share a sign.
3. Say what the slope would be if $r = 0$, and what that means for the line.
:::

::: exercise exr:f4-14-through-means {level=3 kind=derivation}
The intercept of the least-squares line is $a = \bar{y} - b \bar{x}$.

1. Put $x = \bar{x}$ into the line $\hat{y} = a + b x$ and simplify.
2. State in words the point the line always passes through.
3. Say why that makes the mean of the first measurement a safe place to read the line.
:::

::: exercise exr:f4-14-critique {level=3 kind=context}
Find a claim in the news, on a label or in a paper that reads a cause from a correlation between two measurements that no one changed on purpose.

1. Name the two measurements and the direction of the reported link.
2. Name at least one lurking variable that could drive both.
3. Describe the experiment that would be needed to test the claim of cause, with its control and the one thing changed.
:::

::: exercise exr:f4-14-own-data {level=3 kind=data}
Gather your own set of paired measurements on at least eight individuals: the length and the width of leaves from one tree, the height and the arm span of people who agree to be measured, or the mass and the price of pieces of fruit.

1. Draw a scatter plot with the first measurement along the bottom and the second up the side, and read its direction, form and strength by eye.
2. Work out the correlation coefficient and the least-squares line, and mark the line on your plot.
3. Say in one or two sentences what the slope means in your units, name the range you fitted, and name one lurking variable you cannot rule out.
:::
