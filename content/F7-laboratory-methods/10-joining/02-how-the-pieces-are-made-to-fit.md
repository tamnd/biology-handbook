---
title: How the pieces are made to fit
---

Two strips of paper lie on a table. Push their ends together, and they fall apart when you breathe. Tear both ends so that a tongue of one strip lies on a tongue of the other, and the glue has something to hold. DNA is joined in the same way: the ends get tongues.

The tongue is a short length of one strand that has no partner. Its letters are free to pair, A with T and G with C. Two tongues hold together when their letters match along the whole length. The pairing is weak and comes apart after a moment. An enzyme called *DNA ligase* then closes the gap in each strand with a real chemical bond, and the joint is as strong as the rest.

So the question "which pieces join?" becomes a question about letters. @fig:f7-10-ends shows the two common ways to get the tongues.

::: figure fig:f7-10-ends {fig=f7-10-ends width=1 alt="Two panels. a, cut ends: a grey piece of double DNA ends in the loose letters TTAA of its lower strand, and a blue piece starts with the loose letters AATT of its upper strand. Pushed together, the loose letters pair and the gap is closed. Below, a ring line with a blue arrow to the right and one with a blue arrow to the left: with the same end on both sides, both ways fit. b, overlaps: a grey piece ends with the letters GCTTAC, marked in orange, and a blue piece starts with the same letters. One strand is taken back at each end, and the loose letters of the two pieces pair. Below, a line with one blue arrow to the right: with a different overlap on each side, one way fits."}
Two ways to make pieces fit, in letters. (a) One enzyme cut both pieces and left the same four loose letters. (b) Both pieces end in the same letters, and one strand of each is taken back. Six letters are drawn here to save room; real overlaps have about twenty or more.
:::

## Ends from a cut

Bacteria defend themselves against foreign DNA with enzymes that cut it. A *restriction enzyme* looks for one short word of letters and cuts both strands there, wherever the word stands. Many of these enzymes cut the two strands a few letters apart. The enzyme in panel (a) reads GAATTC and leaves the loose letters AATT.

Read AATT on one strand, and then its partner strand in the opposite direction. It is AATT again. So each end made by this enzyme fits each other end made by it, no matter whether the DNA came from a yeast, a worm or a ring. That is useful, and it is also the weakness. The ring can close again with nothing in it. The piece can go in either way round. Two pieces can go in together.

One trick removes most of this. Open the ring with two enzymes that leave different ends, and cut the piece with the same two. Now the ring does not fit itself, and each end of the piece finds one partner only. Jeffrey Vieira and Joachim Messing built a pair of carriers with a row of such cutting places in 1982. A piece cut with two enzymes goes in one way in the first carrier, and the other way in the second [@vieira1982].

The word must be in the right place, however. A word of six letters turns up by chance once in $4^6 = 4096$ letters, if the four letters are equally common. A gene of 2,727 letters may contain it, and then the enzyme that opens the ring also cuts the gene in two. So the letters decide which enzymes you can use.

## Ends that overlap

The second way does not wait for a word. In Chapter 9 you saw that a primer becomes a part of each copy. So the primer can bring a tail of new letters, and you choose them. Give the piece a tail that repeats the end of the ring. Now both molecules end in the same twenty or so letters: they *overlap*.

Two double strands with the same ends still do not stick, for each strand has its partner already. One strand has to go. Daniel Gibson and co-workers described in 2009 how three enzymes do the whole work in one tube. One chews one strand back from each end. The bared tongues pair. A second enzyme fills what was chewed too far, and ligase seals [@gibson2009].

With a different overlap at each joint, a piece fits at one place and one way round. Several pieces can be joined in order, like carriages with different couplings.

::: compare cmp:f7-10-two-ways-to-fit (Cut ends and overlaps)
| | cut ends | overlaps |
| --- | --- | --- |
| Where do the loose letters come from? | an enzyme cuts at its word | a primer brings them, and an enzyme bares them |
| How many letters pair? | usually two to four | about twenty or more |
| What limits you? | the word must stand outside the gene and must not stand inside it | the overlap must be found at one place only |
| Which way round does the piece go? | both ways with one enzyme, one way with two | one way |
| What goes wrong most often? | the ring closes with no insert | the uncut ring is carried along; two like stretches are mixed up |
:::

## How long must an overlap be?

Think of the overlap as an address. If it is too short, it stands in other places too, and it holds badly.

::: example ex:f7-10-chance-of-an-overlap (Is the address unique?)
*Question.* A ring has 2,600 letter pairs. How often does a certain word of 6 letters, or of 18 letters, stand in it by chance?

*Step 1. Places.* A word can start at 2,600 places on each of the two strands, so at $2 \times 2600 = 5200$ places.

*Step 2. Chance at one place.* If the four letters are equally common, a word of 6 letters stands at a given place with a chance of 1 in $4^6 = 4096$. For 18 letters it is 1 in $4^{18} = 6.9 \times 10^{10}$.

*Step 3. The number expected.* For 6 letters $5200/4096 = 1.27$. For 18 letters $5200/(6.9 \times 10^{10}) = 7.5 \times 10^{-8}$.

*Answer.* A word of six letters is expected about once by chance. A word of 18 letters is expected in fewer than one ring in ten million. Real DNA has repeats, so a careful person still looks.
:::

Is this what happens? Faqing Huang and co-workers let bacteria themselves join two pieces of a ring with the gene of green fluorescent protein. The authors changed only the length of the overlap [@huang2017clone]. With six letters or fewer they saw no colony that carried the joined ring. With nine letters they counted seven colonies in two experiments together. Between 18 and 25 letters the number rose about tenfold. So short overlaps fail, as the sum suggests. The sum cannot explain why 25 letters beat 18, for both are unique. Perhaps the longer pairing holds better.

::: check chk:f7-10-same-end
A ring is opened with one enzyme, and a piece was cut with the same enzyme at both ends. List three products that can come out of the tube.
:::

::: check chk:f7-10-address
You join three pieces into one ring by overlaps. How many joints are there, and how many different overlaps do you need? What happens if two of the overlaps have the same letters?
:::
