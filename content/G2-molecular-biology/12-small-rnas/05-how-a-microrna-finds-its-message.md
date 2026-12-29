---
title: How a microRNA finds its message
---

Lay *lin-4* beside its places in the *lin-14* message, and something is odd. In the middle the letters do not fit. But the first letters of *lin-4*, from its 5' end, fit nearly each time. When there were many microRNAs and whole genomes to search, this became the rule.

## Eight letters do most of the work

In animals the letters 2 to 7 of a microRNA matter most. A message that pairs with these six, and best with one or two more beside them, is a possible target. The rest of the microRNA may pair or not [@bartel2009].

::: definition def:g2-12-seed (Seed) {lean="none: a term of biology"}
The **seed of a microRNA** is its letters 2 to 7, counted from the 5' end. A place in a message that pairs with the seed is a *seed match*.
:::

You have seen the reason in @fig:g2-12-argonaute. Argonaute holds these letters out, stacked like a flight of steps, so that a message meets them first. If they fit, the protein opens a little and lets more of the message in. If they do not, the message slides on.

The strength of a place goes with its length. Letter 8 may pair as well. An A in the message opposite letter 1 helps too, whatever letter 1 is, because Argonaute has a small pocket for this A [@schirle2014].

| Kind of place | What the message has | Effect on the message |
| --- | --- | --- |
| 8 letters | pairs with 2 to 8, and an A opposite 1 | strongest |
| 7 letters | pairs with 2 to 8 | next |
| 7 letters | pairs with 2 to 7, and an A opposite 1 | weaker |
| 6 letters | pairs with 2 to 7 | weakest |

Six letters are not many. Let us count.

::: example ex:g2-12-seed-by-chance (How often does chance make a seed match?)
A message has 1,604 letters behind its stop codon, like *lin-14*. Take the four letters as equally common. *How many matches to a given seed of 6 letters do you expect by chance?*

There are 1,599 places where 6 letters can start, and each fits with a chance of $1/4^{6} = 1/4096$. So we expect $1599/4096 = 0.39$ matches.

*Think about it.* So about one message in three of this length has a match to any seed that you name, for no reason at all. With 7 letters it is $1598/16384 = 0.10$. A match by itself is weak evidence. One needs a second witness.
:::

The second witness is time. If a place does a job, selection keeps its letters while the letters around it drift. In 2005 Benjamin Lewis, Christopher Burge and David Bartel compared the ends of messages of human, mouse, rat, dog and chicken. Seed matches had been kept far more often than other pieces of the same length. By their count, more than a third of all human genes are kept as targets of microRNAs [@lewis2005].

## Search a real message yourself

::: lab lab:g2-12-find-the-landing-places (Find the landing places of *lin-4*) {kind=data data=lin-4-and-lin-14 hazard=0 minutes=45}
*Question.* Where can *lin-4* land on the *lin-14* message, and is this more than chance?

*Your prediction.* *lin-4* begins with 5'-UCCCUGAG-3', so its seed is CCCUGA. Write the six letters that pair with them, from 5' to 3'. How many matches do you expect by chance in 360 letters?

*Work.* Here are the letters 801 to 1,160 behind the stop codon of *lin-14* from *C. elegans*, 40 in each line [@ensembl2024].

| Line | Letters, from 5' to 3' |
| --- | --- |
| 801 | GUCAUUUUGAUUACACUCUCUUUUAAUCCAACUCAGGGAA |
| 841 | CCAAUUUUUUUUCUCAUUGAACUCAGGAAUUUCUUCUACC |
| 881 | UCAGGGAACCUACCUCAUCCACUUUUCAGUUGUUUGGGGC |
| 921 | CAAAUAUCUAUAUCCAAAGUAGUAGUCUACAAUUUAGUAU |
| 961 | UUUAUUAUUACCUCCCGCCGUUUUAGCUUUUAAUGUUAAA |
| 1,001 | AUCAGGAACUUUUGAAAAUGAUCUUCACCUCAUUCAGAAG |
| 1,041 | CAAAAAUCAGGCAUUUUCCAAAGAUUUUGAAAACACAUAA |
| 1,081 | ACCUCCUUCCAAGUCAAAACUCACAACCAACUCAGGGACC |
| 1,121 | UUUUUCUUACUUCUGUAUCACAAAAAUGAUUAUAUUUCUG |

1. Mark each UCAGGG with a filled dot. These are the whole seed matches.
2. Mark each UCAGG that has another letter behind it with an open dot. Look also across the ends of the lines.
3. Write down where each begins.
4. Do the same for UACCUC, the match to the seed of *let-7*.

*Control.* Search for six letters of your own choice, such as GACUUG, in the same way.

*Think.* You found more than chance gives. Is this enough to say that *lin-4* works at each of these places? Which second witness could you ask? (@fig:g2-12-seed-map has one.)
:::

::: figure fig:g2-12-seed-map {fig=g2-12-seed-map width=1 alt="Two horizontal orange lines, the ends of the lin-14 messages of two worms, on a scale from 0 to 1,600 letters behind the stop. The upper line, Caenorhabditis elegans, has eight marks between 669 and 1,112, and three of them are filled. The lower line, Caenorhabditis briggsae, has seven marks between 686 and 1,187, and three of them are filled. Grey lines join seven marks of the upper line with the seven of the lower one."}
The letters UCAGG and UCAGGG in the ends of the *lin-14* messages of two worms. The numbers count letters behind the stop codon. The grey lines join places that stand in the same order. One place of *C. elegans*, at 1,047, has no partner. The lower line shows the 1,400 letters that we looked at.
:::

The whole end of the *lin-14* message of *C. elegans* has eight UCAGG. In *C. briggsae* there are seven, in the same order. Even which of them are followed by a third G is the same. The eighth place, at 1,047, is absent in the second worm. These are the seven elements that Wightman and co-workers described in 1993. The odd one may well be chance.

In the open places one of the three C of *lin-4* finds no G. This C must bulge out, or stand unpaired. In 1996 Ilho Ha, Wightman and Ruvkun tested such places on their own, and found that the ones with a bulge can work [@ha1996]. The first case ever found is an exception to the rule of the seed.

## Two ways to lose a message

What happens after the landing? It depends on how well the two fit.

::: evidence ev:g2-12-pairing-decides (Is it the RNA or the fit that decides?)
*Question.* Do siRNAs and microRNAs do different things because they are different molecules?

*Predictions.* If the molecules differ, a microRNA will never cut a message. If the fit decides, a microRNA will cut a target that pairs with it from end to end.

*Method.* György Hutvágner and Zamore used an extract of human cells. These cells hold their own *let-7*. They gave the extract a target with a full match to *let-7* [@hutvagner2002].

*Control.* The natural targets of *let-7* in animals pair with it in part, and they were not known to be cut in this way.

*Result.* The full match was cut, in the middle, by the cell's own *let-7*. One complex cut target after target.

*Rules out.* That a microRNA lacks the power to guide a cut.

*Open.* It does not show what a guide does on a target that pairs only in part.
:::

::: compare cmp:g2-12-two-outcomes (The same protein, two results)
| | Whole match | Seed match |
| --- | --- | --- |
| Usual in | RNA interference; microRNAs of plants | microRNAs of animals |
| Pairs | about 21 | 6 to 8, and a few more |
| What Argonaute does | cuts the message | holds on, and brings helper proteins |
| What happens to the message | two halves, soon broken down | loses its tail and its cap, and is translated less |
:::

The helper proteins shorten the tail at the 3' end of the message. A message without its tail and cap is soon broken down, as you know from Chapter 6, RNA processing. When people measured message and protein for thousands of genes at once, most of the loss of protein came with a loss of message. The rest came from less translation [@bartel2018].

How large is the effect? Small, for most targets. When a microRNA is added to a cell or taken away, the amounts of hundreds of proteins shift, and most by less than a factor of two [@baek2008]. This is no switch. It is more like many small weights on many scales. Several places on one message work together: if each leaves 70 percent, seven leave $0.70^{7} = 0.08$, a twelfth. So a target with many places, like *lin-14*, is close to a switch.

## One letter, more meat

What if a message gets a landing place by accident? Texel sheep have heavy muscles. The team of Michel Georges in Belgium traced a part of this to the gene of *myostatin*, a protein that holds back muscle growth. Its coding part was normal. But in the end of the message one G had become an A [@clop2006].

::: example ex:g2-12-texel (What does the new letter make?)
In ordinary sheep the end of the myostatin message has the letters 5'-ACGUUCCA-3'. In Texel sheep the G is an A. The microRNA miR-206, which is common in muscle, begins with 5'-UGGAAUGU-3'. *What changes?*

Write the partner of the eight letters of miR-206 from 5' to 3': ACAUUCCA. This is what the Texel message has. In ordinary sheep one letter does not fit, opposite letter 6 of the seed.

*Check it.* With one letter the message goes from "no place" to a place of the strongest kind. The muscles then make less myostatin, and they grow more [@clop2006].
:::

A change of one letter in a part of the gene that codes for nothing made the sheep heavier. The end of a message is not packing material.

::: check chk:g2-12-write-the-seed
The microRNA miR-165 of a plant begins with 5'-UCGGACCAGG-3'. Which six letters of a message pair with its letters 2 to 7? Write them from 5' to 3'.
:::

::: check chk:g2-12-one-in-three
A web page lists 5,000 human messages with a six-letter match to a microRNA and says: "this microRNA controls 5,000 genes". What do you answer?
:::
