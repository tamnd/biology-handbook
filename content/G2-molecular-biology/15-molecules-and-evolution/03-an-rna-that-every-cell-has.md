---
title: An RNA that every cell has
---

Which molecule would you ask, if you wanted to compare a mouse, a duckweed and a gut bacterium? Not haemoglobin, for only one of the three makes it. Not a protein of leaves. You need something that all three have, that does the same work in all of them, and that they got from their parents.

Each cell has [[ribosome|ribosomes]]. In the small part of each ribosome lies one long [[ribosomal-rna|ribosomal RNA]]. In *Escherichia coli* it has 1,541 letters and is called 16S, a name that says how fast it sinks in a centrifuge. In a mouse it has 1,869 and is called 18S.

This RNA suits the purpose for four reasons. All cells have it. It does the same work everywhere. There is plenty of it, so in the days before genes could be read one could get enough. And it changes slowly, since so many partners hold on to it, though not at the same speed in each part.

::: definition def:g2-15-conserved-position (Conserved position) {lean="none: a term of biology"}
A **conserved position** is a place in a sequence at which related molecules of many species have the same letter.
:::

@fig:g2-15-aligned-stretch shows one stretch of 44 letters from near the end of this RNA, in eight kinds of ribosome. Read a column from top to bottom. Where all eight agree, the field is white. Now look at the framed column, where a U stands against a C.

::: figure fig:g2-15-aligned-stretch {fig=g2-15-aligned-stretch width=1 alt="Eight rows of 44 letters each, one below the other: yeast, mouse, duckweed, E. coli, a Bacillus, a chloroplast, a methane maker from sludge and one from mud. The rows are broken once, after 18 letters. Columns in which all eight letters agree are white, and the others are tinted by letter. A long run of agreement, ACACACCGCCCGUC, stands in the lower half. In the column before it the first six rows have U and the two methane makers have C, and a frame marks this column."}
The same stretch of the small ribosomal RNA in eight kinds of ribosome. The framed column has U in eukaryotes, bacteria and the chloroplast, and C in the methane makers. Data set `small-subunit-rna` [@enasmallrna2026].
:::

## Reading without a machine that reads

Today a machine reads such a gene in hours. In the early 1970s nobody could read 1,500 letters in a row. Woese used a method for short pieces, which Frederick Sanger's laboratory had worked out. @fig:g2-15-cut-and-sort shows its steps.

::: mechanism mech:g2-15-catalogue (From cells to a catalogue of words)
1. **Label.** Cells grow in a broth with radioactive phosphorus-32. Each letter of their RNA then has a chance to carry the [[radioactive-label|label]].
2. **Cut.** The long RNA is taken out of the ribosomes and mixed with an enzyme that cuts after each G. The pieces are short words, and each ends in G.
3. **Spread.** An electric field pulls the words across a sheet in one direction, and then in a second direction under other conditions. Words of different letters end at different places.
4. **Film.** The sheet lies on a film in the dark. Each word leaves a spot.
5. **List.** The spots are cut out, cut again with other enzymes, and read. The list of all words is the catalogue of this organism.

::: figure fig:g2-15-cut-and-sort {fig=g2-15-cut-and-sort width=1 alt="Five panels in a row. 1, label: a flask with cells and small dots of phosphorus-32. 2, cut: a long strand of RNA with scissors after each letter G, and short pieces below. 3, spread: a square sheet with two arrows at a right angle and pieces that lie at different places. 4, film: a dark-edged film with a cloud of spots. 5, list: a sheet with short words, each ending in G: AAUACG, UUCCCG, UACACACCG."}
:::
:::

This was slow. One catalogue took three to four weeks, and the sheets were almost a metre long [@fry2024; @pace2012]. The words were called oligonucleotides, from the Greek for "few".

::: definition def:g2-15-oligonucleotide-catalogue (Oligonucleotide catalogue) {lean="none: a term of laboratory work"}
An **oligonucleotide catalogue** is the list of the short pieces that a cutting enzyme makes from one RNA, each with its sequence.
:::

A word of two or three letters occurs in any long RNA by chance. So Woese and Fox counted only words of six letters or more. How alike are two catalogues A and B? Let $a$ be the number of letters in the words of A, $b$ the number in those of B, and $c$ the number of letters in the words that are in both. Then
$$ S = \frac{2c}{a + b}. $$
If the catalogues are the same, $a = b = c$ and $S = 1$. If they have no word in common, $S = 0$.

::: example ex:g2-15-cut-by-hand (Two catalogues by hand)
Take the stretch of @fig:g2-15-aligned-stretch for three organisms, and cut after each G. Only words of six or more letters count.

*Escherichia coli* gives AAUACG, UUCCCG, UACACACCG and UCACACCAUG. That is $a = 6 + 6 + 9 + 10 = 31$ letters.

*The Bacillus* gives AAUACG, UUCCCG, UACACACCG and UCACACCACG, also $b = 31$ letters. Three words are shared, with $6 + 6 + 9 = 21$ letters, which is $c$. So $S$ is $2 \times 21/(31 + 31) = 0.68$.

*The methane maker from sludge* gives AAUACG, UCCCUG, CUCCUUG and CACACACCG, so $b = 6 + 6 + 7 + 9 = 28$. It shares only AAUACG with *Escherichia coli*. So $S$ is $2 \times 6/(31 + 28) = 0.20$.

The stretch is short, so the values jump about. The whole RNA has some 70 words, and there the values are steadier. The ranking is the same.
:::

Look at the last word of the methane maker again: CACACACCG. The other two have UACACACCG. One letter differs, and in the catalogue it is another word. All nine letters count as not shared. This makes the measure sharp among close relatives and blunt among distant ones, where hardly a word survives whole.

## Do it yourself

The thirteen RNAs of the table of 1977 can be read from databases today. So you can do in an hour what took the laboratory months.

::: lab lab:g2-15-table-again (The table of 1977 once more) {kind=data data=small-subunit-rna minutes=60 alt="A long line of letters is cut after each G into words, and the words of two organisms stand in two columns with the shared ones joined by lines."}
*Question.* Do sequences of today give the shares that Woese and Fox found with films?

*You need.* The files `sequences.fa` and `sab-1977.csv` of the data set `small-subunit-rna`, a text editor and a spreadsheet.

*Your prediction.* Which pair will share more: *Escherichia coli* with the *Bacillus*, or *Escherichia coli* with *Methanosarcina barkeri*, a microbe of mud that makes methane?

1. Copy the sequence of *Escherichia coli* (number 4) into the editor. Remove the line breaks.
2. Replace each G by a G and a line break. Now each line is a word.
3. Paste the lines into a column of the spreadsheet. Next to each word let the sheet count its letters. Remove all words with fewer than six. The last word of the sequence may lack its G. Remove it as well.
4. Count the words and add up their letters.
5. Do the same for the *Bacillus* (number 6) and for *Methanosarcina* (number 13).
6. Find the words that two lists share, and add up their letters. If a word occurs twice in one list and once in the other, count it once.
7. Work out $S$ for the two pairs, and compare with the table of 1977.

*Control.* Turn the sequence of the *Bacillus* round, so that it runs backwards, and do steps 2 to 7 with it. It has the same letters and no shared history in this order. The value that you get is what chance gives.
:::

::: check chk:g2-15-lab-numbers
Write down your counts from @lab:g2-15-table-again: words and letters for the three organisms, and $S$ for the two pairs. How far are you from the values of 1977? Name one reason why they need not agree to the last digit.
:::

::: check chk:g2-15-which-molecule
Somebody proposes to compare a mouse, a duckweed and a bacterium by the RNA of the large part of the ribosome. Does it meet the four demands of this section? And beta-globin?
:::
