---
title: Beads on a string
---

Sit down, bend one arm and let it go loose. Now let somebody pull your hand slowly until the arm is straight. The muscle on the front of the upper arm gets longer and pulls back a little, although you do nothing. Part of that pull comes from one protein, titin. It is a spring in each muscle cell, and it is the longest protein chain in your body.

The human titin gene gives a chain of 34,350 residues with a mass of nearly \qty{3.8}{Mg/mol}, that is 3.8 million grams for each mole [@uniprotm1ch05]. Stretched to the last residue it would be \qty{13}{\micro m} long, longer than a red blood cell is wide. Does such a chain fold into one enormous ball?

It does not. It folds into about 280 small balls in a row, with the chain running from one into the next. The balls are of two kinds. In the database 152 are of the immunoglobulin type and 132 of a type called fibronectin 3 [@uniprotm1ch05]. Each has about 90 to 100 residues, and each is a small sandwich of two beta sheets.

::: definition def:m1-05-protein-domain (Protein domain) {lean="none: a term of biochemistry, not a statement of mathematics"}
A **protein domain** is a part of a protein chain that folds into a compact unit of its own. Many domains still fold when they are cut out of the chain.
:::

(The same word *domain* names the three great branches of life in Volume C1. The two have nothing to do with each other.)

Look at the two halves of the definition. The first half is about shape: more contacts inside the part than between it and the rest. A contact map shows that as separate blocks along the diagonal. The second half is a test that you can make in the laboratory. Donald Wetlaufer drew both together in 1973, when only a few folds were known. Several of them showed separate regions on one chain, and Wetlaufer proposed that each region starts to fold on its own [@wetlaufer1973].

## Pull until it gives

Here is a test with the bare hands, or nearly. Glue one end of a titin molecule to a surface and catch the other end with a fine springy needle. Then pull. The needle bends, and its bend tells the force. The instrument is an atomic force microscope. @fig:m1-05-titin-pull shows what happens.

::: mechanism mech:m1-05-titin-pull (How a row of domains gives way under a pull)
1. The needle moves up. The loose chain between the balls straightens, and the force stays low.
2. The chain is tight. The force climbs steeply, and all balls in the row carry the same force.
3. One ball gives way. Which one it is, is chance. Its 90 or so residues come out as loose chain, so the row is suddenly longer, and the force falls.
4. The needle moves on. It takes up the new slack, the force climbs again, and the next ball gives way.

::: figure fig:m1-05-titin-pull {fig=m1-05-titin-pull width=1 alt="Four numbered panels in a row above a graph. Each panel shows a surface below, three balls on a chain and a needle on a springy arm on top. 1: slack chain. 2: tight chain, bent arm. 3: the middle ball has opened into a long loop, and the arm is straight again. 4: the longer chain is tight again and the arm is bent. Below, a graph of force against length with a sawtooth line: slow rise, peak, sudden fall, again and again. The numbers 1 to 4 mark the places on the line. A bar between two peaks reads 25 to 28 nanometres."}
Pulling a row of domains apart, in four moments. The graph below is drawn after the sawtooth curves of the experiment and is not measured data. The numbers show which panel belongs to which part of the line.
:::
:::

The force therefore goes up and down like the teeth of a saw. Each tooth is one domain. You can count the domains by counting the teeth.

::: example ex:m1-05-one-tooth (How long should one tooth be?)
One domain of titin, entry 1TIT, has 89 residues, and its two ends lie \qty{4.3}{nm} apart in the fold [@improta1996]. Stretched, 88 steps of \qty{0.38}{nm} give
$$ 88 \times 0.38 = 33.4 $$
nanometres. The row gets longer by the new length less the old one,
$$ 33.4 - 4.3 = 29.1 $$
nanometres. The experiment found 25 to 28 nanometres between two teeth [@rief1997]. The estimate is a little high, and there is a good reason. At the moment when a domain gives way, the loose chain is not yet pulled fully straight.
:::

::: evidence ev:m1-05-sawtooth (Do the teeth come from single domains?)
*Question.* A force that jumps up and down could have dull causes. Molecules could slip on the surface, or two of them could stick together and come apart. Are the teeth single domains that unfold?

*Method.* Matthias Rief and co-workers pulled single molecules of titin with an atomic force microscope and recorded the force and the length [@rief1997].

*Control.* They made two shorter pieces of titin of different lengths, with immunoglobulin domains and nothing else, and pulled those as well. The pattern was the same. In a later study by another group a chain made of copies of one single domain gave teeth of nearly one height and one spacing [@carrionvazquez1999].

*Result.* The teeth came every 25 to 28 nanometres, as they should for a chain of 89 residues. The peaks lay between 150 and 300 piconewtons, and faster pulling gave higher peaks. When the needle went back, the domains folded again, and a second pull gave teeth again.

*Rules out.* That a tooth is a slip on the surface, because a slip has no fixed length. Also that a domain cannot fold without its neighbours, because it folds again while the others stay as they are.

*Open.* A muscle pulls more slowly and with less force on each molecule. How often a domain of titin unfolds in a living muscle is still being worked out.
:::

The domain unfolds in what is nearly one step, all of it or nothing. That is worth keeping in mind. A fold is not a bit of order here and a bit there. The contacts hold each other up, and when a few go, the rest go too. Chapter 6 measures this with heat.

## The same pieces in many proteins

Titin is an extreme case of something common. More than 70% of the proteins of eukaryotes have two domains or more [@han2007]. And the same kinds of domain come back in protein after protein, in new orders. @fig:m1-05-domain-maps shows three human proteins that carry signals inside the cell.

::: figure fig:m1-05-domain-maps {fig=m1-05-domain-maps width=1 alt="Three horizontal bars drawn to one scale, from residue 1 to 536. SRC has 536 residues: a loose start, then an SH3 domain as a small circle, an SH2 domain as a rounded box and a long kinase domain. GRB2 has 217 residues: SH3, SH2, SH3. NCK1 has 377 residues: SH3, SH3, SH3, SH2. A key says that SH3 holds a stretch with many prolines, SH2 holds a tyrosine with a phosphate, and the kinase moves a phosphate."}
Three human proteins as rows of domains, drawn to one scale [@uniprotm1ch05]. The same two small domains, SH2 and SH3, stand in all three in different orders. The thin line is chain outside the domains.
:::

Each small domain keeps its job wherever it stands. An SH2 domain binds a tyrosine that carries a phosphate. An SH3 domain binds a stretch with many prolines. GRB2 is made of nothing but these grips: two SH3 and one SH2. It cuts no bond and makes none. It holds one partner with one hand and another partner with the other, and so it brings the two together.

How did this come about? In the DNA a stretch that codes for a domain can be copied and end up in another gene. Most such accidents give a useless protein. Now and then one works, and selection keeps it. Chapter 16, Families of proteins, tells how we know.

An antibody shows the same principle in one molecule. Gerald Edelman and co-workers read its whole sequence in 1969. They found stretches of about 110 residues that were like each other, again and again along the chains. From the sequence they proposed that each stretch folds as one compact domain [@edelman1969]. The crystals later showed them to be right. The sandwich of the antibody is also the sandwich of titin, and so a blood protein gave its name, immunoglobulin, to more than half of the beads of a muscle spring.

::: check chk:m1-05-one-or-two
A protein of 300 residues is cut once in the middle by an enzyme. Both halves stay folded and each still binds its own partner. What do you conclude? What would you expect if the 300 residues made one single domain?
:::

::: check chk:m1-05-count-the-teeth
In a pulling experiment you see seven teeth, each about \qty{28}{nm} from the next, and then the molecule comes off the needle. How many domains unfolded? By how much did the molecule get longer?
:::

::: check chk:m1-05-longer-domain
Another protein has domains of 160 residues whose ends lie \qty{4}{nm} apart. Estimate the length of one tooth.
:::
