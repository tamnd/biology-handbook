---
title: The deviation and the variance
---

Start with the distance of each measurement from the mean. For a measurement $x$ and a mean $\bar{x}$, this distance is the deviation, $x - \bar{x}$. It is positive for a measurement above the mean and negative for one below. Take the five leaves again, 8, 9, 10, 11, 12, with mean $\bar{x} = \qty{10}{cm}$. The deviations are $-2$, $-1$, $0$, $+1$, $+2$ centimetres. A leaf two centimetres short of the mean has a deviation of \qty{-2}{cm}, a leaf two centimetres long has a deviation of \qty{+2}{cm}, and the leaf at the mean has a deviation of zero.

Now you want one number that sums up how large these deviations are. The first idea, to add them up, fails at once. The deviations of the five leaves add to $-2 - 1 + 0 + 1 + 2 = 0$. This is not bad luck. The deviations always add to zero, for any set of numbers, because the mean sits exactly at their balance point: the pull of the measurements below it cancels the pull of those above. So the plain sum of deviations tells you nothing about the spread, because it is always zero. You need to stop the positive and negative deviations from cancelling.

The fix is to square each deviation before you add. A square is never negative, so squaring turns every deviation, up or down, into a positive contribution, and they no longer cancel. For the five leaves the squared deviations are $4$, $1$, $0$, $1$, $4$, in square centimetres, and they add to $10$. A measurement far from the mean, up or down, adds a large square; a measurement near the mean adds a small one; the measurement at the mean adds nothing. The sum of squared deviations is large for a varied group and small for a tight one, which is just what you want.

::: check chk:f4-07-deviations-sum
Work out the five deviations for these masses in grams: 18, 19, 20, 21, 22. Show that they add to zero, and say in one sentence why that had to happen.
:::

To make a fair summary you divide the sum of squares by the number of measurements, so that a group of fifty leaves is not made to look more varied than a group of five just because it has more terms to add. This mean squared deviation is the variance, written $s^2$. For the five leaves,

$$ s^2 = \frac{4 + 1 + 0 + 1 + 4}{4} = \frac{10}{4} = \qty{2.5}{cm^2}. $$

Look at the divisor. You might expect to divide by five, the number of leaves, to get a plain average of the five squares. The rule divides instead by $n - 1$, one less than the number of measurements, here by four. The reason is that the deviations are measured from the mean of the same five leaves, not from some separate known value. The mean is tuned to those five numbers, so it sits a little closer to them than the true average of all leaves would, which makes the squared deviations come out a little small. Dividing by $n - 1$ rather than $n$ corrects for this and gives a variance that does not run low on average. For a large sample the difference between $n$ and $n - 1$ is slight; for a small one it matters, and dividing by $n - 1$ is the honest choice. The proof that this correction is right belongs to math3:P2, and here you take it as a rule.

::: definition def:f4-07-variance (The variance)
The **variance** of a sample of $n$ measurements is the sum of the squared deviations from the mean, divided by $n - 1$:
$$ s^2 = \frac{1}{n - 1} \sum (x - \bar{x})^2. $$
It is large for a varied group and small for a tight one, and it is never negative.
:::

The variance does the job of summing up the spread, with every measurement having its say, and it never cancels to zero. It has one awkward feature: its units are the square of the units of the data. The leaves were measured in centimetres, so their variance is in square centimetres, \qty{2.5}{cm^2}. A spread reported in square centimetres is hard to picture, because the leaves themselves are not areas. That awkwardness is what the next section clears away, by taking the square root and coming back to centimetres.

::: check chk:f4-07-variance-units
A set of body masses is measured in grams, and their variance is worked out. In what units is the variance? Explain why this makes the variance hard to compare directly with a mass.
:::
