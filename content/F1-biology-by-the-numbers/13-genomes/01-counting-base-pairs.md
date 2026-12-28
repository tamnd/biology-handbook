---
title: Counting base pairs
---

Start with the thing being counted. A genome is the whole of the DNA in one copy of a cell's instructions. DNA is a long double thread, and the two strands are held together by pairs of bases, one base on each strand, like the rungs of a twisted ladder. Each rung is a base pair, and the base pair is the natural unit of length for a genome, the way a letter is the natural unit of length for a book. The **genome size** is the number of base pairs in one copy of the genome, and it is the first of the three numbers this chapter keeps apart.

For a human the genome size is about 3.2 billion base pairs, which is $3.2 \times 10^9$ [@ihgsc2001]. That is a large number, but it is worth turning into something the body can hold. Each base pair is a step of about one third of a nanometre along the thread, so the DNA of one human cell, stretched end to end, is about a metre long, coiled inside a nucleus a few micrometres across. The full set is carried twice over in most of your cells, one copy from each parent, so a cell holds about two metres of DNA in all. The genome is the single copy, about 3.2 billion base pairs and about a metre.

Other living things carry other sizes, and the range is wide. A bacterium such as *Escherichia coli* has a genome of about 4.6 million base pairs, which is $4.6 \times 10^6$, about seven hundred times smaller than yours. Baker's yeast has about 12 million. A fruit fly has about 140 million. The onion of the opening question has about 16 billion, five times yours, and the largest genomes yet measured, in a lungfish, in the plant *Paris japonica* and in a small fork fern, run to well over a hundred billion base pairs [@gregory2005] [@cho2025] [@fernandez2024]. Across all of life the genome size ranges over more than a hundred thousandfold, from a small bacterium to a large plant.

There is a second way to give a genome size, and the chapter needs it, because the oldest and simplest measurements use it. Instead of counting base pairs, which needs the full sequence, you can weigh the DNA. The DNA in one copy of a genome has a mass, and for a human that mass is about 3.5 picograms, written $\qty{3.5}{pg}$, where a picogram is a millionth of a millionth of a gram. The mass and the base-pair count are two readings of the same thing, because each base pair has a fixed mass, and the rule that ties them is worth holding by heart.

::: estimate est:f1-13-pg-to-bp (How many base pairs in a picogram?)
Each base pair has a mass of about $\qty{1.0e-21}{g}$, which is about 650 daltons. One picogram is $\qty{1e-12}{g}$, so the number of base pairs in a picogram is

$$ \frac{\qty{1e-12}{g}}{\qty{1.0e-21}{g}} \approx 1 \times 10^{9}. $$

So one picogram of DNA is about a billion base pairs. The careful figure is about 978 million, close enough to a billion for every estimate in this chapter. This is the bridge between the two ways of giving a genome size: multiply a mass in picograms by about a billion to get base pairs, or divide base pairs by about a billion to get a mass in picograms.
:::

With that rule, the human genome checks both ways: a mass of about $\qty{3.5}{pg}$ times about a billion base pairs per picogram gives about $3.4 \times 10^9$ base pairs, which matches the 3.2 billion read from the sequence to the one figure that either number deserves. @sec:the-c-value takes up the mass reading in full, because it has a name, the C-value, and a history older than the first sequence. For now hold the plain fact: a genome size is a count of base pairs, about 3.2 billion for a human, and it can be given as a mass of about 3.5 picograms, the two tied by the rule that a picogram is about a billion base pairs.

::: check chk:f1-13-genome-size
What is a genome size, and in what unit is it counted? Give the size of the human genome in base pairs and the size of the *E. coli* genome, and say about how many times smaller the bacterium is.
:::

::: check chk:f1-13-pg-rule
A plant has a genome with a mass of about $\qty{2}{pg}$ of DNA in one copy. About how many base pairs is that? State the rule you used.
:::
