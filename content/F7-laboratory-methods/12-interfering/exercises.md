---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:f7-12-needed-or-enough {level=1 kind=context}
Say for each sentence whether it is about *needed*, about *enough*, or about neither.

1. Without gene R no root hairs grow.
2. A leaf cell to which gene R was added grows root hairs.
3. Gene R is copied ten times more in roots than in leaves.
4. Plants without gene R have root hairs in wet soil and none in dry soil.
:::

::: exercise exr:f7-12-wrong-letters {level=1 kind=computation}
Take words of 20 letters from A, C, G and T.

1. How many words differ from a given word in exactly one letter?
2. How many differ in exactly two letters?
3. A small RNA needs only 12 fitting letters. How many words of 12 letters are there?
:::

::: exercise exr:f7-12-corrected-rest {level=1 kind=computation}
The numbers are made up. Bands of protein Y and of the loading control:

| Lane | Y | Loading control |
| --- | --- | --- |
| RNA that fits nothing | 200 | 100 |
| RNA 1 against Y | 40 | 80 |
| RNA 2 against Y | 36 | 120 |

Calculate for each RNA how many percent of Y are left. Which of the two would you use, and what else would you want to know about it?
:::

::: exercise exr:f7-12-in-step {level=1 kind=computation}
After a cut, a made-up set of 12 strains was read. They had lost 1, 1, 2, 3, 3, 4, 6, 7, 8, 9, 10 and 12 letters.

1. In how many strains is the reading of the gene out of step?
2. Which strains would you not call a knockout without a further test?
:::

::: exercise exr:f7-12-waiting-time {level=2 kind=computation}
A stable protein gets less only by the growth of the cells, which halves it at each division. No new protein is made. The cells divide every 20 hours.

1. How many divisions does it take until less than 10 percent is left?
2. How many hours is this?
3. A second protein is also broken down, so that half of it is gone every 5 hours even without growth. How much of it is left after 20 hours, if both losses are counted?
:::

::: exercise exr:f7-12-another-rescue {level=2 kind=data}
Colonies from 100 cells after a mild warming and strong heat, with made-up numbers for a gene P.

| Strain | Culture 1 | Culture 2 | Culture 3 |
| --- | --- | --- | --- |
| with P | 62 | 58 | 60 |
| without P | 10 | 14 | 12 |
| P put back | 40 | 44 | 36 |
| empty carrier | 24 | 20 | 22 |

1. Calculate the four means.
2. Which part of the loss comes back through the gene?
3. Somebody compares "P put back" with "without P". Which part do they find, and what is wrong with it?
:::

::: exercise exr:f7-12-three-guides {level=2 kind=computation}
In a made-up laboratory one guide in four slows the cells for a reason that has nothing to do with the target.

1. How likely is it that two independent guides both do so?
2. How many independent guides are needed so that this chance falls below 1 in 100?
3. In 1,000 genes that do no harm, two guides each are tried. How many genes look harmful although they are not?
:::

::: exercise exr:f7-12-how-long-a-word {level=3 kind=derivation}
A genome has $N$ places at which a word can begin, both strands counted. Its letters are equally common and fall by lot.

1. Show that a word of $L$ letters is expected $N/4^L$ times.
2. For yeast take $N = 24300000$. What is the shortest word that is expected less than once?
3. Do the same for $N = 6000000000$.
4. A guide has 20 letters. Is it long enough by this measure? What does the measure leave out?
:::

::: exercise exr:f7-12-rise-and-need {level=2 kind=data}
A made-up collection holds 5,000 yeast strains, each without one gene. In salt, 400 genes make more messenger. In salt, 250 strains grow badly, and 24 of these lack one of the 400 genes.

1. Which part of the genes that rise is needed in salt?
2. Which part of all genes is needed in salt?
3. Does a rise tell you anything here about the need? Compare the two parts.
:::

::: exercise exr:f7-12-our-word {level=2 kind=data}
For the word of @lab:f7-12-near-matches we found these numbers of places.

| Wrong letters | Chromosome | Shuffled | Expected by lot |
| --- | --- | --- | --- |
| 5 | 3 | 2 | 1.6 |
| 6 | 23 | 17 | 11.8 |
| 7 | 148 | 119 | 71.0 |
| 8 | 632 | 552 | 346.1 |

1. Divide the column "shuffled" by the column "expected by lot" for 7 and for 8 wrong letters.
2. The word has 13 letters A or T, and on the chromosome 61 letters in 100 are A or T. Explain the result of question 1.
3. What does the difference between "chromosome" and "shuffled" tell you, and how sure can you be with one word?
:::

::: exercise exr:f7-12-mixed-dish {level=2 kind=computation}
Cells with a green mark have lost gene Q, and cells without the mark have not. They start in one dish, half and half. The normal cells divide once a day. The numbers are made up.

1. The green cells need 1.25 days for a division. How many divisions has each kind behind it after 10 days?
2. What part of the dish is green then?
3. Why is this test sharper than counting two dishes?
:::

::: exercise exr:f7-12-read-a-claim {level=2 kind=context}
A made-up summary says: "We turned down gene D in cultured worm cells with a small RNA. The messenger of D fell to 30 percent of its value in untreated cells. The cells moved more slowly. We conclude that D is the motor of the cell."

Name four doubts, and for each the experiment that would remove it.
:::

::: exercise exr:f7-12-mothers-supply {level=2 kind=estimation}
The egg of a fish holds messenger that the mother made. Suppose half of it is gone every 4 hours.

1. Estimate how much is left after one day.
2. The protein made from it is stable. When would you begin to trust that a mutant fish lacks the protein?
3. How could you get rid of the mother's supply?
:::

::: exercise exr:f7-12-relatives {level=3 kind=data}
Use `count.py` and the data set `yeast-chromosome-one`.

1. Run the program with `--own` and check the 348 of 2,000.
2. Change it so that it prints the places on the chromosome of the words that have a near match. Make a rough map: how many of them lie in the first tenth, in the middle and in the last tenth?
3. Do the same with the shuffled chromosome. What do you expect, and what do you find?
4. Write three sentences: what does your map say about the choice of a guide, and what can one chromosome not tell you?
:::

::: exercise exr:f7-12-a-pair-of-papers {level=3 kind=context}
Look for two published reports on one gene of yeast, the worm or the zebrafish that used two methods and got two answers. Reviews of morpholinos and of RNA interference are a good start.

1. Fill in the table of six reasons from @sec:why-two-methods-disagree for your pair. Which rows did the authors test?
2. Which one experiment would you add?
3. Write the result of both sides in two sentences each, so that both groups would agree with your words.
:::
