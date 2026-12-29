---
title: Fewer animals from better plans
---

In 2009 Carol Kilkenny and co-workers read 271 papers about studies with rats, mice and monkeys, paid for with public money in Britain and the United States. Only 12 of 100 papers said that chance had decided which animal went into which group. Of 48 papers read more closely, not one explained why it had used that many animals [@kilkenny2009]. This section shows how to find the number before the study.

## Partners from one litter

After six weeks the mean mass of the lit mice is compared with that of the dark mice. The mice within a group differ too, and this noise is measured by the variance. Let $\sigma^2$ be the variance of the mass in each group. With n mice in each group, each mean has the variance $\sigma^2/n$, and the difference of the two means has the sum of both:
$$ \operatorname{Var}(D_{\text{ind}}) = \frac{2\sigma^2}{n}. $$

To make it small you can raise n, and use more animals. Or you can take away some of the noise. Much of the difference between mice comes from their litters: other genes, another mother, a crowded or an empty nest. Volume F4, Chapter 11 put two mice from the same litter to work as a pair, one in each group, and compared them with each other. The noise that they share drops out.

How alike two mice of a litter are is measured by their correlation r (Volume F4, Chapter 14). It is 0 when they are no more alike than strangers, and close to 1 when they are nearly the same.

::: proposition prop:f11-08-partners-save-animals (Partners save animals)
Take n pairs, with one member of each pair in each group. Let each value have the variance $\sigma^2$, let the two members of a pair have the correlation r, with $0 \le r < 1$, and let different pairs be independent. Then the difference of the two means has the variance
$$ \operatorname{Var}(D_{\text{pair}}) = \frac{2\sigma^2}{n}\,(1-r). $$
So partners reach the variance of a study with n independent animals in each group with $(1-r)\,n$ animals in each group.
:::

::: proof
Let $x_i$ and $y_i$ be the values of the two members of pair i, and let $d_i = x_i - y_i$. The variance of a difference is the sum of the two variances minus twice the covariance. The covariance of the partners is $r\sigma^2$, so
$$ \operatorname{Var}(d_i) = \sigma^2 + \sigma^2 - 2r\sigma^2 = 2\sigma^2(1-r). $$
The difference of the two means is the mean of the n values $d_i$. The pairs are independent, so the variance of this mean is one n-th of the variance of one $d_i$, which is the first claim. For the second claim take m pairs. Their variance is $2\sigma^2(1-r)/m$. It equals $2\sigma^2/n$ when $m = (1-r)\,n$.
:::

@fig:f11-08-partners shows the rule.

::: figure fig:f11-08-partners {fig=f11-08-partners width=1 alt="Panel a: from each of four nests one mouse goes up to a lit shelf and one down to a dark shelf; a coin decides which. Panel b: the animals needed in place of 40 fall in a straight line from 40 at r = 0 to 0 at r = 1. Dots: 32 at 0.2, 24 at 0.4, 16 at 0.6, 8 at 0.8."}
(a) One mouse of each pair goes to each group, and a coin decides which. (b) The more alike the partners are, the fewer animals give the same precision.
:::

::: example ex:f11-08-forty-to-sixteen (Precision for the forty mice)
The plan has $n = 20$ mice in each group. Take $r = 0.6$ for litter mates. This number is assumed, and a real team would look for it in earlier studies. The same precision needs $m = (1 - 0.6) \cdot 20 = 8$ mice in each group, which is 16 mice in place of 40.
:::

::: check chk:f11-08-partner-sums
(a) A plan needs 30 independent animals in each group. How many are needed with partners and r = 0.5? (b) What would r = 0 mean, and what would the partners save then?
:::

::: simulation sim:f11-08-sample (Forty mice or sixteen) {sim=sample}
The program `sample` plans a study with two groups of invented mice, one of them treated. When $n$ independent mice are in each group, the variance of the difference of the means is $2v/n$. Here $v$ is the variance of one value. When each treated mouse has a litter mate as partner in the other group, it is $2v(1 - r)/n$, with the correlation $r$ between litter mates. For $r = 0.6$ a plan with 40 mice in each group becomes a plan with 16. For $r = 0$, 0.2, 0.4 and 0.8 it needs 40, 32, 24 and 8. Over 100,000 invented studies the variance stayed within 0.9 percent of the formula. A study with too few mice wastes all of them. With 4, 8, 16 and 32 independent mice in each group it finds a true effect of one standard deviation in 22, 46, 78 and 98 of 100 studies. With partners and $r = 0.6$ this is 34, 77, 99 and over 99.

*What it leaves out.* Nobody knows $r$ before the study, and with $r = 0$ partners save nothing. Few pairs also have a price, because the test must learn the spread from them. By the formula 5 pairs are as precise as 12.5 independent mice in each group. But they find the effect in 48 of 100 studies, and 12 independent mice in each group find it in 65. It takes 7 pairs to do as well. The program cannot decide whether a study is worth the life of any animal.

*What to change.* In the folder `sims`, run `go run ./F11/sample -r 0.8`. By the formula 8 pairs now replace 40 independent mice in each group, and the test needs 10. Then run it with `-effect 0.5`, an effect that is half as large. Before you look, say what happens to the chance that 16 independent mice in each group find it.
:::

## What eight pairs cannot do

The proposition speaks of the variance and of nothing else. A test needs one thing more: it must learn from the data how large the noise is. Two groups of twenty mice tell it that with 38 degrees of freedom (Volume F4, Chapter 11), and eight pairs with only 7. Suppose that the lamp changes the mass by one standard deviation, and that the test may give a false alarm 5 times in 100. Then the chance to find the change is this:

| In each group | Independent mice | Partners with r = 0.6 |
| --- | --- | --- |
| 4 | 22 of 100 | 34 of 100 |
| 8 | 46 of 100 | 77 of 100 |
| 10 | 56 of 100 | 88 of 100 |
| 20 | 87 of 100 | more than 99 of 100 |

Eight pairs are a little worse than twenty and twenty, and ten pairs are as good. So the honest answer to the second line of the form is twenty mice in all, and not sixteen.

Partners do not always help. If litter mates turn out to be hardly alike, pairs are a little worse than loose groups, and a pair is lost when one of the two falls ill. The opposite mistake is to put a whole litter into *one* group. Then five sisters count for little more than one mouse. So a plan must count litters [@valiquette2023].

## Too few is not kind

Look at the first row of the table. A team is fond of animals and uses four mice in each group. In 78 of 100 such studies the paper says "no effect was seen", though it was there. A study with too few animals to answer its question has not saved animals. It has wasted all of them. *Reduction means the smallest number that can answer.*

When a small study does find something, it often finds too much, because only a lucky large difference passes the test. Katherine Button and co-workers wrote about this in 2013 under the title "Power failure: why small sample size undermines the reliability of neuroscience" [@button2013].

::: check chk:f11-08-who-saved
Team A uses 6 mice where 20 are needed. Team B uses 40 where 20 are needed. How many mice has each one used for nothing?
:::

In 2010 Kilkenny and co-workers printed the ARRIVE guidelines, a list of what a paper about animals has to say: how many, why so many, and who went into which group [@kilkenny2010]. Did it help? Kaitlyn Hair and co-workers tested the list itself. Chance divided 1,689 manuscripts at one journal. For one half the authors had to fill in the list. In the end *no* paper in either group had everything. Of the single points about 37 of 100 were met without the list and about 40 with it [@hair2019]. In 2020 the authors made the list shorter, with ten points that come first [@perciedusert2020].

The mathematics cannot tell you that a mouse may be used. It tells you that, if mice are used, twenty who might have been in this study need not be.
