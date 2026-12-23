---
title: Map functions
---

A map built from short intervals adds up, as the worked cross showed: 10 and 20 map units make 30. But a recombination-frequency measured between two far-apart genes does not keep pace with the true distance. The deeper the chromosome stretch, the worse it lags, and it can never pass one half. Here is why, and how to put it right.

A gamete is recombinant for two genes only if an odd number of crossovers falls between them: one crossover swaps the ends, a second swaps them back, a third swaps them again. An even number returns the parental arrangement. Over a short stretch, crossovers are rare, nearly all recombinants come from a single crossover, and the recombination-frequency rises in step with the distance. Over a long stretch, two, three or more crossovers become common, the odd and even counts even out towards equal, and the recombination-frequency levels off at one half. That is the ceiling you met in the last chapter: 0.5 is the recombination-frequency of genes so far apart that odd and even crossover counts are equally likely, which is the same as no linkage at all.

So the recombination-frequency $r$ is a fair measure of distance only while it is small. To read a distance from a large $r$, you need a formula that undoes the hidden multiple crossovers. Such a formula is a map function.

::: definition def:map-function (Map function)
A **map function** is a formula that turns a recombination-frequency $r$ into a map distance $d$, correcting for the multiple crossovers that a simple count misses. Map distance is measured in morgans, where one morgan is the length over which one crossover is expected on average, so 0.30 morgans is 30 map units. A good map function has $r \approx d$ for small distances and $r \to 0.5$ as $d$ grows, so that far genes give a recombination-frequency of one half. The two in common use are Haldane's and Kosambi's.
:::

The first map function, from J. B. S. Haldane in 1919, treats crossovers as falling at random and independently along the chromosome, with no interference at all [@haldane1919].

::: model mod:haldane-function (Haldane's map function) {lean="none: a model of crossovers as chance events, not a statement of mathematics"}
Crossovers fall independently along the chromosome, at an average of $2d$ for a map distance $d$ in morgans, with no interference. The recombination-frequency is then
$$ r = \frac{1 - e^{-2d}}{2}, $$
and, turned round to give distance from frequency,
$$ d = -\tfrac{1}{2}\ln(1 - 2r). $$
The model fails where crossovers are not independent, which is to say wherever interference is at work.
:::

The **Haldane function** is the name of this pair of formulae. It has the right shape: for small $d$ it gives $r \approx d$, and as $d$ grows $r$ climbs towards one half but never reaches it. Its flaw is the assumption of no interference. Because real crossovers do interfere, Haldane's function spaces genes too far apart over middle distances.

In 1944 D. D. Kosambi built a map function that allows for interference, letting a crossover suppress its neighbours more when they are close and less when they are far [@kosambi1944].

::: model mod:kosambi-function (Kosambi's map function) {lean="none: a model of crossovers with distance-dependent interference, not a statement of mathematics"}
Interference is strong between close crossovers and fades with distance, in the particular way that makes the coefficient of coincidence equal to $2r$. The recombination-frequency is then
$$ r = \frac{\tanh(2d)}{2}, $$
and, turned round,
$$ d = \tfrac{1}{4}\ln\!\left(\frac{1 + 2r}{1 - 2r}\right). $$
The model fails where interference does not follow this rule, but over short and middle distances it fits real data well.
:::

The **Kosambi function** is the name of this pair. Like Haldane's it gives $r \approx d$ for small $d$ and $r \to 0.5$ for large $d$, but between the two it lies closer to the straight line, because it does not assume crossovers are independent. @fig:g1-09-map-functions sets the two curves against the raw relation $r = d$.

::: figure fig:g1-09-map-functions {fig=g1-09-map-functions width=1 alt="A graph with map distance d in Morgans on the horizontal axis, from 0 to 1, and recombination fraction r on the vertical axis, from 0 to 0.5. A dashed horizontal line marks the ceiling at r equals 0.5. Three curves start together at the origin, where all equal d for short distances. The straight dashed line r equals d rises fastest and reaches the ceiling at d equals 0.5. The Kosambi curve rises next fastest and bends over, approaching 0.5 from below. The Haldane curve rises most slowly and stays lowest, also approaching 0.5. Labels read raw r equals d, Kosambi, and Haldane."}
Recombination-frequency against map distance. The straight dashed line is the naive reading, that frequency equals distance; it holds only near the origin. Both map functions bend away from it and flatten towards the ceiling at 0.5, because multiple crossovers hide inside the count. Kosambi, which allows for interference, stays nearer the straight line than Haldane, which does not.
:::

Work the correction for our cross. The outer genes $a$ and $b$ gave a two-gene recombination-frequency of 0.276. Read as a raw distance that is 27.6 map units, short of the true 30 the short intervals gave. Put $r = 0.276$ through Haldane:
$$ d = -\tfrac{1}{2}\ln(1 - 0.552) = -\tfrac{1}{2}\ln(0.448) = 0.40, $$
which is 40 map units, well over the true 30, because Haldane ignores the interference that is strong here. Now through Kosambi:
$$ d = \tfrac{1}{4}\ln\!\left(\frac{1.552}{0.448}\right) = \tfrac{1}{4}\ln(3.46) = 0.31, $$
which is 31 map units, close to the 30 the interval map gave. For this cross, where interference is real, Kosambi is the better correction. That is the usual finding: Haldane is the simpler model, Kosambi the better fit over the distances a single cross can reach.

A map function matters most when genes are too far apart to measure in short steps. For close genes $r$ and $d$ are nearly equal and either function leaves the number almost unchanged. The craft is to build a map from short intervals where you can, as the three-point cross lets you, and to reach for a map function only when a distance is large enough that the hidden crossovers bite.

::: check chk:g1-09-why-half
Why can a recombination-frequency never rise above one half, however far apart two genes lie? Use the idea of odd and even numbers of crossovers in your answer.
:::

::: check chk:g1-09-which-function
A two-gene cross gives a recombination-frequency of 0.30. You know that interference in this organism is strong over such a distance. Which map function would you trust more for the map distance, and why?
:::
