---
title: Speed, across scales
---

Take one word of 25 letters that is not in the genome, and look for it on one strand. In a genome with letters at random the walk makes about four comparisons for each three places. The table shows what this means for real sizes.

| Genome | Letters | Walk: comparisons | Sorted list: looks | Map: questions |
| --- | --- | --- | --- | --- |
| phage lambda | 48,502 | 65,000 | 16 | 1 |
| *Escherichia coli* | 4.6 million | 6.2 million | 23 | 1 |
| baker's yeast, *Saccharomyces cerevisiae* | 12 million | 16 million | 24 | 1 |
| rice, *Oryza sativa* | 389 million | 520 million | 29 | 1 |
| human | 3.1 billion | 4.1 billion | 32 | 1 |
| the fern *Tmesipteris oblanceolata* | 160 billion | 214 billion | 38 | 1 |

The sizes are from [@blattner1997; @goffeau1996; @irgsp2005; @nurk2022; @fernandez2024], and the last one is the largest genome known so far. The steps are calculated. Real genomes have many repeats, so a real walk needs somewhat more.

Read the rows from top to bottom. The genome grows more than three million times. The walk grows with it. The sorted list goes from 16 looks to 38. This is why a search through all known sequences can answer while you wait. BLAST, a program that biologists use each day, starts from short words that fit and looks further only around them [@altschul1990; @altschul1997].

**A cell has the same problem.** Before it divides, a cell must copy its whole genome. Most bacteria begin at one place on their ring of DNA [@goodall2023]. A human cell has about 6 billion letters to copy, and it begins at 30,000 to 50,000 places in each division [@mechali2010]. So each start serves 120,000 to 200,000 letters on average, a small part of the length that *E. coli* copies from its one start. Many hands at once are older than any computer. The cell shares out its work well, because one stretch of DNA can be copied without waiting for the others.

What stays the same across the scales is the question. How does the work grow when the thing grows? A biologist has asked this about bones, hearts and forests. Now you can ask it about a program.
