---
title: The isoelectric point
---

Put a little cold milk in a clear glass and add lemon juice, a few drops at a time. At first nothing happens. Then, within a few drops, the milk goes grainy. White flakes, the curds, gather and sink, and a thin yellowish water, the whey, stands above them. What did the lemon do?

Milk is white because it is full of small balls of protein, the casein micelles. In fresh milk they drift about for days and do not clump. Fresh milk has a pH near 6.6. Casein comes out of it when the pH has fallen to about 4.6 [@nziccasein].

## Where the plus and the minus are equal

In the last section the net charge of a peptide fell from plus to minus as the pH rose. On its way it must pass through zero. @fig:m1-02-charge-curve shows the whole curve for ADHK, drawn with the exact formula.

::: definition def:m1-02-isoelectric-point (Isoelectric point) {lean="none: a term of chemistry; the existence of one crossing follows from an exercise of the chapter"}
The **isoelectric point** of a molecule, written pI, is the pH at which its mean net charge is zero.
:::

Glycine did this in Volume F3. Its two pKa values are 2.34 and 9.60, and its pI is the middle, 5.97.

::: figure fig:m1-02-charge-curve {fig=m1-02-charge-curve width=1 alt="A graph of net charge from minus 3 to plus 4 against pH from 0 to 14 for the peptide A D H K. The curve starts near plus 3 and falls in steps near 3.7, 6.5, 8.0 and 10.4, which dashed lines mark, to minus 2. A dot marks the crossing of the zero line at pH 7.25, the isoelectric point."}
The net charge of the peptide ADHK against pH, calculated with the formula of this chapter. It crosses zero at one pH only, the isoelectric point.
:::

The whole-number count shows between which two steps the charge goes through zero.

::: example ex:m1-02-pi-of-adhk (The isoelectric point of ADHK)
Order the pKa values: 3.7 twice, 6.5, 8.0, 10.4. Start in strong acid with $+3$ and go up. After the two groups with 3.7 the net charge is $+1$. After 6.5 it is 0. After 8.0 it is $-1$.

So the form with the net charge 0 lives between 6.5 and 8.0. In the middle the two groups on either side of it balance, as in glycine:
$$ \mathrm{pI} = \frac{6.5 + 8.0}{2} = 7.25. $$
Check it with the exact formula. At pH 7.25 the amino end gives $+0.849$, histidine $+0.151$, lysine $+0.999$, and the two acid groups $-1.000$ each. The sum is $-0.001$, zero within the rounding.
:::

::: simulation sim:m1-02-titrate (The charge of a peptide against pH) {sim=titrate}
The program `titrate` adds up the charge of all groups of a peptide at each pH, with a pKa for each group [@thurlkill2006; @fitch2015]. It looks for the pH at which the mean charge is zero, the isoelectric point. It writes the curves to `sims/M1/titrate/out/`. For glycine, with the pKa values 2.34 and 9.60, the point is 5.97, the mean of the two. The default peptide is angiotensin II, a hormone of eight residues that raises the blood pressure. Its isoelectric point is 7.27. Its mean charge is $+2.96$ at pH 2, $-0.08$ at pH 7.4 and $-2.01$ at pH 12.

*What it leaves out.* Each group keeps its pKa. In a real molecule the charges act on each other, and a group inside a folded protein can have a pKa that is several units away from the table. A mean charge of zero does not say that each molecule has no charge: at each moment some have $+1$ and some have $-1$.

*What to change.* In the folder `sims`, run `go run ./M1/titrate -sequence DRVYIAPF`. Alanine now stands in place of histidine, and the isoelectric point falls to 5.98. Then run it with `-sequence KKKK`, four lysines. Before you look, say on which side of pH 7 the point must be.
:::

The rule of the middle works when the other pKa values lie far away, as here. A protein with fifty groups needs the full sum, and a computer does it by trying one pH after the other.

At the pI, is the peptide free of charges? No. Lysine is positive, aspartate and the carboxyl end are negative. The charges are there, and they balance.

## Why the milk clumps

Far above its pI each molecule is negative, and so are all its neighbours. Like charges push each other away. So two molecules part before they can touch.

As the pH falls towards the pI, the net charge shrinks, and with it the push. Now two molecules that meet can touch. Then the short-range forces have their turn: an oily patch meets an oily patch, a plus on one meets a minus on the other. The molecules stick, more come, and a flake grows. Most proteins are therefore least soluble near their isoelectric point [@pace2009b].

Below the pI the molecules carry a net charge again, now positive. They push each other away as before. With enough acid many a protein goes back into solution. This is the answer to the second prediction: the lumps need not stay. In a kitchen lemon juice does not take you so far. A laboratory with a stronger acid can go there.

For casein a machine can watch the balls drift in an electric field. In conditions like those of milk they have a surface potential of about \qty{-20}{mV}. At pH 5 it is \qty{-6.0}{mV}, and at pH 2 to 3 it is \qty{9.7}{mV}. The curve crosses zero at pH 4.7 [@casanova2017]. Can you calculate this from the sequence? For alpha-S1-casein, a chain of 199 residues from cow's milk [@uniprotcasa1], our formula gives a pI near 4.8. But the model leaves out the phosphate groups on its serines, the calcium in the balls and the other caseins. So the good fit is in part luck.

## How do we know? Egg white that changes sides

In the 1890s nobody had seen the sequence of a protein, and pH did not exist as a word. William Bate Hardy in Cambridge had egg white, acid, alkali and a battery [@hardy1899]. @fig:m1-02-hardy shows the trial that settled the matter.

::: evidence ev:m1-02-hardy (Does a protein change the sign of its charge?)
*Question.* Do particles of protein carry a charge of their own, or do they take it from the acid or alkali around them?

*Method.* Hardy mixed the white of an egg with nine times its volume of distilled water, filtered it, boiled it and washed the salts out. That left a cloudy fluid full of small particles. He sent an electric current through it and watched which way they moved. In a second trial he put washed clumps of the protein in the bend of a U-shaped tube, with a pole in each arm and 100 volts across \qty{10}{cm} [@hardy1900].

*Control.* The same tube, the same clumps and the same voltage, with no acid and no alkali. Nothing moved in 48 hours.

*Result.* With a trace of alkali the particles moved towards the positive pole, so they were negative. With a trace of acid they moved towards the negative pole, so they were positive. In the U-tube the smallest addition of acetic acid or of caustic soda set the clumps free. In 20 hours they rose in one arm or in the other, almost up to the metal.

*Rules out.* That the protein has a fixed charge of one sign. The same particles went both ways. It also rules out that the current carries along anything that swims, since without acid or alkali nothing moved.

*Open.* Hardy could not say which atoms carry the charge. He saw that the particles clump where they and the water are, in his word, "iso-electric".
:::

::: figure fig:m1-02-hardy {fig=m1-02-hardy width=1 alt="Three U-shaped tubes side by side, each with a minus pole in the left arm and a plus pole in the right arm. Panel a, a trace of acid: the cloud of particles has risen in the left arm, and the particle below has mostly plus signs. Panel b, nothing added: the cloud lies in the bend, and the particle has as many plus as minus signs. Panel c, a trace of alkali: the cloud has risen in the right arm, and the particle has mostly minus signs."}
Hardy's trial with washed egg white in a U-shaped tube. (a) With a trace of acid. (b) With nothing added. (c) With a trace of alkali. The small circles below show the net charge of a particle. The drawing is not to scale, and the numbers of signs are made up.
:::

::: principle prin:m1-02-sequence-and-ph (The net charge belongs to the protein and to its water) {scope="proteins and peptides in water, without other molecules bound to them; the salt and the temperature shift the values a little" evidence=ev:m1-02-hardy}
The net charge of a protein is set by two things: which groups its chain carries, and the pH of the water around it. It is positive below the isoelectric point, zero on average at this point, and negative above it.
:::

So "a positive protein" is short for "a protein that is positive at this pH". Lysozyme has its pI near 11 (the formula of this chapter gives 10.8), and it is positive in nearly any living place. Casein has its pI below 5 and is negative in milk.

A difference in charge is also a handle. Two proteins with different pI values can be parted at a pH between them, for there one is positive and the other negative. Chapter 3, Reading a sequence, uses this to clean a protein. In a gel with a slope of pH each protein runs until it reaches its own pI and stops (Volume F7).

## Try it: which drop curdles the milk?

::: lab lab:m1-02-milk-and-acid (Which drop curdles the milk?) {kind=home kit=kitchen hazard=1 minutes=40 days=1 replicates=3 people=none control="the same milk with the same number of drops of water"}
You need skimmed milk from the fridge, lemon juice, clear vinegar, water, nine small clear glasses, a tablespoon, a drinking straw or a dropper, and a pen.

First write a prediction: will the change come step by step, or all at once?

1. Put three tablespoons of cold milk in each glass. Mark three glasses L, three V and three W.
2. Add lemon juice to the first L glass, five drops at a time. Stir gently after each time, wait half a minute, and look at the film of milk on the wall of the glass. Write down the number of drops at which you first see grains.
3. Do the same with vinegar in the first V glass. Put as many drops of water in the first W glass as the larger of the two numbers.
4. Repeat with the other glasses. Change the order, so that lemon is not always first.
5. Let all glasses stand for ten minutes. Then compare them.

Make a table with the three numbers for lemon and for vinegar. Calculate the mean and the spread of each. The water glasses show whether stirring and thinning curdle milk without acid.

*What to report.* The numbers, and the look of the film before and after the change. Give one reason why lemon and vinegar need not take the same number of drops. If you have paper strips for pH, test the whey and compare with 4.6.

::: safety
Lemon juice and vinegar sting in the eyes and on cut skin, so rinse with water if they get there. Use no other acid, and never mix kitchen acids with cleaning products. Nobody eats or drinks anything from this lab. Pour the whey down the sink with water, put the curds in the kitchen waste, and wash the glasses and your hands.
:::
:::

::: check chk:m1-02-find-the-pi
A peptide has the pKa values 3.7 and 4.3 on two acid groups and 8.0 on its amino end. What is its pI? Between which two numbers does the neutral form live?
:::

::: check chk:m1-02-which-pole
Lysozyme has a pI near 11 and alpha-S1-casein one near 5. Both sit in the middle of a gel at pH 8. Towards which pole does each move?
:::
