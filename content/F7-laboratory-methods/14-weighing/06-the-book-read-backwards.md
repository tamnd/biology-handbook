---
title: The book read backwards
---

How many of a class guess in a test? The teacher puts in a few questions about a king who never lived. Whoever ticks a year for him was guessing. This says nothing about a single tick on the real questions. But the *number* of ticks at the false king tells how much guessing there is.

A search always has a best suspect, even for a spectrum of noise. With 80,000 spectra no person looks at each. A line is drawn at some score, and the names above it go into the paper. How many of them are wrong?

## Sequences that no cell makes

Take each peptide of the book and turn it round, but leave its last letter in place, so that it still looks like a piece from trypsin. Our peptide NTDGSTDYGILQINSR becomes SNIQLIGYDTSGDTNR.

The new sequence has the same length, the same letters and the same mass. It passes round one of the search as easily as the real one. But no cell makes it, or hardly ever. If a spectrum finds its best suspect here, the name is wrong, and we know it without looking.

With the spectrum of @fig:f7-14-spectrum the reversed peptide has one hit of 30, the single letter R at the end. So a good spectrum goes to its true name. A bad spectrum has no true name in reach, and chance decides.

::: definition def:f7-14-target-decoy (Target-decoy search) {lean="none: a term of laboratory work"}
A **target-decoy search** looks for each spectrum in a book with two halves of the same size. One half has the real sequences, called the target. The other has sequences that no cell makes, called the decoy, such as the real ones read backwards. The matches on the decoy half estimate how many matches on the real half are wrong.
:::

Joshua Elias and Steven Gygi worked this out in 2007 and tested what can go wrong with it [@eliasgygi2007]. Others had used reversed sequences before. A later text of the two authors calls it the simplest way to make the second half, and the most common one [@eliasgygi2010].

## Why the two halves can be compared

A wrong match has no reason to prefer a half. The two are equally large and have the same masses and the same letters. So a wrong match is like a coin that falls on "real" or on "reversed". That is the whole assumption, and the rest is counting.

::: proposition prop:f7-14-decoys-count-the-wrong (The reversed half counts the wrong names)
Suppose that no true match lies in the reversed half, and that each wrong match above a chosen score falls on the real half or on the reversed half with the chance 1/2 each. Then the expected number of wrong matches in the real half equals the expected number of matches in the reversed half.
:::

::: proof
Let $W$ be the number of wrong matches above the score, in both halves together. First take $W$ as known.

For match $i$ let $R_i = 1$ when it falls on the real half, and $R_i = 0$ when it does not. Let $D_i = 1 - R_i$, which is 1 when it falls on the reversed half.

By the assumption each of the two has the value 1 with the chance 1/2. So the expected value of $R_i$ is $1 \times 1/2 + 0 \times 1/2 = 1/2$, and that of $D_i$ is the same.

The number of wrong matches in the real half is the sum of all the $R_i$. Expected values add. So its expected value is $W \times 1/2 = W/2$.

The number of wrong matches in the reversed half is the sum of all the $D_i$, with the expected value $W/2$ too. And because no true match lies there, these are *all* the matches of the reversed half.

So for each value of $W$ the two expected numbers are equal. In a real run $W$ itself depends on chance. The mean over all its values of two numbers that are equal for each value is equal again, and this is the claim.
:::

The proof is mathematics about a model. Whether the matches of a real run obey the assumption is a question for a test and not for a proof.

Let $n$ be the number of names above the line in the real half, and $d$ the number in the reversed half. About $d$ of the $n$ are wrong, and the share of wrong names is about $d/n$. Statisticians call the expected share the [[false-discovery-rate>]], or FDR.

::: check chk:f7-14-pure-noise
A cable is loose, and all 10,000 spectra of a run are noise. How many best matches do you expect in each half? What is $d/n$, and what does it tell you?
:::

## A line at 1 percent

@fig:f7-14-decoys shows a list of 10,000 spectra. It is an example with made-up numbers, from a small program that knows the truth: 4,000 spectra have a true name and 6,000 have none.

::: figure fig:f7-14-decoys {fig=f7-14-decoys width=1 alt="Two histograms on one axis of scores from 0 to 100. Upward, the matches on the real half have a tall hill around 20 and a broad one around 62. Downward, those on the reversed half have one hill, around 20. A dashed line stands at 47. Right of it are 3,608 real matches and 32 reversed ones."}
Scores of 10,000 made-up spectra. Upward the matches on the real half, downward those on the reversed half. The left hill above has its mirror image below, so it is made of wrong names. The right hill has none.
:::

::: example ex:f7-14-one-percent (Where to draw the line, with made-up numbers)
For each line, count the matches at that score or above.

| Line at | Real half, $n$ | Reversed half, $d$ | $d/n$ in percent | Truly wrong among $n$ |
| --- | --- | --- | --- | --- |
| 0 | 7,008 | 2,992 | 42.7 | 3,008 |
| 30 | 4,363 | 403 | 9.2 | 376 |
| 40 | 3,953 | 86 | 2.2 | 75 |
| 46 | 3,667 | 38 | 1.04 | 25 |
| 47 | 3,608 | 32 | 0.89 | 20 |
| 60 | 2,269 | 8 | 0.35 | 2 |

*The line.* At 46 the share is above 1 percent, and at 47 it is below: $32/3608 = 0.0089$. So the list with "at most 1 percent wrong" begins at a score of 47 and has 3,608 names.

*Look at the last column.* A real laboratory does not have it. The reversed half said 32, and in truth 20 names were wrong. A count near 30 scatters by about $\sqrt{30} \approx 5$ to each side, and the number of wrong names scatters too. Here the estimate was too high. Another run may miss on the other side.

*What to keep.* Of the 4,000 true names $3608 - 20 = 3588$ are in the list, and 412 are lost. The line does not part right from wrong. It fixes how much wrong you accept.
:::

::: check chk:f7-14-draw-a-line
A list has 1,500 names on the real half and 30 on the reversed half above a score of 35, and 1,200 and 6 above a score of 45. What is the estimated share of wrong names in each case? How many right names does the stricter line cost, about?
:::

::: simulation sim:f7-14-match (Counting wrong names with peptides read backwards) {sim=match}
The program `match` compares made-up spectra with 73 real peptides of two yeast proteins, Hsp104 and Pgk1, and with the same 73 read backwards. The score of a peptide is the number of its pieces that have a peak at their place, and the highest score wins. The program writes the results to `sims/F7/match/out/`. With 10,000 random spectra the real half wins 5,016 times and the reversed half 4,984 times, and all winners are wrong. In a second set of 10,000 spectra half are true. There 3,581 real winners have a score of 5 or more, with 174 reversed winners beside them. The program knows the truth: 171 of the real ones are wrong. So the reversed winners tell how many names are wrong, but not which ones. From a score of 7 on, there are 2,095 real winners and 6 reversed ones, and 1 real winner is wrong.

*What it leaves out.* Real peaks have heights, and real peptides carry more than one charge and lose small parts. A real machine weighs the whole peptide first, and the search compares only peptides of nearly that mass. Real lists hold many thousand peptides. A wrong name can also be a real peptide that resembles the true one, and the reversed half does not count such errors well.

*What to change.* In the folder `sims`, run `go run ./F7/match -true 0.1`. Say first whether a score of 5 is still as good as before. Now 187 reversed winners stand beside 861 real ones, about one in five, and before it was one in twenty. Then run it with `-peaks 200` and find the score from which the reversed winners are at most 1 percent.
:::

## What the backwards book does not see

"FDR 1 percent" stands in many papers with this method. It is a good sentence, and it says less than it seems to.

*It does not say which.* About 1 name in 100 is wrong, and the list does not mark it. If the news of a paper rests on *one* spectrum, the 1 percent of the whole list is no comfort. Ask to see that spectrum.

*It counts coins only.* The proposition needs a wrong match that falls on both halves with the same chance. A peptide with one changed letter resembles its true relative in the real half, and nothing in the reversed half. Such an error is not counted.

*It counts names of peptides.* The true names pile up on a few hundred or thousand proteins, and each wrong one tends to hit a protein of its own. So the share of wrong *proteins* is larger than that of wrong peptides (@exr:f7-14-from-names-to-proteins). A paper should give a value for the proteins too.

*It does not ask where the peptide came from.* Keratin from a finger gives a true name with a high score. The search did its work, and the flake was in the tube. For this you need the blank. The next case turns on this point.

## Peptides from a bone of 68 million years

In 2007 John Asara, Mary Schweitzer and co-workers reported peptides from a bone of *Tyrannosaurus rex*, 68 million years old [@asara2007]. The names were pieces of [[collagen>]], the protein of the ropes in bone, and they resembled those of birds. If they held, the family tree of the dinosaurs could be tested with molecules.

Two questions came up, and we keep them apart. *Are the names right?* And if so, *is the collagen from the dinosaur?*

::: evidence ev:f7-14-rex-peptides (Were there peptides of a dinosaur?)
*Question.* Do the spectra from the bone show collagen, and is it as old as the bone?

*Method.* A bone extract was cut with trypsin and measured. The spectra were searched against known sequences and against collagen sequences made up from living relatives [@asara2007].

*Control.* All 31,367 spectra were opened later. Others could search them with other programs, with reversed sequences and with lists of usual dirt [@bern2009].

*Result.* Some names held and some did not. Marshall Bern and co-workers counted seven claimed collagen peptides. They confirmed three with good scores and a fourth with a weak one. They also found a peptide of a bird's haemoglobin [@bern2009].

*Rules out.* That the whole finding is noise with names on it.

*Open.* Where the collagen came from. No score can tell the age of a peptide.
:::

The first question was asked at once. Pavel Pevzner and co-workers wrote that among thousands of spectra such matches could come by chance, and they asked for all the data [@pevzner2008]. The authors replied that two search programs found the matches significant, and that peptides made in the laboratory gave spectra like the ones from the bone [@asara2008]. They then opened the data, and so the question could be answered.

The second question is harder. Mike Buckley and co-workers looked at other marks of old collagen, such as its slow damage. The evidence for the *T. rex* did not pass, and that for a mastodon from the same paper did [@buckley2008]. Bern and co-workers noted that ostrich samples had been run in the same laboratory more than a year before. They called contamination a tricky question that may never be settled [@bern2009].

The authors went on with new work. In 2009 they reported collagen from a duck-billed dinosaur, *Brachylophosaurus canadensis*, 80 million years old [@schweitzer2009]. In 2017 they measured new material of that bone, in rooms where no bone of a living species had been handled. They ran blanks and samples of the surrounding rock beside it. They found eight collagen peptides and none in the blanks, and they called a contamination highly unlikely [@schroeter2017].

In the same year Buckley and co-workers measured the bones of three ostriches. All the peptides proposed for the two dinosaurs matched them, except for one. They wrote that a contamination could not be ruled out [@buckley2017].

So where does it stand? The controls got better with each round. Whether collagen can last for 70 million years is still open. The case teaches what to ask. The backwards book tells whether a name is right. Whether the peptide is from this bone, only a blank, a clean room, a second laboratory and a second kind of evidence can tell.

::: check chk:f7-14-two-questions
Which of the two questions does each of these answer?

1. A search in a book read backwards.
2. A piece of the rock around the bone, treated like the bone.
3. A peptide made in the laboratory whose spectrum looks the same.
:::
