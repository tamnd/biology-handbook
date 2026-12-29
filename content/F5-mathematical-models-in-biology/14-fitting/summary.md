---
title: Summary
---

@fig:f5-14-summary holds the chapter in three pictures.

::: figure fig:f5-14-summary {fig=f5-14-summary width=1 alt="Three panels. Panel a: dots, a curve through them and short upright bars for the gaps. Panel b: a valley with its lowest point and a dashed level line that cuts it at two places, with a double arrow between them. Panel c: a round spot and a long narrow band, side by side."}
(a) A fit makes the gaps small. (b) The width of the valley gives the range. (c) A round spot: both parameters are known. A long band: only one combination is.
:::

Model fitting looks for the parameters with the smallest distance between curve and data. Here the distance is the misfit, the sum of the squared gaps (@def:f5-14-model-fitting, @sec:seven-tubes-of-sugar).

For the seven tubes of 1913 the misfit has its lowest point at a top speed of 39.1 and a half point of 17.9. A usual gap is 0.67 (@sec:the-smallest-misfit).

One over the rate against one over the sugar is a straight line, and it stretches the errors of the slow tubes. Fit what you measured (@sec:the-old-straight-line-plot).

The likelihood is the chance of the data that you saw, as a function of the parameters. For counts by the rule of Poisson the best average is the mean. For normal errors of equal size, maximum likelihood is least squares (@def:f5-14-likelihood-function, @sec:the-likelihood-of-what-you-saw).

Keep each value whose $\ln L$ lies at most 1.92 below the top. The range holds only if the model holds (@sec:how-sure-of-a-fitted-number).

Three thin tubes fix the ratio of the two parameters and leave a long valley. Measure next where the ends of the valley disagree most (@sec:the-valley-of-fits).

A total count gives $b - d$ and never the two rates. This is a lack of identifiability. The young counted apart, or the spread of many colonies, bring the second equation (@def:f5-14-identifiability, @sec:births-and-deaths-in-one-count).

The same holds for a level of virus and for the tree of living species (@sec:fitting-across-scales). And a good fit is no proof (@sec:wrong-ideas-about-fitting).

## New terms

| Term | Section |
| --- | --- |
| model fitting | @sec:seven-tubes-of-sugar |
| likelihood function | @sec:the-likelihood-of-what-you-saw |
| maximum likelihood | @sec:the-likelihood-of-what-you-saw |
| identifiability | @sec:births-and-deaths-in-one-count |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $v$ | rate of the enzyme reaction | @sec:seven-tubes-of-sugar |
| $s$ | concentration of sugar | @sec:seven-tubes-of-sugar |
| $V_\mathrm{max}$ | maximal rate of an enzyme reaction | @sec:seven-tubes-of-sugar |
| $K_\mathrm{M}$ | Michaelis constant | @sec:seven-tubes-of-sugar |
| $M$ | misfit, the sum of the squared gaps | @sec:seven-tubes-of-sugar |
| $h$ | share of the maximal rate | @sec:the-smallest-misfit |
| $\sigma$ | standard deviation of one measured rate | @sec:the-smallest-misfit |
| $\mu$ | mean number of cells in a square | @sec:the-likelihood-of-what-you-saw |
| $x$ | number of cells in one square | @sec:the-likelihood-of-what-you-saw |
| $L$ | likelihood of the parameters | @sec:the-likelihood-of-what-you-saw |
| $N$ | number of individuals in a population | @sec:births-and-deaths-in-one-count |
| $b$ | births per head in one unit of time | @sec:births-and-deaths-in-one-count |
| $d$ | deaths per head in one unit of time | @sec:births-and-deaths-in-one-count |
| $W$ | variance of the count over many colonies | @sec:births-and-deaths-in-one-count |

## Recall

The last three questions go back to earlier chapters.

::: check chk:f5-14-recall
1. What three things does a fit need?
2. Why do we square the gaps before we add them?
3. Why does the upside-down plot give a worse fit than the curve?
4. What is held fixed in a likelihood function, and what runs?
5. When is least squares the same as maximum likelihood?
6. How do you get a range of 95 percent from the misfit?
7. What is a valley of fits, and how do you shorten it?
8. Which number does a population have to have so that it stays at rest when each individual has births at the rate $b$ and deaths at the rate $d$? (Chapter 3, Rates of change.)
9. What does $K$ mean in the logistic equation, and what is the growth when $N = K$? (Chapter 4, Limits to growth.)
10. The mean and the variance of a count are both 4. Which rule does this suggest, and what is the standard deviation? (Chapter 12, Small numbers.)
:::
