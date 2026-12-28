---
title: Paying for the unfavourable step
---

A cell is full of reactions that will not run on their own. To grow, it must build large molecules from small ones, gather ions against their spread, and hold itself in a tidy, low-entropy state while the world around it runs down. Each of these has a positive [[gibbs-free-energy|free energy change]], so by itself it goes the wrong way. The cell does not break the second law to make them go. It pays for them. It joins each uphill reaction to a downhill one that gives out more free energy than the uphill one takes in, so that the pair, counted together, runs downhill. This joining has a name.

::: definition def:f2-11-energy-coupling (Energy coupling) {lean="none: a term of chemistry, not a statement of mathematics"}
**Energy coupling** joins a reaction with a positive free energy change to a second reaction with a larger negative free energy change. The two together then have a negative total. The reactions must share a common molecule, so that the first cannot happen without the second. The free energy changes add:
$$ \Delta G_\mathrm{total} = \Delta G_\mathrm{uphill} + \Delta G_\mathrm{downhill}. $$
The pair runs by itself when this total is negative, even though the uphill reaction by itself would not.
:::

The downhill reaction the cell uses again and again is the breakdown of ATP. ATP is the cell's energy coin, a molecule carrying three phosphate groups in a row. When the end phosphate comes off, ATP becomes ADP and a free phosphate, and the reaction gives out free energy. Its $\Delta G$ is about \qty{-30}{kJ/mol} under standard conditions, and nearer \qty{-50}{kJ/mol} in a working cell [@milo2015]. The cell makes ATP by burning its food, as Chapter 10 described, and spends it to drive the uphill reactions of life.

## Where the energy is, and where it is not

It is tempting to say the energy is stored in the bond that breaks, and set free when it breaks. This is the error of Chapter 3 and Chapter 10, met once more, and it is worth killing again. Breaking any bond costs energy, as [[bond-energy]] set out. The phosphate bond of ATP is no different: pulling the phosphate off costs energy, it does not give it out. @fig:f2-11-atp-ledger draws the full ledger, with water included and every bond counted.

::: figure fig:f2-11-atp-ledger {fig=f2-11-atp-ledger width=0.9 alt="A ledger in two columns with an energy diagram beside it. On the left, the reactants: ATP drawn as a chain of three linked phosphate circles, plus a water molecule H O H. On the right, the products: ADP drawn as two linked phosphate circles, plus a free phosphate group with an O H, and the broken-off hydrogen of water joined on. Between them, a note lists bonds broken, the phosphate to phosphate link and an O H of water, and bonds made, the O H of water on the phosphate and its H on the ADP. To the side, an energy diagram shows the reactants high and the products lower by about 30 kilojoules per mole, marked delta G negative, with a caption that the products are more stable, not that the broken bond released energy."}
The ledger of ATP breakdown, with water included. Breaking the phosphate link and a bond of water costs energy. Making the new bonds of the products gives more back. The products, ADP and free phosphate, are more stable than ATP and water together: they carry less electric strain and sit more easily among the surrounding water. The free energy falls by about \qty{30}{kJ/mol}. The drop comes from the products being more stable, not from a bond setting its energy free as it breaks.
:::

So the free energy of ATP is not hidden in one bond, waiting to burst out. It is the gap in free energy between the reactants, ATP and water, and the more stable products, ADP and phosphate. The cell draws on that gap. It never gets the energy by breaking a bond on its own; it gets it by letting the whole reaction run to its more stable products, water and all.

## Coupling a real step

Watch the cell couple ATP to the first step it takes with the sugar from your food. To trap glucose inside the cell, the cell adds a phosphate to it, making glucose 6-phosphate. Adding a phosphate to glucose from free phosphate is uphill and will not run on its own. The cell couples it to the breakdown of ATP, which runs downhill, and the pair goes.

::: example ex:f2-11-coupling (Trapping glucose with a phosphate from ATP)
Adding a phosphate to glucose, on its own, is uphill [@alberts2023]:
$$ \text{glucose} + \text{phosphate} \rightarrow \text{glucose 6-phosphate} + \text{water}, \qquad \Delta G = \qty{+13.8}{kJ/mol}. $$
Breaking ATP is downhill:
$$ \text{ATP} + \text{water} \rightarrow \text{ADP} + \text{phosphate}, \qquad \Delta G = \qty{-30.5}{kJ/mol}. $$
The cell runs the two as one reaction, in which ATP hands its phosphate straight to the glucose, so they share the phosphate and the water:
$$ \text{glucose} + \text{ATP} \rightarrow \text{glucose 6-phosphate} + \text{ADP}. $$
Add the two free energy changes:
$$ \Delta G_\mathrm{total} = \qty{+13.8}{kJ/mol} + (\qty{-30.5}{kJ/mol}) = \qty{-16.7}{kJ/mol}. $$
The total is negative, so the coupled reaction runs by itself. The uphill step is paid for, with change to spare. @fig:f2-11-coupling draws the uphill arrow and the longer downhill arrow adding to a net fall.
:::

::: figure fig:f2-11-coupling {fig=f2-11-coupling width=0.85 alt="An energy diagram showing free energy up the side. On the left, a short upward arrow marked adding phosphate to glucose, delta G plus 13.8 kilojoules per mole, uphill. In the middle, a longer downward arrow marked breaking ATP, delta G minus 30.5 kilojoules per mole, downhill. On the right, a single arrow from the start level to a level below it, marked the coupled reaction, net delta G minus 16.7 kilojoules per mole, which runs by itself. A bracket shows that the downhill arrow is longer than the uphill arrow by the net amount."}
Coupling an uphill step to a downhill one. Adding a phosphate to glucose climbs \qty{13.8}{kJ/mol} and will not run on its own. Breaking ATP falls \qty{30.5}{kJ/mol}. Run as one reaction that shares the phosphate, the pair falls a net \qty{16.7}{kJ/mol}, so it runs by itself. The downhill reaction pays for the uphill one, with free energy to spare.
:::

::: evidence ev:f2-11-coupling (A shared intermediate is what makes coupling work)
*Question.* Why can ATP drive an uphill reaction, when running the two reactions in the same beaker does not?

*Method.* Biochemists compare an uphill reaction by itself, ATP breakdown by itself, and the two joined through a shared intermediate by an enzyme, measuring how far each runs [@alberts2023].

*Control.* Glucose and ATP mixed in water with no enzyme: neither the phosphate transfer nor the ATP breakdown runs at any useful rate.

*Result.* Only when an enzyme passes the phosphate straight from ATP to glucose, through a shared step, does the glucose get its phosphate. The free energy of ATP breakdown is then spent on the uphill step.

*Rules out.* It rules out the idea that heat from ATP breakdown warms the uphill reaction into going. The link is a shared molecule, not shared heat.

*Open.* The numbers here are for standard conditions; the real free energy in a cell depends on the amounts of ATP, ADP and phosphate present, which Chapter 13 takes up.
:::

This is the cell's answer to the second law. It cannot make an uphill reaction run by wishing. It pays, in the free energy of ATP, and it makes ATP by running the downhill oxidation of food. A living body holds its tidy, low-entropy order by pouring out a larger disorder to its surroundings, as heat and as waste. @sec:direction-across-scales follows that payment from one molecule up to the whole body.

::: check chk:f2-11-coupling-total
An uphill reaction has $\Delta G = \qty{+20}{kJ/mol}$. It is coupled to ATP breakdown at $\qty{-30}{kJ/mol}$. What is the total free energy change, and does the coupled reaction run by itself?
:::

::: check chk:f2-11-not-in-bond
A student says "the energy of ATP is stored in its last phosphate bond and is released when the bond breaks." Give the two things wrong with this, using the ledger of @fig:f2-11-atp-ledger.
:::

::: check chk:f2-11-shared
Why must the two reactions in a coupling share a common molecule, rather than happening side by side in the same beaker? Answer in one sentence.
:::
