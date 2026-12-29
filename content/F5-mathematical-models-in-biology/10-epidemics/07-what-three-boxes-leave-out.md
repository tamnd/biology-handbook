---
title: What three boxes leave out
---

In the notebooks of English doctors measles had a rhythm. A year with many cases, a year with few, a year with many. In 1959 the reports came to 540,000, in 1960 to 159,000, in 1961 to 764,000. Look for the rhythm in @fig:f5-10-measles-waves.

::: figure fig:f5-10-measles-waves {fig=f5-10-measles-waves width=1 alt="Dots for the notifications of measles in England and Wales each year from 1940 to 2000, in thousands. From 1950 to 1967 high and low years take turns, between 147 and 764. A line marks the vaccine of 1968. After it the dots lie between 42 and 307 and sink with the years. A second line marks the MMR vaccine of 1988. From 1989 on all dots lie below 27."}
Measles in England and Wales, reported cases per year [@ukhsameasles]. A report is the view of a doctor and not a test, and many cases were never reported. Follow the dots of the 1950s: up in odd years, down in even ones.
:::

Our model cannot do this. In three boxes an outbreak comes once and is over, because nothing ever fills the box $S$ again. In a country something does. Children are born, and each of them starts in $S$. After a large outbreak $S$ lies far below the threshold, and measles nearly vanishes. Births fill the box, for a year and more, until $S$ is above the threshold again. Then the next wave comes. The rhythm needs two more things. Schools bring children together during term and send them apart in the holidays, and this keeps the swing going [@keeling1997]. The number of births sets the beat: more births can turn a two-year rhythm into a yearly one, and vaccination, which acts like fewer births, breaks the rhythm up [@earn2000].

So one arrow more, births into $S$, and one rate that changes with the season, and the three boxes begin to sing in two-year time. The data show a pattern, and you ask which assumption forbids it. That is how a model gets better.

## The list of the mice and the tigers

Chapter 1, What a model is for, asked of each wrong assumption whether it is a mouse or a tiger: small enough to live with, or not. The answer depends on the question.

| The model assumes | In real outbreaks | What it changes |
| --- | --- | --- |
| Everybody meets everybody | People meet their family, class and street | Most often fewer are reached; places with little immunity can still have an outbreak |
| You infect others at once | There is a silent stage first | The wave comes later and grows more slowly; the final size stays [@ma2006] |
| A fixed share recovers each day | Most people are ill for about the same time | The shape of the curve; the final size stays [@ma2006] |
| Nobody changes what they do | Ill people stay at home, others keep away | $\beta$ falls during the outbreak |
| The recovered stay safe | Protection fades, or the germ changes | The disease can return or stay |
| Nobody is born | Births refill $S$ | Waves come back, as with measles |
| Numbers follow an average | A case is one person with luck, good or bad | A small beginning can die out by chance |

The last row is easy to test with a coin. An outbreak begins with *one* ill person, and one person is no average. They may recover before they have passed anything on. A small program, written for this chapter, played the start of an outbreak 4,000 times, with $R_0 = 2$, one ill person and chance in each step. In about half of the games the disease died out after a few cases. The equation, which knows only averages, sees an outbreak each time. Chapter 12, Small numbers, tells you how such a program works, and @exr:f5-10-luck gives you the exact chance.

::: check chk:f5-10-mouse-or-tiger
You want to know the final size of an outbreak in one school. Take two rows of the table and say for each whether it is a mouse or a tiger for this question.
:::
