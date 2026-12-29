---
title: How sure of a fitted number?
---

One square of yeast had five cells. From this square you would say "about five on average". Would you bet your wages on it? The table of the last section showed that 3 and 8 are not absurd. After 400 squares you would bet on 4.7.

An honest fit comes with a range: *keep each value of the parameter that explains the data nearly as well as the best one*. But what is "nearly"?

## How far down the hill?

Draw $\ln L$ against the parameter. It is a hill, and the best value is at the top. A value a little beside the top has a slightly lower $\ln L$. We keep all values down to a certain drop.

Take the bell curve to find the drop. For a normal curve, 95 percent lies within 1.96 standard deviations of the middle (Volume F4). There the exponent is $-1.96^2/2 = -1.92$. So the rule is: keep each value whose $\ln L$ lies at most 1.92 below the top. In a long run of experiments such a range catches the true value about 95 times in 100. This is a [[confidence-interval>]] of 95 percent. For a few data the 95 is only near, and Math 3.0, Volume P7, has the theorem behind it.

::: example ex:f5-14-yeast-interval (400 squares of yeast)
Is an average of 4.5 still in? For $n = 400$ and $T = 1872$, @eq:f5-14-log-likelihood gives the drop from the top at 4.68:

$$ -400\,(4.5 - 4.68) + 1872\,\ln\frac{4.5}{4.68} = 72.0 - 73.4 = -1.4 . $$

This is less than 1.92 below the top, so 4.5 stays in. For 4.4 the same sum gives $-3.5$, and 4.4 is out. The borders lie at 4.47 and 4.90.
:::

How does the range shrink with work? Do the same for one square, for the 20 squares of the first row and for all 400 [@student1907]:

| Squares | Cells | Best average | Range |
| --- | --- | --- | --- |
| 1 | 5 | 5.0 | 1.8 to 10.8 |
| 20 | 91 | 4.55 | 3.7 to 5.6 |
| 400 | 1,872 | 4.68 | 4.47 to 4.90 |

From 20 to 400 squares the work is 20 times as much, and the range is about 4.5 times as narrow. That is the root of 20. To halve a range you need four times the data.

## The range of the half point

For the tubes, @eq:f5-14-normal-likelihood turns the drop into a rise. If $\ln L$ may fall by 1.92, then the misfit may rise by $2\sigma^2 \times 1.92 = 3.84\,\sigma^2$. With $\sigma^2 = 0.452$ from @ex:f5-14-average-gap this is 1.73. So the bar stands at $2.26 + 1.73 = 3.99$.

Go back to the table of @sec:the-smallest-misfit. Half points of 17, 18 and 19 lie under the bar. The values 16 and 20, with 4.05 and 4.10, lie barely over it. A fine search finds the borders at 16.0 and 19.9 (@fig:f5-14-interval).

::: figure fig:f5-14-interval {fig=f5-14-interval width=1 alt="Panel a: a hill, the log likelihood against the average from 4.2 to 5.2, with its top at 4.68. A dashed level line lies 1.92 below the top, and two dotted lines lead down from the hill to 4.47 and 4.90. Panel b: a valley, the misfit against the half point from 14 to 22, with its lowest point at 17.9. A dashed level line at 3.99 cuts it, and two dotted lines lead down to 16.0 and 19.9."}
The same rule twice. (a) Yeast in 400 squares: keep what lies at most 1.92 below the top. (b) Invertase in seven tubes: keep what lies at most $3.84\,\sigma^2$ above the bottom. Data from [@student1907; @michaelis1913].
:::

Now look back at @sec:the-old-straight-line-plot. There 10,000 made-up experiments gave half points from 16.0 to 19.9. Two roads lead to the same range. The one asks which values explain *these* data nearly as well. The other asks how far the best value jumps when the experiment is done again.

One step was a little bold. We took $\sigma$ from the same seven tubes, and five gaps do not fix it well. The table of $t$ in Volume F4 allows for this and widens the range to 15.5 to 20.6.

## A test between experiments

If the half point belongs to the enzyme, then another experiment with the same enzyme should agree within the ranges.

::: evidence ev:f5-14-same-enzyme (Does the half point belong to the enzyme?)
*Question.* Does the fitted half point describe the enzyme, or only the tubes in front of us?

*Method.* The three series of @rem:f5-14-three-series, at 25 °C and with two amounts of enzyme [@michaelis1913]. We fit each by least squares, without the thickest tube in series 2 and 4, and take each range with its own $\sigma$.

*Control.* The amount of enzyme changes, so the top speed must differ. It checks that the fit can see a difference.

*Result.* The half points are 17.9 (16.0 to 19.9), 17.8 (15.3 to 20.7) and 20.6 (14.6 to 27.8). The three ranges overlap, and 18 lies in all of them. The top speeds are 39, 80 and 40.

*Rules out.* It rules out that the half point follows the amount of enzyme.

*Open.* Two points were left out, because the rate falls in thick sugar and the law cannot fall. The paper gives no repeats, so the size of the errors comes from the gaps. An error that all series share, such as a wrong thermometer, stays hidden.
:::

## What the range does not say

The range answers one question: which values of the parameter agree with these data, *if the model and the errors are as we said*?

Fit experiment 4 with its thickest tube and the best half point is 14.0. Without the tube it is 20.6. No range from inside the model warns you of that. You see it in the gaps: do they jump about zero, or do they follow a pattern? Chapter 15, Criticism, begins there.

::: remark rem:f5-14-reporting (How to report a fit)
Give the model, the best numbers with units, the range and how you found it. Say how many data points it used, and what you left out and why. Add a drawing of the curve over the points. "Half point \qty{17.9}{mmol/L}, 95 percent range 16.0 to 19.9, seven tubes, least squares, none left out."
:::

::: check chk:f5-14-is-it-in
The misfit for a half point of 15 is 6.70. Is 15 inside the range of 95 percent? How far is $\ln L$ below its top there? Use $\sigma^2 = 0.452$.
:::

::: check chk:f5-14-half-the-range
A student counts 100 squares and finds a range of width 0.85 for the average. How many squares does it take to bring the width down to about 0.2?
:::
