---
title: Building a cell
---

A single protein takes 15 seconds. A whole cell is a different scale of job. To divide, a cell must build a full second copy of everything it is made of, and most of its dry mass is protein. So the real question is not how long one ribosome takes over one protein, but how many ribosomes the cell must run at once to build all its protein in the time it has. This is where the slow, careful ribosome of @sec:the-ribosome meets the bead line of @sec:the-assembly-line: the cell cannot speed one ribosome, so it runs a crowd of them.

First count the job. A growing *E. coli* holds about 3 million protein molecules [@milo2013], each about 300 amino acids long [@milo2015]. So the whole protein content is about $3 \times 10^6 \times 300 \approx 10^9$ amino acids, a thousand million bonds to form. To double in one division, the ribosomes must form that many bonds again in one division time. A fast cell divides in about 20 minutes, or 1200 seconds [@schaechter1958]. Now the arithmetic of @sec:the-assembly-line runs in reverse: you know the job and the time, and you want the number of machines.

::: estimate est:f1-09-ribosomes (How many ribosomes to double the protein in one division?)
The cell holds $N_\mathrm{p} = \qty{3e6}{}$ proteins [@milo2013], each $N_\mathrm{aa} = \qty{300}{aa}$ long [@milo2015], so it must form about $N_\mathrm{p} N_\mathrm{aa}$ bonds in one division. Each ribosome works at $k_\mathrm{r} = \qty{20}{aa/s}$ [@bremer1996], and the division time is $t = \qty{1200}{s}$ [@schaechter1958]. The number of ribosomes needed is the total work divided by the work one ribosome does in that time:
$$ N_\mathrm{r} = \frac{N_\mathrm{p} \, N_\mathrm{aa}}{k_\mathrm{r} \, t} = \frac{\qty{3e6}{} \times \qty{300}{aa}}{\qty{20}{aa/s} \times \qty{1200}{s}} \approx \qty{4e4}{}. $$
About forty thousand ribosomes, running flat out together, to keep pace with a cell that doubles every 20 minutes.
:::

The number is worth a pause, because you can check it, and that is the real test of an estimate. A fast-growing *E. coli* has been measured to hold a few tens of thousands of ribosomes, rising towards 70,000 in the fastest growth [@bremer1996]. The estimate of 40,000 sits squarely in that band. You did not look the count up: you built it from the size of the protein job, the speed of one ribosome, and the time available. When a number you reason out matches a number someone measured, both grow more trustworthy. This is the habit the whole volume teaches, worked on the busiest factory in the cell.

Now turn the estimate around and it tells you something the cell cannot escape. Rearrange the same relation for the time:
$$ t = \frac{N_\mathrm{p} \, N_\mathrm{aa}}{k_\mathrm{r} \, N_\mathrm{r}}. $$ {#eq:f1-09-floor}
The division time falls as the number of ribosomes rises, so to divide faster a cell runs more ribosomes. But it cannot run an unlimited number. Ribosomes are large, and the crowd they sit in is already a quarter full of macromolecules, so there is a ceiling on how many fit (this is the [[macromolecular-crowding]] of Chapter 6). Worse, a ribosome is itself built of protein and RNA, so making more ribosomes is one of the jobs the ribosomes must do. A cell that must grow faster has to spend a larger share of its ribosomes on building ribosomes, and that share cannot pass one. Together these limits set a shortest division time for *E. coli*, about 20 minutes, below which no amount of effort takes it. The speed of making sets a floor under the [[doubling-time>]], the subject of a later chapter.

So two floors stand under the life of a fast cell, and the chapter has reached both. One round of copying the DNA takes about 40 minutes, and the cell slips past that floor by overlapping rounds. Building a second copy of all the protein takes the full work of tens of thousands of ribosomes, and the cell cannot slip past that floor at all, because the ribosomes are already working as hard and as many as they can. The fastest an *E. coli* divides is set, in the end, by how fast its ribosomes can build the next set of ribosomes. @fig:f1-09-summary gathers the whole chain.

::: check chk:f1-09-ribosome-count
Show how 40,000 ribosomes follows from 3 million proteins of 300 amino acids each, a ribosome rate of 20 amino acids a second, and a division time of 1200 seconds. Why is it reassuring that the measured count is a few tens of thousands?
:::

::: check chk:f1-09-floor
Using @eq:f1-09-floor, say what a cell must do to divide faster, and give one reason it cannot keep doing so without limit.
:::
