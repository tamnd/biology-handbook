---
title: The flat peptide bond
---

Dissolve a little N-acetylglycine in hot water and let it cool, and small clear crystals grow. The molecule is an amino acid with one peptide bond. An X-ray beam through such a crystal gives the place of each atom. In Pasadena Robert Corey and others did this for single amino acids and for a few molecules with one peptide bond. From their short table of lengths and angles all the models were built [@pauling1951helix].

One number in the table does not fit the usual picture of the bond.

## Six atoms in one plane

You know the peptide bond from Volume F3, Chapter 15, as an [[amide]]. The acid group of one amino acid and the amino group of the next join, and water leaves. What is left of each amino acid in the chain is called a [residue]{.idx}. The carbon that carries the side chain is the alpha carbon, written $\mathrm{C_\alpha}$.

::: definition def:m1-04-peptide-bond (Peptide bond) {lean="none: a term of chemistry, not a statement of mathematics"}
A **peptide bond** is the amide bond between the carbonyl carbon of one residue and the nitrogen of the next residue in the chain.
:::

Now compare two bonds of the same nitrogen. To its own alpha carbon it has a common single bond, 0.146 nm long. To the carbonyl carbon the distance is only 0.133 nm. Both are bonds between carbon and nitrogen, and one is a tenth shorter. A shorter bond holds more electrons.

The electrons come from the nitrogen, which has a pair that it does not need for its three bonds. Beside the carbonyl group this pair spreads out over the nitrogen, the carbon and the oxygen. In Volume F3, Chapter 6, you met such a spread as [[resonance]]. @fig:m1-04-peptide-plane shows the two drawings that we need for one molecule. The true molecule lies between them all the time. Pauling put the share of the double bond at nearly one half [@pauling1951helix].

::: figure fig:m1-04-peptide-plane {fig=m1-04-peptide-plane width=1 alt="Above, two drawings of the same group of six atoms with a double-headed arrow between them. In the left drawing carbon and oxygen share two pairs of electrons and nitrogen has one pair of its own. In the right drawing carbon and nitrogen share two pairs, oxygen has three pairs and a minus sign, and nitrogen has a plus sign. Below left, a grey plate that holds all six atoms, with the lengths 0.146, 0.133, 0.152 and 0.123 nanometres and the distance 0.38 nanometres between the two alpha carbons on opposite sides. Below right, the cis plate, where both alpha carbons are on the same side."}
The peptide bond. Above: two resonance forms of the same group. Below: the plate that follows from them, in the common trans form and in the rare cis form. The coloured line is the peptide bond. The lengths are means that we took from ten proteins measured in fine detail.
:::

A double bond does not turn, as you know from Volume F3, Chapter 4. A bond that is half double resists. So the carbon, the oxygen, the nitrogen, its hydrogen and the two alpha carbons on either side lie in one plane. Think of these six atoms as a small stiff plate. A protein is a chain of such plates.

## What a twist costs

How stiff is the plate? Turn one half against the other by an angle $\delta$. The electrons of the nitrogen then overlap less with the carbonyl group, and the gain from resonance shrinks. In words: the cost is the full gain, times the square of the sine of the angle. In symbols
$$ E_\mathrm{twist} = A \sin^2 \delta. $$
Pauling and Corey took about 30 kcal for each mole for the full gain $A$, which is about \qty{126}{kJ/mol} [@pauling1951sheet]. The formula is a model, and the value is a rounded one of that time.

::: example ex:m1-04-cost-of-a-twist (Twist a plate by 10, 20 and 90 degrees)
For 10 degrees the sine is 0.174 and its square is 0.0302. So
$$ E_\mathrm{twist} = \qty{126}{kJ/mol} \times 0.0302 = \qty{3.8}{kJ/mol}. $$
For 20 degrees the square of the sine is 0.117, and the cost is \qty{14.7}{kJ/mol}. At 90 degrees the sine is 1, and the whole \qty{126}{kJ/mol} is lost.

The heat motion at room temperature gives about \qty{2.5}{kJ/mol} to such a motion. So a twist of some degrees comes for little, and a twist of 20 degrees must be paid for by something else.
:::

So the plate is stiff but not made of steel. Today this can be tested in proteins themselves.

::: evidence ev:m1-04-how-flat (Is the peptide bond flat in proteins?)
*Question.* The plate was found in crystals of small molecules. A protein pulls at its chain from many sides. Does the bond stay flat there?

*Method.* The angle between the two halves is measured on atom coordinates. It is 180 degrees for a flat trans bond. Donald Berkholz and co-workers took 32,549 bonds from proteins measured to \qty{0.10}{nm} or finer [@berkholz2012]. For this chapter we did the same with ten proteins of that kind and 2,165 trans bonds.

*Control.* Coarse measurements prove nothing here, because the computer programs that place the atoms are told to expect a flat bond. So only the finest pictures count, where the data outweigh this hint. The bond in small molecules, for which no such hint is needed, is a second comparison.

*Result.* The mean was 179.1 degrees in the large study, with a standard deviation of 6.3. Our ten proteins gave 179.1 and 6.2. The small molecules had nearly the same spread, 5.9 degrees. In our set 89 in 100 bonds were within 10 degrees of flat, and the largest departure was 27 degrees.

*Rules out.* A bond that turns freely would show all angles from 0 to 360 degrees. A bond that is flat without exception is ruled out as well.

*Open.* Why one bond is bent and its neighbour is not can seldom be said.
:::

## Trans and cis

A flat plate can be flat in two ways. The two alpha carbons can stand on opposite sides of the peptide bond or on the same side. This is the [[cis-trans-isomerism|cis-trans isomerism]] of Volume F3, Chapter 4. In the trans form the alpha carbons are 0.38 nm apart and their side chains have room. In the cis form they are only about 0.30 nm apart and bump into each other.

So nearly all peptide bonds are trans. David Stewart and co-workers looked at 31,005 bonds before a residue other than proline and found 17 in the cis form. Before proline they found 99 in 1,534, which is 6.5 in 100 [@stewart1990].

Why proline? Its side chain bends back and binds to its own nitrogen. So this nitrogen carries two carbon atoms and no hydrogen. Whichever way the plate lies, one of the two is close to the alpha carbon before it. Trans is no longer much better than cis.

Among the 2,168 bonds of our ten proteins we found 3 in the cis form, two of them before proline.

The distance of 0.38 nm between neighbour alpha carbons is worth keeping in mind. It is the same in each trans plate, whatever the chain does.

::: check chk:m1-04-which-bond-is-short
A nitrogen in a chain has two bonds to carbon, 0.146 and 0.133 nm long. Which one is the peptide bond, and how can you tell?
:::
