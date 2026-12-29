---
title: Sequences
---

::: figure fig:f6-08-opening-plate {fig=f6-08-opening-plate width=1 alt="A particle of phage lambda stands on the wall of a bacterium. Its head is cut open to show the DNA wound inside, and under it is a long thin tail. A thread of DNA leads from the head to the right, where it becomes a sheet with rows of the letters A, C, G and T, headed by the word lambda."}
A virus and its text. Written down as letters, the DNA in the head of phage lambda is a file that you can read with a short program. The letters on the sheet are the first of the real file.
:::

In a drop of dirty water, a particle with a round-looking head and a long thin tail meets the wall of a bacterium, as in @fig:f6-08-opening-plate. The tip of the tail holds on to a protein in the wall, and the thread that was packed in the head slides into the cell. The bacterium is *Escherichia coli*, and the particle is *Escherichia phage lambda*, a virus of bacteria. Later the cell may burst, and new particles come out.

What went in was one long molecule of DNA. In 1982 Frederick Sanger and co-workers published the order of all its 48,502 building blocks [@sanger1982]. Written with four letters, the whole virus fits in a file that is smaller than a photograph on your phone.

The file shows `GGGCGGCGACCTCGCGGG` and goes on like that for 809 lines. Nothing on it says where a gene begins. Somewhere in there is the plan of the tip of the tail. Can a program that you write yourself find it?

## Goals

After this chapter you can:

- read a file in FASTA format into one text, and check that you have all the letters and nothing else;
- count the letters of a genome in windows, and say what the counts show;
- write the other strand of a piece of DNA with a program, and test the program in two different ways;
- cut a sequence into groups of three in each of its reading frames, and turn the groups into the letters of a protein;
- find the open reading frames of a genome, and say which of them could be there by chance;
- explain why a long open reading frame is a good guess and not yet a gene.

## Are you ready?

You need no knowledge of DNA. The answers to these questions are at the start of the solutions.

::: check chk:f6-08-ready
1. The box `s` holds the text `"PETAL"`. What is `s[0]`, and what is `s[1:3]`? (Chapters 3 and 5.)
2. A map `count` has no entry for the word `"owl"`. What do you get from `n, ok := count["owl"]`? (Chapter 5.)
3. A function gives back an error value. What must the program do before it uses the other result? (Chapter 4.)
4. What does a test with a known answer compare? (Chapter 6.)
5. You shuffle the labels of an experiment a thousand times and compute the difference each time. What do these differences show? (Volume F4, Chapter 9.)
:::

## The map of the chapter

@fig:f6-08-chapter-map shows the way, from the file to a list of places that may be genes.

::: figure fig:f6-08-chapter-map {fig=f6-08-chapter-map width=1 alt="A winding path with six numbered stops and a small picture at each: a file, a row of bars, two rows of letters with arrows in opposite directions, letters under three brackets, a line with coloured bars, and a die."}
Six stops, one for each of the next six sections.
:::

## Predict

Write your answers on paper before you read on.

1. You shuffle all 48,502 letters of the virus, so that no message is left. Will the program still find something that looks like a gene?
2. A program that writes the other strand passes this test: when you use it twice, the first strand comes back. Can the program still be wrong?
