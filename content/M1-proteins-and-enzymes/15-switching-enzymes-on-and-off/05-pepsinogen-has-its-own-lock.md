---
title: Pepsinogen has its own lock
---

The wall of your stomach has pits, and at the bottom of the pits sit cells packed with small round [[secretory-granule>|granules]]. Each granule is full of a protein that is ready to be sent out. It is one step away from pepsin, and pepsin cuts proteins into pieces. The cell around it is made of proteins. What keeps them apart is a piece of 44 amino acids.

## A chain with a piece too many

In 1938 Roger Herriott grew crystals of this protein from the lining of a pig's stomach. The crystals did not cut protein. In acid they turned into pepsin, and pepsin itself sped the change up. Between 15 and 20 percent of the nitrogen of the protein split off on the way [@herriott1938]. So the active enzyme is *smaller* than the inactive one. Something is taken away.

::: definition def:m1-15-zymogen (Zymogen) {lean="none: a name of a kind of protein"}
A **zymogen** is a protein that has no activity, or almost none, and becomes an enzyme when one or more of its peptide bonds are cut. The part that is cut off is the *pro part*.
:::

A name with *-ogen* at the end often marks a zymogen: pepsinogen gives pepsin, trypsinogen gives trypsin. The rule has gaps, for glycogen is a sugar store and no zymogen.

Pepsinogen of the pig has 370 amino acids. The first 44 are the pro part, and the other 326 are pepsin [@hartsuck1992]. Go back to @fig:m1-15-opening-plate. The body of the enzyme is nearly the same in both pictures, and the cleft is there before the cut. The enzyme is finished. The pro part lies in the cleft like a cork in a bottle, and nothing else gets in.

## What holds the lid, and what lets it go

Pepsin works with two aspartates at the bottom of its cleft, numbers 32 and 215. In pepsinogen a lysine of the pro part, number 36, reaches down between them. In entry 3PSG its nitrogen lies \qty{0.32}{nm} from an oxygen of the first and \qty{0.29}{nm} from an oxygen of the second. This is an [[ionic-bond|ionic bond]] on each side. The two side chains that should cut are holding a lysine.

The rest of the pro part is held in the same way. It has 13 basic side chains and only 3 acidic ones. The pepsin part has 43 acidic side chains and only 4 basic ones. We counted both from the sequence in the coordinates. In a neutral solution one is positive, the other negative, and they stick.

Now lower the pH. An acidic side chain takes up a proton and loses its charge. The basic ones keep theirs, and the positive charges of the pro part find nothing to hold on to.

::: example ex:m1-15-lid-charges (How many acidic side chains are still charged?)
The mean pKa of aspartate in folded proteins is 3.5 [@grimsley2009]. The [[henderson-hasselbalch-equation|Henderson-Hasselbalch equation]] gives the share that has lost its proton and carries a charge:

$$\frac{1}{1 + 10^{\,\mathrm{p}K_\mathrm{a} - \mathrm{pH}}}$$

*At pH 6.5:* $1/(1 + 10^{-3}) = 0.999$. All but one in a thousand are charged.

*At pH 1.7,* the pH of an empty human stomach [@dressman1990]: $1/(1 + 10^{1.8}) = 1/64 = 0.016$. Of 43 acidic side chains fewer than one is charged on average, $43 \times 0.016 = 0.7$.

The true pKa of each side chain depends on its neighbours. The two aspartates in the cleft are far from the mean. So this is an estimate for the crowd, and not for one of them.
:::

@fig:m1-15-pepsinogen-steps shows what follows.

::: mechanism mech:m1-15-pepsinogen (Pepsinogen becomes pepsin)
1. *Held.* Near pH 7 the positive pro part lies on the negative body and fills the cleft.
2. *Let go.* In acid the carboxylates take up protons. The ionic bonds break, and the pro part lifts out of the cleft.
3. *Cut.* The open cleft cuts the pro part, first after amino acid 16 and then after amino acid 44 [@lin1995].
4. *Away.* The pieces drift off. The new front end of the chain moves by about \qty{4}{nm} and becomes a strand of the body [@hartsuck1992]. This pepsin now cuts other chains, and other pepsinogens too.

::: figure fig:m1-15-pepsinogen-steps {fig=m1-15-pepsinogen-steps width=1 alt="Four panels with a plum body that has a cleft at the top. One: an orange strand with three plus signs lies in the cleft, held by minus signs of the body. Two: the minus signs are gone, small discs marked H sit there, and the orange strand has lifted out. Three: the strand is cut at two places, marked 16 and 44. Four: two orange pieces drift away, and the cleft holds a grey chain."}
Pepsinogen wakes up. Orange is the pro part. The plus and minus signs are charges, and H is a proton that has been taken up. The numbers are the places of the cuts. Not to scale.
:::
:::

Steps 1 and 4 are seen in crystals [@james1986; @sielecki1991]. Steps 2 and 3 are inferred from experiments in solution: nobody has a picture of the lid while it lifts.

## Who makes the first cut?

Step 3 has a puzzle in it. Pepsin speeds up the change of pepsinogen. But where does the first pepsin come from?

::: evidence ev:m1-15-who-cuts (Can a pepsinogen cut itself?)
*Question.* Is each pepsinogen cut by a pepsin that is there already, or can a molecule cut its own pro part?

*Method.* Jean Marciniszyn and co-workers put pepsinogen into acid and followed how fast it changed, at different concentrations [@marciniszyn1976].

*Control.* The same with pepstatin, a small molecule that blocks the active site, and with much globin, another protein to cut.

*Result.* Below pH 3, and with less than \qty{1}{mg/mL}, the same share of the pepsinogen changed in each second, whatever the concentration was. Pepstatin and globin slowed the change.

*Rules out.* That two molecules have to meet in this first step. If they had to, thinner solutions would have been slower for each molecule. The control shows that the active site of pepsinogen does the cutting.

*Open.* The paper speaks for dilute solutions below pH 3. In other mixtures pepsin that is ready does a part of the work too [@sanny1975; @hartsuck1977].
:::

This is the test for the order of a reaction from F2, Chapter 12: a first-order reaction has the same [[half-life]] at each concentration.

::: check chk:m1-15-first-order
At pH 2 half of a dilute pepsinogen solution has changed after a time $t$. You dilute it ten times and start again. When has half of it changed if each molecule cuts itself? How would the answer differ if two molecules had to meet?
:::

## Back to Hunter's bodies

The lock guards the cell that makes the enzyme. But once pepsin is free in the stomach, what guards the wall? In a living stomach the wall makes a gel of mucus and sends hydrogencarbonate into it. The surface under the gel stays near neutral, and there pepsin does little. The gel is worn away all the time and must be renewed [@allen2005].

A dead body makes no new gel, while the acid and the pepsin are still there. This fits what Hunter saw in people who died in full health, soon after a meal. It is our reading, and not his. Hunter's "living principle" was, at least in part, a layer of slime that takes work to keep up.
