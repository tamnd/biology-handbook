---
title: The least-squares line
---

The correlation says the cricket points sit almost on a line, but it does not give the line. For that you need the one straight line that runs closest to the cloud, so that you can read a chirp rate off a temperature and say how much the chirp rate changes for each degree. Many lines pass near the points. You want the single best one, and best needs a plain meaning before you can find it.

Fix a line and read off, for each temperature you measured, the chirp rate the line predicts. The gap between the chirp rate you counted and the chirp rate the line predicts is the error the line makes at that point, measured up and down, the vertical distance from the point to the line. A line that sits close to the cloud makes small gaps; a line that sits far makes large ones. To weigh a line by its gaps, square each gap, so that gaps above and below the line both count as positive and a large gap counts for much more than a small one, then add the squares. The best line is the one whose squared gaps add to the least.

::: definition def:f4-14-least-squares (The least-squares line)
The method of **least squares** fits a straight line to a scatter of points by choosing the line whose summed squared vertical gaps from the points are as small as can be. The fitted value $\hat{y}$ for a given $x$ is the height of the line there, $\hat{y} = a + b x$, where $b$ is the slope and $a$ the intercept. The gap $y - \hat{y}$ between a measured value and the fitted value is the error the line makes at that point.
:::

The line this method gives is the **regression line**, and its slope and intercept come straight from the sums you already formed for the correlation. The slope is the sum of the paired products divided by the sum of the squared deviations of the first measurement, and the intercept then fixes the height so that the line passes through the point of the two means. In symbols,
$$ b = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sum (x_i - \bar{x})^2}, \qquad a = \bar{y} - b \bar{x}. $$
The slope can also be read as the correlation scaled by the two spreads, $b = r \, s_y / s_x$, where $s_x$ and $s_y$ are the standard deviations of the two measurements. This shows that the sign of the slope and the sign of the correlation always agree: a climbing cloud has both positive, a falling cloud has both negative.

::: example ex:f4-14-fit-line (The line for the cricket data)
The sums are already in hand from the correlation: $\sum (x_i - \bar{x})(y_i - \bar{y}) = 80$ and $\sum (x_i - \bar{x})^2 = 40$. So the slope is $b = 80 / 40 = 2$ chirps for each degree. The means are $\bar{x} = 18$ and $\bar{y} = 34$, so the intercept is $a = 34 - 2 \times 18 = -2$ chirps. The regression line is $\hat{y} = -2 + 2 x$. At the mean temperature of 18 degrees it predicts $\hat{y} = -2 + 2 \times 18 = 34$ chirps, which is the mean chirp rate, so the line passes through the point of the two means, as it must.
:::

@fig:f4-14-least-squares draws the line through the five points, with a short vertical bar to show each gap the line leaves. The fitted values are 26, 30, 34, 38 and 42 chirps, so the gaps are $0, 1, -1, -1, 1$. They are small, they fall on both sides, and they add to zero, which is the mark of a line that fits. Read the slope in the units of the data: a slope of 2 means that each extra degree of air temperature goes with about 2 more chirps in 15 seconds. That one number is what the line adds to the correlation. The correlation said the link was tight; the slope says how large it is, in chirps for each degree.

::: figure fig:f4-14-least-squares {fig=f4-14-least-squares width=0.9 alt="A scatter plot of the five cricket points on axes of chirps against temperature, with the fitted straight line drawn through them. The point at fourteen degrees lies on the line. From each of the other four a short vertical bar runs to the line, one chirp long, marking the gap between the counted chirp rate and the rate the line predicts. Two of the points sit above the line and two sit below it, the mark of a line that fits. The line rises by two chirps for each degree."}
The least-squares line through the five evenings. The coolest evening sits on the line, and each of the other four misses it by one chirp. No other straight line gives a smaller sum of squared gaps than this one, which gives 4.
:::

::: check chk:f4-14-slope-units
A regression line of resting heart rate in beats for each minute against body mass in kilograms, fitted across mammals of 10 to 60 kilograms, has a slope of $-0.9$. Say in one sentence what that slope means in the units of the data, and say what the minus sign tells you about the direction of the link.
:::

The intercept needs more care than the slope. Here it is $-2$ chirps, the chirp rate the line predicts at 0 degrees. A cricket cannot make $-2$ chirps, and in truth it falls silent long before 0 degrees. The intercept is the height of the line where the first measurement is zero, and when zero sits far outside the data, as 0 degrees does here, the intercept is a number that pins the line, not a chirp rate anyone could measure. That gap between what the line says and what is real at the edges is the subject of the last section.
