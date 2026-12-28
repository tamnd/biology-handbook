---
title: Degrees of freedom and the p value
---

A ratio of 23 is large, but to turn any F into a p value you need to know how much F would wobble if the groups were in truth alike. That wobble is set by two counts called degrees of freedom, one for the top of the ratio and one for the bottom. A degree of freedom is the number of values that are free to vary once a mean has been fixed: fixing one mean uses up one of them, which is why each count falls short of the plain number of items by the number of means fixed.

Let $k$ be the number of groups and $n$ the total number of measurements across all the groups. The between-group mean square rests on the $k$ group means, scattered around one grand mean, so it has $k - 1$ degrees of freedom. The within-group mean square rests on the $n$ measurements, scattered around the $k$ group means, so it has $n - k$ degrees of freedom. The two always add to $n - 1$, the degrees of freedom of the whole pooled sample.

::: example ex:f4-13-count-df (The degrees of freedom of the running example)
The running example has $k = 4$ groups and $n = 20$ plants in all. The between-group mean square has $k - 1 = 3$ degrees of freedom, which is why the between-group sum of squares of 175 was divided by 3. The within-group mean square has $n - k = 20 - 4 = 16$ degrees of freedom, which is why the within-group sum of squares of 40 was divided by 16. The two counts add to $3 + 16 = 19$, one less than the twenty plants, as they should.
:::

With the two degrees of freedom in hand, F has a known shape when the groups are in truth alike. That shape is the F distribution, and there is one for each pair of degrees of freedom. @fig:f4-13-f-distribution draws the one for 3 and 16. It starts at zero, rises fast to a hump near 0.3, and trails off in a long tail to the right. The long tail pulls its mean up to near one, which fits the reading of the last section: with no treatment effect, the two spreads are about equal and their ratio is about one. Values far out in the right tail are rare when the groups are alike.

::: figure fig:f4-13-f-distribution {fig=f4-13-f-distribution width=0.9 alt="A curve on axes of the F statistic against how often it falls, for 3 and 16 degrees of freedom. The curve starts at zero, rises fast to a hump near nought point three, then trails off in a long tail to the right, settling near zero by about five. A vertical mark stands at three point two four, the value that cuts off the top five in a hundred, and the small tail area beyond it is shaded. An arrow runs off the right of the scale beside a label reading observed F equals twenty-three, far out in the tail, where the area beyond is tiny."}
The F distribution for 3 and 16 degrees of freedom, the shape F takes when the groups are in truth alike. The shaded tail beyond 3.24 holds five in a hundred of the area. The observed F of 23 lies far off the right of the scale.
:::

The p value is the area of that right tail beyond your F. It is the chance, if the groups were in truth alike, of an F as large as the one you got or larger. A large F sits far out in the tail, cuts off a tiny area, and so gives a small p value. You read the area from a table of the F distribution or from software, entering with the two degrees of freedom.

::: example ex:f4-13-the-p-value (From F to a p value)
For 3 and 16 degrees of freedom, the value that cuts off the top five in a hundred of the F distribution is about 3.24. An F at or above 3.24 would be called significant at the usual level. The running example gave an F of 23, far beyond 3.24 and far out in the tail, so the tail area beyond it is tiny, well under one in a thousand. The four feeds differ by much more than within-group variation can explain, and the result is significant.
:::

::: check chk:f4-13-count-df
A study compares six groups with eight measurements in each, so $k = 6$ and $n = 48$. Give the between-group and the within-group degrees of freedom, and check that they add to $n - 1$.
:::

The F statistic and its two degrees of freedom are reported together, in the form $F$ with the between count and the within count in brackets, then the p value. For the running example you would write that the groups differ, with F of 23 on 3 and 16 degrees of freedom and a p value under one in a thousand. That line says the groups are not all alike. It does not say which feed beat which, and reaching for that is the subject of the last section.
