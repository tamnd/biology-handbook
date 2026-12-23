---
title: The geometric mean
---

You have a low and a high for each factor, and the multiplication wants one number for each. Which single number best stands for a low of 20 and a high of 80? The obvious answer, the ordinary average, is wrong for a guess, and seeing why is the heart of this chapter. The ordinary average of 20 and 80 is 50. But think in ratios, as a guess must. From 20 up to 50 is a factor of 2.5; from 50 up to 80 is a factor of 1.6. So 50 is not in the middle at all: it sits much closer to the high than to the low when you measure by ratio, which is the only honest way to measure a rough guess. The number that sits truly between them, the same factor above the low as below the high, is the geometric mean.

::: definition def:f1-03-geometric-mean (Geometric mean)
The **geometric mean** of two positive numbers, a low $a$ and a high $b$, is the square root of their product, written $\sqrt{a \times b}$. It is the single value that lies the same factor above the low as below the high: if the geometric mean is $g$, then $g / a$ equals $b / g$. For numbers that span powers of ten, as a low guess and a high guess do, it is the honest middle, where the ordinary average $(a + b)/2$ is not.
:::

For the twig, with a low of 20 and a high of 80, the geometric mean is the working number you will multiply.

::: estimate est:f1-03-geometric-mean (The middle of a low and a high)
The geometric mean of the low, 20, and the high, 80, is
$$ N = \sqrt{20 \times 80} = 40. $$
Check that 40 is the true middle by ratio: from 20 up to 40 is a factor of 2, and from 40 up to 80 is a factor of 2, the same both ways. The ordinary average, 50, fails this test, sitting a factor of 2.5 above the low but only 1.6 below the high. So 40, not 50, is the number to carry forward for this factor.
:::

@fig:f1-03-geometric-mean puts the two kinds of average on one scale, drawn by ratio. The geometric mean sits in the middle of the band; the ordinary average is pulled towards the high end, because the ordinary average listens to the size of the numbers and a guess cares only about their ratio.

::: figure fig:f1-03-geometric-mean {fig=f1-03-geometric-mean width=0.85 alt="A scale drawn by ratio, so equal spacings are equal factors, marked at 20, 40 and 80. A band runs from the low at 20 to the high at 80. The geometric mean, 40, sits exactly in the middle of the band, with a factor of two to each side marked by equal arrows. The ordinary average, 50, is marked to the right of 40, nearer the high end, labelled pulled towards the high."}
The two middles of a low and a high. On a scale by ratio, the geometric mean of 20 and 80 sits dead centre at 40, a factor of two from each end. The ordinary average, 50, sits off centre, nearer the high. For a guess, which cares about ratios, the geometric mean is the honest middle.
:::

The reason is clearest on a scale of powers of ten, the ladder of Chapter 1. There the geometric mean is the plain midpoint.

::: remark rem:f1-03-log-midpoint (The geometric mean on a log scale)
On a logarithmic scale, where a number is placed by its power of ten, the geometric mean of a low and a high sits exactly halfway between them. This is a short piece of mathematics:
$$ \log \sqrt{a \times b} = \tfrac{1}{2}(\log a + \log b), $$
and the right side is the ordinary midpoint of the two logarithms. So taking the geometric mean of two numbers is the same act as taking the ordinary average of their positions on the ladder of sizes. The book's formal companion states and proves this as a small theorem; here it is enough to see that the geometric mean is the natural middle whenever a quantity is placed by its order of magnitude.
:::

This answers the second Predict question. For a low of 10 and a high of 1000, the honest single number is not the ordinary average, 505, which is pulled right up to the high. It is the geometric mean, $\sqrt{10 \times 1000} = 100$, which sits a factor of ten above the low and a factor of ten below the high, the plain midpoint of the three rungs 10, 100 and 1000. Whenever your low and high are a few factors apart, reach for the geometric mean, and your working number will be the one an honest reader would also choose.

::: check chk:f1-03-gmean-vs-mean
Your low guess is 2 and your high guess is 200. Work out both the ordinary average and the geometric mean. Which lies the same factor from each end, and by what factor?
:::

::: check chk:f1-03-log-midpoint
Explain, using the idea of the ladder of sizes from Chapter 1, why taking the geometric mean of a low and a high is the same as standing halfway between them on the ladder.
:::
