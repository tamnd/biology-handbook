---
title: The ribosome
---

The ribosome is the cell's protein factory. It takes hold of a strand of messenger RNA, reads it three letters at a time, and for each triplet it adds one amino acid to the growing protein. Each cycle of reading and adding takes a short, roughly fixed time. The question is how short, because that sets how long a protein takes to build.

The speed has been measured many times in *E. coli*, and the answer is near 20 amino acids a second in a fast-growing cell at body temperature [@bremer1996]. The exact value drifts with the growth rate, from about 12 amino acids a second in a slowly growing cell to about 20 in a fast one, because a cell that grows fast runs its ribosomes harder. Take 20 amino acids a second as the benchmark for a fast cell, and remember it comes with an organism and a condition, as every good number does.

::: evidence ev:f1-09-ribosome-rate (How fast does a ribosome build a protein?)
*Question.* How many amino acids does one ribosome add to a growing protein each second in a living *E. coli* cell?

*Method.* Bremer and Dennis gathered measurements of growing *E. coli*: the total protein made in a known time, the number of ribosomes at work, and the share of those ribosomes that were active. They divided the amino acids joined each second by the number of working ribosomes to get the rate for one ribosome, at several growth rates [@bremer1996].

*Control.* The rate was found at a range of growth rates set by the richness of the medium, so the trend with growth rate, not one single condition, supports the value.

*Result.* One ribosome adds about 12 to 21 amino acids a second, rising with the growth rate. In a fast-growing cell the rate is close to 20 amino acids a second, at \qty{37}{°C}.

*Rules out.* It rules out the idea that a ribosome runs at one fixed speed for all cells. The speed is set by the state of the cell, not by the ribosome by itself.

*Open.* The figure is an average over all the proteins a cell makes. A single ribosome on a single message can pause at a hard spot, so the instant rate varies around the average.
:::

Now put the rate to work. A typical bacterial protein is a chain of about 300 amino acids [@milo2015]. At 20 amino acids a second, how long does it take to build?

::: estimate est:f1-09-translate (How long to build one protein?)
A ribosome adds amino acids at a rate $k = \qty{20}{aa/s}$ in a fast-growing cell [@bremer1996]. A typical protein is $N = \qty{300}{aa}$ long [@milo2015]. The time to build it is the length divided by the rate, from @eq:f1-09-build-time:
$$ t = \frac{N}{k} = \frac{\qty{300}{aa}}{\qty{20}{aa/s}} = \qty{15}{s}. $$
So a ribosome finishes a middling protein in about 15 seconds. The rate is good to about one figure, and proteins run from under 100 to over 1000 amino acids, so read the answer as a few seconds to a minute, with 15 seconds for the typical case. Even the longest single protein, a chain of a few thousand amino acids, is built in a few minutes.
:::

This answers your first prediction. A protein is not built in an instant, nor does it take minutes. It takes seconds: about 15 for a typical one. @fig:f1-09-ribosome-timeline draws the clock. The number is worth holding, because it sets the pace of much that a cell does. When a cell meets a new condition and must make a new protein to answer it, the wait is seconds, not less and rarely much more.

::: figure fig:f1-09-ribosome-timeline {fig=f1-09-ribosome-timeline width=0.8 alt="A horizontal time bar from zero to twenty seconds, marked every five seconds. A ribosome sits at the left and a growing protein chain stretches along the bar as time passes, reaching its full length of three hundred amino acids at the fifteen-second mark, which is highlighted. Each bead of the chain is one second of work. Another mark shows that a short protein of one hundred amino acids is done at five seconds, and a note at the right says that a long one of six hundred takes about thirty seconds, off the end of the bar. The picture shows that a typical protein is built in about fifteen seconds."}
Building a protein, drawn against a clock. At 20 amino acids a second, a 300-amino-acid protein is finished at about 15 seconds. A short protein finishes sooner, a long one later, all in the range of a few seconds to a minute. Time from @est:f1-09-translate.
:::

It helps to set this time beside another the cell knows well. A small protein crosses the width of an *E. coli* cell by a random walk in a fraction of a second, far less than the 15 seconds it took to build (the time to wander a distance is the subject of [[diffusion-time>]], met in a later chapter and in Volume C1). So a finished protein reaches its place in the cell much faster than it was made. Building, not moving, is the slow step for a single protein. That will matter when the chapter counts how much building a whole cell must do.

::: check chk:f1-09-protein-time
A ribosome builds at about 20 amino acids a second. Show that a 300-amino-acid protein takes about 15 seconds, and say how long a 1200-amino-acid protein would take.
:::

::: check chk:f1-09-rate-varies
A slowly growing cell builds protein at about 12 amino acids a second, a fast one at about 20. Why does the same ribosome run at different speeds in the two cells, and which speed should go in your notebook with the number?
:::
