---
title: Quality
---

::: figure fig:f6-09-opening-plate {fig=f6-09-opening-plate width=1 alt="At the top left phage lambda, a virus with a six-cornered head and a long tail. Beside it a long bar, one read of 154 letters, with a window that opens to a row of 28 letters, 112 to 139. A red column on each letter shows the chance that it is wrong. Below runs the genome with the same letters, except at the marked places 120 and 136: there the read has T and the genome has A and G."}
A machine read 154 letters of the DNA of phage lambda and said, letter by letter, how far to doubt each one. The red columns are its doubts. Two of the letters differ from the published genome [@foley2023; @sanger1982].
:::

A small drop of water holds the DNA of phage lambda, a virus of bacteria. Somebody puts it into a machine that reads DNA. Some hours later the virus is a text file: rows of A, C, G and T, cut into short pieces. Under each row stands a second row of odd signs, such as `>>A1A1DFFF@B1AE1F1A1`. It looks as if a cat had walked over the keyboard.

Those signs are the honest part of the file. Each one says how far to doubt the letter above it.

Take piece number 64, the one in @fig:f6-09-opening-plate. It has 154 letters. Its signs promise that 1.84 of them are wrong, so about two. They do not say which two. For this virus we can look it up, because its whole genome of 48,502 letters was published in 1982 [@sanger1982]. Laid along the genome, the piece fits from letter 44,033 on, and it differs in two places, letter 120 and letter 136. The promise was good.

Now take the DNA of a beetle that nobody has read before, or of a bacterium from a hot spring. There is no page to look it up, and the odd signs are all that you have. How far can you trust a letter, and which pieces do you put aside?

## Goals

After this chapter you can:

- say how a machine turns DNA into letters, and why it makes mistakes;
- read a file of sequencing reads by program, four lines at a time;
- turn a sign into a score and a score into the chance that a letter is wrong, by hand and by program;
- work out how many wrong letters to expect in a read, and say why the average score misleads;
- cut a read, keep it or set it aside by a rule, and count what the rule costs;
- tell a fault of the machine from a real change in the DNA.

## Are you ready?

These questions come from earlier chapters of this volume and from F4. The answers are at the start of the solutions.

::: check chk:f6-09-ready
1. The box `dna` holds the text `GATTACA`. What are `dna[0]` and `len(dna)`? (Chapter 3, Choices and loops.)
2. What does `lines.Scan()` do, and what does it answer at the end of the file? (Chapter 7, Files and tables.)
3. What is `letters[:4]` when `letters` holds `GATTACA`? (Chapter 5, Many things.)
4. Write the reverse complement of `GATTAC`. (Chapter 8, Sequences.)
5. A bag holds one red bean and 99 white ones. You draw a bean and put it back, 200 times. How many red beans do you expect? (Volume F4.)
:::

## The map of the chapter

@fig:f6-09-chapter-map shows the way.

::: figure fig:f6-09-chapter-map {fig=f6-09-chapter-map width=1 alt="A path with seven numbered stops and a small picture at each: the machine, four lines, one sign, add, along the read, cut or keep, and the genome with a virus."}
Seven stops, one for each section, from the glass plate of @sec:how-a-machine-reads-dna to the virus of @sec:does-the-read-fit-the-genome.
:::

## Predict

Write your answers on paper before you read on.

1. Two pieces of ten letters have the same average score, 20. Must you expect the same number of wrong letters in both?
2. Where do you expect more mistakes in a read: at the start, in the middle or at the end?
3. A careful person puts each doubtful read aside. What does that cost, if it costs anything?

@sec:add-chances-not-scores answers the first question, @sec:doubt-along-the-read the second, and @sec:does-the-read-fit-the-genome the third.
