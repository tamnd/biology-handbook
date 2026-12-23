---
title: From molar to copies
---

Now join the three tools. You have the counting bridge, the relation $N = c \, V \, \const{N_A}$ of @eq:f1-05-count, and the cell volumes of @sec:the-volumes-to-know. Put a concentration and a cell volume into the relation, and out comes a count of molecules in one cell. This count has a name, and it is the core idea of the chapter.

::: definition def:f1-05-molecules-per-cell (Molecules per cell)
The **molecules per cell** of a substance is the count of its molecules in one cell. It is found from the concentration $c$ of the substance and the volume $V$ of the cell by $N = c \, V \, \const{N_A}$ (@eq:f1-05-count), and it runs the other way by $c = N / (V \, \const{N_A})$. A concentration is the same in a vat and in a cell, but the molecules per cell depend on the volume, so they are small in a bacterium and larger in a bigger cell.
:::

Work the anchor question of the chapter. A molecule is held at one nanomolar in an *E. coli*. One nanomolar is \qty{1e-9}{mol/L}, and the cell is about one femtolitre. Put both into @eq:f1-05-count.

::: estimate est:f1-05-nanomolar (How many molecules is one nanomolar in a bacterium?)
Take a concentration $c = \qty{1}{nM}$ in a cell of volume $V = \qty{1}{fL}$, the volume of an *E. coli*. The count of molecules is
$$ N = c \, V \, \const{N_A} = \qty{1}{nM} \times \qty{1}{fL} \times \const{N_A} \approx \qty{0.6}{}. $$
So one nanomolar is about one molecule in a bacterium: a little over half a copy, which rounds to one. At this concentration the cell holds roughly a single molecule, not a smooth sea of them.
:::

This result is worth keeping as a rule. One nanomolar is about one molecule in the volume of a bacterium, good to a factor of two [@milo2015; @phillips2012]. Learn it, and you can read any concentration in an *E. coli* as a count at a glance. The exact factor is about 0.6 copies for each nanomolar, so the rule rounds a little high, but a benchmark promises only a factor of two and this is well inside it. @fig:f1-05-molar-to-copies lays the rule out as a ladder, with a concentration on the left and a count in an *E. coli* on the right.

::: figure fig:f1-05-molar-to-copies {fig=f1-05-molar-to-copies width=0.85 alt="Two vertical axes side by side, both by powers of ten, joined by level lines. The left axis is concentration in an Escherichia coli, marked at one nanomolar, one micromolar, one millimolar and two hundred millimolar. The right axis is the count of molecules in the cell, marked at one, about six hundred, about six hundred thousand, and about one hundred million. A level line joins one nanomolar to about one copy, another joins one micromolar to about six hundred, and another joins two hundred millimolar to about one hundred million. A label reads multiply by six hundred million, the volume of the cell times Avogadro's number. The ladder shows that in a bacterium a concentration and a count are the same information, read on two scales."}
From a concentration to a count in one *E. coli*. Each rung on the left is a concentration; the rung beside it on the right is the count in a cell of one femtolitre. The whole ladder is one multiplication, by the volume of the cell times Avogadro's number, about six hundred million. One nanomolar sits beside one copy.
:::

Climb the ladder to see the range. A protein held at one micromolar, a thousand times the nanomolar rung, is about a thousand times the count.

::: estimate est:f1-05-micromolar (A protein at one micromolar in *E. coli*)
A housekeeping protein sits at about $c = \qty{1}{\micro M}$ in an *E. coli* of volume $V = \qty{1}{fL}$. The count is
$$ N = c \, V \, \const{N_A} = \qty{1}{\micro M} \times \qty{1}{fL} \times \const{N_A} \approx \qty{600}{}. $$
So a micromolar protein is present at about six hundred copies, which the nanomolar rule rounds to about a thousand. Many of the working proteins of a bacterium sit near this concentration, so a few hundred to a few thousand copies is a common count for one protein species [@milo2013].
:::

At the other end sit the ions and small molecules, held at millimolar concentrations, a million times the nanomolar rung. Potassium, the main positive ion inside a cell, sits near two hundred millimolar.

::: estimate est:f1-05-ions (The potassium ions in a bacterium)
Potassium is held at about $c = \qty{200}{mM}$ in a growing *E. coli* of volume $V = \qty{1}{fL}$ [@milo2015]. The count is
$$ N = c \, V \, \const{N_A} = \qty{200}{mM} \times \qty{1}{fL} \times \const{N_A} \approx \qty{1e8}{}. $$
So one bacterium holds about a hundred million potassium ions. A millimolar small molecule is a crowd, not a handful. The same cell that holds one copy of a nanomolar protein holds a hundred million of a millimolar ion.
:::

The ladder runs both ways, and the reverse is just as useful. A single molecule in one cell is a concentration. Divide one copy by the volume of an *E. coli* and by Avogadro's number, and you reach the smallest concentration a cell can hold.

::: estimate est:f1-05-one-copy (The concentration of a single molecule)
One copy, $N = \qty{1}{}$, sits in an *E. coli* of volume $V = \qty{1}{fL}$. By @eq:f1-05-conc the concentration is
$$ c = \frac{N}{V \, \const{N_A}} = \frac{\qty{1}{}}{\qty{1}{fL} \times \const{N_A}} \approx \qty{1.7}{nM}. $$
So a single molecule in a bacterium is a concentration of about one to two nanomolar. There is no lower concentration in that cell than one molecule, so nanomolar is the floor: below it the cell holds nothing at all of the substance.
:::

Four counts now hang on the ladder, each from the same multiplication. One molecule at a nanomolar, a few hundred at a micromolar, a hundred million ions at a few hundred millimolar, and a single copy as the floor near one nanomolar. This answers the first Predict question: a protein at one nanomolar in an *E. coli* is about one copy, not a thousand and not a million. The next section asks what that single copy means when a measured concentration is only an average.

::: check chk:f1-05-nanomolar-rule
State the nanomolar rule in one sentence. Use it to say, without a calculator, about how many copies of a protein held at \qty{10}{nM} are in one *E. coli*.
:::

::: check chk:f1-05-in-a-human-cell
A protein sits at \qty{1}{nM} in a human cell of about \qty{2000}{fL}, not in a bacterium. About how many copies is that? Why is the answer not "about one"?
:::

::: check chk:f1-05-floor
Why can a bacterium not hold a substance at a concentration below about one nanomolar, except as nothing at all? Use the idea that the count must be a whole number.
:::
