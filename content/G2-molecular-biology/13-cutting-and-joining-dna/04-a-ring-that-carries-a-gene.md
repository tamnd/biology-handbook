---
title: A ring that carries a gene
---

Picture a dish of jelly with food for bacteria and with two antibiotics in it, tetracycline and kanamycin. You spread many millions of cells on it. In the morning there are a few white spots. Each spot is a crowd of cells that came from *one* cell, and that one cell could stand both drugs.

In 1973 such spots told Stanley Cohen, Annie Chang, Herbert Boyer and Robert Helling that they had joined two DNAs and that a bacterium was copying the result [@cohen1973]. This section explains how white spots can tell so much.

## Small rings beside the chromosome

The chromosome of *E. coli* is one large ring. Many bacteria carry small rings of DNA beside it.

::: definition def:g2-13-plasmid (Plasmid) {lean="none: a term of molecular biology"}
A **plasmid** is a DNA molecule in a cell, most often a small ring, that is separate from the chromosome and is copied on its own account. It has a place at which its copying begins, the *origin*.
:::

A plasmid is copied because it has an origin, and what else is written on it does not matter for that. So a foreign gene in the ring is copied with the rest. When the cell divides, the daughters get rings too. After 30 doublings one cell has become $2^{30}$, about a thousand million cells, and each of them holds the foreign gene. A joined molecule that was far too little to see has become enough to weigh.

Plasmids were known because of the harm they do in hospitals. Some of them carry genes that let a cell stand an [[antibiotic>]], a drug against bacteria, and they can move from one cell to another. How such [[antibiotic-resistance>|resistance]] arises and spreads is a subject of Volume B7. Here the same genes do a service: they make a cell with the ring *visible*.

## Two rings become one

Cohen and Chang had two plasmids. pSC101 lets a cell live with tetracycline, and EcoRI cuts it once. pSC102 lets a cell live with kanamycin, and EcoRI cuts it into three pieces [@cohen2013]. @fig:g2-13-two-resistances shows what was done with them.

::: mechanism mech:g2-13-1973 (The experiment of 1973)
1. Take the two plasmids. One carries the resistance to tetracycline, the other the resistance to kanamycin.
2. Cut both with EcoRI. All ends are now alike.
3. Mix them and add DNA ligase. Some of the new rings hold pieces of both.
4. Bring the DNA to cells of *E. coli* that hold no plasmid. A few cells take up a ring. To take up naked DNA is called [[bacterial-transformation>|transformation]].
5. Spread the cells on food with both drugs. Only a cell with both genes grows to a spot.
6. Take the rings out of the cells of one spot, cut them again with EcoRI, and look at the pieces in a gel. A joined ring shows the pieces of both parents.

::: figure fig:g2-13-two-resistances {fig=g2-13-two-resistances width=1 alt="Six panels. a: two rings, one with a thick blue part and one with a thick orange part. b: the same as two open bows. c: one larger ring with a blue and an orange part and two teal enzymes on its seams. d: the large ring in front of a cell with rounded ends, with an arrow into it. e: a round dish with six small spots. f: a gel with three lanes: one band, another band, and both bands together."}
The six steps. Blue is the resistance to tetracycline, orange the resistance to kanamycin. The drawing is simplified: in truth EcoRI cuts the second plasmid into three pieces, and only the one with the resistance is needed. Not to scale.
:::
:::

You may have seen the hole in this logic. A cell on the double food may hold *one* joined ring. But it may as well hold two rings, one of each kind, that came in one after the other. The spots look the same.

::: evidence ev:g2-13-one-ring (One ring or two?)
*Question.* Do cells that stand both drugs hold a joined ring, or both old rings?

*Method.* Cohen, Chang, Boyer and Helling gave cells the same mixture of the two plasmids in three states: not cut, cut, and cut with ligase added. They counted the cells that stood one drug or both. The numbers here are from the patent on the method, for each microgram of DNA [@cohenboyer1980].

| DNA | Tetracycline | Kanamycin | Both |
| --- | --- | --- | --- |
| Not cut | 200,000 | 100,000 | 200 |
| Cut by EcoRI | 10,000 | 1,100 | 70 |
| Cut, then ligase | 12,000 | 1,300 | 570 |

*Control.* The first two rows. Without a cut, 200 cells took both rings. This tells how often two rings come in together.

*Result.* Ligase hardly changes the first two columns. In the last column it lifts the number from 70 to 570, about eightfold. And a line of cells with both resistances held *one* kind of ring, called pSC105. Cut again, it gave the piece of pSC101 and a piece of pSC102.

*Rules out.* That most of these cells hold two separate rings. A ring that holds both pieces cannot arise by mere uptake.

*Open.* Whether DNA from another kind of living thing is copied as well.
:::

Read the middle row again. Ligase was not there, and still 70 cells stood both drugs. Sticky ends hold for a moment even without ligase, and a cell has ligase of its own. A row that is not zero is no accident to be hidden. It tells you what the cells do by themselves.

## A frog in a bacterium

The next step crossed a border. John Morrow, Cohen, Chang, Boyer, Goodman and Helling cut DNA of the clawed frog *Xenopus laevis* with EcoRI. It held the genes for [[ribosomal-rna|ribosomal RNA]], the RNA of the ribosome, and came from the laboratory of Donald Brown. They joined the pieces to pSC101 and gave them to *E. coli*. The bacteria copied frog DNA, generation after generation, and made RNA from it [@morrow1974; @cohen2013].

Think what this means. The enzymes of a bacterium that copy DNA do not ask whose DNA it is. The pairing of bases is the same in a frog and in a bacterium. So *any* gene that fits into the ring can be copied in this way, and the four acts are complete: cut, sort, join, copy. To bring one piece of DNA into a ring and to grow a line of cells from one cell that holds it is called [[molecular-cloning>|cloning]]. Volume F7 has the methods.

## A ring made for the work

Plasmids from nature are awkward tools. So in 1977 Francisco Bolivar, Raymond Rodriguez, Boyer and others put together a better one from pieces of several: pBR322 [@bolivar1977]. It is the ring of your puzzle. Its sequence is known to the last letter: 4,361 base pairs [@watsonn1988]. @fig:g2-13-pbr322-map is its map.

::: figure fig:g2-13-pbr322-map {fig=g2-13-pbr322-map width=1 alt="Left, a ring of two grey strands with 4,361 letters. A thick blue arrow, tet, runs with the clock from the top to a quarter of the way. A short teal arrow, rop, lies at the foot. A thick orange arrow, bla, runs against the clock on the left. A small open circle marks the origin. Eight sites stand round the ring: EcoRI at 4,359 at the top, HindIII 29, BamHI 375, SalI 651, PvuII 2,066, NdeI 2,296, PstI 3,611, ScaI 3,846. Right, a gel with three lanes: the ruler of lambda DNA, the plasmid cut by EcoRI with one band, and the plasmid cut by PstI, BamHI and PvuII with three bands."}
The plasmid pBR322, drawn by a program from its sequence [@enapbr322]. The number beside each enzyme is the last letter before its cut. *tet* and *bla* are genes against tetracycline and ampicillin, *rop* helps to set the number of copies, and ori is the origin. Right, the lengths of its pieces in a gel, calculated and not photographed. P, B and V are PstI, BamHI and PvuII.
:::

You read such a map like a clock with 4,361 minutes. The top is letter 1. Genes are arrows, because a gene is read in one direction: *tet* with the clock, *bla* against it. Each of the eight enzymes on the map cuts the ring once. This matters. An enzyme that cuts once opens the ring, and an enzyme that cuts often breaks it to bits.

The map also shows a trick with two genes. BamHI cuts *inside* the gene *tet*. Put a foreign piece in there, and the gene is broken. The cell then lives with ampicillin but dies with tetracycline.

::: example ex:g2-13-broken-by-a-guest (Which cells hold the foreign piece?)
You open pBR322 with BamHI, add foreign pieces with the same ends, join, and bring the DNA to cells without a plasmid. Then you test each line of cells on both drugs.

| The cell holds | Ampicillin | Tetracycline |
| --- | --- | --- |
| no ring | dies | dies |
| pBR322 that closed again | lives | lives |
| pBR322 with a guest in *tet* | lives | dies |

First keep what lives with ampicillin: these cells have a ring. Then look which of them die with tetracycline: these have a guest. To find a line that dies, you must have a copy of it that never met the drug. So each line is grown at two places.
:::

::: check chk:g2-13-other-gene
A foreign piece goes into the site of PstI. On which drug does the cell live now, and on which does it die? Use @fig:g2-13-pbr322-map.
:::

Work like this belongs in a laboratory with rules, not in a kitchen. Two experiments of the handbook plan use these ideas. In a school club, the [[polymerase-chain-reaction>|polymerase chain reaction]] can copy a stretch of DNA that tells one species from another. And a harmless strain can take up a plasmid, in a recognised laboratory with a trained teacher. We name them here and print no steps. Do not try to change any living thing at home.
