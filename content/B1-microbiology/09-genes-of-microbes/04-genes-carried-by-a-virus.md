---
title: Genes carried by a virus
---

Take a glass tube bent like the letter U, and put a filter at the lowest point. The pores let water and small things through and hold every cell back. Now fill one arm with one strain of bacteria and the other arm with another strain. Bernard Davis built this tube in 1950, for a question that waits in the next section. With his strains of *E. coli* nothing crossed that changed a cell [@davis1950].

Two years later the same kind of tube gave a different answer, and it was one that nobody had looked for.

## A surprise in Wisconsin

Norton Zinder was a graduate student of Joshua Lederberg. They wanted to know whether *Salmonella enterica* can cross its strains as *E. coli* does. Zinder had strains that could no longer make some amino acid. On a plate without that amino acid such a strain does not grow. If a mixture of two different strains gives colonies on this plate, some cells must have got the missing gene from the other strain. Of twenty strains tested in pairs, one pair gave many such colonies.

Zinder put this pair in a U-tube [@zinder1952; @parkinson2016].

::: evidence ev:b1-09-through-the-filter (Something small enough to pass)
*Question.* Must the cells of the two strains touch for a gene to pass?

*Method.* The two strains of *Salmonella* grew in the two arms of a U-tube, with a filter between them that stopped cells (@fig:b1-09-u-tube) [@zinder1952]. Then cells from the arms were spread on plates that lacked the substances they needed.

*Control.* Each strain by itself on the same plates shows how often a lost trait comes back by mutation. The tube of Davis with *E. coli* shows that the filter does stop a transfer that needs contact.

*Result.* Cells with the missing gene appeared although the strains had not touched. The carrier survived an enzyme that cuts free DNA. It had the size of a phage, it stuck to the same cells as a phage, and in each step of cleaning it stayed together with the phage.

*Rules out.* Contact of cells is not needed, and the gene does not travel as naked DNA, as in transformation. It travels inside a phage.

*Open.* Whether a phage carries any gene of its host or only some was the next question, and the answer differs between phages.
:::

::: figure fig:b1-09-u-tube {fig=b1-09-u-tube width=1 alt="Two U-shaped tubes, each with a filter at the lowest point. Blue rods, strain A, are in the left arm and white rods, strain B, in the right arm. Panel a: only fluid passes the filter, and the plates under both arms are empty. Panel b: small red dots, phages, are on both sides of the filter and in the arms, and the plate under the right arm has colonies."}
Two experiments with one tube. (a) Two strains of *E. coli* exchange nothing when a filter keeps them apart. (b) Two strains of *Salmonella* do, for a phage crosses the filter. The plates lack a substance that each strain needs. The cells and phages are drawn far too large, and the numbers of colonies are made up.
:::

What had happened is a small loop. Strain B carried a sleeping phage, which woke in a cell now and then and burst it. Some new phages went through the filter and multiplied in strain A. A few of them packed a piece of the DNA of A by mistake, went back through the filter and brought genes of A to cells of B.

## A wrong parcel

A phage is a coat of protein with DNA inside. It cannot copy itself. It needs a cell for that, and Chapter 12 tells more about its way of life. @fig:b1-09-transduction-strip shows how the wrong DNA gets in.

::: mechanism mech:b1-09-transduction (Transduction in four steps)
1. A phage sticks to a cell, and its DNA goes in.
2. The cell now makes parts of phages. With some phages, such as P1 of *E. coli*, the DNA of the cell is cut in pieces meanwhile.
3. The new heads are filled with DNA. Once in a while a head takes in a piece of the cell's DNA in place of phage DNA. The cell bursts and sets all of them free.
4. The particle with the wrong piece still sticks to a cell and injects what it holds. No phage can grow from it, so the cell lives. If the piece takes the place of the cell's own stretch, the cell has a gene of the last host.

::: figure fig:b1-09-transduction-strip {fig=b1-09-transduction-strip width=1 alt="Four panels. Panel a: a phage stands on a rod-shaped cell and its grey DNA goes in. The cell has a blue loop of DNA with one thick red gene. Panel b: the loop is cut into blue pieces, one of them with the red gene, and empty heads and grey phage DNA lie between them. Panel c: the cell has burst. Three phages carry grey DNA, and one carries the red piece. Panel d: the phage with the red piece stands on a second cell, and the red gene lies in the blue loop of this cell."}
How a phage carries a gene from one cell to the next. The panels go with the four steps. Grey is phage DNA, blue is DNA of the cells, and red is the gene that moves. In truth such wrong parcels are much rarer than one in four.
:::
:::

::: definition def:b1-09-transduction (Transduction) {lean="none: a biological process, with no mathematical statement"}
**Transduction** is horizontal gene transfer in which a phage carries DNA of one bacterial cell into another.
:::

::: example ex:b1-09-what-fits-in-a-head (What fits in a head)
The DNA of phage P1 has 93,601 base pairs [@lobocka2004]. A head that takes a wrong piece takes about as much.

*Share of the genome.* $93601/4641652 = 0.020$. So one head holds about a fiftieth of the genome of *E. coli* K-12, with about $93601/1075 = 87$ genes.

*The chance of one gene.* Take a gene of 1,000 base pairs, and let the piece begin at any place with the same chance. The whole gene is inside if the piece begins at one of $93601 - 1000 + 1 = 92602$ places. The chance is $92602/4641652 = 0.01995$, about one in 50.

*Two genes at once.* If two genes lie 200,000 base pairs apart, no head can hold both. If they often arrive together, they are near neighbours. In 1955 Edwin Lennox showed that P1 carries genes between strains of *E. coli* [@lennox1955], and for decades people used it to order the genes on the map.
:::

Another phage, lambda, can rest in the genome of *E. coli* at one fixed place. When it leaves, it sometimes takes its next neighbours along, for example a gene for the use of the sugar galactose, and no others [@morse1956].

## How often does it happen?

Takehiko Kenzaka and co-workers counted in two ways [@kenzaka2007]. They let P1 carry a gene and counted the colonies that had gained it: at most 2 in a million for each phage. Then they stained the gene and looked at single cells. Now they found it in about one cell of a thousand. So DNA arrives far more often than it leads to a colony. The authors later saw the same in fresh water [@kenzaka2010].

## Sleeping passengers

Look once more at the red blocks round @fig:b1-09-genome-circle. A phage can write its whole DNA into the circle of a cell and be copied with it for generations. In this state it is called a *prophage*. After enough changes of its letters it can no longer wake, and what is left is a ruin.

::: example ex:b1-09-share-of-prophages (How much of K-12 came with phages?)
The record names 12 such ruins. Their lengths in base pairs are 34,308, 21,302, 15,204, 23,060, 20,469, 162, 12,729, 629, 10,215, 6,790, 22,031 and 1,266. The sum is 168,165.

*Share.* $168165/4641652 = 0.036$, so 3.6 percent of the genome came in with phages and can still be recognised.

*Do they show in the letters?* The last step of the lab gives 18 windows with less than 45 percent of G and C. Four of them touch one of the twelve ruins, so $4/18 = 22$ percent. Of all 465 windows 28 do, so $28/465 = 6$ percent. Odd letters are a hint of a guest, and not a proof.
:::

Is a ruin of no use? Xiaoxue Wang and co-workers cut nine of them out of K-12 [@wang2010b]. The cells lived, but they grew less well under several sorts of stress.

::: check chk:b1-09-three-tests
A gene passes between two strains. It passes a filter that stops cells, and an enzyme that cuts DNA in the water does not stop it. Which way of transfer fits, and which observation rules out each of the two others?
:::

::: check chk:b1-09-why-the-cell-lives
A cell that is infected by P1 usually dies. Why does a cell live after it got a particle with a wrong piece?
:::
