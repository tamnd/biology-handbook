---
title: Rivals that fit as well
---

Imagine that you stand beside Carlson at the seventh reading. You have the amounts from hour 0 to hour 6, and the last one is 174.6 units. Somebody asks: "How much will there be in the end?" You fit a curve, and it goes through the dots so well that a pencil line covers the miss. Would you name a number?

## Four curves through seven dots

Let us try it with four curves. Each has its constants chosen so that it misses the seven dots by as little as possible.

- **No limit.** Growth at a constant rate, two constants.
- **Logistic.** The solution of the last section, three constants.
- **The curve of Gompertz.** Benjamin Gompertz made it in 1825 for another purpose, the number of people alive at each age [@gompertz1825]. As a rule of growth it says that growth for each individual falls with the *logarithm* of the amount:
$$ \frac{dN}{dt} = k\,N \ln \frac{K}{N}. $$ {#eq:f5-04-gompertz}
- **The sum under a bell.** Growth per hour first rises and then falls along the bell curve of Volume F4. No story of births and crowding stands behind it. It has three constants.

| Curve | Mean miss, hours 0 to 6 | Foretold for hour 9 | Foretold for hour 18 | Ceiling |
|---|---|---|---|---|
| No limit | 2.7 | 670 | 36,300 | none |
| Logistic | 1.8 | 417 | 653 | 657 |
| Sum under a bell | 1.9 | 523 | 3,946 | 7,706 |
| Gompertz | 1.9 | 537 | 6,061 | 255,000 |
| *Measured* | | *441.0* | *661.8* | |

Look at the second column of the table and then at the last one. Three curves miss by the same small amount, and their ceilings are 657, 7,706 and 255,000. @fig:f5-04-three-rivals carries them on. Here the logistic curve turns out right. But at hour 6 nothing in the numbers told you to choose it.

::: figure fig:f5-04-three-rivals {fig=f5-04-three-rivals width=1 alt="Two graphs. Panel a, hours 0 to 6: three curves lie on top of each other through seven filled dots, from 9.6 to 174.6. Panel b, hours 0 to 18, up to 1,000 units: the same seven dots and twelve hollow ones that level off near 660. The full curve, logistic, bends and levels off with the hollow dots at 653. The dashed curve, sum under a bell, and the dotted curve, Gompertz, go on up and leave the graph between hour 10 and hour 12."}
Three curves fitted to the first seven readings only. (a) In these hours the eye cannot tell them apart. (b) The same three curves carried on to hour 18. The hollow dots are the readings that the curves have not seen.
:::

::: evidence ev:f5-04-early-rivals (Can early data choose the curve and the ceiling?)
*Question.* Do the readings before the bend show which curve is right and where growth will stop?

*Method.* We fitted three curves with three constants each to the first seven readings of Carlson's yeast [@pearl1925], by least squares. Then we carried them on to hour 18. The computation is ours.

*Control.* The same three curves, fitted to all 19 readings.

*Result.* On seven readings the mean misses are 1.8, 1.9 and 1.9 units, and the ceilings differ by a factor of almost 400. On all 19 readings the misses are 3.2 units for the logistic curve, 6.1 for the sum under a bell and 14.5 for Gompertz. The ceilings are then 663, 658 and 689.

*Rules out.* That a small miss on early data gives a safe ceiling.

*Open.* On the whole run the logistic curve wins, for this one flask. Another flask or another microbe may favour another curve.
:::

Data past the bend fix the ceiling, and they begin to tell the rivals apart. Before the bend these are nearly the same curve, since each of them is growth that slows a little from hour to hour. Two or more sets of constants that fit equally well are a problem of [[identifiability>]], and Chapter 14, Fitting, returns to it.

## A fit is not a proof

In 1940 the mathematician Willy Feller looked at the evidence for the logistic law. Raymond Pearl and others had shown curve after curve that fitted. Feller took the same kinds of data and fitted other S-shaped curves with three constants. They did equally well, although they rest on other ideas about the biology [@feller1940]. A list of good fits, however long, then supports none of them against the others.

::: principle prin:f5-04-fit-not-proof (A good fit does not prove a model) {scope="models compared by their fit to one set of data; the weaker the test, the more rivals pass it" evidence=ev:f5-04-early-rivals}
That a model fits the data shows that it may be right. It counts as support only where a rival model would have failed. Look for the measurement on which the rivals differ.
:::

Feller also said where to look. Change the conditions, and see whether the curve moves as the story behind it says.

## Change the conditions

Oscar Richards did this with yeast in 1928. If something in the flask stops growth, then growth should go on when the liquid is changed again and again.

::: evidence ev:f5-04-fresh-medium (Does yeast stop when its liquid stays fresh?)
*Question.* Is the ceiling a property of the yeast or of the liquid around it?

*Method.* Richards grew yeast in a liquid that was kept nearly the same by fresh supply [@richards1928]. We could read the summary of the article and not its tables.

*Control.* Yeast in liquid that was not changed.

*Result.* In the unchanged liquid growth slowed down when the waste of the yeast, mainly alcohol, had built up, from about 1 milligram of yeast in each cubic centimetre. In the fresh liquid the yeast went on at a constant rate. Richards called this growth "potentially unlimited".

*Rules out.* A fixed number at which yeast stops by itself.

*Open.* Fresh liquid takes waste away and brings food at the same time. The summary says that waste comes first. To tell the two apart you would add alcohol without taking food.
:::

This is worth more than ten fitted curves. It says what the bracket $1 - N/K$ stands for in the flask. It is not room. It is a liquid that the yeast itself makes worse.

## Is the straight line common?

What about animals in the wild? Richard Sibly and co-workers took 1,780 records of mammals, birds, fish and insects, counted year after year [@sibly2005]. In most of them the growth for each animal did fall with crowding. But the line was not straight. It fell fast at low numbers and then ever more slowly. (We read the summary of the article.) For such a species the logistic equation gives a wrong pace, even where its two ends are right. The straight line is a good first guess and not a law of life.

::: check chk:f5-04-which-hour
Look at @fig:f5-04-three-rivals (b). At which hour could you first have told the dashed curve from the full one, if your readings can be wrong by 10 units? What does that say about when to stop measuring?
:::
