---
title: Forty reprints from Brno
---

On New Year's Day of 1867 Mendel posted a reprint to Anton Kerner, professor of botany in Innsbruck, who worked on crosses between wild plants. A letter went with it. In those days a reader had to cut the folded pages of a new paper with a knife. After Kerner's death the reprint was found in his library. Its pages had never been cut [@posner1968].

The question of the time was not "what is a gene?". It was: do hybrids between two forms follow any law? Breeders had made thousands of crosses, and the young came out in great variety. Most botanists judged the whole plant: like the father, like the mother, or between. Behind this lay the common picture of [[blending-inheritance>]].

## What a reader would have found

Mendel had done two things that were not usual. He followed single characters, such as the form of the seed, and he counted. He tried 34 varieties of pea, *Pisum sativum*, for two years. The work went on for eight, with more than 10,000 plants [@mendel1866; @abbott2016]. Recall the result: a hybrid $Aa$ gives $AA$, $Aa$ and $aa$ in the ratio 1:2:1, which the eye sees as 3:1. Two such characters together give 9:3:3:1.

The paper goes further. In the table below each line comes from the line above it: multiply by 4, by 3 and by 2.

| Characters that differ | Pairs of pollen and egg | Kinds of offspring | Kinds that are pure |
| --- | --- | --- | --- |
| 1 | 4 | 3 | 2 |
| 2 | 16 | 9 | 4 |
| 3 | 64 | 27 | 8 |
| 4 | 256 | 81 | 16 |

: The series of Mendel for one to four characters. The last line is the example that he prints. {#tbl:f9-07-series}

Mendel wrote $n$ for the number of characters in which the two parent stocks differ. Then "$3^n$ yields the number of classes in the combination series, $4^n$ the number of individuals that belong to the series, and $2^n$ the number of combinations that remain constant" [@mendel1866, in the translation of @abbott2016]. Pure means that the plant breeds true for every character.

::: proposition prop:f9-07-mendels-series (Mendel's series)
Two parents both carry two forms for each of $n$ characters. Each parent gives one of its two forms of each character, and all choices are equally likely and independent. Offspring that got $A$ from one parent and $a$ from the other are one kind, whichever parent gave the $A$. Then there are $4^n$ equally likely pairs of choices, they give $3^n$ kinds of offspring, and $2^n$ of these kinds are pure for every character.
:::

::: proof
Take one character. Each parent has 2 choices, so there are $2 \times 2 = 4$ equally likely pairs. They give 3 kinds, $AA$, $Aa$ and $aa$, and 2 of these, $AA$ and $aa$, are pure. Now add one more character. Each earlier pair can go with each of the 4 new pairs, so the number of pairs is multiplied by 4. An offspring is described by its old kind and one of 3 new kinds, so the number of kinds is multiplied by 3. It is pure for every character only when it was pure before and is pure for the new one, so the number of pure kinds is multiplied by 2. After $n$ characters the numbers are $4^n$, $3^n$ and $2^n$.
:::

Mendel worked with seven characters, which makes 2,187 kinds. He writes that he obtained all 128 pure ones [@mendel1866].

## Where the copies went

The paper had two ways to reach a reader. One was the journal of the natural science society of Brno, which went to 115 universities, academies and societies in exchange for theirs [@posner1968]. The other was the forty reprints in Mendel's own hands.

::: evidence ev:f9-07-library-inquiry (Could a botanist of 1870 find the paper?)
*Question.* Was the volume with the paper of 1866 on the shelves of the great libraries?

*Method.* E. Posner and J. Skutil got the list of exchange partners from the museum in Brno. In the 1960s they wrote to libraries in Europe and asked whether they still had the volume [@posner1968].

*Control.* The list names the places that should have a copy. Copies bought later were counted apart.

*Result.* At least 41 original volumes still existed in Europe, and 12 more had burned in the air raids of 1944 and 1945. Two London societies got theirs in 1867.

*Rules out.* It rules out that the paper could not be had.

*Open.* A book on a shelf is not a book that was read. No library had kept its lists of loans.
:::

Of the forty reprints we know less. One belonged to the great botanist Carl von Nägeli in Munich, who wrote letters with Mendel for seven years and never named the peas in his thick book on inheritance of 1884 [@posner1968]. People tell that Darwin had one uncut on his shelf. The story has no source, although he owned a book in which Mendel is named, and the pages about Mendel in that copy are uncut [@fairbanks2020].

## Who named him

So was Mendel unknown? @fig:f9-07-mentions shows the few printed traces that we know of. Most are a line in a list. In 1881 Wilhelm Focke, a physician in Bremen, printed a thick book on plant hybrids in which Mendel appears many times. About the peas he says only that Mendel believed that he had found constant ratios [@fisher1936; @sturtevant1965].

::: figure fig:f9-07-mentions {fig=f9-07-mentions width=1 alt="A time line from 1865 to 1900. Dots: 1866 the paper, 1869 Hoffmann, 1874 Schmalhausen (red, understood the ratios), 1881 Focke and Britannica, 1892 Bailey, 1900 three papers. Below the line: a grey bar from 1866 to 1873, letters to Nägeli, and a mark at 1884, Mendel dies."}
Printed mentions of Mendel's paper on peas before 1900, as listed by Posner and Skutil and by Sturtevant [@posner1968; @sturtevant1965]. Red: the one writer who is known to have explained the ratios.
:::

One reader understood. Ivan Schmalhausen, a young botanist in St Petersburg, met the paper in 1874, when his thesis on hybrids was already at the printer. He added a footnote. It says that the method deserves close attention, and that Mendel had set out to count the kinds and to find their ratios. A year later a German journal printed the thesis without the footnote [@posner1968].

Why did the others pass by? Historians give several reasons that can all be true. The title speaks of hybrids, not of a law of inheritance for all living things. Algebra was rare in botany. Nägeli's own plant, the hawkweed, did not follow the ratios, and today we know why: it makes much of its seed without fertilisation. Mendel himself became abbot in 1868 and had little time left. What is still argued is how he saw his own paper: as a law for hybrids, or as a law of inheritance.

::: check chk:f9-07-on-the-shelf
A friend says: "The volume stood in the library of the Linnean Society from 1867. So the English biologists knew Mendel's result and hid it." Which step in this argument has no evidence?
:::
