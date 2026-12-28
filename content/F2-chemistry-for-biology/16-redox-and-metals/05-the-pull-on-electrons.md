---
title: The pull on electrons
---

Drop zinc into copper sulphate and the zinc dissolves while copper plates out. Drop copper into zinc sulphate and nothing happens. The reaction goes one way and not the other. Something decides the direction: some substances pull electrons harder than others, and electrons flow towards the stronger pull. This section puts a number on that pull.

::: definition def:f2-16-electrochemical-series (Electrochemical series) {lean="none: a term of chemistry, not a statement of mathematics"}
The **electrochemical series** is a list of half-reactions in order of their pull on electrons, each with a measured voltage called its standard electrode potential. A high, positive potential means a strong pull: that half-reaction takes electrons readily and runs as a reduction. A low or negative potential means a weak pull: that half-reaction gives electrons up and runs as an oxidation.
:::

When two half-reactions meet, the one with the higher potential takes the electrons, and the one with the lower potential gives them up. That is the rule that decides the direction. @fig:f2-16-electrochemical-series sets out the ladder.

::: figure fig:f2-16-electrochemical-series {fig=f2-16-electrochemical-series width=0.82 alt="A vertical scale of standard electrode potentials in volts, strong oxidising agents at the top, strong reducing agents at the bottom. From the top: fluorine to fluoride at plus 2.87 volts, oxygen to water at plus 1.23, iron three to iron two at plus 0.77, copper two to copper at plus 0.34, hydrogen ion to hydrogen at zero, iron two to iron at minus 0.44, zinc two to zinc at minus 0.76, lithium ion to lithium at minus 3.04. An upward arrow on the left is labelled stronger pull on electrons, better oxidising agent; a downward arrow on the right is labelled gives electrons up, better reducing agent."}
The electrochemical series, a ladder of pull. Near the top sit the greedy electron-takers, the strong oxidising agents: fluorine and oxygen. Near the bottom sit the ready electron-givers, the strong reducing agents: lithium and zinc. Zinc, lower than copper, gives its electrons to the copper ion, so zinc dissolves and copper plates out. Copper, higher than zinc, will not give electrons to a zinc ion, so the reverse does nothing. The potential is measured against the hydrogen half-reaction, set at zero by agreement.
:::

::: definition def:f2-16-cell-potential (Cell potential) {lean="none: a term of chemistry, not a statement of mathematics"}
The **cell potential** is the voltage a redox reaction can drive, equal to the electrode potential of the half-reaction that takes electrons minus the electrode potential of the half-reaction that gives them. The wider the gap between the two half-reactions, the larger the cell potential, and the harder the push on the electrons through the wire.
:::

For zinc and copper the gap is $0.34 - (-0.76) = 1.10$ volts, which is why a single zinc and copper cell gives about one volt.

The cell potential ties straight back to the [[gibbs-free-energy]] of Chapter 11. A reaction goes by itself when its Gibbs free energy change is negative, and that is exactly when the cell potential is positive. The link is one short equation:

$$ \Delta G = -n F E $$ {#eq:f2-16-nernst}

Here $E$ is the cell potential, $n$ is the number of electrons moved, and $F$ is the Faraday constant, the charge on one mole of electrons. The minus sign carries the whole meaning: a positive potential $E$ gives a negative $\Delta G$, so a reaction that pushes electrons hard is a reaction that goes by itself. The voltage you can measure with a meter and the spontaneity you met as an abstract idea are the same thing, seen two ways. This is the bridge between electricity and the energy of reactions, and life uses it on every scale.

::: principle prin:f2-16-electron-flow (Electrons flow towards the stronger pull) {scope="any pair of redox half-reactions, from a metal in solution to the carriers of a living cell" evidence=ev:f2-16-volta}
Electrons flow from the half-reaction of lower electrode potential to the one of higher. The size of the gap, the cell potential $E$, measures how hard they are pushed, and through $\Delta G = -nFE$ it measures how strongly the reaction is driven to go. A living cell is, in this sense, a tiny wet battery: it holds its electron-givers and electron-takers apart and lets the electrons fall through a chain, harvesting the push as it goes.
:::

Volta built the first battery out of exactly this gap, long before anyone knew what an electron was.

::: evidence ev:f2-16-volta (Two different metals in a salty damp give a steady current)
*Question.* Can two different metals, with a salty damp between them, give a steady electric current?

*Method.* In 1800 Alessandro Volta stacked discs of zinc and copper with brine-soaked card between each pair, and joined the two ends of the stack [@volta1800].

*Control.* A stack of discs of one metal only, with no second metal, gave no steady current.

*Result.* The pile gave a steady current that lasted, the first in history, and adding more pairs of discs gave a larger push.

*Rules out.* It ruled out the idea that electricity could come only as a single stored spark, as from a rubbed rod.

*Open.* The pile did not show what carried the current. The electron was found only a century later.
:::

::: check chk:f2-16-series
Use the electrochemical series in @fig:f2-16-electrochemical-series.

1. Silver ions have an electrode potential of $+0.80$ volts. If you dip a strip of copper into silver nitrate solution, will anything happen? Say which metal dissolves and which plates out.
2. Which is the stronger oxidising agent, fluorine or the oxygen you breathe?
3. Estimate the cell potential of a zinc and silver cell, using zinc at $-0.76$ volts and silver at $+0.80$ volts.
:::
