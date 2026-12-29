---
title: Dayhoff's book and the protein bank
---

The *Atlas of Protein Sequence and Structure* of 1965 is a thin book. Most of its pages look like the print of a machine: capital letters in rows, one for each amino acid of a protein. One page shows cytochrome c of the horse, another that of the hen, a third that of a human being. It is a [[protein>]] that cells use when they take energy from food. The authors were Margaret Dayhoff, Richard Eck, Marie Chang and Minnie Sochard, at a small foundation in Silver Spring near Washington. The data stood on punched cards, and the preface thanks Javier Albarran for the work on the computer [@dayhoff1965].

The question behind the book was plain. By 1965 chemists had read the [[amino-acid>]] chains of some dozens of proteins, each by years of work, and had printed them in many journals. If you put all of them side by side, what would you see that no single paper shows? The book holds 65 sequences. Its preface says openly that this first edition has gaps and faults, and it asks the readers to send in corrections [@dayhoff1965].

@fig:f9-13-atlas-rows shows a small piece of what a reader could now see. In the hen and the horse, 9 of the 104 letters of cytochrome c differ. Between human and horse it is 12. The record of the hen in UniProt today differs from the *Atlas* at positions 100, 103 and 104, so a count today gives 13 between human and hen and 11 between horse and hen [@uniprotcytc]. Dayhoff and her colleagues said what this meant: in each family of proteins lies the story of its evolution [@dayhoff1965]. Volume E3 tells how such counts became a [[molecular-clock>]].

::: figure fig:f9-13-atlas-rows {fig=f9-13-atlas-rows width=1 alt="Three rows of capital letters, one row each for human, horse and hen, under a ruler from 1 to 20. Positions where the three do not all agree stand in shaded columns: positions 3, 11, 12 and 15. At the right, three boxes give the differences in the whole chain of 104 letters: human and horse 12, human and hen 11, horse and hen 9."}
The first 20 of the 104 amino acids of cytochrome c in three animals, with the letters of the *Atlas* of 1965 [@dayhoff1965]. The shaded columns show where the three rows do not agree. The counts at the right are for the whole chain and were made again for this book.
:::

Was this science? Nobody at the foundation had made an experiment for the book. The historian Bruno Strasser treats experiment and collection as two different ways to know something, and he concludes that biology in the twentieth century needed both [@strasser2010]. A collection hides more people than an experiment does. The *Atlas* carries four names, and a few more in the thanks.

Now the second collection. In 1971 the shapes of proteins were the subject of a meeting at Cold Spring Harbor, near New York. Few structures were known. Each one was a list of the places of its atoms, and it travelled by post, as a box of punched cards. Walter Hamilton, who worked on crystals at Brookhaven, was already building a computer library of structures with Edgar Meyer. He offered to keep a common store. Then he flew to Cambridge in England to agree on it with Olga Kennard, who led a collection of crystal data there. In October 1971 a short article announced the Protein Data Bank, with seven structures [@berman2014]. Hamilton died in 1973, and Tom Koetzle carried the work on.

The [Protein Data Bank]{.idx} is a public store of the measured structures of proteins and other large molecules. Each entry gives the places of the atoms and, today, also the data of the measurement.

At first nobody had to give anything. A structure could be worth years of work, and some people waited. What changed that was a rule, and the rule came from the scientists. In the 1980s Fred Richards sent round a petition, and hundreds of them signed it. Guidelines followed in 1989. In time nearly all the journals asked for the structure as a condition for the paper, and in the early 1990s the first funding agency asked for it too [@berman2014]. @fig:f9-13-pdb-growth shows the number of new entries per year.

::: figure fig:f9-13-pdb-growth {fig=f9-13-pdb-growth width=0.95 alt="A chart with the years 1976 to 2026 across and new entries per year on a scale that goes up by tens, from 1 to 100,000. Points lie between 6 and 36 until 1987, then climb to 74 in 1989, 696 in 1993 and 1,289 in 1994, and more slowly to 17,959 in 2026. A dashed vertical line at 1989 is marked guidelines for deposit."}
New entries in the Protein Data Bank per year, 1976 to 2026, from the statistics of the bank [@rcsb2026]. Each step up on the left is ten times more. The rule and the climb came at the same time. That does not show how much of the climb the rule caused.
:::

::: check chk:f9-13-rule-or-machine
The rise after 1989 fits the new rule. Name one other cause that could give the same rise, and one kind of data that would tell the two apart.
:::

At the end of 2026 the bank holds 265,176 entries [@rcsb2026]. Anybody may use them without payment and without a request. It is the principle of Bermuda, reached by a longer road.

::: principle prin:f9-13-shared-data {scope="collections of sequences and structures since 1965" evidence=ev:f9-13-blind-test}
A shared collection makes questions possible that no single measurement can answer. It needs three things that a paper does not reward: people who check, a common form, and a rule that everyone gives.
:::

Dayhoff saw further than the counts. Suppose, says the preface, that we knew the forces between the atoms in detail and had good enough programs. Then "we should then be able to determine the three-dimensional structure of a protein, given only its amino acid sequence" [@dayhoff1965]. The two collections together, the letters and the shapes, became the school in which a machine learned to do it. It took another way than forces.

What is still argued is who should be named when a collection makes a discovery possible: those who asked the question, or also the thousands who gave the data.
