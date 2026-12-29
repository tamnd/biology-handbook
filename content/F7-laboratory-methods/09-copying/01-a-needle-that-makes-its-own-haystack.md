---
title: A needle that makes its own haystack
---

Print the genome of one person as a book, with 3,200 letters on a page. It has a million pages. In volumes of 500 pages that makes 2,000 volumes, a good village library with four letters in it. Now find one stretch of 200 letters.

A library has a catalogue. A tube with DNA has none. And it holds the DNA of many thousands of cells, broken into pieces and mixed.

## Too little to see

Suppose that somebody did pick out the right piece for you. Could you see it?

::: estimate est:f7-09-visible-band (How often must one molecule double before you see a band?)
A base pair has a mass of about \qty{650}{g/mol}. So one piece of 200 base pairs weighs
$$ \frac{200 \times \qty{650}{g/mol}}{\const{N_A}} = \qty{2.2e-19}{g}. $$

A band in a gel needs about a nanogram of DNA before the eye finds it with a common dye. That is a round number for this estimate. A nanogram of our piece holds $\frac{\qty{1e-9}{g}}{\qty{2.2e-19}{g}} = 4.5 \times 10^9$ molecules. How many doublings lead from one to this number? The logarithm to base 2 answers: $\log_2 (4.5 \times 10^9) = 32$.
:::

One molecule is hopeless: it is short by a factor of four billion. And four billion is near, if you can double.

A cell does double its DNA. It has an enzyme for this, *DNA polymerase*. You met it in Chapter 9 of Volume F1 as the quick one, with a thousand letters in a second. It runs along a strand and puts opposite each letter its partner. If you let it loose on your library, you get two libraries, and the search is as hard as before.

You need a way to say: *copy this stretch, and leave the rest.*

## An enzyme that cannot begin

The way comes from a weakness of the enzyme. DNA polymerase cannot start on a bare strand. It can only lengthen a strand that is there already and is paired with the one to be copied.

To see what follows, you need one more fact about DNA. A strand has a direction, as a line of text has. Its two ends are different, and chemists call them the 5' end and the 3' end, read "five prime" and "three prime". In a double strand the two lines run in opposite directions, like the lanes of a road. The enzyme adds new letters at the 3' end only.

So take a short strand, some twenty letters long, that fits to one place in the genome. Such a short strand is a *primer*. Where it has paired, it offers its 3' end, and there the enzyme starts. Where no primer sits, the enzyme stands idle.

One primer says where to start. For the other side you take a second primer. It pairs with the *other* strand, and it points back towards the first. The two look at each other across the stretch you want. Each of them starts a copy that runs through the stretch, and past the place of the other. In the next section you will see why this pair of starts also makes two ends.

::: example ex:f7-09-twenty-letters (Why twenty letters are an address)
A place in a strand can hold one of four letters. So there are $4^{10} = 1048576$ words of ten letters and $4^{20} = 1.1 \times 10^{12}$ words of twenty.

The genome of a person has 3.2 billion places to begin on each of its two strands, $6.4 \times 10^9$ in all. Suppose that the letters followed each other by lot. Then a given word of twenty letters would stand by chance in
$$ \frac{6.4 \times 10^9}{1.1 \times 10^{12}} = 0.0058 $$
places, and a word of ten letters in $6.4 \times 10^9/1048576 = 6100$ places.

Ten letters are like a first name in a big country. Twenty letters are nearly always a full address.
:::

*What is assumed?* That the letters come by lot, and in a genome they do not. Some stretches stand there a thousand times, nearly alike. Primers also hold on, with less force, to places that fit nearly. So the address is good, and it needs a proof from outside. The length of the product, seen in a gel, is the first proof. Its sequence is the best one.

## What the method can say

So the search has become a question: does the sample hold a place where both primers fit, at the right distance and facing each other? If yes, copies appear. If no, nothing grows.

About the rest of the library the copies are silent.

::: check chk:f7-09-one-primer
Somebody forgets the second primer. (a) The tube holds one double-stranded piece at the start. How many new strands are there after 30 rounds, if the one primer works in each round? (b) Why is this no chain reaction?
:::
