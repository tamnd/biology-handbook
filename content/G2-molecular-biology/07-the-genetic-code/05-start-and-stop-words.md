---
title: The words for start and stop
---

A phage infects a bacterium, and one of its proteins comes out too short. The front part is right. Then the chain ends, as if somebody had cut it. The gene has not lost a piece: one base has been exchanged for another.

So there must be words that end a chain. How do you find such a word, if you can see no gene?

## Seven neighbours give it away

Alan Garen and Martin Weigert worked with an enzyme of *Escherichia coli*, alkaline phosphatase. They had a mutant with a chain that stopped too early. At the place of the stop the normal enzyme has tryptophan. Now they looked for bacteria in which the enzyme worked again, and there were many. In each the unknown word had changed by one letter into a word for some amino acid. So they purified the enzyme of these bacteria and asked which amino acid stood at the place [@weigert1965; @garen1968].

Seven different ones turned up: tryptophan, serine, tyrosine, leucine, glutamic acid, glutamine and lysine. This is a list of *neighbours*. The unknown word is one letter away from a word for each of the seven. Which word has such neighbours? Let us find it with the wheel. In 1965 the table had gaps, and the argument was longer.

*Tryptophan* has one word, UGG. The unknown word differs from it in one letter. That leaves nine: AGG, CGG, GGG, UAG, UCG, UUG, UGA, UGC, UGU.

*Lysine* has AAA and AAG. Which of the nine is one letter away from one of these? Only AGG and UAG.

*Tyrosine* has UAC and UAU. AGG differs from both in all three letters. UAG differs in one. So the word is UAG, and @fig:g2-07-one-from-uag shows all its neighbours.

::: figure fig:g2-07-one-from-uag {fig=g2-07-one-from-uag width=1 alt="In the middle the codon UAG in a red box marked stop. Nine lines lead to nine codons around it, three for each letter. First letter changed: AAG Lys, CAG Gln, GAG Glu. Second letter changed: UCG Ser, UGG Trp, UUG Leu. Third letter changed: UAA stop, UAC Tyr, UAU Tyr."}
The nine words that are one letter away from UAG. One of them is a stop too. The other eight call for seven different amino acids, and these are the seven that were found.
:::

::: evidence ev:g2-07-seven-amino-acids (Which word ends the chain?)
*Question.* Which three letters end the chain in this mutant?

*Method.* Bacteria with a working enzyme were selected from the mutant. The enzyme of each line was purified, and the amino acid at the place of the fault was found [@garen1968].

*Control.* Perhaps the list shows only which amino acids this place of the enzyme can bear. So the stop UAG was turned into the other stop, UAA, at the same place, and the search was done again. Six of the seven came back, and tryptophan did not. The place had not changed, but the word had. So the list depends on the word.

*Result.* For the first word seven amino acids, with tryptophan. For the second six, without it.

*Rules out.* Each word but UAG. In the table no other word has these seven among its neighbours.

*Open.* Whether there are more stop words. The list for UAA is a problem at the end of the chapter.
:::

The phages of Sydney Brenner and co-workers led to the same two words by another way [@brenner1965]. The third one, UGA, was the last empty place of the table. A mutant of the rII gene turned out to have it, and in 1967 it was named the third stop [@brenner1967].

::: definition def:g2-07-stop-codon (Stop codon) {lean="none: a term of molecular biology"}
A **stop codon** is a codon that ends the chain. In the standard code there are three: UAA, UAG and UGA.
:::

A stop codon has no amino acid, and in the standard code no transfer RNA fits it. A protein binds to it in place of a transfer RNA and sets the finished chain free (Chapter 8, Translation). In the laboratory UAG is still called *amber* and UAA *ochre*.

::: check chk:g2-07-one-from-uga
Which amino acids can take the place of a stop, if UGA changes by one letter? Would lysine turn up?
:::

## Where does the chain begin?

A ribosome does not begin at the first base of a message. In beta-globin 50 bases stand before the first word. So something says: here.

The first hint was chemical. In 1964 Kjeld Marcker and Frederick Sanger found in *E. coli* a transfer RNA with a strange load. It carried methionine with a formyl group (CHO) on its amino group [@marcker1964]. Look at what that does. An amino acid joins the chain with its amino group. If this group is covered, the amino acid cannot stand in the middle of a chain. It can stand only at the start. Two years later it was shown that proteins of bacteria do begin with it [@adams1966].

The words that call for it were AUG and also GUG [@crick1967]. In your own cells the first amino acid is methionine without the formyl group. In both cases enzymes often cut it off later. That is why the finished beta-globin chain has 146 amino acids, while the message has 147 words before its stop.

::: definition def:g2-07-start-codon (Start codon) {lean="none: a term of molecular biology"}
A **start codon** is the first codon of a message that is translated. Most often it is AUG.
:::

How often is "most often"? In the lists of genes of 69 bacterial chromosomes and plasmids AUG had 81.8 percent, GUG 13.8 percent and UUG 4.3 percent [@hecht2017]. All other words together had less than a tenth of one percent.

AUG has two jobs. At the start it says "begin with methionine". Inside a gene it says "methionine". A stop codon can be known by its three letters. A start codon cannot. What tells the ribosome which AUG is the first is the message *around* it, and Chapter 8 shows how.

::: pitfall pit:g2-07-gug-start (GUG at the start is not valine)
You translate a gene of *E. coli* that begins with GUG and write Val as the first amino acid. The cell does not agree. At the start the special transfer RNA with methionine binds, and it accepts GUG and UUG. So the first amino acid is methionine. A GUG further on is valine.
:::

## How soon does random text stop?

Three of 64 words are a stop. Suppose that you write the four bases in random order, each as often as the others, and read from the first letter. How many words will you read until the first stop, counted with the stop?

Call the mean number $m$. You always read the first word. In 3 cases of 64 it is a stop, and you are done. In 61 cases of 64 it is not, and then you stand where you stood at the start, with $m$ words before you on average. So
$$ m = 1 + \frac{61}{64}\, m. $$
Take the second part to the left: $\frac{3}{64}\,m = 1$, and so $m = 64/3 = 21.3$ words. Volume F6 finds the same number with a program that writes random text.

::: example ex:g2-07-how-far (A gene is no random text)
Beta-globin has 147 words before its stop. How probable is that in random text?

*Step 1. One word.* It is no stop with the probability $61/64 = 0.953$.

*Step 2. All of 147 words.* Multiply: $(61/64)^{147} = 0.00086$, less than one in a thousand.

*Step 3. Compare.* For 20 words the same rule gives $(61/64)^{20} = 0.38$. A short stretch with no stop is common. A long one is rare.

So a long row of words with no stop is a sign that a gene is there. It is a sign and no proof. In a genome of millions of letters even rare things happen, and real DNA has unequal shares of its bases.
:::
