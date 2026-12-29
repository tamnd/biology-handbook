---
title: Genes passed by touch
---

In 1946 Joshua Lederberg was a student of medicine, about 20 years old. He went to Edward Tatum at Yale with a question: do bacteria have anything like sex [@lederberg1946]? Most biologists thought not. If two strains could mix their genes, one would have to catch the mixture, even if it formed only once among millions of cells.

## A cross that can catch one in ten million

The trick is to let every other cell starve. *E. coli* K-12 builds all its amino acids and vitamins from sugar and salts. Tatum had mutants that had lost some of these abilities. Take one strain with two losses and another strain with two other losses. Neither can grow on a plate of sugar and salts. A cell that has all four abilities can, and it makes a colony.

::: evidence ev:b1-09-cross-of-two-strains (Two losses against two losses)
*Question.* Can two strains of *E. coli* K-12 give cells with traits of both?

*Method.* Strain one needs biotin and methionine. Strain two needs threonine and proline. The two were mixed and spread on plates without any of the four [@tatum1947].

*Control.* Each strain was plated by itself. Next, a mixture was made with one strain and only the broth of the other, filtered so that no cell was in it.

*Result.* The mixture gave about 100 colonies for each $10^9$ cells. Each strain by itself gave none, and the filtered broth gave none. The new cells bred true: their daughters had all four abilities.

*Rules out.* The colonies are not two strains that live side by side and feed each other, for they bred true. They are not made by a substance in the broth. That they are lucky mutants is ruled out by a count (@ex:b1-09-two-mutations-at-once).

*Open.* Does the gene pass through a bridge, by fusion of two cells, or by something that lives only for a moment in the water?
:::

::: example ex:b1-09-two-mutations-at-once (Could it be mutation?)
A strain with one loss can regain the ability by a new mutation. Tatum and Lederberg found about one such cell in $10^7$.

*Two at once.* If the two changes are independent, their chances multiply: $10^{-7} \times 10^{-7} = 10^{-14}$.

*Expected.* Among $10^9$ cells this gives $10^9 \times 10^{-14} = 10^{-5}$ colonies, so one colony in 100,000 such experiments.

*Seen.* About 100 colonies. That is $100/10^{-5} = 10^7$ times as many as mutation gives. This is why each strain had *two* losses. With one loss each, $10^9 \times 10^{-7} = 100$ colonies would come from mutation, as many as from the cross, and nobody could tell them apart.
:::

The last open question was the one that Davis took to his U-tube. He put the two kinds of cells in the two arms and let the fluid pass through the filter. No new cells appeared, as panel (a) of @fig:b1-09-u-tube shows. Without the filter they did. So here the cells must touch [@davis1950]. Keep the picture: the filter *stops* this transfer and *does not stop* a phage. (We know the work of Davis from later accounts, which agree, and not from the paper itself.)

## The ring that spreads

The transfer has a direction. In 1952 the Lederbergs and Luca Cavalli found that some strains give and others only receive, and that the ability to give is itself passed on by contact [@ledcavalli1952]. A cell that receives it becomes a donor.

The cause is a second, small ring of DNA beside the large circle. Such a ring is called a *plasmid*, and it is copied by itself. This one is the F plasmid, F for fertility, with 99,159 base pairs [@enafplasmid]. Some of its genes build a thin thread, a [[pilus>]], and others the machine that hands over the DNA. The whole process is called [[bacterial-conjugation>|conjugation]] (@fig:b1-09-conjugation-strip).

::: mechanism mech:b1-09-conjugation (Conjugation in four steps)
1. A pilus of the donor touches a cell without the plasmid and sticks to it.
2. The pilus gets shorter, and the two cells lie wall to wall. In the donor an enzyme cuts one of the two strands of the plasmid at a fixed place.
3. The cut strand passes into the other cell, its cut end first. Each cell makes the missing second strand from the strand that it has.
4. Both cells now have a whole plasmid. The donor has lost nothing, and the recipient can give in its turn.

::: figure fig:b1-09-conjugation-strip {fig=b1-09-conjugation-strip width=1 alt="Four panels with two rod-shaped cells side by side. Each cell has a blue loop of DNA. Panel a: the left cell also has a small ring of two red strands, the F plasmid, and a thin thread from it touches the right cell. Panel b: the cells lie against each other, and one strand of the ring is cut. Panel c: the cut strand runs from the left cell into the right cell. Panel d: both cells have a ring of two red strands, and both have thin threads on their surface."}
The F plasmid passes from a donor to its neighbour. The panels go with the four steps [@virolle2020]. The plasmid is drawn much too large: in truth it has a fiftieth of the length of the large circle.
:::
:::

Most transfers are seen between cells that lie close together [@goldlust2023]. In that study a cell had between none and five F pili, on average about one micrometre long. DNA was also seen to pass between cells that a pilus held at a distance.

The plasmid carries the genes for its own passage, so it can spread even when it costs its hosts something. Other plasmids carry genes that help their host as well, for example against an antibiotic. Chapter 15 and Volume B7 tell what this means in a hospital.

## A map made with a clock

Now and then the F plasmid is written into the large circle. When such a cell acts as a donor, it hands over the start of F and then, without a break, the large circle behind it. The whole circle would take about 100 minutes. The pair nearly always breaks apart earlier. So genes near the start arrive in many cells, and genes far from it in few.

Élie Wollman, François Jacob and William Hayes used this as a clock [@wollman1956]. They broke the pairs apart after different times and asked which genes had arrived. The genes came in a fixed order, one after the other. Distances on a molecule had become minutes. For decades the map of *E. coli* was printed as a circle divided into minutes, and in its last edition it had 100 of them [@berlyn1998].

Then the letters were read. Do the minutes and the letters agree?

| Gene of the cross | What it does | Name in the record | Position (base pairs) |
| --- | --- | --- | --- |
| *azi* | makes a cell sensitive to azide | *secA* | 108,279 |
| *ton* | lets phage T1 attach | *fhuA* | 167,484 |
| *lac* | use of milk sugar | *lacZ* | 363,231 |
| *gal* | use of galactose | *galK* | 788,831 |

In the crosses they came in the order *azi*, *ton*, *lac*, *gal*. The record has the same order.

::: example ex:b1-09-minutes-and-letters (From minutes to letters)
*Speed.* If 100 minutes bring 4,641,652 base pairs, one minute brings $4641652/100 \approx 46400$, and one second about 770.

*Predict the gaps.* From *azi* to *ton* there are $167484 - 108279 = 59205$ base pairs, so $59205/46400 = 1.3$ minutes. From *ton* to *lac*: $195747/46400 = 4.2$ minutes. From *lac* to *gal*: $425600/46400 = 9.2$ minutes.

*The plasmid by itself.* At the same speed the 99,159 base pairs of F need $99159/46400 = 2.1$ minutes.

*What is assumed.* The strand passes at an even speed, and all pairs start together. Both are only roughly true.
:::

So two methods that have nothing in common, a clock and a reading machine, give one order of genes.

::: check chk:b1-09-why-two-losses
Why did Tatum and Lederberg not use strains with one loss each?
:::

::: check chk:b1-09-copy-not-move
After conjugation, how many cells have the F plasmid if there was one donor and one recipient? How is this different from handing over a coin?
:::

::: check chk:b1-09-order-of-arrival
A made-up donor passes the genes *k*, *m*, *p* in this order. The pairs are broken apart after a time at which about half of the cells have got *m*. Which gene is in more cells, *k* or *p*, and why?
:::
