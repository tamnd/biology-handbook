---
title: Solutions
---

## Are you ready?

::: answer chk:f1-09-ready
1. A protein is a chain of amino acids, and a typical bacterial protein is about 300 of them (200 to 400).
2. About three million protein molecules in one growing *E. coli* cell.
3. A fraction of a second. A small protein crosses the width of an *E. coli* cell by a random walk in well under a second.
4. $200 / 10 = \qty{20}{s}$.
5. The geometric mean, the square root of the product of the two ends.
:::

## Check yourself

::: answer chk:f1-09-what-is-rate
A synthesis rate is the number of monomers a machine adds to a growing chain each second. A ribosome's rate is in amino acids a second, because it adds amino acids to a protein; a DNA polymerase's rate is in nucleotides a second, because it adds nucleotides to a strand of DNA.
:::

::: answer chk:f1-09-build-time
The time is the length divided by the rate, $t = N/k$. For a 600-nucleotide RNA at 60 nucleotides a second, $t = \qty{600}{nt} / \qty{60}{nt/s} = \qty{10}{s}$.
:::

::: answer chk:f1-09-protein-time
At 20 amino acids a second, $t = \qty{300}{aa} / \qty{20}{aa/s} = \qty{15}{s}$. A 1200-amino-acid protein is four times as long, so it takes four times as long, $\qty{1200}{aa} / \qty{20}{aa/s} = \qty{60}{s}$, about a minute.
:::

::: answer chk:f1-09-rate-varies
The ribosome's speed is set by the state of the cell, not by the ribosome by itself. A fast-growing cell holds more of the parts and energy a ribosome needs for each step, so each step is quicker, up to about 20 amino acids a second; a slow cell runs them nearer 12. Write the number with its condition: "about 20 a second in a fast-growing *E. coli* at body temperature".
:::

::: answer chk:f1-09-order
Slowest first: the ribosome at about 20 amino acids a second, the RNA polymerase at about 60 nucleotides a second, the DNA polymerase at about 1000 nucleotides a second. A cell can afford a slow ribosome because it runs tens of thousands at once, so the crowd keeps up; it cannot afford a slow DNA polymerase because it has only one genome to copy and little parallel help, so that one line is built for speed.
:::

::: answer chk:f1-09-transcribe
The message takes $t = \qty{1200}{nt} / \qty{60}{nt/s} = \qty{20}{s}$ to transcribe. The protein takes $t = \qty{400}{aa} / \qty{20}{aa/s} = \qty{20}{s}$ to translate. The two steps take about the same time, a few tens of seconds together.
:::

::: answer chk:f1-09-one-vs-two
Two forks start from one origin and copy in opposite directions, so each covers only half the loop, $\qty{2.3e6}{nt}$, and they finish at the same time. Half the length at the same rate is half the time, so about 40 minutes rather than 77. It is not a quarter, because only two forks start from the one origin, not four.
:::

::: answer chk:f1-09-overlap
The cell starts a new round of copying at the origin before the last round has finished, so the loop carries nested forks from more than one round at once. A fresh copy begins every 20 minutes even though each takes 40 to finish, so a full loop is ready for each daughter at every division.
:::

::: answer chk:f1-09-ribosome-count
The cell must form $\qty{3e6}{} \times \qty{300}{aa} \approx \qty{1e9}{}$ bonds in one division. One ribosome forms $\qty{20}{aa/s} \times \qty{1200}{s} = \qty{2.4e4}{}$ bonds in that time. So the number needed is $\qty{1e9}{} / \qty{2.4e4}{} \approx \qty{4e4}{}$, about forty thousand. It is reassuring because a microscope counts a few tens of thousands of ribosomes in such a cell: a number reasoned from the job matches a number measured, so both are more trustworthy.
:::

::: answer chk:f1-09-floor
From $t = N_\mathrm{p} N_\mathrm{aa} / (k_\mathrm{r} N_\mathrm{r})$, the division time falls as the number of ribosomes rises, so to divide faster a cell runs more ribosomes. It cannot do so without limit, because a ribosome is itself built of protein and RNA, so the share of ribosomes spent building ribosomes cannot pass one; crowding also caps how many fit.
:::

::: answer chk:f1-09-parallel
The cell copies from many origins at once, tens of thousands of them, so thousands of forks run in parallel all over the genome instead of one or two. You first met the trick with the two forks on the *E. coli* loop, and again with the crowd of ribosomes on one cell's messages: to go faster, run many machines side by side.
:::

::: answer chk:f1-09-floor-vs-job
A rate sets a floor under the time for one machine: one fork cannot copy the loop faster than its fixed speed allows. But the whole job can run on many machines at once, so the floor under one machine is not a floor under the job: two forks copy the loop in half the time, and tens of thousands of origins copy a human genome in hours, though each fork still runs at its own fixed rate.
:::

## Recall

::: answer chk:f1-09-recall
1. A synthesis rate is the number of monomers a machine adds to a growing chain each second. A ribosome's is in amino acids a second, a DNA polymerase's in nucleotides a second.
2. $t = N/k$, the length divided by the rate.
3. About 20 amino acids a second. A 300-amino-acid protein takes $\qty{300}{aa} / \qty{20}{aa/s} = \qty{15}{s}$.
4. Slowest first: the ribosome at about 20 amino acids a second, the RNA polymerase at about 60 nucleotides a second, the DNA polymerase at about 1000 nucleotides a second.
5. About 40 minutes with two forks. Two forks start from the one origin and copy opposite halves of the loop at once, so each covers half the length in half the time.
6. The cell starts a new round of copying before the last one finishes, so rounds overlap and a full loop is ready for each daughter every division.
7. About forty thousand ribosomes. It is reassuring because a microscope counts a few tens of thousands in such a cell, so the reasoned number matches the measured one.
8. It runs more machines at once. For example, many ribosomes on one message, two forks on one loop, or tens of thousands of origins on a human genome.
9. $t = \qty{900}{} / \qty{30}{} = \qty{30}{s}$.
10. A ribosome is built of protein and RNA, so making more ribosomes is itself a job for the ribosomes. The fastest a cell can double is set by how fast its ribosomes build the next set, and no number of them crosses that floor.
:::

## Problems

::: answer exr:f1-09-build-time
1. $t = N/k$. 2. \qty{20}{s}. 3. \qty{20}{s}.
:::

::: solution exr:f1-09-build-time
1. The time is the length divided by the rate, $t = N/k$.
2. $t = \qty{400}{aa} / \qty{20}{aa/s} = \qty{20}{s}$.
3. $t = \qty{1200}{nt} / \qty{60}{nt/s} = \qty{20}{s}$.
:::

::: answer exr:f1-09-true-false
1. False. 2. True. 3. False. 4. True.
:::

::: solution exr:f1-09-true-false
1. False: the machine runs at a fixed rate, so a bigger protein takes longer, in proportion to its length.
2. True: at about 1000 nucleotides a second it is the fastest of the three.
3. False: a typical protein takes about 15 seconds to build, not no time.
4. True: a cell cannot speed one ribosome, so it runs more of them at once.
:::

::: answer exr:f1-09-order
1. Ribosome \qty{20}{aa/s}, RNA polymerase \qty{60}{nt/s}, DNA polymerase \qty{1000}{nt/s}. 2. Ribosome, RNA polymerase, DNA polymerase. 3. About 50 times.
:::

::: solution exr:f1-09-order
1. The ribosome builds protein at about \qty{20}{aa/s}, the RNA polymerase copies DNA into RNA at about \qty{60}{nt/s}, and the DNA polymerase copies DNA at about \qty{1000}{nt/s}.
2. Slowest first: ribosome, RNA polymerase, DNA polymerase.
3. $1000 / 20 = 50$, so the DNA polymerase is about fifty times quicker than the ribosome.
:::

::: answer exr:f1-09-protein-time
1. \qty{5}{s}. 2. \qty{50}{s}. 3. \qty{15}{s}; the three span seconds to about a minute.
:::

::: solution exr:f1-09-protein-time
1. $t = \qty{100}{aa} / \qty{20}{aa/s} = \qty{5}{s}$.
2. $t = \qty{1000}{aa} / \qty{20}{aa/s} = \qty{50}{s}$.
3. $t = \qty{300}{aa} / \qty{20}{aa/s} = \qty{15}{s}$. The answers run from 5 to 50 seconds, so seconds to about a minute, never hours.
:::

::: answer exr:f1-09-rate-with-growth
1. No. 2. It holds more parts and energy for each step. 3. About \qty{20}{aa/s} in a fast-growing *E. coli* at body temperature.
:::

::: solution exr:f1-09-rate-with-growth
1. No, the same ribosome runs at different speeds in different cells.
2. A fast-growing cell holds more of the charged parts and energy a ribosome needs for each step, so each step is quicker.
3. Write the benchmark with its condition: about \qty{20}{aa/s} in a fast-growing *E. coli* at body temperature, falling towards \qty{12}{aa/s} in a slow one.
:::

::: answer exr:f1-09-one-fork
1. About \qty{4600}{s}, which is about \qty{77}{min}. 2. No.
:::

::: solution exr:f1-09-one-fork
1. $t = \qty{4.6e6}{nt} / \qty{1000}{nt/s} = \qty{4600}{s}$, which is $4600/60 \approx \qty{77}{min}$.
2. No. One fork needs about 77 minutes, far longer than the 20-minute division time, so one fork by itself cannot keep up.
:::

::: answer exr:f1-09-two-forks
1. Half, about \qty{2.3e6}{nt}. 2. About \qty{38}{min}. 3. It matches the measured \qty{40}{min}.
:::

::: solution exr:f1-09-two-forks
1. The two forks share the loop, so each copies half of it, about \qty{2.3e6}{nt}.
2. $t = \qty{2.3e6}{nt} / \qty{1000}{nt/s} = \qty{2300}{s}$, which is about \qty{38}{min}.
3. This is close to the \qty{40}{min} Cooper and Helmstetter measured for one round, so the estimate and the experiment agree.
:::

::: answer exr:f1-09-overlap
1. About \qty{40}{min}. 2. It overlaps rounds, starting a new one before the last finishes. 3. A fast cell holds more than one copy of the region near the origin.
:::

::: solution exr:f1-09-overlap
1. If copying had to be serial, the shortest division time would be one full round, about \qty{40}{min}.
2. The cell starts a new round at the origin every division time, so the loop carries nested forks from more than one round at once, and a full loop is ready for each daughter.
3. It pays by carrying more DNA: a fast cell holds more than one copy of the region near the origin, so it has more DNA than a slow cell even though the genome is the same.
:::

::: answer exr:f1-09-transcribe-translate
1. \qty{15}{s}. 2. \qty{15}{s}. 3. About \qty{30}{s}, so seconds.
:::

::: solution exr:f1-09-transcribe-translate
1. $t = \qty{900}{nt} / \qty{60}{nt/s} = \qty{15}{s}$.
2. $t = \qty{300}{aa} / \qty{20}{aa/s} = \qty{15}{s}$.
3. Together about \qty{30}{s}, a few tens of seconds, so the answer is in seconds.
:::

::: answer exr:f1-09-ribosome-count
1. About \qty{1e9}{} bonds. 2. About \qty{2.4e4}{} bonds. 3. About \qty{4e4}{} ribosomes, which matches the measured count.
:::

::: solution exr:f1-09-ribosome-count
1. $\qty{3e6}{} \times \qty{300}{aa} = \qty{9e8}{} \approx \qty{1e9}{}$ bonds.
2. $\qty{20}{aa/s} \times \qty{1200}{s} = \qty{2.4e4}{}$ bonds in one division.
3. $N_\mathrm{r} = \qty{9e8}{} / \qty{2.4e4}{} \approx \qty{4e4}{}$, about forty thousand, which sits in the measured band of a few tens of thousands.
:::

::: answer exr:f1-09-floor
1. $t = N_\mathrm{p} N_\mathrm{aa} / (k_\mathrm{r} N_\mathrm{r})$. 2. Run more ribosomes. 3. The share of ribosomes building ribosomes cannot pass one.
:::

::: solution exr:f1-09-floor
1. Multiply both sides by $t$ and divide by $N_\mathrm{r}$: $t = N_\mathrm{p} N_\mathrm{aa} / (k_\mathrm{r} N_\mathrm{r})$.
2. The time falls as $N_\mathrm{r}$ rises, so to divide faster a cell runs more ribosomes.
3. A ribosome is itself built of protein and RNA, so making more ribosomes is a job for the ribosomes, and the share of them spent that way cannot pass one. Crowding also limits how many fit.
:::

::: answer exr:f1-09-human-protein
1. About \qty{100}{s}. 2. About 7 times slower.
:::

::: solution exr:f1-09-human-protein
1. $t = \qty{400}{aa} / \qty{4}{aa/s} = \qty{100}{s}$, a little under two minutes.
2. The bacterial protein takes $\qty{300}{aa} / \qty{20}{aa/s} = \qty{15}{s}$, so the human one is $100 / 15 \approx 7$ times slower.
:::

::: answer exr:f1-09-geometric-mean
1. 750. 2. About 707. 3. The geometric mean, because the range spans a factor.
:::

::: solution exr:f1-09-geometric-mean
1. The plain average is $(500 + 1000)/2 = 750$.
2. The geometric mean is $\sqrt{500 \times 1000} = \sqrt{\qty{5e5}{}} \approx 707$, about 700.
3. The geometric mean is the honest middle, because a range that spans a factor has its middle in powers, not in equal amounts. It sits an equal factor from each end.
:::

::: hint exr:f1-09-threading-lab
Keep all three times, not only the mean: the spread is the real result. Count the pile before you start, and lay the beads out so you do not lose time hunting. A tangle or a small hole slows a run below your true rate.
:::

::: answer exr:f1-09-threading-lab
A sample result: times of 95, 108 and 120 seconds for 100 beads, so rates of about 1.05, 0.93 and 0.83 beads a second, an honest range of about 0.8 to 1.1 with a middle near 0.9. At 0.9 beads a second, @eq:f1-09-build-time predicts $250 / 0.9 \approx \qty{280}{s}$ for 250 beads. A tangle in the pile, a bead that will not thread, or a pause to rest would each make a run slower than your true rate, which is why the fastest clean run is nearest your real speed.
:::

::: hint exr:f1-09-parallel-lines
For the number of forks, divide the whole length by what one fork covers in the time: a fork at \qty{1000}{nt/s} running for 8 hours copies $\qty{1000}{nt/s} \times t$ nucleotides. Keep seconds throughout.
:::

::: answer exr:f1-09-parallel-lines
1. $t = \qty{3.2e9}{nt} / \qty{1000}{nt/s} = \qty{3.2e6}{s}$, which is $\qty{3.2e6}{} / 86400 \approx 37$ days.
2. Eight hours is $\qty{2.88e4}{s}$. One fork copies $\qty{1000}{nt/s} \times \qty{2.88e4}{s} \approx \qty{2.9e7}{nt}$ in that time, so the cell needs about $\qty{3.2e9}{} / \qty{2.9e7}{} \approx 110$ forks running the whole time. In fact it fires tens of thousands of origins, each firing for only a short stretch, which copies the genome comfortably inside 8 hours.
3. It is the same trick as the two forks on the *E. coli* loop: run many machines in parallel rather than speed one. You first met it in @sec:copying-the-genome.
:::

::: hint exr:f1-09-time-budget
First find how many whole proteins one ribosome can finish in a row in one division time, by dividing the division time by the time for one protein. Then share the whole protein job among the ribosomes.
:::

::: answer exr:f1-09-time-budget
1. $\qty{1200}{s} / \qty{15}{s} = 80$ proteins, one after another, on a single ribosome.
2. $\qty{3e6}{} / 80 \approx \qty{3.75e4}{} \approx \qty{4e4}{}$ ribosomes, the same forty thousand as @exr:f1-09-ribosome-count.
3. Counting whole proteins in series bundles the same amino-acid bonds a different way: 80 proteins of 300 amino acids is $\qty{2.4e4}{}$ bonds, exactly what one ribosome forms in 1200 seconds. Both routes give the same floor, because the floor is set by the total bonds divided by the rate and the time, however you group them.
:::
