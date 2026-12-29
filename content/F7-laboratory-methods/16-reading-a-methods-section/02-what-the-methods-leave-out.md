---
title: What the methods leave out
---

A methods section is a promise that the work could be done again. Read a few with care and you find the same gaps, paper after paper. The gaps are rarely hidden. They are the things that were clear to the author and left unsaid. A checklist of them grows on its own as you read, and you can carry it to the next paper.

## Which antibody? Which cell line?

Start with the materials. "We used an antibody against protein X" names a wish, not a thing. There are often many antibodies against one protein, from many sellers, and they do not behave alike. "The cells were MCF10A" names a line, but not which bottle, nor whether anybody checked that it was still that line. You met in Chapter 3 how a line can be the wrong one for years.

Nicole Vasilevsky and co-workers took 238 papers and asked a plain question of each material in them: from what the paper says, could a reader get the same one? [@vasilevsky2013] @fig:f7-16-what-is-identifiable shows the answer by kind.

::: figure fig:f7-16-what-is-identifiable {fig=f7-16-what-is-identifiable width=1 alt="A bar chart. For each kind of material, the share that a reader could identify without doubt: constructs 25 percent, cell lines 43, antibodies 44, organisms 77, knockdown reagents 83. A dashed line marks the whole at 54 percent. Counts of Vasilevsky and co-workers."}
The share of materials that a reader could identify without doubt, by kind, as reported by Vasilevsky and co-workers. All kinds together: about 54 percent.
:::

Across all kinds, a little over half could be identified, so a little under half could not. Constructs fared worst, at about a quarter. Antibodies and cell lines, the two a blot rests on, were named less than half the time, near 44 and 43 percent. For antibodies, only about a quarter carried a catalogue number.

This paper also teaches a smaller lesson, about reading. Its abstract and its table disagree. The table counts about 54 percent of the materials as identifiable. A sentence in the abstract says about 54 percent could not be identified. The two statements cannot both be right, and the detailed table is the one to trust. A reader who takes a single number from the abstract can come away with the share back to front. The cure is the one this chapter keeps repeating: go to the table and count for yourself.

## An identifier for each thing

The fix for a nameless material is a name that cannot be mistaken.

::: definition def:f7-16-rrid (The research resource identifier) {lean="none: a term of laboratory practice"}
A **research resource identifier**, or RRID, is a short label that points to one exact material in a public catalogue: an antibody, a cell line, an organism or a software tool. It is written as the letters "RRID" and a colon and an accession, such as a cell line's entry in a public register. Two papers that cite the same RRID used materials that the reader can check are the same.
:::

Anita Bandrowski and co-workers ran a trial in which several journals asked authors to add such identifiers to their methods [@bandrowski2015]. Before the request, only about half to three fifths of the main materials could be pinned down. After editors asked for the identifier at submission, the share rose to four fifths and more. The materials did not change. The reporting did.

## The checklist that grows

Here is a short list to hold against a methods section. It is not a rule to pass or fail a paper. It is a set of questions whose answers change how far you trust the result.

- Which antibody, by seller and catalogue or RRID? Was it shown to hit the right protein?
- Which [[cell-line|cell line]], and was its identity checked? (Chapter 3.)
- How many *biological* repeats, from separate cultures or animals, not only separate wells?
- Does the loading control itself answer to the treatment? (Chapter 2.)
- How was the "representative" figure chosen, and out of how many?
- Which exact statistical test, and on how many units?
- Where are the data and the uncropped images?

A reader who can say which of these a paper answers, and which it leaves out, has read its methods. The next sections show what to do with the gaps: read the picture of a blot with care, and, when something you need is missing, write and ask for it.

::: check chk:f7-16-nameless
A methods section says: "Cells were treated with an inhibitor of protein X and compared with untreated cells. Antibodies were from commercial sources." Name two things a reader cannot check, and the identifier that would fix the materials.
:::
