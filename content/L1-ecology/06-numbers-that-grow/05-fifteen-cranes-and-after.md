---
title: Fifteen cranes, and after
---

In December 1941 fifteen whooping cranes stood on their winter marsh in Texas. A second flock lived the whole year in Louisiana. These two were all that people knew of a species that once had many hundreds of birds, and perhaps many thousands. Shooting had taken many, and the plough and the drain had taken much of the wet land on which cranes breed [@cwsusfws2005].

One flock grew to 220 birds by 2005. The other died out. The Louisiana flock had 13 birds in 1939 and raised no more young after that year. By 1945 two were left, then one, and in March 1950 the last bird was caught and taken into captivity [@cwsusfws2005]. Why did one small flock live and the other end?

## Luck with a coin and luck with the weather

Take a flock of 15 birds in which each bird has a chance of 1 in 10 to die within the year. The mean loss is 1.5 birds. Nobody can lose half a bird, so the real loss is 0, 1, 2 or more, by luck. The chance that all 15 live is $0.9^{15} = 0.21$. The chance that 3 or more die is 0.18, and that is a fifth of the flock or more.

This is luck of the first kind: luck for each individual by itself. It weighs little on a large flock, because the good and the bad luck of many birds cancel. The chapter on chance in Volume E1 met the same effect in alleles. The table shows how far the yearly change is spread by this luck, if births and deaths have the size that the cranes had.

| Birds in the flock | Spread by luck, in birds | Spread, in percent of the flock |
| --- | --- | --- |
| 15 | 1.9 | 13 |
| 150 | 6.0 | 4 |
| 1,500 | 19 | 1.3 |

The spread is one standard deviation. With a hundred times as many birds, its share falls to a tenth. At 15 birds the luck of a year is three times as large as the mean growth of 4 percent.

Now the second kind. A storm, a drought or a hunter does not roll a separate die for each bird. It changes the chance for all of them in the same year. A flock of a thousand feels it as much as a flock of ten.

::: example ex:l1-06-coin-or-year (Which kind of luck was the winter of 1941?)
From the winter of 1940 to that of 1941 the ledger shows 13 of 26 birds lost. Suppose that each bird had its usual chance of 1 in 10. The mean loss is then 2.6 birds. The chance to lose 13 or more is about 3 in ten million.

So single bad luck does not explain that year. Two explanations are left. Something may have struck the whole flock, or some living birds were missed in the count. The recovery plan prints 14 older birds for this winter and 13 as the first count, so at least a small part is counting [@cwsusfws2005]. The next winter's ledger shows no loss at all, which fits with a bird or two that had been overlooked. The rest is still a bad year, and its cause is not known to us.
:::

We assumed the plain case, luck of single birds, and asked how often it gives what was seen. Volume F4 did the same with the [[p-value]].

## Up, but not every year

After 1941 the flock grew, by 4 percent a year on average. In 15 of the 59 winters from 1947 to 2005 it was smaller than in the winter before.

Why did it climb? The hunting of cranes was against the law, the marsh was a refuge from 1937, and the nesting ground in Canada lay inside a national park, where it was found in 1954. But be careful with "because". Nobody could keep a second flock without protection to compare. The Louisiana flock is no such control: it was smaller, it lived in another place, and it had stopped breeding. What we can say is that deaths per head fell (@sec:the-ledger-of-a-crane-flock), and that shooting and lost land were the known causes of deaths before. The case is good, and it is not an experiment.

## A forecast that came due

In 2002 the flock had 185 birds. A forecast from those years said: about 500 birds around 2025, and 1,000 around 2041 [@cwsusfws2005]. It rests on steady growth. You can check the sum with the mean growth of 4.5 percent a year that the same plan gives: $185 \times 1.045^{23} = 509$.

The date has come. In the winter of 2024 observers in aircraft estimated 557 birds in the main area, with an interval from 478 to 645 [@butler2025]. The forecast of 500 lies inside. The dashed line of @fig:l1-06-crane-log, which knows only the counts up to 2005, gives about 450 for that winter, a little under the interval.

Should we now trust the 1,000 for 2041? Three cautions belong here.

- The two series were made in different ways. The early number is a count of nearly all birds, and the late one is an estimate from a part of them.
- A forecast that comes true once has passed one test. A rate that stays the same was a good guess for these years. It is not a law.
- The authors of the report write that the number has looked stable in the last two years. The intervals are wide, so a stop and a steady climb both fit. In a few more winters the two will come apart.

So the flock has more than thirty times as many birds as in 1941, and the next step is open. Its genes tell of the bad years too. All birds of the flock come from an estimated six to eight founders [@cwsusfws2005], a case of the [[population-bottleneck]] of Volume E1.

::: check chk:l1-06-luck-in-a-pond
A pond has 6 frogs of a kind, and a lake has 6,000. Each frog has a chance of one half to live to the next year, by itself. In which water can the number fall to zero in one year by luck? A dry summer comes. Which water is safer now?
:::

::: check chk:l1-06-forecast-test
Why is the crane forecast of 2002 a better test of the growth rule than the straight line through the counts from 1938 to 2005?
:::
