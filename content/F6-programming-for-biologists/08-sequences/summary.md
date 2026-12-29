---
title: Summary
---

- A sequence is a text of the letters A, C, G and T, written from 5' to 3'. The FASTA format puts a line with `>` and a name before the letters. Join the lines first and compare the length with a known one (@sec:a-genome-in-a-text-file).
- Counted in windows, the share of G and C in phage lambda is above 55 percent on the left and below 50 on the right (@sec:the-letters-of-lambda-counted).
- The other strand is the reverse complement: swap each letter for its partner and turn the row round. Twice gives the start. Test the program with a known answer too (@sec:the-other-strand-by-program).
- A strand is read in groups of three, in one of three frames, and the other strand has three more. The table of codons is a map from 64 codons to 21 meanings. So you can go from DNA to protein without a doubt, and not back (@sec:three-letters-at-a-time).
- An open reading frame starts with ATG and runs to the first stop in the same frame. The phage has 67 with 100 codons or more, and 46 of them end at the stop of a known gene (@sec:open-frames-in-a-virus).
- Shuffled letters show what chance can do: about 10 frames of 100 codons or more on average. What is left need not be a gene (@sec:frames-by-chance).

@fig:f6-08-summary puts the chapter on one picture.

::: figure fig:f6-08-summary {fig=f6-08-summary width=1 alt="A sheet with letters leads to two rows of letters with arrows in opposite directions, and then to a row with brackets of three. At the lower right six lines carry dark and white boxes, and beside them a die stands for the shuffled text. At the lower left a question mark stands beside a chain of beads, a shadow and a die."}
Tell the story in your own words: one text, two strands, six readings, a list of candidates, and three explanations for each of them.
:::

You can now give the program of this volume a new part: it reads a genome from a file and lists the open frames of both strands.

## New terms

| New term | Section |
| --- | --- |
| sequence as text | @sec:a-genome-in-a-text-file |
| bioinformatics | @sec:a-genome-in-a-text-file |
| FASTA format | @sec:a-genome-in-a-text-file |
| reverse complement | @sec:the-other-strand-by-program |
| reading frame | @sec:three-letters-at-a-time |
| open reading frame | @sec:open-frames-in-a-virus |

## Symbols

| Symbol | Meaning |
| --- | --- |
| $L$ | length of a sequence, in letters |

## Recall

These questions go back to earlier chapters of this volume and to Volume F4. Answer from memory.

::: check chk:f6-08-recall
1. The text `s` has five letters. What happens when the program asks for `s[5]`, and which index has the last letter? (Chapter 3.)
2. What is the difference between `i < len(s)` and `i <= len(s)` in the head of a loop? (Chapter 3.)
3. Why does a function that cannot answer give back an error value, and not the number 0? (Chapter 4.)
4. Two slices were cut from the same row of boxes. You write into the first. What can happen to the second? (Chapter 5.)
5. What does the second name get in `v, ok := table["ATG"]`? (Chapter 5.)
6. A test passes. What does it show about the program, and what does it not show? (Chapter 6.)
7. What is the use of `defer file.Close()`, and when does it take effect? (Chapter 7.)
8. A program that cleans a table drops three rows. What should it leave behind? (Chapter 7.)
9. What stays the same and what is destroyed when you shuffle the labels of an experiment? (Volume F4.)
10. You try many places and report the longest run that you found. Why must you count how many places you tried? (Volume F4.)
:::
