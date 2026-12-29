---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:m1-16-fifteen-places {level=1 kind=computation}
Here are 15 places from the middle of human alpha and beta, laid side by side with no gap.

`SAQVKGHGKKVADAL`

`NPKVKAHGKKVLGAF`

1. At how many places do the letters agree, and what is the identity of this piece?
2. The whole chains agree at 45 percent. Give a reason why this piece does better.
:::

::: exercise exr:m1-16-price-of-gaps {level=1 kind=computation}
A gap costs 11 points, and one more for each place in it. The alignment of alpha and beta has gaps of one, two and six places, and its score is 277 points.

1. What do the three gaps cost together?
2. How many points do the pairs of letters bring?
3. A friend cuts the gap of six into two gaps of three. How many more points must the letters bring to pay for that?
:::

::: exercise exr:m1-16-five-pairs {level=1 kind=context}
Paralogues or orthologues? Say for each pair what happened at the last common ancestor.

1. The beta chains of horse and dog.
2. Trypsin and chymotrypsin of cattle.
3. Myoglobin of the sperm whale and human myoglobin.
4. The alpha chain of the carp and the beta chain of the carp.
5. The alpha chain of the carp and the beta chain of a person.
:::

::: exercise exr:m1-16-read-the-row {level=1 kind=data data=globins}
Look at @fig:m1-16-gene-rows.

1. How many copies stand in both rows together, and how many of them are silent?
2. Which chains does the blood of an embryo use, one from each row?
3. A person lacks the piece of chromosome 11 with delta and beta. At which age would you expect the trouble to begin, and why not earlier?
:::

::: exercise exr:m1-16-tree-by-hand {level=1 kind=data}
Four made-up chains A, B, C and D differ at so many of 100 places.

| | B | C | D |
| --- | --- | --- | --- |
| A | 48 | 12 | 50 |
| B | | 47 | 30 |
| C | | | 49 |

1. Draw the tree.
2. Which copying came first?
3. What would you think if A and D differed at 80 places and all other numbers stayed?
:::

::: exercise exr:m1-16-when-copied {level=2 kind=computation}
Use $d = -\ln(1-p)$ and the rate $k = 0.0015$ changes for each place in a million years.

1. Two made-up globins differ at 30 percent of their places. When did they part?
2. Two others differ at 86 percent. What does the formula give?
3. Change the 86 percent to 84 percent and to 88 percent, and work out both times. Why would you not trust the date?
:::

::: exercise exr:m1-16-three-meets-one {level=2 kind=derivation}
One chromosome has $n$ alpha genes in a row, and its partner has $m$. Gene number $i$ of the first pairs with gene number $j$ of the second, and an exchange happens inside this pair.

1. Show that the products carry $i + m - j$ and $j + n - i$ genes.
2. Show that the two together always have as many genes as before.
3. A chromosome with three genes meets one with a single gene. Which pairs of products are possible?
:::

::: exercise exr:m1-16-letters-by-luck {level=2 kind=estimation}
Lay two unrelated chains of 139 places on each other with no gap and no shifting.

1. If all 20 amino acids were equally common, at how many places would the letters agree by luck?
2. In globins some are common. Leucine makes up about 12.5 percent of the letters, alanine 12.5 percent, valine 11 percent, lysine 8 percent, glycine and histidine 7 percent each, and the other 14 share the rest about equally. Estimate the number again.
3. Section 1 found 30 places for scrambled chains. Where does the rest come from?
:::

::: exercise exr:m1-16-whole-database {level=2 kind=computation}
Of 1,000 scrambled chains, 4 agree with alpha at as many places as myoglobin does. Now you compare alpha with all chains of a database, 500,000 of them (a made-up round number).

1. How many unrelated chains would you expect to agree as well as myoglobin by luck?
2. You want at most one such false hit in the whole search. How rare must a likeness be by luck in a single comparison?
3. Why does one look at the score and not at the count?
:::

::: exercise exr:m1-16-yeast-triad {level=2 kind=data data=families-coordinates}
In the turned coordinates of carboxypeptidase Y, in ångströms, the oxygen of serine 146 lies at (6.684, 0.723, 39.698). The near nitrogen of histidine 397 lies at (7.446, 4.051, 41.337), and its other nitrogen at (8.370, 4.918, 43.104). An oxygen of aspartate 338 lies at (9.698, 5.582, 45.674).

1. Work out the distance from serine to histidine and from histidine to aspartate, in nanometres.
2. In chymotrypsin the two distances are 0.28 and 0.26 nanometres. A hydrogen bond between nitrogen and oxygen is mostly 0.26 to 0.33 nanometres long. What do you notice?
3. The structure was solved at a resolution of 0.28 nanometres, that of subtilisin at 0.078. How much weight do you give to the difference?
:::

::: exercise exr:m1-16-four-changes {level=2 kind=context}
A globin of an unknown animal differs from whale myoglobin at four places, among others. (a) On the surface stands glutamate for aspartate. (b) Isoleucine stands for valine 68. (c) Glycine stands for the histidine at place 93. (d) In the middle of a helix, on its inner side, lysine stands for leucine.

1. Order them from the least to the most harmful, and give your reasons.
2. One of the four makes you doubt that the protein holds a haem in the usual way. Which one?
3. Which measurement would settle your doubt?
:::

::: exercise exr:m1-16-headline {level=2 kind=context}
A headline says: "Enzyme from a hot spring is 24 percent identical to a human enzyme: we share an ancestor with the microbe." The article says that the stretch compared was 60 amino acids long.

1. Name two reasons why the 24 percent does not carry the headline.
2. Which three things would you ask the authors for?
3. Is the headline false?
:::

::: exercise exr:m1-16-places-not-drawn {level=3 kind=derivation}
In the test of Felsenstein you draw 138 times from 138 places, and each place may come up again.

1. What is the chance that a certain place is not drawn in one draw, and in all 138?
2. Show that for many places this chance comes close to $e^{-1}$.
3. How many of the 138 places are in a repeat on average, at least once?
4. A fork rests on only two places of the alignment, and it comes back when at least one of them is drawn. In what share of the repeats does it stand? Compare with the 98 percent of beta and delta.
:::

::: exercise exr:m1-16-bent-clock {level=3 kind=computation}
The clock of Section 4 lets all places change. Suppose now that a share $f = 0.8$ of the places may change, and that the other fifth never does.

1. Show that the number of changes for each free place is $d = -\ln(1 - p/f)$.
2. Set the clock with the carp: 71 of 141 places differ after 435 million years. Work out the date for alpha and beta, with 77 of 139 places, once with $f = 1$ and once with $f = 0.8$.
3. The number of changes grew by nearly half. Why did the date move so little?
4. What does your result say about dates from a clock that is set with a point near the event?
:::

::: exercise exr:m1-16-new-cutter {level=3 kind=context}
From a pond you get an enzyme that cuts proteins and is stopped by a molecule that attacks reactive serines. Its sequence resembles nothing in the database.

Plan how you find out whether it belongs to the chymotrypsins, to the subtilisins, to the alpha/beta hydrolases, or to none. Say for each step what it can show and which control it needs. At which result would you announce "a new origin of the triad"? What could you still not exclude?
:::
