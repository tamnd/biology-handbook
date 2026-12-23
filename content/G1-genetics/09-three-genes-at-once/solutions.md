---
title: Solutions
---

## Are you ready?

::: answer chk:g1-09-ready
1. A test cross crosses the individual in question to one that is homozygous recessive for the genes being followed. The tester can pass only recessive alleles, so each offspring is recessive wherever the trihybrid gave a recessive allele and shows the dominant form wherever it gave a dominant one. The offspring phenotype therefore reads out the gamete it got from the other parent.
2. Crossing-over is the exchange of matching lengths between the two members of a pair of homologous chromosomes. It happens in prophase of the first meiotic division, while the homologues are paired.
3. Two genes show linkage when they sit on the same chromosome and tend to be inherited together. Linkage makes the parental combinations more common than independent assortment would, so the recombinant classes fall below the half-and-half that unlinked genes give.
4. The recombination-frequency is $80/1000 = 0.08$, which stands for a map distance of 8 map units.
5. A gamete is recombinant only if an odd number of crossovers falls between the two genes. As the genes move apart the crossovers become many, and an odd number and an even number become equally likely, so the recombination-frequency climbs no higher than one half.
:::

## Check yourself

::: answer chk:g1-09-find-middle
Compare a parental class with a rarest class. The parental class is $d\,e\,f$ and the rarest is $d\,f$: the one gene that differs between them is $e$, so $e$ is the middle gene. The order of the three genes is $d$, $e$, $f$.
:::

::: answer chk:g1-09-why-rarest
A double-crossover gamete needs a crossover in both intervals in the same meiosis. Each crossover is already uncommon, so both at once is rarer still, which makes the double-crossover classes the two smallest of the eight. If a class you took for a double crossover were as common as a single-crossover class, you would have the order wrong: the true double crossovers are always the rarest pair, so a common class cannot be one.
:::

::: answer chk:g1-09-both-intervals
A double crossover is made with a crossover in region I and a crossover in region II, so it is recombinant across each interval and must be counted in both distances. If you left them out, region I would come to $(46 + 42)/1000 = 0.088$ and region II to $(95 + 93)/1000 = 0.188$, both a little too short, and the two would no longer give the true interval widths.
:::

::: answer chk:g1-09-add-up
The student is not wrong, and nothing is broken. A direct count of the outer genes $a$ and $b$ misses the double crossovers, because a crossover in both intervals returns $a$ and $b$ to their parental pairing, so they do not show as recombinant. The interval-by-interval sum, 30 map units, counts those doubles and is the truer distance. The next section measures the gap as interference.
:::

::: answer chk:g1-09-coincidence
Independence predicts $0.08 \times 0.15 \times 2000 = 24$ double crossovers. The coefficient of coincidence is $c = 18/24 = 0.75$, and the interference is $1 - c = 0.25$. So three-quarters of the expected double crossovers appear, and a first crossover has removed a quarter of the second ones.
:::

::: answer chk:g1-09-no-interference
If crossovers were completely independent, the coefficient of coincidence would be $c = 1$: the observed double crossovers would match the number the product predicts. If a crossover in region I made a crossover in region II impossible, $c$ would be 0: there would be no double-crossover classes at all. Real values lie between, where some but not all of the expected doubles appear.
:::

::: answer chk:g1-09-why-half
A gamete is recombinant for two genes only if an odd number of crossovers falls between them. When the genes are far apart the number of crossovers is large, and an odd total and an even total become equally likely, each with chance about one half. So the recombination-frequency rises towards 0.5 and no further, which is the same figure that unlinked genes give.
:::

::: answer chk:g1-09-which-function
The Kosambi function, because it allows for interference. At a recombination-frequency of 0.30 the hidden multiple crossovers matter, and Haldane, which assumes crossovers fall independently, would space the genes too far apart. Where interference is known to be strong, Kosambi gives the distance closer to the truth.
:::

::: answer chk:g1-09-recall
1. Two genes give only a distance, and a line with two points has no middle. A third gene gives an order, because the two short distances must add up to the long one, and it lets you check the map.
2. A three-point cross follows three linked genes through one cross, a trihybrid to a triple-recessive tester. The tester passes only recessive alleles, so every offspring shows, in its own body, the gamete it got from the trihybrid.
3. The two parental classes are the most common; the two double-crossover classes are the rarest. The doubles are rarest because they each need a crossover in both intervals in the same meiosis.
4. Compare a double-crossover class with a parental class. The one gene that differs between them is the middle gene; no arithmetic is needed.
5. A double crossover has a crossover in region I and in region II, so it is recombinant across each interval and counts towards both distances.
6. Because a direct count of the outer two genes misses the double crossovers: a crossover in both intervals returns the outer genes to their parental pairing, so they do not show as recombinant there.
7. Interference is the tendency of one crossover to lower the chance of another close by. The coefficient of coincidence is the observed double crossovers divided by the number expected under independence, $r_{1} r_{2}$ times the total.
8. A value of 0.6 means that 60 per cent of the double crossovers that independence predicts do appear, so interference has removed 40 per cent of them.
9. Because a recombinant needs an odd number of crossovers between the genes, and over large distances an odd number and an even number become equally likely.
10. A map function turns a recombination-frequency into a map distance, correcting for hidden multiple crossovers. Haldane assumes no interference and Kosambi allows for it; the difference matters when the recombination-frequency is large.
:::

## Problems

::: answer exr:g1-09-two-not-enough
Two genes give one distance, which is a length with no sense of order. A third gene adds an order, because the three pairwise distances can be arranged on a line only one way, with the two short ones adding to the long one. It also lets you find interference, which two genes cannot show.
:::

::: solution exr:g1-09-two-not-enough
A recombination-frequency between two genes says how far apart they are but nothing about what lies between them, and with only two genes there is no between. A third gene gives three pairwise distances, and three distances fix a single order along the line: the gene whose two distances add to the third is in the middle. In one three-point cross the order drops out of the rarest classes directly, and the same counts give both interval distances and the interference, none of which a two-gene cross can reach.
:::

::: answer exr:g1-09-match
1 double crossover, 2 map function, 3 parental class, 4 coefficient of coincidence, 5 interference.
:::

::: solution exr:g1-09-match
A double crossover is a gamete made with a crossover in both intervals at once (1). A map function is the formula that turns a recombination-frequency into a map distance (2). The parental classes are the two most common, carrying the trihybrid's starting combinations (3). The coefficient of coincidence is the observed double crossovers over the number expected under independence (4). Interference is the tendency of one crossover to lower the chance of another close by (5).
:::

::: answer exr:g1-09-find-order
1. Parental: $p\,q\,t$ and $+\,+\,+$. Double crossovers: $p\,q$ and $t$. 2. The middle gene is $t$. 3. The order is $p$, $t$, $q$.
:::

::: solution exr:g1-09-find-order
The two most common classes, $p\,q\,t$ and $+\,+\,+$, are the parental classes, and the two rarest, $p\,q$ and $t$, are the double crossovers. Compare a parental class with a rarest class: $p\,q\,t$ against $p\,q$ differ only at $t$, which is wild in the double crossover and mutant in the parental. The gene that a double crossover moves is the middle one, so $t$ lies in the middle and the order is $p$, $t$, $q$.
:::

::: answer exr:g1-09-full
1. Order $p$, $t$, $q$. 2. $p$ to $t$ is 10 map units and $t$ to $q$ is 6 map units. 3. $c = 0.5$, interference $0.5$.
:::

::: solution exr:g1-09-full
1. The parental classes are $p\,q\,t$ and $+\,+\,+$; the rarest are $p\,q$ and $t$. The double crossover $p\,q$ differs from the parental $p\,q\,t$ at $t$ only, so $t$ is the middle gene and the order is $p$, $t$, $q$.
2. Region I, between $p$ and $t$, holds the single crossovers $p$ (97) and $q\,t$ (97) and both double crossovers (3 and 3): $r_{1} = (97 + 97 + 3 + 3)/2000 = 200/2000 = 0.10$, so 10 map units. Region II, between $t$ and $q$, holds $p\,t$ (57) and $q$ (57) and the two doubles: $r_{2} = (57 + 57 + 3 + 3)/2000 = 120/2000 = 0.06$, so 6 map units.
3. Independence predicts $0.10 \times 0.06 \times 2000 = 12$ double crossovers. The observed number is $3 + 3 = 6$, so $c = 6/12 = 0.5$ and the interference is $1 - 0.5 = 0.5$.
:::

::: answer exr:g1-09-recombinant-classes
1. $p$, $q\,t$, $p\,q$, $t$. 2. $p\,t$, $q$, $p\,q$, $t$. 3. $p$, $q\,t$, $p\,t$, $q$. The doubles are recombinant in each single interval but not for the outer pair, because a crossover in both intervals returns $p$ and $q$ to their parental pairing.
:::

::: solution exr:g1-09-recombinant-classes
1. Recombinant across $p$ to $t$ are the offspring whose gamete had a crossover in region I: the single crossovers $p$ and $q\,t$, and both double crossovers $p\,q$ and $t$.
2. Recombinant across $t$ to $q$ are those with a crossover in region II: the single crossovers $p\,t$ and $q$, and again both doubles.
3. The outer pair $p$ and $q$ is recombinant wherever $p$ and $q$ have come apart, which is the four single-crossover classes $p$, $q\,t$, $p\,t$ and $q$. The doubles $p\,q$ and $t$ are not among them: a crossover in region I and another in region II swap the middle gene out and back, leaving $p$ and $q$ in their parental pairing, so the doubles count for each interval but not for the outer pair.
:::

::: answer exr:g1-09-outer-gap
1. $r_{pq} = 308/2000 = 0.154$. 2. The interval sum is 0.16; the direct count is smaller because it misses the double crossovers. 3. $r_{1} + r_{2} - 2c\,r_{1}r_{2} = 0.10 + 0.06 - 2(0.5)(0.10)(0.06) = 0.154$.
:::

::: solution exr:g1-09-outer-gap
1. The outer pair $p$ and $q$ is recombinant in the four single-crossover classes: $(97 + 97 + 57 + 57)/2000 = 308/2000 = 0.154$.
2. The two intervals add to $0.10 + 0.06 = 0.16$, larger than the direct 0.154. The direct count leaves out the six double crossovers, which are parental for the outer pair though recombinant in each interval.
3. With $r_{1} = 0.10$, $r_{2} = 0.06$ and $c = 0.5$, the formula gives $0.10 + 0.06 - 2(0.5)(0.10)(0.06) = 0.16 - 0.006 = 0.154$, matching the direct count. The term $2c\,r_{1}r_{2} = 0.006$ is the double crossovers, taken off once for each interval they were counted in.
:::

::: answer exr:g1-09-map-functions-calc
1. 30 map units. 2. Haldane: 45.8 map units. 3. Kosambi: 34.7 map units; Kosambi is the one to trust over this distance.
:::

::: solution exr:g1-09-map-functions-calc
1. Read raw, $r = 0.30$ is 30 map units.
2. Haldane: $d = -\tfrac{1}{2}\ln(1 - 0.60) = -\tfrac{1}{2}\ln(0.40) = -\tfrac{1}{2}(-0.916) = 0.458$ morgans, or 45.8 map units.
3. Kosambi: $d = \tfrac{1}{4}\ln(1.60/0.40) = \tfrac{1}{4}\ln(4) = \tfrac{1}{4}(1.386) = 0.347$ morgans, or 34.7 map units. At this distance the raw 30 is an undercount, because multiple crossovers hide in it. Haldane over-corrects by ignoring interference, so Kosambi, at about 35 map units, is the figure to trust where real crossovers interfere.
:::

::: answer exr:g1-09-which-trust
1. The 0.05 pair: $r$ and $d$ are nearly equal there, so a map function barely changes the number. 2. Kosambi, because it allows for the strong interference. 3. Use a map function when the recombination-frequency is large, roughly above 0.15; for small frequencies leave it as it is.
:::

::: solution exr:g1-09-which-trust
1. At $r = 0.05$ the genes are close, few multiple crossovers hide in the count, and $r$ and $d$ are almost the same. A map function moves the number by a hair, so it hardly matters whether you apply one.
2. At $r = 0.35$ multiple crossovers are common. Because interference is strong here, Kosambi, which builds interference in, gives the distance closer to the truth; Haldane, which assumes none, spaces the genes too far.
3. A map function earns its keep only when the recombination-frequency is large enough that hidden crossovers bite, roughly above 0.15. Below that, build from the raw frequency; above it, correct, and prefer Kosambi where interference is known to be strong.
:::

::: hint exr:g1-09-derive-outer
The recombination-frequency of an interval counts both its single crossovers and the double crossovers. The outer pair counts only the single crossovers. Write the single-crossover fractions as $r_{1}$ and $r_{2}$ each less the doubles, then add.
:::

::: answer exr:g1-09-derive-outer
Region I recombinants are its single crossovers plus the doubles, so the single-crossover fraction is $r_{1} - f_{\mathrm{d}}$; likewise $r_{2} - f_{\mathrm{d}}$ for region II. The outer pair is recombinant for the singles only, so $r_{ab} = (r_{1} - f_{\mathrm{d}}) + (r_{2} - f_{\mathrm{d}}) = r_{1} + r_{2} - 2f_{\mathrm{d}}$. With $f_{\mathrm{d}} = c\,r_{1}r_{2}$, this is $r_{ab} = r_{1} + r_{2} - 2c\,r_{1}r_{2}$, and $2c\,r_{1}r_{2}$ is the double crossovers, removed once for each interval.
:::

::: solution exr:g1-09-derive-outer
1. The fraction recombinant across region I is its single crossovers together with the double crossovers, so it equals $r_{1}$, and the single-crossover part by itself is $r_{1} - f_{\mathrm{d}}$. In the same way the single-crossover part of region II is $r_{2} - f_{\mathrm{d}}$.
2. The outer pair $a$ and $b$ is recombinant for a single crossover in either interval, but a double crossover leaves $a$ and $b$ in their parental pairing. So $r_{ab}$ counts only the singles: $r_{ab} = (r_{1} - f_{\mathrm{d}}) + (r_{2} - f_{\mathrm{d}}) = r_{1} + r_{2} - 2f_{\mathrm{d}}$.
3. Put $f_{\mathrm{d}} = c\,r_{1}r_{2}$ into that result to get $r_{ab} = r_{1} + r_{2} - 2c\,r_{1}r_{2}$. The term $2c\,r_{1}r_{2}$ is twice the double-crossover fraction: each double crossover was counted once in $r_{1}$ and once in $r_{2}$, so it is taken off twice when the outer distance is read directly.
:::

::: hint exr:g1-09-half-ceiling
Think of the crossovers between two genes as a count that can be 0, 1, 2, 3 and so on. Only an odd count gives a recombinant. For the last part, use $e^{-x} \approx 1 - x$ for small $x$ and $e^{-x} \to 0$ for large $x$.
:::

::: answer exr:g1-09-half-ceiling
1. One crossover swaps the two ends and gives a recombinant; a second swaps them back to parental; a third gives a recombinant again, so only an odd number of crossovers makes a recombinant. 2. As the genes move apart the crossover count grows, and an odd and an even total become equally likely, each about one half, so $r \to 0.5$. 3. In $r = \tfrac{1}{2}(1 - e^{-2d})$, as $d \to \infty$ the term $e^{-2d} \to 0$ so $r \to 0.5$; for small $d$, $e^{-2d} \approx 1 - 2d$ so $r \approx d$. Inverting, $d = -\tfrac{1}{2}\ln(1 - 2r)$.
:::

::: solution exr:g1-09-half-ceiling
1. A gamete is parental for two genes unless the piece between them is swapped an odd number of times. One crossover swaps the ends, giving a recombinant; a second crossover swaps them back, giving a parental; a third gives a recombinant once more. So an odd count of crossovers makes a recombinant and an even count makes a parental.
2. The farther apart the genes, the more crossovers fall between them, and for a large count the chance of an odd total and the chance of an even total each approach one half. The recombinant fraction is the chance of an odd total, so it approaches 0.5 and climbs no higher.
3. In the Haldane form $r = \tfrac{1}{2}(1 - e^{-2d})$, as $d$ grows $e^{-2d}$ falls to zero and $r$ rises to $\tfrac{1}{2}$. For small $d$, $e^{-2d} \approx 1 - 2d$, so $r \approx \tfrac{1}{2}(2d) = d$, the straight line near the origin. To invert, write $2r = 1 - e^{-2d}$, so $e^{-2d} = 1 - 2r$, and taking logs gives $-2d = \ln(1 - 2r)$, that is $d = -\tfrac{1}{2}\ln(1 - 2r)$.
:::

::: hint exr:g1-09-design
The trihybrid must carry all three mutations on one chromosome and the wild-type alleles on the other, and the tester must be homozygous for all three mutations. The parental classes will be the most common, the double crossovers the rarest, whatever the order turns out to be.
:::

::: answer exr:g1-09-design
Cross a trihybrid, carrying all three mutations on one chromosome and the wild-type alleles on its partner, to a triple-recessive tester. Count the eight classes among the offspring; the two most common are the parental classes and the two rarest are the double crossovers. Compare a double-crossover class with a parental class to find the middle gene, read each interval distance from its recombinant fraction with the doubles counted in both, and get interference from the doubles against the expected number. Raise enough offspring, in the thousands, that the rare double-crossover classes are not missed.
:::

::: solution exr:g1-09-design
1. First build a trihybrid that carries the three mutations $1$, $2$ and $3$ together on one chromosome and the three wild-type alleles on the homologue. Cross it to a tester that is homozygous recessive for all three. The tester passes only recessive alleles, so each offspring's phenotype reads out the gamete it got from the trihybrid.
2. Count all the offspring and sort them into the eight phenotypic classes. You do not need the order in advance: the two most common classes are always the parentals, and the two rarest are always the double crossovers, because a double needs two crossovers in one meiosis.
3. Lay a double-crossover class beside a parental class; the single gene that differs is the one in the middle, which fixes the order. Read each interval distance as its recombinant fraction, counting the double crossovers in both intervals. Find the coefficient of coincidence as the observed doubles over $r_{1} r_{2}$ times the total, and the interference as $1 - c$. Because the double-crossover classes may be well under one in a hundred, raise offspring in the thousands so that those classes are seen and counted.
:::
