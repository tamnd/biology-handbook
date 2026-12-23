---
title: The cost of breaking
---

Now the most important fact about bonds, and the one most often told the wrong way round. A bond is a dip in energy, as @sec:why-atoms-join showed. Two bonded atoms sit at the bottom of the dip, below two free atoms. To pull them apart, you must lift them out of the dip, and lifting costs energy. So breaking a bond always costs energy. It never gives energy out. The energy you must put in to break one mole of a given bond is the bond energy.

::: definition def:f2-03-bond-energy (Bond energy) {lean="none: a term of chemistry, not a statement of mathematics"}
The **bond energy** $E_\mathrm{b}$ is the energy needed to break one mole of a given bond, pulling the joined atoms fully apart. It is always positive, because breaking a bond always costs energy. The same amount is given out when the bond forms. Bond energy is measured in kilojoules per mole, kJ/mol. A strong bond has a large bond energy; a weak bond a small one.
:::

Read the definition twice, because its second half is the half that gets lost. Breaking a bond costs energy. Making a bond gives the same energy back. These are two sides of one coin: the depth of the dip is both the energy you spend climbing out and the energy you gain falling in. A bond can never "release" energy by breaking. The breaking is the costly step. @fig:f2-03-bond-ledger draws both directions.

::: figure fig:f2-03-bond-ledger {fig=f2-03-bond-ledger width=0.85 alt="An energy diagram with two levels. The lower level is two bonded atoms, drawn joined. The higher level is the same two atoms pulled apart. An upward arrow from low to high is labelled breaking the bond, costs energy, bond energy E sub b. A downward arrow from high to low is labelled making the bond, gives the same energy back. The two arrows are the same length, showing the cost up equals the gain down."}
Breaking and making a bond. The joined atoms sit low; the free atoms sit high by the bond energy $E_\mathrm{b}$. To break the bond you climb the arrow upward, which costs energy. To make the bond you fall the arrow downward, which gives the same energy out. The up arrow and the down arrow are the same height: breaking costs exactly what making gave.
:::

Some bond energies, for the bonds of this chapter, are in @tbl:f2-03-energies. Notice that the double bond in oxygen is far stronger than the single bond in hydrogen, and the triple bond in nitrogen stronger still, as @sec:sharing said. Notice too that the ionic grip in salt is strong, which answers the second predict question: it costs more to break a mole of Na-Cl bonds than a mole of H-H bonds.

| Bond | Kind | Bond energy (kJ/mol) |
| --- | --- | --- |
| H-H | single covalent | 436 |
| Cl-Cl | single covalent | 243 |
| H-Cl | single covalent | 431 |
| O=O | double covalent | 498 |
| N#N | triple covalent | 945 |
| Na-Cl | ionic, in the lattice | 787 |

: Bond energies for the bonds met in this chapter. The covalent values are from a standard table [@flowers2019]; the salt value is the energy to pull its whole lattice apart. The triple bond of nitrogen is written N#N and the double bond of oxygen O=O. {#tbl:f2-03-energies}

## Where the energy of a reaction comes from

A chemical reaction breaks some bonds and makes others. The atoms of the starting molecules are pulled apart, which costs energy, and then join in new ways, which gives energy back. Whether the reaction gives out energy overall, or takes it in, depends only on the balance of the two. Add up the energy to break every bond in the starting molecules, call it $E_\mathrm{break}$. Add up the energy given back as every bond in the products forms, call it $E_\mathrm{make}$. The net change is the difference.

$$ E_\mathrm{net} = E_\mathrm{break} - E_\mathrm{make}. $$

If $E_\mathrm{net}$ is negative, more energy came back from making bonds than was spent breaking them, so the reaction gives out energy and warms its surroundings. If $E_\mathrm{net}$ is positive, the reaction takes energy in. Work one case through.

::: example ex:f2-03-hcl (Does hydrogen burning in chlorine give out energy?)
Hydrogen gas reacts with chlorine gas to make hydrogen chloride: $\mathrm{H_2} + \mathrm{Cl_2} \rightarrow 2\,\mathrm{HCl}$. Use @tbl:f2-03-energies.

First break the starting bonds: one H-H bond and one Cl-Cl bond.
$$ E_\mathrm{break} = \qty{436}{kJ/mol} + \qty{243}{kJ/mol} = \qty{679}{kJ/mol}. $$
Then make the new bonds: two H-Cl bonds.
$$ E_\mathrm{make} = 2 \times \qty{431}{kJ/mol} = \qty{862}{kJ/mol}. $$
The net change is
$$ E_\mathrm{net} = \qty{679}{kJ/mol} - \qty{862}{kJ/mol} = \qty{-183}{kJ/mol}. $$
The answer is negative, so the reaction gives out energy. It gives out more by making the two H-Cl bonds than it spent breaking the H-H and Cl-Cl bonds. The energy did not come from breaking bonds. Breaking bonds cost energy. The energy came from making the new, stronger bonds. This is the pattern in every reaction that gives out energy, including the burning of your food.
:::

## The ATP point

You will often read that ATP, the energy carrier of the cell, "stores energy in a high-energy bond" that "releases energy when the bond breaks". Read with this chapter in mind, you can see that this cannot be right. Breaking a bond always costs energy. The breaking of the bond in ATP does not release energy any more than breaking any other bond does.

What happens is the pattern of @ex:f2-03-hcl. When ATP reacts with water, some bonds break, which costs energy, and new bonds form in the products, which gives more energy back. The products, taken together with the water around them, sit at a lower energy than the starting ATP. The net is energy given out. But the energy comes from the whole swap of bonds, and above all from the new bonds made, not from the breaking by itself. Chapter 11 works this through in full. For now, hold the rule: no bond, not even the bond in ATP, releases energy by breaking.

This answers the first predict question. When the bonds in sugar break inside you, that step costs energy. The energy that keeps you warm comes from what happens next: the carbon and hydrogen of the sugar form new, strong bonds to oxygen, as carbon dioxide and water. Those new bonds give out far more energy than the breaking took in. Your warmth comes from making bonds to oxygen, not from breaking the bonds of sugar.

::: check chk:f2-03-break-cost
A book says "energy is released when the bonds in glucose are broken". Using @def:f2-03-bond-energy, say what is wrong with this sentence and give the correct version.
:::

::: check chk:f2-03-net-sign
In a reaction, $E_\mathrm{break} = \qty{600}{kJ/mol}$ and $E_\mathrm{make} = \qty{500}{kJ/mol}$. Find $E_\mathrm{net}$, and say whether the reaction gives out energy or takes it in.
:::

::: check chk:f2-03-atp
Explain, in two sentences, why the bond in ATP cannot "release energy by breaking", and say where the energy of ATP comes from.
:::
