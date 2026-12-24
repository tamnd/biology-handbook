---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Give every rate, length and time with its unit, and ask of each answer: is it seconds, minutes or hours, and does it sit below the floor the machines allow?

::: exercise exr:f1-09-build-time {level=1 kind=computation}
A machine adds monomers to a growing chain at a rate $k$, to a chain of length $N$.

1. Write the time $t$ to build the chain in terms of $N$ and $k$.
2. A ribosome adds \qty{20}{aa/s}. How long does it take to build a protein of \qty{400}{aa}?
3. An RNA polymerase adds \qty{60}{nt/s}. How long over a message of \qty{1200}{nt}?
:::

::: exercise exr:f1-09-true-false {level=1 kind=context}
For each statement, say whether it is true or false, and correct the false ones in one line.

1. A bigger protein is built faster than a small one.
2. The DNA polymerase is the fastest of the three making-machines.
3. A cell makes a protein the instant it needs one.
4. To build protein faster, a cell runs more ribosomes at once.
:::

::: exercise exr:f1-09-order {level=1 kind=context}
The three making-machines of *E. coli* run at about \qty{20}{aa/s}, \qty{60}{nt/s} and \qty{1000}{nt/s}.

1. Name each machine and match it to its rate.
2. Put them in order of speed, slowest first.
3. By about what factor is the fastest quicker than the slowest?
:::

::: exercise exr:f1-09-protein-time {level=1 kind=computation}
A ribosome builds at \qty{20}{aa/s}.

1. How long does it take over a short protein of \qty{100}{aa}?
2. How long over a long one of \qty{1000}{aa}?
3. Give the time for a typical \qty{300}{aa} protein, and say whether the three answers span seconds, minutes or hours.
:::

::: exercise exr:f1-09-rate-with-growth {level=1 kind=context}
A ribosome runs at about \qty{12}{aa/s} in a slowly growing *E. coli* and about \qty{20}{aa/s} in a fast one.

1. Does the same ribosome run at one fixed speed in every cell?
2. In one line, say why a fast-growing cell runs its ribosomes harder.
3. Which rate, and which condition, should go in your notebook beside the number?
:::

::: exercise exr:f1-09-one-fork {level=2 kind=computation}
The *E. coli* loop is about \qty{4.6e6}{nt} along one strand, and one fork copies it at about \qty{1000}{nt/s}.

1. How long does one fork take to copy the whole loop, in seconds and in minutes?
2. A fast cell divides every \qty{20}{min}. Can one fork keep up? Answer yes or no.
:::

::: exercise exr:f1-09-two-forks {level=2 kind=computation}
The cell opens its loop at one origin and sends out two forks in opposite directions, each at \qty{1000}{nt/s}.

1. How much of the loop does each fork copy?
2. How long is one full round of copying now, in minutes?
3. Compare your answer with the \qty{40}{min} Cooper and Helmstetter measured.
:::

::: exercise exr:f1-09-overlap {level=2 kind=context}
A round of copying the *E. coli* loop takes about \qty{40}{min}, yet a fast cell divides every \qty{20}{min}.

1. If a cell had to finish one copy before starting the next, what would the shortest division time be?
2. What does the cell do instead, so that each daughter still gets a full loop?
3. What does the cell pay for this trick, in terms of how much DNA a fast cell holds?
:::

::: exercise exr:f1-09-transcribe-translate {level=2 kind=computation}
A gene of \qty{900}{nt} is copied into a message at \qty{60}{nt/s}, and the \qty{300}{aa} protein it encodes is then built at \qty{20}{aa/s}.

1. How long does the transcription take?
2. How long does the translation take?
3. Add them. Is the total seconds, minutes or hours?
:::

::: exercise exr:f1-09-ribosome-count {level=2 kind=estimation}
A growing *E. coli* holds about \qty{3e6}{} proteins, each about \qty{300}{aa} long, and must double them in one division time of \qty{1200}{s}. Each ribosome works at \qty{20}{aa/s}.

1. How many amino-acid bonds must the cell form in one division?
2. How many bonds does one ribosome form in \qty{1200}{s}?
3. Divide to find the number of ribosomes needed, and compare it with the measured few tens of thousands.
:::

::: exercise exr:f1-09-floor {level=2 kind=derivation}
Start from $N_\mathrm{r} = N_\mathrm{p} N_\mathrm{aa} / (k_\mathrm{r} t)$, the number of ribosomes needed to double the protein in a time $t$.

1. Rearrange it to give the division time $t$ in terms of the number of ribosomes $N_\mathrm{r}$.
2. From your result, say what a cell must do to divide faster.
3. Give one reason the cell cannot keep doing so without limit.
:::

::: exercise exr:f1-09-human-protein {level=2 kind=computation}
A ribosome in one of your cells builds at about \qty{4}{aa/s}, slower than the \qty{20}{aa/s} of a fast *E. coli*. A human protein averages about \qty{400}{aa}.

1. How long does a typical human protein take to build?
2. By about what factor is this slower than building a 300-amino-acid bacterial protein at \qty{20}{aa/s}?
:::

::: exercise exr:f1-09-geometric-mean {level=2 kind=computation}
The fork speed is given as a range, about \qty{500}{nt/s} to \qty{1000}{nt/s}.

1. Find the plain average of the two ends.
2. Find the geometric mean, the square root of their product.
3. Which is the honest middle of a range that spans a factor, and why?
:::

::: exercise exr:f1-09-threading-lab {level=3 kind=data}
Carry out @lab:f1-09-threading-beads and report your work.

1. Give all three of your threading times, not only their mean, and the rate in beads a second for each.
2. State your synthesis rate as an honest range, from your slowest to your fastest run, with a middle value.
3. Using your middle rate and @eq:f1-09-build-time, predict the time for a chain of 250 beads, then compare with your measured time. Name one thing that could have made a run slower than your true rate.
:::

::: exercise exr:f1-09-parallel-lines {level=3 kind=estimation}
A human genome is about \qty{3.2e9}{} base pairs. One fork copies at about \qty{1000}{nt/s}.

1. How long would a single fork need to copy the whole genome, in days?
2. A human cell copies its genome in about 8 hours. About how many forks must run at once to do this, if each still runs at \qty{1000}{nt/s}?
3. In one or two sentences, say how this is the same trick the *E. coli* cell used, and where you first met it in the chapter.
:::

::: exercise exr:f1-09-time-budget {level=3 kind=estimation}
A fast *E. coli* divides in about \qty{1200}{s}. In that time it must build a full second copy of itself.

1. One typical protein takes about \qty{15}{s} to build on one ribosome. How many proteins could a single ribosome build, one after another, in one division time?
2. The cell needs about \qty{3e6}{} proteins. How many ribosomes, each working alone one protein at a time, would it take to build them all in one division? Compare with your answer to @exr:f1-09-ribosome-count.
3. In one or two sentences, say why counting whole proteins in series gives the same number as counting amino-acid bonds, and what this tells you about the floor under the division time.
:::
