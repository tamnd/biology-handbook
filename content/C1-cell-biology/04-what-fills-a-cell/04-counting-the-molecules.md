---
title: Counting the molecules
---

Shares of mass are useful, but they hide the thing that makes a cell a crowd: the sheer number of molecules. A cell is small, so you might think the counts are small. They are not. To see why, we turn a concentration into a count. The tool is one short sum, and it works for every molecule in the cell.

::: derivation der:count-from-conc (From a concentration to a count)
A concentration $c$ is an amount of substance for each volume, in moles per litre. To get the number of molecules in a cell, multiply the concentration by the volume $V$ of the cell and by the number of molecules in one mole, the Avogadro constant $N_A = \qty{6.0e23}{1/mol}$:
$$ N = c \, V \, N_A. $$
If instead you know the mass $m$ of some kind of molecule in the cell and the mass $M$ of one mole of it, the count is
$$ N = \frac{m}{M} \, N_A. $$
Both are the same idea: find how many moles there are, then multiply by the number in a mole.
:::

We use a round model cell: a rod of *E. coli* with a volume of about \qty{1}{\micro m^3}, which is \qty{1e-15}{L}, and a wet mass of about \qty{1}{pg}. These are good average numbers for a growing cell [@milo2015]. Keep in mind that the counts are rough, good to a factor of about two, because the volume, the water share and the concentrations all shift with the cell.

::: estimate est:water-count (How many water molecules?)
The cell is \qty{1}{pg} and 70 percent water, so the water mass is about \qty{0.7}{pg} $= \qty{0.7e-12}{g}$. One mole of water is \qty{18}{g}. So
$$ N = \frac{\qty{0.7e-12}{g}}{\qty{18}{g/mol}} \times \qty{6.0e23}{1/mol} \approx \qty{2e10}{}. $$
About twenty thousand million water molecules in one bacterium. This answers the first predict question: the big number was right.
:::

::: estimate est:ion-count (How many potassium ions?)
Potassium inside is about \qty{0.2}{mol/L} (@ev:cell-ions). In a cell of \qty{1e-15}{L},
$$ N = \qty{0.2}{mol/L} \times \qty{1e-15}{L} \times \qty{6.0e23}{1/mol} \approx \qty{1e8}{}. $$
About a hundred million potassium ions. Glutamate, the main negative ion, comes to a few tens of millions the same way.
:::

::: estimate est:protein-count (How many protein molecules?)
The dry mass is about \qty{0.3}{pg}, and protein is 55 percent of it, so the protein mass is about \qty{0.17}{pg} $= \qty{1.7e-13}{g}$. A typical bacterial protein has a mass of about \qty{30000}{g/mol}. So
$$ N = \frac{\qty{1.7e-13}{g}}{\qty{30000}{g/mol}} \times \qty{6.0e23}{1/mol} \approx \qty{3e6}{}. $$
A few million protein molecules, of a few thousand different kinds. A direct count in single cells gives 2 to 4 million, which agrees [@milo2013].
:::

The same sum, run on each part of the cell, gives the census in @fig:c1-04-census. Read it from the top: water, in its tens of thousands of millions, then the ions in their hundreds of millions, then the proteins in their millions, then the ribosomes.

::: figure fig:c1-04-census {fig=c1-04-census width=0.85 alt="A chart with a scale of counts that climbs by factors of ten, from one up to one hundred thousand million. Bars for one E. coli cell: water near twenty thousand million, potassium about a hundred million, glutamate a few tens of millions, protein about three million, ribosomes about eighteen thousand, messenger RNA a few thousand, and DNA a single loop marked as one. Each bar is coloured by its kind: small molecule, ion, protein, nucleic acid."}
A census of one *E. coli* cell. The scale climbs by factors of ten, so each step up is ten times as many. Water and ions outnumber the proteins by thousands to one, yet the proteins, being huge, hold most of the dry mass. Counts from the data set `ecoli-contents`.
:::

The ribosomes deserve a word. A cell must have enough of them to build all its proteins. A slow-growing cell holds about eight thousand, and a fast one up to about seventy thousand [@bremer1996]. Either way, ribosomes are among the most common large machines in the cell, which is why RNA is a fifth of the dry mass.

Now put the two kinds of number side by side. By count, the cell is mostly water and ions: the small things win by thousands to one. By mass, the cell is mostly protein and other macromolecules: the big things win, because each is thousands of times heavier. Both statements are true, and neither is the whole picture. The picture comes when you ask not how many or how heavy, but how much room the big molecules take. That is @sec:the-crowded-cell.

::: check chk:c1-04-count-glucose
Glucose inside a cell is at about \qty{0.01}{mol/L}. Using @der:count-from-conc and a cell of \qty{1e-15}{L}, about how many glucose molecules are there? Is this more or fewer than the number of proteins?
:::

::: check chk:c1-04-why-rough
@est:protein-count used a mean protein mass of \qty{30000}{g/mol}. Name two things about the cell that would change the answer, and say whether the count would rise or fall if each protein were larger.
:::
