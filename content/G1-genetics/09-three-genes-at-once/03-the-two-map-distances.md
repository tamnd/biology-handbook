---
title: The two map distances
---

The order is $a$, $c$, $b$, so the chromosome has two intervals: region I between $a$ and $c$, and region II between $c$ and $b$. Each interval has its own map distance, and you read it the same way as for two genes: count the offspring that are recombinant across that interval, and divide by the total.

Which classes are recombinant across region I, between $a$ and $c$? Any offspring whose gamete had a crossover somewhere in region I. That is the two single-crossover classes for region I, which are $a$ at 46 and $b\,c$ at 42, and it is also the two double-crossover classes, $a\,b$ at 6 and $c$ at 6, because a double crossover has a crossover in region I as well as in region II. This is the step that catches people out: the double crossovers are recombinant in both intervals, so they count towards both distances.

So the recombinants across region I number $46 + 42 + 6 + 6 = 100$, and the map distance is
$$ r_{1} = \frac{46 + 42 + 6 + 6}{1000} = \frac{100}{1000} = 0.10, $$
which is 10 map units. For region II, between $c$ and $b$, the recombinants are the two single-crossover classes $a\,c$ at 95 and $b$ at 93, plus the same two double-crossover classes, 6 and 6:
$$ r_{2} = \frac{95 + 93 + 6 + 6}{1000} = \frac{200}{1000} = 0.20, $$
which is 20 map units. The map is drawn in @fig:g1-09-map-build.

::: figure fig:g1-09-map-build {fig=g1-09-map-build width=0.95 alt="A linkage map drawn as a horizontal line with three genes marked on it: a on the left, c in the middle, b on the right. The gap from a to c is labelled region one, 10 map units; the gap from c to b is labelled region two, 20 map units. Below region one a note reads a to c, 100 of 1000, equals 0.10. Below region two a note reads c to b, 200 of 1000, equals 0.20. A line along the bottom reads a to b, 30 map units in all."}
The map from the counts. Region I, between $a$ and $c$, holds 100 recombinants in 1000, so it is 10 map units wide. Region II, between $c$ and $b$, holds 200, so it is 20 map units. The two add to 30 map units from $a$ to $b$.
:::

The two intervals come to 10 and 20 map units, so $a$ and $b$ are 30 map units apart along the chromosome. Keep that figure of 30 in mind. If you had measured $a$ and $b$ as a pair, ignoring $c$ in the middle, you would not have got 30. You would have counted as recombinant every offspring whose outer two genes, $a$ and $b$, had come apart, and the double crossovers do not do that: a crossover in both intervals returns the outer genes to their parental pairing. The next section follows this gap, between the 30 map units the map says and the smaller number a two-gene count of $a$ and $b$ would give.

::: check chk:g1-09-both-intervals
Why are the double-crossover classes counted in the recombinants of both region I and region II? What would your two distances come to if you forgot to count them at all?
:::

::: check chk:g1-09-add-up
The two intervals come to 10 and 20 map units. A student measures $a$ and $b$ directly, as a pair, and gets 27.6 map units, not 30. Is the student wrong, or is something else going on? (You will answer this fully in the next section.)
:::
