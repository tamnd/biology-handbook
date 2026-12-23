---
title: Distance on a chromosome
---

A recombination frequency is a chance, a number between zero and one half. The leap of this chapter is to read it as a length. The reasoning is simple. A crossover can fall anywhere along a chromosome, at roughly the same rate per unit length. So a long gap between two genes catches more crossovers than a short one. The share of meioses with a crossover in the gap, which is the recombination frequency, grows with the length of the gap. Turn that around and the frequency becomes a measure of the length. Two genes that recombine often are far apart; two that recombine rarely are close.

This gives a unit of distance with no microscope and no ruler, only a count of offspring.

::: definition def:g1-08-map-unit (Map unit)
A **map unit** is the distance between two genes that gives a recombination frequency of one per cent. One map unit is one per cent recombination. It is also called the centimorgan, written cM, after Thomas Hunt Morgan. Two genes 5 map units apart recombine in 5 per cent of gametes; two genes 20 map units apart recombine in 20 per cent.
:::

The map unit is defined so that the number is the same as the percentage. A recombination frequency of 18 per cent, as in the worked test cross, means the two genes lie 18 map units apart, or 18 cM. For small distances you can read one straight off the other. The distance is a property of the chromosome, fixed for a given pair of genes; the recombination frequency is how you measure it. Over short gaps the two match closely, and this match is what lets a count of flies draw a map.

Over short gaps the distances also add up, and that is what makes a map possible. Suppose gene $A$ recombines with gene $B$ at 5 per cent, and $B$ recombines with gene $C$ at 8 per cent, with $B$ in the middle. Then $A$ and $C$ should recombine at about $5 + 8 = 13$ per cent. The gaps lie end to end along the chromosome, so their lengths add. Measure a few short neighbouring distances, lay them end to end, and you have placed the genes in a line with a distance between each. That line is a map.

::: definition def:g1-08-genetic-map (Genetic map)
A **genetic map** is a line that shows the order of the genes on a chromosome and the distance between them in map units, worked out from recombination frequencies. It is also called a linkage map. A genetic map gives the order and the spacing of the genes; it does not give the real size of the chromosome in nanometres, because a map unit is a rate of recombination, not a true length.
:::

Here is the smallest useful map, from two genes. The worked test cross gave a recombination frequency of 18 per cent between body colour and wing shape. That is a two-point map: two genes, 18 cM apart, drawn as two points on a line with 18 between them. Add a third gene and you can order all three and space them, which is the next chapter's work. The two-point map is the first step, and it needs nothing more than one recombination frequency.

The addition of distances holds only while the gaps are short. @fig:g1-08-rf-vs-distance shows why. For close genes the recombination frequency rises in step with the true distance, almost a straight line, and the distances add. For distant genes the line bends over and flattens toward the ceiling of 50 per cent. Over a long gap a second crossover can fall on top of the first and undo it, so two crossovers can leave the alleles in their parental combination. These double crossovers are missed by the count, and the measured frequency falls short of the true distance. So a recombination frequency read over a long gap underestimates the distance. The cure is to add up short gaps, each measured on its own, where double crossovers are rare. Sturtevant saw this in 1913, and it is why his map is built from short steps.

::: figure fig:g1-08-rf-vs-distance {fig=g1-08-rf-vs-distance width=0.95 alt="A curve on a pair of axes. The horizontal axis is the true map distance between two genes, from 0 to 90 map units. The vertical axis is the recombination frequency in per cent, from 0 to 50. A dashed straight line rises from the origin at 45 degrees, labelled short gaps: frequency equals distance. A solid curve follows the dashed line closely near the origin, then bends away and flattens, approaching a horizontal dashed line at 50 per cent without touching it. The horizontal line is labelled ceiling, 50 per cent. A note near the flat part reads: double crossovers hide recombination over long gaps. A note near the origin reads: distances add here."}
Recombination frequency against true distance. For short gaps the frequency equals the distance, so the dashed line and the curve agree and distances add. For long gaps double crossovers hide some recombination, the curve bends below the line, and the frequency flattens toward the ceiling of 50 per cent. A map is therefore built from short steps added together.
:::

So the recombination frequency is a ruler that reads true only in small steps, and a map is made by laying many small steps end to end. With that rule in hand you can read the first map ever drawn.

::: check chk:g1-08-rf-to-distance
Two genes show a recombination frequency of 12 per cent. How far apart are they in map units? Draw the two-point map.
:::

::: check chk:g1-08-add-distances
Gene $M$ recombines with gene $N$ at 6 per cent, and $N$ with gene $O$ at 9 per cent, with $N$ in the middle. About what recombination frequency do you expect between $M$ and $O$, and why do the distances add?
:::

::: check chk:g1-08-underestimate
Why does a recombination frequency measured over a long gap underestimate the true distance? How does building the map from short neighbouring distances avoid the problem?
:::
