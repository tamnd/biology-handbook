---
title: Proteins in a coat of soap
---

Dish soap has two ends. One end likes fat and the other likes water, and so it carries fat off a plate. One soap of this kind, sodium dodecyl sulfate or SDS, makes protein gels possible. Before it came, proteins had a long story with electric fields.

## From five parts to eleven

In Uppsala, in the 1930s, Arne Tiselius filled a glass tube in the shape of a U with a protein solution and laid clear buffer on top on both sides. A field was switched on, and the edges of the protein moved. Each protein had its own speed and so its own edge. Nobody could see them with the bare eye, but an edge bends light. In 1937 he described a much better apparatus [@tiselius1937]. Serum showed albumin and then a part called globulin, and the globulin came apart into three, alpha, beta and gamma [@tiselius1937b]. He received the Nobel Prize in Chemistry in 1948 [@tiseliusbiography].

The U-tube had no net. It sorted proteins by their charge and their drag in open water. Two proteins with one speed stayed together. And the parts never came free of each other, for only their edges moved apart.

You know what came next: the kitchen starch of Oliver Smithies. His gel was a net with small holes. Of two proteins with the same speed in water, the larger one was now held back more. Five parts became eleven bands [@smithies1955]. Some people had bands that others lacked, and the reason turned out to be a gene [@smithies2007].

But a new difficulty came with the net. A band now depends on *charge*, *size* and *shape*, all at once. Its place says "different" and does not say why.

## A coat that makes proteins equal

DNA has the same charge for its length wherever you look. Proteins do not. SDS gives them what DNA has by nature. Volume M1 told how: heat and SDS open the chain, and many proteins take up about the same mass of SDS for each gram, 1.4 grams [@reynoldstanford1970]. Each SDS carries one negative charge.

::: example ex:f7-07-soap-count (How many soap molecules sit on two yeast proteins?)
SDS has a molar mass of 288.4 g/mol. Hsp104 is a yeast protein of 908 residues with 102,000 g/mol [@uniprothsp104yeast]. Pgk1 is an enzyme of 416 residues with 44,700 g/mol [@uniprotpgk1yeast].

*On Hsp104* sit $1.4 \times 102000/288.4 = 495$ molecules of SDS. That is one for each $908/495 = 1.83$ residues.

*On Pgk1* sit $1.4 \times 44700/288.4 = 217$. That is one for each $416/217 = 1.92$ residues.

*What to keep.* The two chains differ in length by more than two times. Their charge for each residue differs by only 5 percent.
:::

A coated chain is therefore much like DNA: the same pull for its length, and the same drag for its length. What would happen without a net? People tried it. In open solution, coated chains from 10,000 to 70,000 g/mol all ran at the same speed [@shirahama1974]. The soap makes them equal, and the net of the gel puts them in order.

::: definition def:f7-07-sds-gel (SDS gel) {lean="none: a term of laboratory work"}
An **SDS gel** is a gel of polyacrylamide in which proteins run unfolded and coated with SDS. Their order is then nearly the order of the mass of their chains.
:::

The coat has a price. SDS opens the protein and parts chains that only lie together. So the gel shows single chains and never the mass of the whole complex. Two chains that are tied by a [[disulfide-bond>]] stay together, unless a substance that opens this bond is in the sample. A pair of lanes, with and without this substance, shows whether such a tie is there.

::: check chk:f7-07-why-a-net
All coated chains run at one speed in open solution. What does the coat do for the gel then? What would go wrong with a net and no coat?
:::

## A thin line at the start

A race is fair when all start on one line. But a drop of sample fills a well several millimetres high. If proteins began the race from there, each band would be as thick as the drop.

In 1964 Leonard Ornstein and Baruch Davis found a way to press the sample into a thin line first [@ornstein1964; @davis1964]. In 1970 Ulrich Laemmli joined it with SDS, in a paper on how a virus of bacteria builds its head [@laemmli1970]. We could open only the records of these three papers and later accounts of them. Today most protein gels are made in this way.

The idea needs one fact. Glycine carries almost no net charge near pH 7, and a good deal more near pH 9.

:::: mechanism mech:f7-07-stack (Pressed between two ions)
1. Heat and SDS turn each protein into an open chain with the same charge for its mass (panel a).
2. The upper gel has wide holes and a pH of 6.8. Chloride from the gel runs ahead. Glycine from the buffer above follows slowly, because at each moment only few of its molecules carry a net charge. Between the two the coated chains are pressed into thin lines, one on the other (panel b).
3. The lower gel has small holes and a pH of 8.8. Here many more glycine molecules are charged, and they overtake the chains. The press is gone, and the net now sorts the chains by length (panel c).

@fig:f7-07-coat-and-stack shows the three steps.

::: figure fig:f7-07-coat-and-stack {fig=f7-07-coat-and-stack width=1 alt="Three panels. Panel a: three folded proteins of different size, an arrow, and below it three straight chains of different length with a coat of small charged heads. Panel b: in the upper gel chloride runs ahead, glycine follows, and the three chains lie as thin lines between them. Panel c: in the lower gel, with a net of dots, glycine has passed the chains, and the chains stand apart, the shortest one lowest."}
(a) The coat. (b) The press in the upper gel. (c) The net in the lower gel. The arrow in (b) shows the way of the run. A drawing, not to scale.
:::
::::

Why does the press hold? The same current must flow through each slice of the gel. Where the ions are slow, the field must be stronger to carry it. A chain that falls back among the glycine meets a strong field and catches up. A chain that runs out among the chloride meets a weak field and slows down.

::: example ex:f7-07-charged-glycine (How many glycine molecules carry the charge?)
The amino group of glycine has a [[pka>]] of 9.6. Below that pH most of the molecules have one plus and one minus, and no net charge. The share with a net negative charge is $1/(1 + 10^{9.6 - \mathrm{pH}})$.

*At pH 6.8* it is $1/(1 + 10^{2.8}) = 0.0016$, or about 2 in 1,000.

*At pH 8.8* it is $1/(1 + 10^{0.8}) = 0.137$, or about 14 in 100.

*What to keep.* The share grows 86 times between the two gels. In a real run the pH shifts a little, so these are the numbers of the idea and not of a certain gel.
:::

::: check chk:f7-07-thick-bands
A gel has its upper part poured by mistake with the pH of the lower part. What becomes of the bands?
:::

## What a protein gel measures

After the run a dye settles on the proteins, and a band gets dark. *What is measured?* The place and the darkness of a dye. *What must be assumed?* That the chain is fully open and coated like those of the ladder, and that the dye takes to it like to other proteins. *How does it fail?* The next section names five ways. *What should a reader ask to see?* The ladder with its numbers, a lane from cells without the protein, and a sign that the lanes hold equal amounts, such as a [[loading-control]].

Masses from the smooth line of the ladder are good to about 10 percent for many proteins [@weberosborn1969]. For some they are wrong by a half.
