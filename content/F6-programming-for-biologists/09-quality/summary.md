---
title: Summary
---

- A machine reads DNA by building a partner strand on hundreds of copies at once, one letter in each round. A read is the row of letters for one piece (@sec:how-a-machine-reads-dna).
- A FASTQ file has four lines for each read: name, letters, plus, signs. The sign `@` can also stand in a score line (@sec:four-lines-for-each-read).
- A sign minus 33 is the Phred score, and the score is $Q = -10 \log_{10} p$. Ten points more, one zero more (@sec:a-letter-for-a-doubt).
- To know how many wrong letters a read has, turn each score into a chance and add the chances. The average score hides the poor letters that matter most (@sec:add-chances-not-scores).
- The doubt grows along the read. Copies fall out of step, and behind a short piece the machine reads the adapter and then noise (@sec:doubt-along-the-read).
- Cut the adapter first, then judge. Write the rule down, and count what each step took (@sec:keep-trim-or-discard).
- A rule has a price: 167 good reads lost in one order of the steps, 5 in the other. Faults scatter, and changes in the DNA agree (@sec:does-the-read-fit-the-genome).
- Living things copy DNA far better than a machine reads it, so each place is read many times (@sec:read-quality-across-scales).

You can now read a file of sequencing reads, keep the good ones by a rule that you can defend, and say how many you lost. The milestone program of this part does the same: it counts what it leaves out and says why.

@fig:f6-09-summary puts the chapter on one picture.

::: figure fig:f6-09-summary {fig=f6-09-summary width=1 alt="Six letters of a made-up read, each with its sign, its score and its chance of being wrong as a red bar. The bars fill a cup to 0.61 of one wrong letter. Is it less than one? With yes the read is kept and held against the genome of the virus, with no it is set aside."}
From a sign to a decision. Cover the numbers, and work out the 0.61 from the six signs.
:::

## New terms

| New term | Section |
| --- | --- |
| sequencing read | @sec:how-a-machine-reads-dna |
| FASTQ format | @sec:four-lines-for-each-read |
| Phred score | @sec:a-letter-for-a-doubt |
| adapter | @sec:doubt-along-the-read |

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $p$ | chance that a letter of a read is wrong | @sec:a-letter-for-a-doubt |
| $Q$ | Phred score of a letter | @sec:a-letter-for-a-doubt |
| $L$ | length of a sequence, in letters | @sec:add-chances-not-scores |

## Recall

Close the book and answer on paper.

::: check chk:f6-09-recall
1. What stands in the four lines of a read in a FASTQ file?
2. A letter has the score 30. What is the chance that it is wrong?
3. Why must you not average the scores of a read?
4. Name two reasons why the end of a read is poorer than its middle.
5. Why do you cut the adapter before you judge the read?
6. A letter differs from the genome in the file. What makes you believe that the DNA itself has changed?
7. What is the difference between a slice and a map? (Chapter 5, Many things.)
8. Why do two samples of beans from one drawer have different means? (Volume F4.)
:::
