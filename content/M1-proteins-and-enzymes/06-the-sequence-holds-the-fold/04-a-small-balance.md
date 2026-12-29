---
title: A small balance
---

Put one drop of ribonuclease solution on a glass slide at \qty{25}{°C}. Every test for activity and shape says that its protein is folded. Yet at this moment many millions of its chains lie wide open. Soon they will be folded again, and others will have opened.

The drop is at [[chemical-equilibrium|equilibrium]] between two states, folded and open. Volume F2 gave you a number for such a case, the [[equilibrium-constant|equilibrium constant]]:

$$ K = \frac{\text{open chains}}{\text{folded chains}}. $$

For ribonuclease at \qty{25}{°C} it is far too small to be read off directly. But the free energy of opening can be measured. Heat the protein, or add urea, until half of it is open, and then work back to the mild conditions. The bridge between the two numbers is the formula that you know:

$$ \Delta G = -RT \ln K. $$

In words: the free energy of opening is large when open chains are rare. Here $\Delta G$ always stands for the step from folded to open. A positive $\Delta G$ means that the folded state wins.

::: example ex:m1-06-open-share (How many chains of ribonuclease are open?) {}
At \qty{25}{°C} and pH 6 it takes \qty{42}{kJ/mol} to open ribonuclease A. What share of the chains is open?

*Known.* $\Delta G = \qty{42}{kJ/mol}$, $T = \qty{298}{K}$, $R = \const{R}$.

*Step 1.* $0.008314 \times 298 = 2.478$, so $RT = \qty{2.478}{kJ/mol}$.

*Step 2.* $\ln K = -42/2.478 = -16.95$.

*Step 3.* $K = e^{-16.95} = 4.4 \times 10^{-8}$.

*Answer.* One chain in about 23 million is open.

*Is it sensible?* A drop of 50 microlitres with one milligram in a millilitre holds about $2.2 \times 10^{15}$ molecules. One in 23 million of them is about $10^{8}$. So a hundred million chains lie open in a drop that looks perfectly folded.
:::

A rule for quick sums: at \qty{25}{°C}, each \qty{5.7}{kJ/mol} is one factor of ten in $K$.

## Forty-two is small

Is \qty{42}{kJ/mol} much? One hydrogen bond in water is worth about 20 (Volume F2, Chapter 5). So the whole molecule, with its 124 links, its four bridges and its hundreds of weak contacts, is held by a margin of about two hydrogen bonds. And ribonuclease A is one of the firm ones. For six small ribonucleases, five from microbes and this one from cattle, Pace and co-workers found values from 12 to \qty{38}{kJ/mol} at pH 7 and \qty{25}{°C} [@pace1998b].

Where has the strength of all those contacts gone? It is used up. @fig:m1-06-small-balance shows the account.

::: figure fig:m1-06-small-balance {fig=m1-06-small-balance width=1 alt="Two pairs of bars. At 25 degrees Celsius the upper bar, the heat of opening, is 297 kilojoules per mole long and the lower bar, temperature times entropy, 255. A short green piece of 42 fills the gap between their ends. At 62 degrees both bars are 476 kilojoules per mole long and no gap is left."}
The opening of ribonuclease A at pH 6, in kJ/mol. The blue bar is the heat that opening costs, and the orange bar is what the gain in freedom is worth. The green piece is the difference, the free energy of opening. Worked out from a melting curve [@klink2000] and from a measured heat capacity [@pace1999].
:::

Two large amounts stand against each other, as in every change of [[gibbs-free-energy|free energy]]: $\Delta G = \Delta H - T\,\Delta S$.

- *The heat.* To pull the contacts of the chain apart costs [[enthalpy]]. This speaks for the folded state.
- *The freedom.* A folded chain has one shape, and an open chain has a vast number. So the [[entropy]] grows when the chain opens. This speaks for the open state.

::: example ex:m1-06-left-over (What is left over?) {}
For the opening of ribonuclease A at \qty{25}{°C}, $\Delta H = \qty{297}{kJ/mol}$ and $\Delta S = \qty{0.855}{kJ/(mol K)}$. What is $\Delta G$, and what is it if $\Delta H$ is smaller by a tenth?

*Known.* $T = \qty{298}{K}$.

*Step 1.* $298 \times 0.855 = 255$, so $T\,\Delta S = \qty{255}{kJ/mol}$.

*Step 2.* $297 - 255 = 42$, so $\Delta G = \qty{42}{kJ/mol}$.

*Step 3.* A tenth less heat is $297 \times 0.9 = 267$. Now $267 - 255 = 12$ is left.

*Answer.* \qty{42}{kJ/mol}, and with a tenth less heat only \qty{12}{kJ/mol}.

*Is it sensible?* A small difference between two large numbers reacts strongly to a small change in either.
:::

This explains the hole in the core of the last section. One smaller side chain cost T4 lysozyme between 11 and \qty{21}{kJ/mol}. Against the strength of all contacts that is little. Against the margin it is a great deal. So a single [[mutation>|change in a gene]] can ruin a protein.

The two bars are sums over the chain *and* the water. Oily side chains that come out into the water change the freedom of the water too, and differently at each temperature. That is why both bars grow so much between 25 and \qty{62}{°C}.

## What the bridges are good for

Anfinsen's experiment said that the four bridges do not choose the fold. Do they do anything at all? Tony Klink, Ronald Raines and co-workers took them out one at a time. In each protein they changed the two cysteines of one bridge into alanines, which cannot make a bridge, and measured at which temperature half of the chains are open [@klink2000].

| Protein | Half of the chains open at |
| --- | --- |
| all four bridges | \qty{62.1}{°C} |
| without 65 to 72 | \qty{42.7}{°C} |
| without 40 to 95 | \qty{39.3}{°C} |
| without 26 to 84 | \qty{26.8}{°C} |
| without 58 to 110 | \qty{26.1}{°C} |

In a cool tube, at \qty{10}{°C}, all four proteins with a missing bridge were folded, and all of them cut RNA. So no single bridge is needed for the shape. But each one makes it firmer, and two of them hold so much that without them half the protein is open in a warm room.

A bridge does this mostly from the other side of the balance. It ties two places of the *open* chain together, so opening gains less freedom, and the orange bar gets shorter.

Proteins that work outside cells often carry bridges. In the liquid of most cells they are rare, because it holds thiols that cut them.

## Why only so little?

A margin of a few hydrogen bonds sounds like bad building, but nobody built it. Changes in genes come by chance. A change that opens the protein in a warm body harms its owner, and it tends to be lost. A change that would make a firm protein ten times firmer brings its owner nothing, and nothing keeps it. So sequences drift about near the lower edge of what is firm enough. This is a likely reason, not a proven one.

::: check chk:m1-06-factor-ten
A change in a protein lowers $\Delta G$ from 30 to \qty{18.6}{kJ/mol} at \qty{25}{°C}. By which factor does the share of open chains grow?
:::

::: check chk:m1-06-which-bridge
Which of the four proteins without a bridge could you still use at \qty{37}{°C}, and why is "it folds" not enough as an answer?
:::
