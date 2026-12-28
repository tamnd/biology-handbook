---
title: Beyond the data
---

A fitted line is drawn across the full width of a plot, and it does not stop at the last point. The pencil runs on past the edge, and so does the temptation to read it there. The cricket line, $\hat{y} = -2 + 2 x$, was fitted to evenings from 14 to 22 degrees. Nothing in the five points speaks for 2 degrees or 40 degrees. Yet the line gives an answer at any temperature you care to put in, and the answer looks as firm as the ones inside the range. It is not.

Push the line to the cold end and it breaks at once. At 0 degrees it predicts $\hat{y} = -2 + 2 \times 0 = -2$ chirps, a count below zero, which no cricket can make. Well before 0 degrees the cricket stops chirping, so the true relationship bends down to zero and flattens, while the straight line runs on into negative numbers. Push the line to the hot end and it breaks the other way: it predicts ever more chirps, but above some temperature the cricket slows, then dies, and the chirp rate falls. The straight line is a fair picture of the data between 14 and 22 degrees and a false one outside.

::: definition def:f4-14-extrapolation (Extrapolation)
**Extrapolation** is the reading of a fitted line outside the range of the data it was fitted to. The line is only known to hold where the points are. Beyond the smallest and the largest value of the first measurement, the straight-line form is a guess, and a biological relationship that looks straight over a short range often bends over a longer one.
:::

The reason the guess is unsafe is that a straight line is almost never the true shape of a biological relationship over a wide range. Growth slows as a body nears its full size. A rate rises with temperature, then falls when the heat harms the animal. A dose helps up to a point, then does nothing more, then harms. Over a narrow range each of these looks straight, and a line fits well, which is why the line works inside the data. Stretch the same line across a wide range and it keeps rising when the real relationship has turned, so the prediction drifts further from the truth the further out you read.

::: example ex:f4-14-read-out (Reading the line too far)
The cricket line fits the evenings from 14 to 22 degrees, where it predicts chirp rates from $\hat{y} = -2 + 2 \times 14 = 26$ to $\hat{y} = -2 + 2 \times 22 = 42$, close to the counts. Read it at 35 degrees and it predicts $\hat{y} = -2 + 2 \times 35 = 68$ chirps in 15 seconds. No one measured the cricket near 35 degrees, and nothing in the five pairs says that the climb goes on that far. So the 68 comes from the formula and not from the data. The honest report gives the range the line was fitted to and reads the line only inside it.
:::

@fig:f4-14-extrapolation draws the line solid across the five points and dashed beyond them, with the dashed part running below zero at the cold end and climbing far past any count in the data at the hot end. The solid part is the result; the dashed part is the warning. The plain rule is to mark the range of the data and to read the line only between the smallest and the largest value you measured.

::: figure fig:f4-14-extrapolation {fig=f4-14-extrapolation width=0.9 alt="A scatter plot of chirps against temperature over a wide range, from zero to thirty-six degrees. The five measured points sit between fourteen and twenty-two degrees, and the fitted line is drawn solid across that stretch. Beyond the points the line is dashed: to the cold side it falls below zero chirps near zero degrees, a count no cricket can make; to the hot side it climbs to about seventy chirps, far past any count in the data. A faint level line marks zero chirps, and the band of the measured range is shaded. The solid part fits the data and the dashed part is the warning."}
The same line, solid over the shaded range of the data and dashed outside it. At 0 degrees the dashed part stands below zero chirps, and at 35 degrees it stands at 68. Neither number was measured, and the first is impossible.
:::

::: check chk:f4-14-extrapolate
A line fitted to the heights of children from ages 5 to 10 gives a slope of about 6 centimetres for each year. A reader uses it to predict the height at age 40. Say what is wrong with that use, and what the true height-against-age curve does after the teens that the line does not.
:::

These two warnings, the one of the last section and the one of this, share a root. A line is a summary, and a summary is safe only for the data it summarises and the question it was built for. Read inside the range, and claim togetherness rather than cause, and the line of this chapter is a sound tool. Read past the edge, or read a cause into it, and the same line misleads. The honest report of Chapter 16 will ask you to say both things plainly: the range you fitted, and whether you are claiming a link or a cause.
