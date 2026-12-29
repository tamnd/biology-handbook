---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:g2-05-both-ways {level=1 kind=context}
The start of the message of human beta-globin has this coding strand: 5'-ACATTTGCTTCTGACACAAC-3'.

1. Write the RNA with its ends.
2. Write the template strand from its 3' end.
3. Somebody takes the coding strand by mistake as the template. Write the RNA that this would give, from its 5' end. How does it differ from yours?
:::

::: exercise exr:g2-05-seconds {level=1 kind=computation}
A polymerase of *E. coli* makes 47.7 letters in a second.

1. How long does it need for the message of *lpp*, with about 320 letters?
2. How long for a gene that codes for 500 amino acids? Count the coding part only.
3. A message has a half-life of \qty{5}{min}. How many times could a polymerase make the *lpp* message in that time?
:::

::: exercise exr:g2-05-which-polymerase {level=1 kind=context}
Which RNA polymerase of a human nucleus makes each of these?

1. The message for insulin.
2. The RNA that is cut into the large RNAs of the ribosome.
3. A transfer RNA.
4. The message for a protein that is part of the ribosome.
:::

::: exercise exr:g2-05-score-by-hand {level=1 kind=data}
Here are the box pairs of four promoters of *E. coli*, from the table of the chapter [@harley1990].

| Promoter | -35 box | Letters between | -10 box |
| --- | --- | --- | --- |
| *spc* | TACCCA | 17 | TATAAT |
| *gal* P2 | GTCACA | 16 | TATGCT |
| M1 RNA | GTGACA | 17 | TATACT |
| *rrn* X P1 | TTGTCT | 16 | TATAAT |

1. Give each its score, one point for each letter that agrees with TTGACA and TATAAT.
2. Add up the points of the four -35 boxes, and those of the four -10 boxes. Which box is nearer to the consensus here?
3. Name all the single changes that would raise the promoter of M1 RNA to eleven points.
:::

::: exercise exr:g2-05-traffic {level=2 kind=estimation}
On the genes for ribosomal RNA one polymerase stands for each 85 base pairs, and each goes at about 42 letters in a second [@french1989; @gotta1991].

1. How much time lies between two polymerases that pass the same point?
2. How many finished RNAs leave one gene in a minute?
3. A cell has seven such groups of genes. For its division it has to add 20,000 ribosomes (a rounded number), with one RNA of each kind in each. How many minutes does it take with one copy of each group? What does this say about the number of copies in a cell that divides each 20 to 30 minutes?
:::

::: exercise exr:g2-05-find-the-hairpin {level=2 kind=data}
In *E. coli* the short message before the *thr* genes ends in this way (coding strand):

5'-GCCCGCACCTGACAGTGCGGGCTTTTTTTTT-3'

1. Write the RNA. Find the longest stem whose two halves pair without a fault, and give the loop.
2. How many G with C pairs does the stem have?
3. Compare it with the stem of *lpp* in @fig:g2-05-terminator. What speaks for the one, and what for the other, if you ask which holds better?
4. A mutant has GCCCGCACCTGACAGTGCGGGCTTCTACGTA. What happens at this place?
:::

::: exercise exr:g2-05-faults {level=2 kind=computation}
RNA polymerase of *E. coli* puts in 4.63 wrong letters for 100,000.

1. How many faults does a message with the 3,072 coding letters of *lacZ* have on average?
2. Which share of such messages has no fault at all? (Use $(1-p)^n$.)
3. A cell makes 20 proteins from each message. What is the difference between a fault of the DNA in this gene and a fault in one message, counted in proteins?
:::

::: exercise exr:g2-05-expected-by-chance {level=2 kind=derivation}
Take a random text in which each of the four letters has the chance 1/4 at each place.

1. What is the chance that six given places read TATAAT?
2. The genome of *E. coli* K-12 has 4,641,652 base pairs. How many TATAAT do you expect on both strands together?
3. The true count is 1,036. Give a reason why it need not agree with your number. Does this show that TATAAT does harm in a wrong place?
:::

::: exercise exr:g2-05-two-changes {level=2 kind=context}
A gene is hardly read, although its boxes are perfect: TTGACA and TATAAT.

1. The number of letters between the boxes is 21. Explain, with the shape of sigma, why the gene is read so little.
2. Four letters between the boxes are taken out. What do you expect?
3. In another gene ten letters are put in between, so that both boxes lie on the same side of the helix again. Would you expect much reading? Give your reason.
:::

::: exercise exr:g2-05-swap {level=2 kind=context}
You have core enzyme, sigma-70, sigma-32, and a DNA in one piece with two genes. Gene A has a promoter for sigma-70. Gene B has one for sigma-32.

1. Fill in: which RNA do you expect with the core only, with sigma-70, with sigma-32, and with both?
2. With both there is twice as much sigma-70 as before, and less RNA of B is made. The enzyme has not been harmed. What does this suggest?
3. Which control tells you that the DNA was in one piece?
:::

::: exercise exr:g2-05-promoter-changes {level=2 kind=data}
The TATA box of human beta-globin reads CATAAAA, with its first letter at place -32.

1. Which letter stands at place -28?
2. A person has the change from A to G there, on one of the two chromosomes. The gene on the other is healthy. Cells in culture make a fourth of the normal message from the changed gene. How much message is there in all, compared with two healthy genes, if nothing else changes?
3. Could you find this change by reading the sequence of the protein? And by reading the message?
:::

::: exercise exr:g2-05-coupled {level=2 kind=computation}
In a bacterium a polymerase makes 48 letters in a second, and a ribosome joins 16 amino acids in a second. The first ribosome starts when 100 letters of the message are there. (Rounded numbers.)

1. How many letters lie between the polymerase and the first ribosome after one minute?
2. A drug slows the ribosomes to 8 amino acids in a second, and suppose the polymerase goes on as before. How long is the bare stretch after a minute?
3. What can rho do now? What do you expect for the end of the message?
:::

::: exercise exr:g2-05-score-table {level=3 kind=derivation}
A pair of boxes has twelve letters. In a random text each agrees with the chance 1/4.

1. Write the chance for exactly $k$ points, and calculate the chance for nine or more.
2. For each place of a -10 box there are five distances, 15 to 19. About how many places of the genome do you expect to have nine or more points? Use 9,283,304 places.
3. The program counted 14,257. Name two reasons why your number is not the same.
4. How many places with all twelve letters do you expect? The program found one.
:::

::: exercise exr:g2-05-better-rule {level=3 kind=data}
Open the data folder `data/G2/ecoli-promoters`. It has the 53 promoters and 100 random pieces.

1. Take 40 promoters and count each letter at each place of their boxes. Give a letter the more points, the more often it stands there. The logarithm of its share divided by 1/4 is a good choice.
2. Score the 13 other promoters and the random pieces with your new rule.
3. Choose the limit so that half of the 13 promoters pass. Which share of the random pieces passes too? Do the same for the plain rule of the lab.
4. Why must you not use the 13 when you count? What does the small number 13 do to your answer?
:::

::: exercise exr:g2-05-plan-the-messenger {level=3 kind=context}
You study a single-celled organism with a nucleus. You want to know whether its messages last minutes or hours. Plan an experiment on one page. Say how you mark new RNA or stop the making of RNA, and how you part messages from the RNA of ribosomes. Say how often you take samples, and which two controls you need. Draw the graph that you expect for a half-life of five minutes and for one of five hours.
:::
