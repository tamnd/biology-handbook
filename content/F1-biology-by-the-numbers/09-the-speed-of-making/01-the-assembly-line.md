---
title: The assembly line
---

A cell builds its large molecules the way a factory builds a car: one part added to a growing whole, over and over, by a machine that does the same step again and again. A protein is a chain of amino acids, joined one at a time by a ribosome. A strand of RNA is a chain of nucleotides, joined one at a time by an RNA polymerase. A strand of DNA is copied the same way, by a DNA polymerase. In each case the chain grows by one monomer at a step, and the machine takes a short, roughly fixed time for each step. This is an assembly line, and like any assembly line it has a speed.

**Synthesis rate** is the speed of such a line: the number of monomers a machine adds to a growing chain each second. Give it the symbol $k$. A ribosome has a synthesis rate in amino acids a second, a polymerase in nucleotides a second. The rate is a property you can measure, and once you have it, the rest is arithmetic. If a chain is $N$ monomers long and the machine adds $k$ of them a second, the time to build the whole chain is the length divided by the rate:
$$ t = \frac{N}{k}. $$ {#eq:f1-09-build-time}

That one line is the engine of the chapter. Everything else is finding the right $k$ for a machine, the right $N$ for a job, and reading the answer with an honest range. The idea is the same as any rate you meet in daily life. A typist who strikes 5 keys a second types a 500-letter message in 100 seconds. A bricklayer who lays 60 bricks an hour builds a 600-brick wall in 10 hours. The cell's machines are faster and smaller, but the sum is the same one.

::: figure fig:f1-09-assembly-line {fig=f1-09-assembly-line width=0.85 alt="A single assembly line drawn as a track. A machine sits on the track and adds square beads to a growing chain that trails behind it to the left, while a long thin template runs under the track to the right, still to be read. Above the machine a label reads it adds k monomers each second. Below the track a formula reads time equals length over rate, t equals N over k. A short worked note beside it reads N equals 300 monomers, k equals 20 each second, so t equals 15 seconds. The picture shows that the build time is the chain length divided by the speed of the machine."}
One assembly line. The machine reads a template and adds monomers to a growing chain at a rate $k$. The time to finish a chain of $N$ monomers is $t = N/k$, the length divided by the rate. The worked note uses a ribosome building a 300-amino-acid protein at 20 amino acids a second, which comes to 15 seconds.
:::

Two things make the cell's lines worth a whole chapter. The first is that the speeds differ a great deal from one machine to the next, by more than a factor of ten, and the differences are not idle: they shape what a cell can do in a given time. The second is that the chains are long. A protein is hundreds of monomers, a messenger RNA is thousands, and the genome is millions. A small rate times a huge length can give a time of seconds, minutes or hours, and a cell lives and dies by which. So the plan is simple. Learn the three rates, then multiply.

Before the cell, measure a synthesis rate with your own hands. The idea of a rate per worker, and of a build time that is the length divided by that rate, comes alive when you are the machine.

::: lab lab:f1-09-threading-beads (How fast can you thread beads?) {kind=home kit=kitchen hazard=1 minutes=30 replicates=3 control="thread the same number of beads a second time and check the two times agree to within a few seconds" people=none}
*Question.* How many beads can you thread onto a string each second, and how long should it take you to thread a chain of a set length?

*Your prediction.* Before you measure, guess your own rate in beads a second, then use @eq:f1-09-build-time to predict how long a chain of 100 beads will take. Write both down.

::: safety
A small hazard only. Beads and a needle are a choking and a sharp risk for a young child, so an adult threads for a child under six, and nobody puts a bead in the mouth. Nothing here is eaten.
:::

*You need.* A pile of at least 120 beads with holes, a shoelace or a stiff string (a blunt bodkin helps), a clock or a phone with a stopwatch, and paper.

*Steps.*

1. Lay out 100 beads where you can reach them. Start the stopwatch and thread beads onto the string one at a time until all 100 are on. Stop the clock. Write down the time in seconds.
2. Your synthesis rate is the number threaded divided by the time: $k = 100 / t$ beads a second.
3. Repeat the whole run three times, resting between, and take your lowest and highest rates as a range.
4. Now predict, with @eq:f1-09-build-time, how long a chain of 250 beads would take at your middle rate. Thread 250 and check the prediction against the clock.

*Analysis.* Most people thread about one bead a second, so 100 beads take a minute or two. Your rate is slower than a ribosome by a large factor, which is the point: the ribosome adds about 20 amino acids a second, roughly twenty times your speed, and it never tires. Your three times give an honest range, not one exact figure, exactly as a measured cell rate does.

*What could be wrong.* If the beads are tangled or the holes are small, you spend time hunting and threading slows, so lay the beads out first. If you count the start bead or miscount the pile, the rate is off, so count the pile before you start. A single run is not enough, because your speed changes as you warm up and tire; the spread across runs is the real result.

*Next.* Thread with a friend in a line, each adding beads to the same string in turn, and measure the rate of the line. Does a line of four people thread four times as fast, or does handing the string along cost time? A cell runs many ribosomes on one messenger RNA at once for exactly this reason.
:::

The bead line also shows the second half of the chapter in miniature. One threader is slow, but a hundred threaders working at once finish a hundred chains in the time one threader finishes one. A cell faces the same choice. It cannot make one ribosome run faster than its fixed rate, so to build protein quickly it runs many ribosomes at once. How many it needs is the question of @sec:building-a-cell. First, the single machine.

::: check chk:f1-09-what-is-rate
In your own words, what is a synthesis rate, and in what units would you give the rate of a ribosome and the rate of a DNA polymerase?
:::

::: check chk:f1-09-build-time
A machine adds monomers at a rate $k$ to a chain of length $N$. Write the time to build the chain, and use it to find the time for a 600-nucleotide RNA built at 60 nucleotides a second.
:::
