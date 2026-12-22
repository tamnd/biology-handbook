---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Write every number with its unit, point the decimals, and ask of each result: can this be true of a living cell? Take the gas constant as $\const{R}$ and body temperature as \qty{310}{K} unless the problem says otherwise.

::: exercise exr:slug-in-salt {level=1 kind=context}
A gardener pours salt on a slug and it shrivels. In three sentences say what crosses the slug's skin and in which direction, what stays behind, and why the slug cannot stop it.
:::

::: exercise exr:sort-the-crossers {level=1 kind=context}
Here are six things outside a cell: oxygen, a sodium ion, water, carbon dioxide, glucose, a potassium ion. Sort them into two lists: those that cross a plain membrane on their own, and those that need a protein. For one in each list, say why it belongs there.
:::

::: exercise exr:one-flow {level=1 kind=computation}
A membrane has a permeability to water of $P_\mathrm{m} = \qty{2e-4}{m/s}$. The concentration of water differs across it by $\Delta c = \qty{50}{mol/m^3}$.

1. Use @eq:flow to find the flow $J$ in mol/(m² s).
2. The same membrane has $P_\mathrm{m} = \qty{1e-12}{m/s}$ to a sodium ion. For the same $\Delta c$, how many times smaller is the flow of sodium?
:::

::: exercise exr:saline-pressure {level=1 kind=computation}
A hospital drip of normal saline is \qty{0.154}{mol/L} of sodium chloride, which splits into two ions.

1. How many moles of dissolved particles are there in a litre? Give the answer in mol/m³.
2. Use @law:vant-hoff to find the osmotic pressure at \qty{310}{K}.
3. Compare it with the pressure of blood, about \qty{0.73}{MPa}. Why is the drip made this way?
:::

::: exercise exr:three-waters {level=1 kind=context}
You have three glasses: pure water, a weak salt solution like the inside of a cell, and strong brine. You drop one red blood cell into each.

1. Draw each cell after a few minutes.
2. Which swells, which keeps its shape, and which shrinks?
3. In which glass, if any, does the cell burst, and why does the wall-less cell have no defence?
:::

::: exercise exr:name-the-protein {level=1 kind=context}
For each job name whether a channel, a carrier or a pump does it, and say whether it spends ATP: (1) let potassium leak out fast down its gradient; (2) bring glucose in down its gradient; (3) push sodium out against its gradient; (4) let water through in single file.
:::

::: exercise exr:two-solutes {level=2 kind=computation}
Cup A holds \qty{0.20}{mol/L} of glucose, which does not split. Cup B holds \qty{0.15}{mol/L} of sodium chloride, which splits into two ions.

1. Find the osmotic pressure of each at \qty{298}{K}.
2. A membrane that passes only water sits between the two cups. Which way does water move at the start?
3. What does this show about which property of the solute sets the osmotic pressure?
:::

::: exercise exr:pump-count {level=2 kind=computation}
A single sodium-potassium pump turns over about 22 times a second (@est:pump-rate). Each turn moves 3 sodium out and 2 potassium in for one ATP.

1. How many sodium ions does one pump move out in a minute?
2. A small cell holds about one million pumps. How many ATP does it spend each second only on this pump?
3. The pump moves 3 positive charges out and 2 in each turn. What is the net charge moved out per turn, and per second for the whole cell?
:::

::: exercise exr:flux-thickness {level=2 kind=derivation}
The permeability of a membrane to a small molecule can be written $P_\mathrm{m} = KD/L$, where $L$ is the thickness, $D$ the diffusion coefficient inside the oil, and $K$ the share of the molecule that dissolves in the oil.

1. Two membranes differ only in thickness: one is twice as thick. Which passes the molecule faster, and by what factor?
2. Why does an ion have a tiny $K$, and what does that do to its $P_\mathrm{m}$?
3. Link this to @chk:c1-06-thicker-membrane and to the fence of @mod:membrane-fence.
:::

::: exercise exr:plan-the-potato {level=2 kind=context}
"Does cold slow osmosis in a potato?" Plan the experiment with the strips of @lab:potato. Say what you change, what you keep the same, how many strips and cups you need, and what your control is. Say what you would see if the answer is yes, and what if the answer is no.
:::

::: exercise exr:read-the-plot {level=2 kind=data}
@fig:c1-06-exr-potato-line shows the change in mass of potato strips against the sugar concentration of the cup they sat in. The numbers are invented for this problem.

1. At which concentration does the line cross zero? What does a strip at that concentration do?
2. Turn that concentration into an osmotic pressure with @law:vant-hoff at \qty{293}{K}. Compare it with the \qty{0.7}{MPa} of a real potato [@bland1985].
3. A strip in pure water gains 18 percent and one in \qty{0.5}{mol/L} loses 22 percent. Why is the gain smaller than the loss, even though pure water is further from the crossing point than \qty{0.5}{mol/L}? Think about the wall.
:::

::: figure fig:c1-06-exr-potato-line {fig=c1-06-exr-potato-line width=0.65 alt="A graph with the sugar concentration of the cup from 0 to 0.5 mol per litre across, and the percent change in mass from minus 25 to plus 20 up. Points fall along a line that starts near plus 18 at zero and reaches about minus 22 at 0.5, crossing zero near 0.29 mol per litre."}
The change in mass of potato strips against the sugar of their cup, for @exr:read-the-plot.
:::

::: exercise exr:ion-data {level=2 kind=data}
Open the data set `ion-gradients`.

1. For each ion in the table, find the ratio of the outside concentration to the inside. For which ion is the ratio largest?
2. Sodium is high outside and potassium is high inside. Which one protein builds both of these gradients at once? Name the chapter section.
3. Calcium is about \qty{1e-4}{mol/L} inside and \qty{1.2}{mol/L} outside. The table calls these rule-of-thumb numbers. Give one reason a single measured cell could differ by a lot, and say why that does not spoil the lesson.
:::

::: exercise exr:why-not-at-rest {level=3 kind=context}
A student says: "If the pump stops, the cell will slowly come to rest with the outside, and then nothing more will happen, so the cell is fine." Say what is right and what is wrong in this. Use @prin:pump-gradients to name three things the cell loses as it drifts to rest, and say which one bursts an animal cell.
:::

::: exercise exr:pump-energy {level=3 kind=estimation}
A resting person uses about \qty{100}{W}. Textbooks say the sodium-potassium pump takes between a fifth and a third of a cell's energy at rest.

1. Estimate the power the whole body spends on this one pump, as a range.
2. One ATP releases about \qty{50}{kJ/mol} in the cell. Estimate how many moles of ATP a second that power buys for the pump.
3. Name two reasons your answer is only a rough guess. Which idea of this chapter does it rest on?
:::

::: exercise exr:single-file {level=3 kind=derivation}
Aquaporin lets water cross but stops protons, although a proton is smaller than a water molecule (@ev:aquaporin).

1. Water crosses the channel in single file. Draw the row of water molecules and mark where a proton would normally hop from one to the next.
2. The channel turns one water molecule in the middle so the row cannot pass a charge along. Explain in your own words why this lets water through but not the proton.
3. Why can the cell not simply use a wider hole to pass water faster? Link your answer to the salt of the opening salad.
:::
