---
title: Chains that stop early
---

A sheet of film from the year 1977 shows four columns of dark lines, like a ladder with most of its rungs missing. A person sits before it with a ruler, begins at the bottom and calls out letters: A, T, G, T, C. A second person writes. Around 1980 this was the sound of reading DNA.

The film was made with a method of Frederick Sanger, Alan Coulson and co-workers [@sanger1977]. It rests on two facts that you know. A gel sorts single chains of DNA by length, and in a thin long gel two chains stay apart even if they differ by one letter (Chapter 7, Gels). And a copying enzyme builds a new chain along an old one, letter by letter, and begins at a short piece called the primer (Chapter 9, Copying). The old chain is the *template*.

## A letter that ends the chain

A growing chain has a hook at its end, a hydroxyl group on carbon 3 of the last sugar. The next letter is tied to this hook. Now take a letter whose sugar has lost the hook. The enzyme can still put it in, but nothing can be tied to it, and the chain ends there. Such a building block is a *stop letter*.

Take a tube with the template, the primer, the enzyme and all four normal letters. Add a small share of stop letters of one kind, say T. Each T is now a small lottery. Most of the time the enzyme takes a normal T and goes on. Now and then it takes a stop T, and the chain is finished. So the tube fills with chains of many lengths, and *each of them ends at a T*. @fig:f7-11-four-lanes (a) shows four of them.

The lengths of these chains are the places of the letter T. Do the same in three more tubes with stop letters for A, C and G, and you have the places of all letters.

::: definition def:f7-11-sanger (Sanger sequencing) {lean="none: a term of laboratory practice"}
**Sanger sequencing** reads the order of the letters in DNA from the lengths of copies that end at known letters. The copies all begin at the same primer, a stop letter ends each one, and a gel sorts them by length.
:::

::: figure fig:f7-11-four-lanes {fig=f7-11-four-lanes width=1 alt="Panel (a), the tube with stop letters for T. A blue template with the letters T A C A G A A A T. Below it four orange new strands of growing length. Each begins with the same primer and ends with a T in a frame. Panel (b), a gel with four lanes A, C, G and T and eighteen bands, one at each height. Read from the bottom, the lanes give A T G T C T T T A T C T T C A A A G."}
Reading by stopping. (a) Four chains from the tube with stop letters for T; each ends at a framed T. (b) The gel with the chains of all four tubes, drawn by a program from the start of the yeast gene for the enzyme Pgk1 [@ensemblf7ch11]. The arrow shows the way of the reader.
:::

## The reader goes up

::: example ex:f7-11-read-the-gel (Read the first letters)
Look at @fig:f7-11-four-lanes (b). The chains start at the top of the gel and run down. The shortest one runs furthest, so the lowest band is the chain that stopped first.

It lies in lane A. So the first letter behind the primer is A. The next band up is in lane T, the third in lane G. Then come T, C, T, T, T. The start reads ATGTCTTT.

At each height there is one band, in one lane. That is the check of the method on itself. Each length can end with one letter only.
:::

You have read the *new* strand. The template carries the partner letters. That is why both are drawn in the figure: under the template T, A, C the new chain has A, T, G.

How far up can you read? Two things set the limit. One is the lottery.

::: example ex:f7-11-chains-that-pass (Chains that get past)
Suppose that at each T one chain in 100 takes a stop letter (a made-up share). How many chains are still growing after 100 letters T?

At each T, 99 of 100 go on. So the part that passes 100 of them is
$$ 0.99^{100} = 0.366 $$
or about 37 of 100. With one stop in 10 it would be $0.9^{100} = 0.0000266$, fewer than 3 in 100,000. The far bands would be empty.
:::

So the stop letters must be few. If they are too few, the near bands are pale. The other limit is the gel. The higher you go, the closer the bands lie, for a chain of 400 and one of 401 letters differ by little.

## What is measured, and what is assumed

*What is measured?* The distance that chains have run, in four lanes. The letters are a conclusion from it. *What is assumed?* That all chains began at the same primer, that all templates in the tube are the same, and that a chain in lane T ended at a stop T.

*How does it fail?* The enzyme can fall off the template at a hard place before it has met a stop letter. Such chains have the same length in all four tubes, so a band stands in all four lanes at one height. If there are two kinds of template in the tube, two lanes have a band at many heights. Both break the rule "one band at each height", and the reader sees it.

*What does a careful reader ask to see?* The other strand. The two readings have to agree. And they ask for a known DNA, treated in the same way. The authors of 1977 worked with DNA of a small virus of bacteria, phiX174 [@sanger1977]. Its order of about 5,375 letters had been read shortly before in Sanger's group, with an earlier method [@sanger1977phix]. So there was an order to compare with.

::: check chk:f7-11-lane-g-empty
In a gel, lane G has no band at all from the bottom to the top. The other three lanes look normal, and at some heights no lane has a band. What happened, and what can you still write down for these heights?
:::

::: check chk:f7-11-template-letters
The lowest five bands of a gel lie in the lanes C, C, A, T, G. Which letters does the template have at these places?
:::
