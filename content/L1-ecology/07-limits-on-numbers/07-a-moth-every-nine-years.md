---
title: A moth every nine years
---

In a normal summer the larches of the high Alpine valleys are light green. Then comes a summer in which whole slopes turn brown in July, as if a fire had passed. Under each branch hang caterpillars of a small grey moth, the larch budmoth, *Zeiraphera griseana*. They eat the needles of the larch, *Larix decidua*. Between outbreaks there may be one caterpillar on a whole tree, and in an outbreak 30,000 [@esper2007]. Most trees live. A few years later the caterpillars are hard to find again.

## Twelve centuries in the wood

How do you count caterpillars in the year 1000? You read the trees. A larch that loses its needles in summer cannot make dense wood in the weeks that follow, and the ring of that year shows it. Jan Esper and co-workers measured the wood of 180 larches from four places in Switzerland, old beams among them. They compared the rings with the years for which caterpillars had been counted. The wood goes back to the year 832. They found 123 outbreaks up to 1981, with a mean of 9.3 years from one to the next. The longest gap was 20 years [@esper2007].

The brown summers came back for more than 1,100 years, through warm and cold centuries. The weather does not have such a calendar. What does?

## A limit that comes late

The logistic model cannot do it, because there the number climbs to $K$ and stays. Let us change one thing only, and let the growth answer to the crowd of the year before. Take a rule for the hand, with made-up numbers. Each year the number is multiplied by a factor. The factor is 2 when the crowd that counts is below 50, it is 1 from 50 to 100, and it is one half above 100. In the first row the crowd that counts is that of the same year. In the second row it is that of the year before. Both start with 10, after a year with 10.

| Year | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Without delay | 10 | 20 | 40 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 | 80 |
| With a delay of one year | 10 | 20 | 40 | 80 | 160 | 160 | 80 | 40 | 40 | 80 | 160 | 160 |

Do the step from year 4 to year 5 in the second row yourself. There are 160, and in the year before there were 80. So the factor is 1, and the number stays at 160. In the next step the year before had 160, the factor is one half, and the number falls to 80. The fall goes on for one more year when the crowd is gone, because the rule still looks at the year before. So the number swings between 40 and 160, with a peak each six years.

When the growth of a population depends on its density at an earlier time, we speak of **delayed density dependence**. A delay does not always make a cycle. If the push is gentle, the swings die away.

## Who brings the delay?

Something must carry the memory of last year's crowd. In the larches there are two candidates. The first is a set of small wasps. A female lays an egg in or on a caterpillar, and the young wasp eats the caterpillar from the inside. Each dead caterpillar can give a wasp, but only in the next year. The second candidate is the tree: after an outbreak its needles can be poor food for some years.

Peter Turchin and co-workers tested models of both kinds with the counts. A model with the wasps explained 90 percent of the variation in the growth of the moth from year to year. Adding the quality of the needles improved it only a little [@turchin2003]. But a model that fits is not a test. We know of no test in which the wasps were taken out of a whole valley. @fig:l1-07-budmoth-cycle draws one round with the wasps.

::: mechanism mech:l1-07-budmoth (An outbreak that ends itself late)
1. There are few caterpillars and few wasps. Most caterpillars live, and their number rises by a large factor each year.
2. There are so many caterpillars that they strip the needles. The wasps find a victim everywhere, and their number rises too, a year behind.
3. The wasps are now so many that most caterpillars carry one. The number of caterpillars falls steeply.
4. With few caterpillars left, most wasps find no place for their eggs, and their number falls too. The needles are green again, and step 1 follows.

::: figure fig:l1-07-budmoth-cycle {fig=l1-07-budmoth-cycle width=1 alt="Four panels, each with a larch branch. Panel a, few of both: a green branch, two caterpillars and one wasp. Panel b, needles eaten: a brown branch, eight caterpillars and three wasps. Panel c, wasps catch up: a branch with few needles, four caterpillars and eight wasps. Panel d, both are rare: a branch with green needles, one caterpillar and two wasps."}
One round of the cycle, as a drawing. The number of wasps follows the number of caterpillars with a delay. The caterpillar is about 1 cm long, and the wasps are drawn too large beside it.
:::
:::

## And then it stopped

After 1981 the calendar failed. The brown summer that was due around 1990 did not come. The caterpillars still rose and fell every eight or nine years, but at such low numbers that the slopes stayed green. In 2017 and 2018 many larches turned brown once more [@buntgen2020].

What had changed? The first suspect is the warmth. Warm winters can kill eggs, warm springs can bring the caterpillars out at the wrong time for the needles, and the best places can move up the slope [@buntgen2020]. Each of these fits the gap. Which of them did it, and why the moth came back, is still open.

There is another case of a late limit that you know. Volume E1 told of the reindeer of St Matthew Island, which grew to about 6,000 and crashed to 42 [@klein1968]. The lichen was eaten faster than it grew, so the food of a winter depended on the reindeer of all the years before. Chapter 9, Eaters and eaten, goes on with hunters and their prey.

::: check chk:l1-07-delay-step
Use the rule with the delay from the table. In one year there are 60, and in the year before there were 30. How many are there in the next three years?
:::

::: check chk:l1-07-stopped-cycle
A student writes: "The outbreaks stopped after 1981 when it became warmer, so warmth ended the cycle." Which part is a pattern and which part is a cause? Name one finding that would speak against the cause.
:::
