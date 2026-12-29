---
title: Breathing without oxygen
---

*Escherichia coli* lives in your gut, where there is almost no oxygen. Often it finds nitrate there, which comes with vegetables and with water. When oxygen runs out, it switches to nitrate and leaves nitrite behind [@openstaxmicro83]. The food is the same, and so is the way to ATP. Only the last stop has changed.

To breathe, in the language of cells, is not to move air. A cell respires when it sends electrons from its food along carriers in a membrane to a taker from outside. In your cells the taker is oxygen. It need not be.

::: definition def:b1-05-anaerobic-respiration (Anaerobic respiration) {lean="none: a term of physiology"}
In **anaerobic respiration** a cell passes electrons along the carriers of its membrane to a taker from outside that is not oxygen, for example nitrate, sulfate, iron oxide or carbon dioxide. It gains ATP from this.
:::

## The same chain, another end

@fig:b1-05-electron-ends sets the two ends below each other.

::: mechanism mech:b1-05-other-end (How a cell breathes with nitrate)
1. With oxygen: the food gives its electrons to the membrane. They pass from carrier to carrier, and protons are moved out on the way. The last machine puts the electrons on oxygen, and water is made.
2. Without oxygen: the cell makes another last machine, which puts the electrons on nitrate. The electrons fall a shorter way. So fewer protons go out for each electron, and less ATP is made.

::: figure fig:b1-05-electron-ends {fig=b1-05-electron-ends width=1 alt="Two strips of membrane. In panel a, food gives electrons to a row of three round carriers. The line of the electrons ends at oxygen, which becomes water, and four arrows show protons that leave the cell. In panel b the line ends at another machine, drawn square, where nitrate becomes nitrite, and two arrows show protons."}
One chain with two ends. The numbers of arrows show more and fewer protons, and are not counts.
:::
:::

Most cells that can do both take oxygen first. Oxygen acts on proteins that switch the genes for the last machines. Volume G2 tells how.

## Takers, from the best to the poorest

Here are the takers that matter most in mud, each with one real microbe. Each equation has hydrogen as the giver, so that you can compare them.

| Taker | Microbe | Equation | What is left |
| --- | --- | --- | --- |
| nitrate | *Paracoccus denitrificans* | $\mathrm{2NO_3^- + 5H_2 + 2H^+ \rightarrow N_2 + 6H_2O}$ | nitrogen gas |
| sulfate | *Nitratidesulfovibrio vulgaris* | $\mathrm{SO_4^{2-} + 4H_2 + H^+ \rightarrow HS^- + 4H_2O}$ | sulfide |
| carbon dioxide | *Methanobacterium bryantii* | $\mathrm{CO_2 + 4H_2 \rightarrow CH_4 + 2H_2O}$ | methane |

*Paracoccus denitrificans* lives in soil. It takes nitrate down to nitrogen gas in four steps, and the last but one leaves nitrous oxide. In acid soil the last step runs badly, and nitrous oxide escapes. It is a greenhouse gas [@olaya2021].

*Nitratidesulfovibrio vulgaris*, which older books call *Desulfovibrio vulgaris*, also eats at iron pipes, and that costs industry much money [@heidelberg2004].

The third microbe is not a bacterium but an archaeon. Its way of life is called [[methanogenesis>]], and Volume B8 has a chapter on it.

## One chart

How much does a cell get? @fig:b1-05-energy-bars takes one mole of hydrogen each time and shows the free energy that is set free with each of four takers.

::: figure fig:b1-05-energy-bars {fig=b1-05-energy-bars width=0.95 alt="A bar chart with four horizontal bars. The axis is the free energy set free, in kilojoules for each mole of hydrogen, from 0 to 250. Oxygen: 237. Nitrate to nitrogen gas: 225. Sulfate to sulfide: 38. Carbon dioxide to methane: 33."}
What one mole of hydrogen is worth with four takers. The values are standard free energies at \qty{25}{°C} and pH 7, worked out from the free energies of formation in a textbook table [@openstaxchemistryg].
:::

::: example ex:b1-05-read-the-bars (Reading the bars)
*Two groups.* Oxygen gives \qty{237}{kJ} and nitrate \qty{225}{kJ}. The ratio is $225/237 = 0.95$. So nitrate is nearly as good as oxygen. Sulfate gives \qty{38}{kJ}, and $38/237 = 0.16$. Carbon dioxide gives \qty{33}{kJ}, and $33/237 = 0.14$. Between the second bar and the third there is a cliff.

*What is not in the chart?* The bars hold for one mole in a litre of each dissolved substance. In mud there is far less, and the short bars change most by that. They also say nothing on speed. And no cell turns all of it into ATP.
:::

In mud the takers are used up in this order: oxygen, then nitrate, then sulfate, and carbon dioxide last. A cell with the better taker gets more ATP from the same food. So it makes more cells, and it can also live on food that is too thin for the others. Look at hydrogen.

::: example ex:b1-05-last-hydrogen (Who gets the last hydrogen?)
A cell that breathes sulfate and a cell that makes methane both live on hydrogen. When hydrogen gets scarce, each mole of it is worth less. At \qty{25}{°C} the loss is \qty{5.708}{kJ/mol} for each factor of ten.

*The lead.* At the same hydrogen, the sulfate breather gets $37.8 - 32.6 = 5.2$ kilojoules more for each mole of it.

*What is the lead worth?* A drop in hydrogen that costs \qty{5.2}{kJ/mol} is
$$ 5.2/5.708 = 0.911 $$
factors of ten, which is a factor of $10^{0.911} = 8.1$.

So where sulfate is plentiful, its users can pull the hydrogen down to an eighth of what the makers of methane need for the same gain. When the sulfate is used up, the turn of the makers of methane comes.
:::

The sea is rich in sulfate, and mud from the shore smells of sulfide. A pond or a flooded rice field has little sulfate, and methane bubbles from its mud.

In your jar the same order lies one above the other. Oxygen reaches the least far down. Below it nitrate is used, then sulfate, and methane is made at the bottom. Rundell and co-workers found the genes of archaea that include the makers of methane well below the surface, at \qty{8}{cm} [@rundell2014].

## Breathing rust

One taker has been left out, because it does not dissolve. Can a cell breathe a solid?

::: evidence ev:b1-05-breathing-iron (Can a cell breathe rust?)
*Question.* In mud without oxygen, rust turns into dissolved iron. Does a cell do this for a living, or does it happen by the way, through sulfide and other substances?

*Method.* Derek Lovley and Elizabeth Phillips took mud from the Potomac River in the United States. They grew one bacterium from it, GS-15, in water without oxygen. Its only food was acetate, and its only taker was iron oxide [@lovley1988].

*Control.* They changed the taker and kept the rest. Manganese oxide and nitrate each took the place of the iron. Then oxygen did.

*Result.* With iron oxide the cells grew, and the acetate became carbon dioxide. Manganese oxide and nitrate worked as well. With oxygen the cells did not grow.

*Rules out.* The iron is not changed by sulfide from other bacteria, for the culture held one kind of cell and lived on nothing else. The gain comes from the pair of acetate and iron oxide.

*Open.* These tests do not show how electrons get from the inside of a cell to a grain of rust outside it. Later work found carriers on the outside of the cell.
:::

GS-15 is now called *Geobacter metallireducens*. When all the iron comes out dissolved, its way to live is

$$ \mathrm{CH_3COO^- + 8Fe(OH)_3 + 15H^+ \rightarrow 2HCO_3^- + 8Fe^{2+} + 20H_2O} $$

Set it beside *Sideroxydans lithotrophicus* from the last section. One turns dissolved iron into rust, at the edge of the oxygen. The other turns rust into dissolved iron, in the dark below. Each makes the food of the other. How much energy rust gives depends on the kind of rust and on how much iron is dissolved already, so it is not in the chart.

## Fermentation is something else

Yeast in dough lives without any taker from outside when its oxygen is gone:

$$ \mathrm{C_6H_{12}O_6 \rightarrow 2C_2H_5OH + 2CO_2} $$

Here the sugar is both giver and taker. A part of it loses electrons and becomes carbon dioxide, and another part gets them and becomes ethanol. No electrons go through a membrane to an outside taker. This is [[fermentation>]].

::: compare cmp:b1-05-three-ways (Three ways to use a sugar)
| | Respiration with oxygen | Anaerobic respiration | Fermentation |
| --- | --- | --- | --- |
| Last taker | oxygen | nitrate, sulfate, iron oxide, carbon dioxide | a part of the food itself |
| Carriers in the membrane | yes | yes | not needed for the ATP |
| What is left of the food | carbon dioxide and water | carbon dioxide, and often acetate | ethanol, acids, hydrogen |
| Example | *Escherichia coli* in a shaken flask | *Paracoccus denitrificans* in wet soil | *Saccharomyces cerevisiae* in dough |
:::

Ferments leave much of the energy in their waste, for ethanol still burns. In mud the waste of one is the food of the next.

::: check chk:b1-05-respire-or-ferment
Which is it: respiration with oxygen, anaerobic respiration or fermentation? (a) A bacterium turns lactate into acetate, and sulfate into sulfide. (b) A bacterium in milk turns sugar into lactic acid. (c) A bacterium turns acetate into carbon dioxide, and nitrate into nitrogen gas.
:::
