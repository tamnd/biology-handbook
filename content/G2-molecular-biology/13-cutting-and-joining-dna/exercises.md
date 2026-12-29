---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:g2-13-find-the-sites {level=1 kind=computation}
Here is one strand of a short line of DNA, from 5' to 3', with 40 letters.

ATGAATTCGGCTAAGCTTACCGGATCCATTGAATTCCAGT

EcoRI has the site GAATTC, HindIII has AAGCTT and BamHI has GGATCC. Each cuts after the first letter of its site.

1. Find all the sites on paper.
2. How long are the pieces after EcoRI only? Count the letters of the strand that is printed.
3. How long are they after all three enzymes?
4. Why need you not search the other strand?
:::

::: exercise exr:g2-13-expected-sites {level=1 kind=estimation}
Treat DNA as letters drawn by chance, with the same share of each base.

1. How far apart are the sites of an enzyme with four letters, with six and with eight, on average?
2. About how many sites of each kind do you expect in the 4.6 million letters of *E. coli*?
3. HaeIII has the site GGCC. How many sites do you expect in pBR322, with 4,361 letters? There are 22. In this ring 53.7 percent of the letters are G or C. Does this explain the gap?
:::

::: exercise exr:g2-13-a-band-between {level=1 kind=computation}
In a gel, a piece of 6,682 base pairs lies \qty{18.4}{mm} from the well and a piece of 4,361 base pairs \qty{25.2}{mm}. An unknown piece lies at \qty{21.3}{mm}. (Made-up distances.)

1. Find its length with the rule of @ex:g2-13-read-the-ruler.
2. A friend says: "21.3 is nearer to 18.4 than to 25.2, so the length is nearer to 6,682." Check it.
:::

::: exercise exr:g2-13-four-tubes {level=1 kind=context}
Four students want to join a foreign piece into a ring. Each makes one mistake. Say what each will find in the end.

1. The ring was cut with EcoRI, and the piece with PstI.
2. The ligase was forgotten, and the mixture was heated a little before use.
3. The ring was not cut at all.
4. All was right with the DNA, but the cells were spread on food without an antibiotic.
:::

::: exercise exr:g2-13-from-one-ring {level=1 kind=computation}
One microgram of pBR322 holds about $2.1 \times 10^{11}$ rings.

1. One cell with one ring divides. Suppose that each cell always holds one ring. After how many doublings are there a microgram of rings?
2. In truth a cell holds many. How many doublings are needed with 20 rings in each cell?
3. A doubling takes \qty{30}{min}. (Made-up, as is the number 20.) How long do you wait in each case?
:::

::: exercise exr:g2-13-second-puzzle {level=2 kind=data}
The ring pBR322 was cut with two enzymes at a time. The lengths are in base pairs, from the sequence.

| Enzymes | Pieces |
| --- | --- |
| HindIII and SalI | 3,739 and 622 |
| HindIII and PstI | 3,582 and 779 |
| SalI and PstI | 2,960 and 1,401 |

1. Put the three sites on a ring, with PstI at the top.
2. Predict the pieces when all three cut together.
3. Compare your ring with @fig:g2-13-pbr322-map. Did you get it or its mirror image?
:::

::: exercise exr:g2-13-map-of-a-line {level=2 kind=computation}
A *line* of DNA has 10,000 base pairs. Enzyme E gives 6,500 and 3,500. Enzyme B gives 8,000 and 2,000. Both together give 6,500, 2,000 and 1,500. (Made-up numbers.)

1. Draw the line with both sites.
2. Which three pieces would both enzymes give if the other possible map were true?
3. One end of the line is marked with a radioactive atom. Can you now tell the map from its mirror image? How?
:::

::: exercise exr:g2-13-a-loose-site {level=2 kind=derivation}
The site of HindII, the enzyme of 1970, is GTYRAC. Y stands for C or T, and R for A or G.

1. Write all sequences that fit.
2. Which of them are palindromes?
3. What is the chance that a given place in random DNA is a site, and how far apart are the sites on average?
4. The enzyme cuts in the middle. What kind of ends does it leave?
:::

::: exercise exr:g2-13-read-the-patent {level=2 kind=data}
Use the table in @ev:g2-13-one-ring.

1. By which factor does ligase change each column?
2. Of the kanamycin cells in the last row, how many in a hundred stand tetracycline too? Of the tetracycline cells, how many stand kanamycin? Why do the two shares differ so much?
3. A critic says: "The 570 cells hold two rings, as in the first row." Give two answers, one from the table and one from the gel.
:::

::: exercise exr:g2-13-guest-in-bla {level=2 kind=context}
You put foreign pieces into the PstI site of pBR322 and test five lines of cells.

| Line | Ampicillin | Tetracycline |
| --- | --- | --- |
| 1 | lives | lives |
| 2 | dies | lives |
| 3 | dies | dies |
| 4 | lives | dies |
| 5 | dies | lives |

1. Which lines hold a ring with a guest?
2. What do lines 1 and 3 hold?
3. Line 4 fits no plan. Name one way in which it could have come about, and a test.
4. How do you find out how long the guest in line 2 is?
:::

::: exercise exr:g2-13-write-a-gene {level=2 kind=computation}
Chain B of insulin begins F, V, N, Q, H. Use the table of the code in Chapter 7, The genetic code.

1. In how many ways can you write these five amino acids?
2. Write one of them as a coding strand from 5' to 3', with the extra codon in front that step 4 of @mech:g2-13-insulin needs.
3. Write the other strand from its 5' end.
4. What must stand behind the last codon of the whole chain?
:::

::: exercise exr:g2-13-small-share {level=2 kind=estimation}
Beta-galactosidase has 1,024 amino acids [@uniprotbgal]. Take it as the front part of the long protein, and count all amino acids as equally heavy.

1. Which share of the long protein is chain A, with one methionine in between?
2. A tank gives 100 g of the long protein. How much chain A can you get at most?
3. In the first trials at most 20 percent of the chains became insulin. How much of chain A is then in insulin?
4. Why did a shorter front part help so much?
:::

::: exercise exr:g2-13-a-library {level=3 kind=derivation}
You cut the DNA of *E. coli* into pieces of the mean length 4,100, put them into rings and grow lines of cells, each with one piece drawn by chance. You want one certain gene, and it lies whole on one piece.

1. The chance that a line holds this piece is $f = 4100/4600000$. Show that $N$ lines miss it with the chance $(1 - f)^{N}$.
2. How many lines do you need so that you miss it with a chance of 5 in 100?
3. There are about 1,122 different pieces. With exactly 1,122 lines, what is your chance to have the one you want?
4. Name one thing in the real world that this sum leaves out.
:::

::: exercise exr:g2-13-your-own-map {level=3 kind=data}
Get the sequence J01749 from the European Nucleotide Archive [@enapbr322], or take it from the folder `data/G2/pbr322` of this book.

1. Write a small program, or use the search of a text editor, that finds each site of a given word. Test it with GAATTC: there is one.
2. The sequence is a ring, but the file is a line. What must you do so that no site is missed?
3. Count the sites of GGCC and list the pieces. Compare with @exr:g2-13-expected-sites.
4. Find a word of six letters that is a palindrome and does not occur at all. How surprising is this?
:::

::: exercise exr:g2-13-who-is-missing {level=3 kind=context}
Choose one decision about a new technique in biology or medicine that is open in your country or town now.

1. Write down who sits in the room where it is decided. Give your source.
2. Write a second list: who will feel the result and is not there?
3. Sort five questions about the technique into the three kinds of @sec:the-meeting-at-asilomar.
4. Write one page to the people in the room. Ask for one change in the list of guests, and give the reason.
:::
