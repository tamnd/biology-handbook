---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:g2-09-three-rulers {level=1 kind=computation}
Exon 1 of the beta-globin gene holds places 1 to 142, intron 1 places 143 to 272, exon 2 places 273 to 495, intron 2 places 496 to 1345. The coding part starts at place 51.

1. c.364G>T: which codon, which letter of it, and which place?
2. Place 125: which coding letter, which codon, which letter of it?
3. c.93-21G>A: which place?
:::

::: exercise exr:g2-09-which-class {level=1 kind=context}
Sort these changes of codons into silent, missense and nonsense. For two of them the three classes are not enough. Say why.

1. CAG to TAG
2. CTG to TTG
3. TGG to CGG
4. GGT to GGC
5. TAA to CAA, at the end of the coding part
6. ATG to ACG, at the start of the coding part
:::

::: exercise exr:g2-09-two-neighbourhoods {level=1 kind=computation}
Write down the nine neighbours of AAG (lysine) and of CGA (arginine), and count the silent, missense and nonsense changes. Which of the two codons is safer against a change of one letter?
:::

::: exercise exr:g2-09-score-the-site {level=1 kind=computation}
The normal start of intron 1 reads CAG|GTTGGT. Compare with CAG|GTAAGT, and count the letters that agree after each change.

1. Base 5 of the intron, G to C.
2. Base 6 of the intron, T to C.
3. Base 3 of the intron, T to A.
4. Base 1 of the intron, G to A.

Which of the four changes do you expect to do no harm? For which one does the count mislead you?
:::

::: exercise exr:g2-09-newspaper {level=1 kind=context}
A made-up headline says: "Alarm: seven of ten people carry a mutation in the gene for haemoglobin." The article is about c.9T>C. Write three sentences that put it right.
:::

::: exercise exr:g2-09-where-is-the-join {level=1 kind=context}
Four beta-globin genes have an early stop: at codon 18 (place 102), at codon 40 (place 298), at codon 100 (place 478) and at codon 122 (place 1394). Exon 2 ends at place 495. Use the rule of 50 bases. For which of them do you expect a normal amount of message? For which is your answer least sure?
:::

::: exercise exr:g2-09-enzyme-test {level=2 kind=data}
The enzyme MstII cuts DNA at CCTNAGG, where N is any base [@arishi2021]. The coding strand of the normal gene reads ACT CCT GAG GAG AAG from codon 5 on.

1. Is the site there in the normal gene, in the gene of haemoglobin S (GTG), in the gene of haemoglobin C (AAG), and in the gene that has lost the A?
2. A test cuts the DNA of a person with this enzyme and finds that one of the two genes is not cut at this place. The report says "carrier of haemoglobin S". What else can it be?
3. Which second test would you ask for?
:::

::: exercise exr:g2-09-two-letters-gone {level=2 kind=computation}
From codon 7 on the coding strand reads

```text
GAG GAG AAG TCT GCC GTT ACT GCC CTG TGG GGC AAG GTG AAC GTG GAT GAA
```

In c.25_26del the first two A of codon 9 are lost. Write the new codons, translate them with the table of Chapter 7, and find the stop. How many amino acids has the chain, and how many of them are wrong? Compare with p.Lys9ValfsTer14.
:::

::: exercise exr:g2-09-ag-twice {level=2 kind=computation}
The coding strand of beta-globin ends like this, from codon 145 on:

```text
AAG TAT CAC TAA GCT CGC TTT CTT GCT GTC CAA TTT CTA TTA AAG G
```

Suppose that the AG of codon 145 is doubled, so that the row begins AAG AGT ATC.

1. Read on to the new stop. How many amino acids has the chain?
2. Do you expect much or little of the message? Give the reason.
3. Do you expect the effect in a person with one such gene to be mild for sure?
:::

::: exercise exr:g2-09-three-hidden-joins {level=2 kind=computation}
With the first base of intron 1 changed, the message is cut 38 or 16 bases before the end of exon 1, or 13 bases into the intron.

1. How many bases does the message lose or gain in each case, and what is the remainder after division by three?
2. Exon 1 holds 92 coding letters. Which is the last codon that is whole and right in each case?
3. A fourth hidden place, 15 bases before the end of exon 1, would give another kind of protein. Which?
:::

::: exercise exr:g2-09-odd-and-even {level=2 kind=derivation}
Prove, without counting them, that the number of silent changes among the 549 is even, and that the number of missense changes is even. What follows for the number of nonsense changes? Check it with the table in @sec:silent-missense-nonsense.
:::

::: exercise exr:g2-09-new-sickle {level=2 kind=estimation}
About 130 million children are born in a year. Use a rate of $1 \times 10^{-8}$ for each base in each generation, with a third of it for each of the three possible exchanges. About how many children in a year get the sickle change as a *new* mutation? Compare with the 10 of 100 genes in the African group of the 1000 Genomes Project. Where do nearly all sickle genes come from?
:::

::: exercise exr:g2-09-enough-people {level=2 kind=estimation}
A variant sits in 1.5 percent of the chromosomes of a group.

1. What is the chance to see it at least once in 20 people of this group?
2. How many people do you need for a chance of 95 percent?
3. A study compares its patients with 200 healthy people, none of them from this group. What can it say about the variant?
:::

::: exercise exr:g2-09-test-a-silent-change {level=3 kind=context}
In a family with an inherited disease, the only difference that was found in a gene is a silent change in the middle of an exon. Plan how to find out whether it is the cause. Name the question, the experiment with cells in culture, two controls, and the result that would speak for each answer. Then say what the experiment cannot tell.
:::

::: exercise exr:g2-09-all-of-a-gene {level=3 kind=data}
Take the coding part of beta-globin from the data set `beta-globin`. With a spreadsheet or a short program, make all changes of one letter in its 147 sense codons.

1. Count the three classes, and compare with 323, 966 and 34.
2. At how many codons can one change make a stop? Which kinds of codon never can?
3. Give each missense change its step on the scale of Kyte and Doolittle. Which part of them has a step of at most 1?
4. Which facts about the protein would you need to say which of the 966 do harm?
:::
