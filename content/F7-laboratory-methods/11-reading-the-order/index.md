---
title: Reading
---

::: figure fig:f7-11-opening-plate {fig=f7-11-opening-plate width=1 alt="Five rows with thirty letters each, all of them A, C, G or T, with one exception: in the last row, read 12,935, the letter of round 123 is N. Below, seven letters of that row are drawn large, T, T, N, A, A, G, A. Under each stands a sign, the capital letter I under the six known letters and a hash sign under the N."}
Five rows from a file of raw reads of baker's yeast [@enaf7ch11]. Each row is one piece of DNA. The rows are 151 letters long, and you see the letters 106 to 135. The sign below a letter tells how sure the machine is: I means sure, and the hash sign means that it does not know.
:::

A laboratory in Belgium put DNA of baker's yeast into a machine. The machine wrote a file, and the file is now open to all [@enaf7ch11]. It has 17,756,670 rows. Each row has 151 letters, and that is all: A, C, G and T, with no space, no comma and no title. This is what a genome looks like when it comes out of the machine.

You run your eye down the page. In row 12,935 there is a letter that does not belong. It is an N. There is no building block of DNA with this name. N stands for *any*. The machine looked, and it could not say what it saw.

One letter in doubt among thousands does not seem to matter. But look at the next row of the file, which is not in the picture. It has an N too, and at the same place, letter 123. So has the row after it, and so have three more. These six rows are six different pieces of yeast DNA. Why does the machine lose its sight for all of them at the same letter?

A machine that writes N is honest. More worrying is a letter that looks like all others and is wrong. The file holds such letters too. By our count there are about 13 in each 10,000, and no sign on the page shows which ones they are.

**How do you read a molecule that nobody can see, letter by letter, and how do you know which letters to believe?**

In this chapter you meet three ways to read DNA. Each turns the order of the letters into something that can be seen or measured: a length, a colour, a current. Each also has its own way to go wrong.

## Goals

After this chapter you can:

- read a sequence from a gel with four lanes, and say why the reader begins at the bottom;
- explain what a coloured peak, a spot of light and a step of current each tell about a letter;
- say why the last letters of a short read are worse than those in the middle;
- name the kind of error that each way of reading makes, and where in the DNA it makes it;
- calculate how often the majority of the reads over one letter is wrong;
- calculate which share of a genome gets no read at a given depth;
- name two faults that more reads do not repair.

## Are you ready?

If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:f7-11-ready
1. Three small pieces of DNA with 100, 200 and 400 pairs run in one lane of a gel. Which one is nearest to the start at the end? (Chapter 7.)
2. In fluorescence, light goes in and light comes out. Which of the two has the longer wavelength? (Chapter 8.)
3. One strand of DNA reads A, C, G, T, T in the direction 5' to 3'. What does the other strand read, also in the direction 5' to 3'? (Chapter 9.)
4. Which sample tells you that a method can find what it looks for? (Chapter 2.)
5. A fair die is thrown twice. How likely are two sixes? (Volume F4.)
:::

## The map of the chapter

@fig:f7-11-chapter-map shows the way. Sections 1 and 2 read chains by their length. Section 3 reads millions of spots at once, and Section 4 reads one molecule at a time. Section 5 puts the errors of all of them on one map. Section 6 asks how many reads are enough.

::: figure fig:f7-11-chapter-map {fig=f7-11-chapter-map width=1 alt="Seven numbered boxes joined by arrows, each with a small picture: 1 chains that stop, 2 four colours, 3 a million spots, 4 one long thread, 5 kinds of error, 6 thirty reads, 7 across scales."}
The way through the chapter. The numbers are the sections. The three questions at the bottom go with you through each of them.
:::

## Predict

Write your answers on paper before you read on, and keep the paper.

1. A machine makes one wrong letter in 100. You read the same place 30 times and let the majority decide. How often is the majority wrong: once in 100 places, once in 3,000, or less than once in a whole genome?
2. The reads of a file are as many as would cover the genome once from end to end. Which share of the genome has no read at all?

@sec:thirty-reads-over-one-letter answers both.
