---
title: Wrong ideas to watch for
---

Each idea below is common, and each has a grain of sense in it. Say first what is wrong, and then read on.

::: misconception mis:g1-09-r-is-distance (The recombination-frequency is the map distance)
For close genes the two are almost the same, so it is easy to treat them as one thing always. They part company as genes move apart. The recombination-frequency counts only the offspring that come out recombinant, and a second crossover turns a recombinant back into a parental, so the count misses the hidden doubles. Worse, it can never pass one half, while a real distance has no ceiling. A map distance is built from short intervals that add up, or recovered from a large frequency with a map function. @sec:map-functions shows the gap and how to close it.
:::

::: misconception mis:g1-09-order-from-names (The letters a, b, c already give the order on the chromosome)
Genes are often named in a list, so the list looks like an order. It is not. The names are only labels, pinned to the genes before anyone knew where they sat. In the worked cross the labels run $a$, $b$, $c$, but the order on the chromosome is $a$, $c$, $b$. The order comes from the counts, not the names: find the gene that the double crossovers move, and that gene is in the middle. @sec:eight-classes-and-the-order finds the order from the data.
:::

::: misconception mis:g1-09-middle-is-present (The middle gene is the one that shows up in the rarest class)
The rarest classes name the middle gene, so it seems the middle gene must be the one you see in them. That is not the rule. The middle gene is the one that differs between a double-crossover class and a parental class, whether it shows or is hidden there. Lay the rarest class beside a parental class and look for the single gene that has flipped; that gene is in the middle. @sec:eight-classes-and-the-order sets the two classes side by side.
:::

::: misconception mis:g1-09-doubles-dont-count (Double crossovers are recombinant for nothing and can be ignored)
The double-crossover classes look like the parental classes at the outer two genes, so it is tempting to set them aside. They are the most informative class of all. They name the middle gene, they are recombinant in both intervals and so count towards both distances, and their number against the expected number gives the interference. Leave them out and both distances come out too short and the interference cannot be found. @sec:the-two-map-distances and @sec:interference-and-coincidence both lean on them.
:::

::: misconception mis:g1-09-interference-blocks-all (Interference means a second crossover cannot happen near the first)
The word interference sounds total, as if one crossover shut the door on another. It only lowers the chance. The coefficient of coincidence measures how far: $c = 1$ is no interference at all, $c = 0$ is a complete block, and real values lie between, such as 0.6 in the worked cross. A value of 0.6 means 60 per cent of the expected double crossovers still appear, not none. @sec:interference-and-coincidence puts the number between the two extremes.
:::

::: misconception mis:g1-09-always-map-function (You must always put a recombination-frequency through a map function)
Map functions fix a real problem, so it seems safest to use one every time. For close genes it changes almost nothing, because $r$ and $d$ are nearly equal there, and it can add false precision. A map function earns its keep only when a distance is large enough that multiple crossovers bite, roughly above 0.15 or so. Build from short intervals where you can, and reach for Haldane or Kosambi only for the long reaches. @sec:map-functions says when each is worth it.
:::
