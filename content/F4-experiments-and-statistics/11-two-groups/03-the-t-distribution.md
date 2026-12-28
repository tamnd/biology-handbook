---
title: The t distribution
---

You have a t. To say how often chance would reach so large a value, you compare it against the curve that t follows when the two groups come from the same source. If you knew the true spread of the measurements, that curve would be the normal bell: the gap between two means, divided by its true noise, scatters in the familiar bell shape. But you do not know the true spread. You estimate it from the same small sample, and the estimate is itself uncertain. That extra uncertainty widens the curve.

Here is why the widening happens. The noise on the bottom of t is built from the sample spreads $s_1$ and $s_2$, and a small sample gives a shaky estimate of spread. Now and then a small sample happens to land tight, so its $s$ comes out too small, the noise comes out too small, and t comes out too large, with no help from any real effect. The normal bell does not allow for this, because it assumes the noise on the bottom is a fixed, known number. The true curve has to carry the risk that the bottom was underestimated, and that risk shows up as fatter tails: large values of t turn up more often than the normal bell would say. The curve that carries this risk is the t distribution.

@fig:f4-11-t-vs-normal shows the t curve against the normal. The t curve sits a little lower in the middle and reaches a little higher in the tails. The gap is wide when the sample is small and narrows as the sample grows, until for a large sample the t curve and the normal bell lie almost on top of each other. The size of the gap is set by one number, the degrees of freedom.

::: figure fig:f4-11-t-vs-normal {fig=f4-11-t-vs-normal width=0.9 alt="Three bell-shaped curves drawn on the same axes, centred on zero, with the horizontal axis marked t from about minus four to four. A solid dark curve is the normal bell, tallest in the middle and with the thinnest tails. A dashed curve for two degrees of freedom sits lower in the middle and has the fattest tails, reaching well above the normal curve out near plus and minus three. A dotted curve for eight degrees of freedom lies between the two, close to the normal in the middle but still a little fatter in the tails. An arrow marked fatter tails points to the curve for two degrees of freedom near three, where it lies well above the normal curve. A key at the top left names the three lines."}
The t curve against the normal bell. For two degrees of freedom the t curve is much lower in the middle and much fatter in the tails. For eight it is close to the normal but still heavier in the tails. As the degrees of freedom grow the t curve rises to meet the normal. The fatter tails are why a small sample needs a larger t to reach the same level of surprise.
:::

::: definition def:f4-11-degrees-of-freedom (Degrees of freedom)
The degrees of freedom count how many independent pieces of information the data give for estimating the spread, after the means have been worked out. Each mean you fix uses up one piece, because once the mean and all but one of the values are known, the last value is fixed too. A single group of $n$ measurements has $n - 1$ degrees of freedom for its spread. Two groups, each giving up one to its own mean, have

$$ n_1 + n_2 - 2 $$

degrees of freedom when the spreads are pooled. The more degrees of freedom, the surer the estimate of spread, and the closer the t curve sits to the normal bell.
:::

The degrees of freedom are the amount of data behind the noise, and the t curve is a whole family of curves, one for each value of them. With few degrees of freedom the spread estimate is shaky, the tails are fat, and a large t is not as surprising as it looks. With many, the spread estimate is firm, the tails are thin, and the curve is the normal bell in all but name. This is the formal reason small samples demand caution: the same t means less when it rests on less data.

Welch's form, which keeps the two spreads apart, does not use the plain count above. Because it mixes two spread estimates of possibly different size, it uses an adjusted number of degrees of freedom that falls between the degrees of freedom of the smaller group and the pooled total, worked out from how the two spreads and sizes combine. You will not often compute it by hand; a table or a program gives it. The rule to carry away is the one the plain count already shows: the adjusted degrees of freedom are smaller when the two groups spread so differently, and smaller degrees of freedom mean fatter tails and a stiffer test. When the two groups match in spread and size, the adjusted number returns to the pooled count above.

::: check chk:f4-11-why-fatter
A friend argues that the curve for t should be the plain normal bell, since the mean of many measurements is bell-shaped. Why is the t curve fatter in the tails than the normal bell when the sample is small?
:::
