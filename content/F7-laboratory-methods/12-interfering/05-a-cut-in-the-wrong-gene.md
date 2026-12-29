---
title: A cut in the wrong gene
---

You are looking for a street called Lime Street, and you get out at Line Street. A taxi driver in a hurry makes this mistake, and so does a molecule that looks for a word.

::: definition def:f7-12-off-target (Off-target effect) {lean="none: a term of laboratory practice"}
An **off-target effect** is a change that a tool causes at a place other than the chosen one, such as a cut in another gene or the loss of another messenger.
:::

## How many near matches by chance?

The guide of Cas9 has a word of 20 letters. The word fits its target without a fault. Cas9 also forgives. In a study with human cells, Yanfang Fu and co-workers looked for cuts at places that resemble the target. They found some for four of six guides, and at places with up to five wrong letters [@fu2013].

So count. A genome is a long row of the four letters, and by chance some of its words will look like yours.

::: example ex:f7-12-near-matches (Near matches in a genome that was thrown with dice)
*How many words are there?* Each of 20 places has one of 4 letters, so there are $4^{20} = 1099511627776$ words, more than a million million.

*How many of them differ from yours in at most three letters?* There is 1 word with no wrong letter. For one wrong letter, choose the place, 20 ways, and then one of 3 other letters. For two, choose 2 places of 20, which is 190 ways, and $3 \times 3$ letters. For three there are 1140 ways and 27 letters. Together
$$ 1 + 20 \times 3 + 190 \times 9 + 1140 \times 27 = 32551 $$

*How many places are there?* Yeast has about 12.16 million letters of DNA. Both strands count, so a word can begin at about 24.3 million places.

*How many near matches do we expect?* If all letters are equally common and fall by lot,
$$ \frac{24300000 \times 32551}{1099511627776} \approx 0.72 $$

A genome of 3,000 million letters has about 6,000 million places. There the same sum gives
$$ \frac{6000000000 \times 32551}{1099511627776} \approx 178 $$
near matches. One place in 16 has the letters GG next to it, which leaves about 11.
:::

Small RNAs are worse, for they need less. Aimee Jackson and co-workers found that a messenger could already be turned down when eleven letters in a row matched [@jackson2003]. A word of 11 letters has $4^{11} = 4194304$ forms, about four million. It is found by chance many times over in the messengers of any animal.

## A real chromosome was not thrown with dice

The sum above holds for letters that fall by lot. DNA does not. We counted on chromosome I of baker's yeast, the smallest one, with 230,218 letters [@bussey1995]. @fig:f7-12-near-matches shows the result.

::: figure fig:f7-12-near-matches {fig=f7-12-near-matches width=1 alt="Panel a: places with 4 to 8 wrong letters on a logarithmic axis. The line for letters by lot rises from 0.16 to 346, and the dots for 200 words drawn by lot lie on it. Panel b: words with a near match elsewhere, in 1,000. The sum gives 14, the shuffled chromosome 30, and the real chromosome 174."}
Near matches on chromosome I of baker's yeast. (a) Words drawn by lot, mean of 200 words, against the sum for letters by lot. (b) Words taken from the chromosome, and how many in 1,000 have another place that differs in at most three letters. Our own count.
:::

Words that were drawn by lot behave as the sum says. But a guide is never a word drawn by lot. It is a word *from the genome*. So we took 2,000 words from the chromosome itself and asked how many of them have a near match somewhere else on it. By lot you would expect
$$ \frac{460398 \times 32551}{1099511627776} \approx 0.0136 $$
or about 14 in 1,000. We found 348 in 2,000, which is 174 in 1,000.

A part of this comes from the letters: A and T are more common on this chromosome than C and G. So we shuffled all its letters and counted once more. Now 59 words in 2,000 had a near match, or about 30 in 1,000. The letters double the number, and their *order* makes it six times larger again.

The reason for that is history. Genes and pieces of chromosomes have been copied, and the copies still resemble each other. So the most dangerous near match is no accident. It is a relative of your gene, with a similar job.

::: lab lab:f7-12-near-matches (Count near matches of a made-up word) {kind=data data=yeast-chromosome-one hazard=0 minutes=50 people=none control="the same word in a shuffled copy of the chromosome" alt="A sheet with a word of 20 boxes, and under it a long row of letters in which one window is framed and three of its letters are marked as wrong."}
*Question.* How often does a word that means nothing come nearly true on a chromosome?

*Your prediction.* Write down how many places with at most five wrong letters you expect among the 460,398 places of both strands.

You need a computer with Python and the folder of the data set `yeast-chromosome-one`. No network is needed.

1. *Draw a word.* Throw a coin twice for each letter: heads heads is A, heads tails is C, tails heads is G and tails tails is T. Twenty letters make a word. Do not take one from a real gene, for the lab is about chance.
2. *Read the program.* Open `count.py`. Find the line that compares the word with a window, and the line that makes the word of the other strand. Say in your own words what each does.
3. *Count.* Run the program with your word. It prints the number of places for each number of wrong letters, and beside it the number expected by lot.
4. *Your control.* Run it again with the word "shuffled" after yours. The program mixes all letters of the chromosome. The same letters are there, and their order means nothing any more.
5. *Compare.* Write the three columns side by side: chromosome, shuffled, by lot.

*What could be wrong.* The four letters are not equally common on this chromosome: only 39 in 100 are G or C. A word with many A and T therefore finds more near matches than the sum says, in the real chromosome and in the shuffled one. And one word is one case. Ask three classmates for theirs.
:::

For our own word, CTTGGACTAATTTCTTGTGA, the program found 1 place with four wrong letters, 3 with five and 23 with six. In the shuffled copy it found 0, 2 and 17.

## Two words that have nothing in common

You cannot see every wrong cut, but you can make it show itself. Take a second guide, with another word from the same gene. Its target is the same, and its near matches are elsewhere.

::: example ex:f7-12-two-guides (Two independent guides)
Suppose, as a made-up number, that one guide in five hits something else that slows the cells. You find a guide after which the cells grow slowly. It may be the gene, or it may be the one in five.

Now a second guide does the same. That *both* are misled, each by its own near match, has the chance $0.2 \times 0.2 = 0.04$. For three guides it is $0.2^3 = 0.008$.
:::

The word *independent* holds the whole sum. Two guides share more than the gene. Both bring in Cas9, and both break the DNA, which by itself can slow a cell. If the gene has a close relative, both words may fit the relative as well. So a third kind of guide is needed: one that cuts at a place where no gene is known to be harmed. It shows what a cut does by itself.

::: evidence ev:f7-12-signature (Each small RNA has its own signature)
*Question.* Does a small RNA turn down its target only?

*Method.* Jackson and co-workers gave cultured human cells several small RNAs against the same gene. They then measured the messengers of many genes.

*Control.* Different small RNAs with one and the same target.

*Result.* The pattern of changed genes belonged to the small RNA and not to the target. Among the changed ones were messengers with only eleven matching letters in a row.

*Rules out.* That all changes follow from the loss of the target, for then the patterns would have been alike.

*Open.* How many of these changes matter to the cell [@jackson2003]. (Read as an abstract only.)
:::

So the rule is the same as for a guide: two different words, the same result, and best of all a rescue.

::: check chk:f7-12-shared-relative
Two guides against gene R both cripple a plant. A close relative of R has the same letters at both places. Are the two guides independent? What would you do?
:::

::: check chk:f7-12-one-strand
A student counts near matches on one strand only and gets half the number. When does the other strand matter, and why?
:::
