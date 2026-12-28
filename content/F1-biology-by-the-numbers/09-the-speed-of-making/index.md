---
title: The speed of making
---

::: figure fig:f1-09-opening-plate {fig=f1-09-opening-plate width=1 alt="Three assembly lines drawn one above the other, each a track with a machine on it that adds beads to a growing chain. The top line is a ribosome building a protein, and it adds about twenty units each second, drawn as one bead. The middle line is an RNA polymerase copying DNA into RNA, and it adds about sixty units each second, drawn as three beads. The bottom line is a DNA polymerase copying DNA, and it adds about a thousand units each second, drawn as a chain of fifty beads in the same time. A note says that one bead stands for twenty monomers. A clock beside the three lines reads one second. The picture shows that the three making-machines of a cell run at different, measured speeds."}
The three machines that build the large molecules of a cell, each shown as an assembly line adding one monomer at a time. In one second the ribosome adds about 20 amino acids, the RNA polymerase about 60 nucleotides, and the DNA polymerase about 1000 nucleotides. One bead stands for 20 monomers. Rates from [@bremer1996], [@vogel1994] and [@cooper1968]; gathered in [@milo2015].
:::

In 1968 Stephen Cooper and Charles Helmstetter timed one of the oldest puzzles in the study of bacteria. An *Escherichia coli* cell in a rich broth divides about every 20 minutes. Yet when they measured how long the cell takes to copy its single loop of DNA, from the start of a round to its end, they found about 40 minutes [@cooper1968]. The sum does not close. A cell that needs 40 minutes to copy its DNA cannot hand a full copy to each daughter every 20 minutes, unless something in the simple picture is wrong. Cooper and Helmstetter found what it was, and the answer is the heart of this chapter: a cell does not wait for one copy to finish before it starts the next.

To reach that answer you first need the speeds. A cell builds its large molecules on assembly lines. A ribosome reads a strand of messenger RNA and adds amino acids to a growing protein, one at a time. An RNA polymerase runs along DNA and adds nucleotides to a growing strand of RNA. A DNA polymerase copies DNA the same way, nucleotide by nucleotide. Each machine has a speed that someone has measured, in monomers added each second, and from that speed you can work out how long any job takes: divide the length of the chain by the rate. This chapter learns the three speeds, uses them to time one protein and one genome, and then steps back to the whole cell.

The reward is a set of numbers you can carry and a way to think with them. You will be able to say how long a cell needs to build a typical protein, how long to copy its genome, how many ribosomes a fast-growing cell must run to keep up with its own growth, and why none of these times can be cheated below a floor set by the speed of the machines. The puzzle of the 20-minute cell is the first worked case, and the floor under the division time is the last.

## Goals

After this chapter you can:

- state the synthesis rate of a ribosome, an RNA polymerase and a DNA polymerase of a bacterium, each with its organism and condition, in monomers added each second;
- turn any one of these rates into a build time, by dividing the length of the chain by the rate, and give the answer with an honest range;
- estimate the time to build a typical protein of 300 amino acids, and show that it is about 15 seconds;
- estimate the time for one replication fork to copy the *E. coli* genome, and explain why the cell uses two forks and why even two are not always enough;
- estimate the number of ribosomes a fast-growing cell must run to double its protein in one division time, and check the answer against the measured count;
- explain why the speed of the machines sets a floor under the time a cell needs to divide, and how overlapping rounds of copying push past one such floor.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f1-09-ready
1. A protein is a chain of which building blocks, and roughly how many of them make a typical bacterial protein? (Volume C1, and Chapter 5.)
2. About how many protein molecules are there in one growing *E. coli* cell? (Chapter 5.)
3. About how long does a small protein take to cross an *E. coli* cell by diffusion, a fraction of a second or many minutes? (Chapter 8, and Volume C1.)
4. A machine adds 10 beads a second to a string. How long does it take to add 200 beads? (School mathematics.)
5. The honest middle of a range that spans factors, such as 500 to 1000, is not the plain average. What is it called? (Chapter 3.)
:::

## The map of the chapter

The way through the chapter is in @fig:f1-09-chapter-map. The first three stops learn the speeds, one machine at a time. The next two put the speeds to work, on one protein and on one whole cell. The last two gather the chapter and clear up the common mistakes.

::: figure fig:f1-09-chapter-map {fig=f1-09-chapter-map width=0.9 alt="A path with seven stops, in two rows, each read from left to right, each with a number and a small icon. One, the assembly line, a track with a bead added. Two, the ribosome, a two-part ribosome on a strand. Three, the polymerases, two strands splitting. Four, copying the genome, a circle with two forks. Five, building a cell, a dividing cell with a clock. Six, the speed of making across scales, a stack of bars. Seven, wrong ideas to watch for, a warning triangle. The first three learn the speeds, the next two use them, and the last two gather the chapter."}
Seven stops, in the order you meet them. You meet the idea of a making-speed in @sec:the-assembly-line, time the ribosome in @sec:the-ribosome, add the two polymerases in @sec:the-polymerases, copy the genome in @sec:copying-the-genome, build a whole cell in @sec:building-a-cell, and gather it all in @sec:speed-of-making-across-scales and @sec:speed-of-making-wrong-ideas.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. A ribosome builds a typical protein of about 300 amino acids. Does this take about a thousandth of a second, about 15 seconds, or about 15 minutes? Write your guess.
2. One copying machine runs from one point on the *E. coli* loop and copies the whole thing. The cell can divide in 20 minutes. Can one such machine, at its measured speed, copy the loop in 20 minutes? Answer yes or no, and say what the cell does about it.

@sec:the-ribosome answers the first question, and @sec:copying-the-genome answers the second.
