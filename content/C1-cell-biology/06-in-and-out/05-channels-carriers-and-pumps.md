---
title: Channels, carriers and pumps
---

Water has its channel. What about everything the oil shuts out: the ions, the sugars, the amino acids that a cell must still move in and out? Each crosses through a protein that spans the membrane. There are three kinds of these proteins, and they differ in how they work and in how fast they go.

Two of the three move a substance only the way it would go anyway, down its own difference in concentration, from crowded to sparse. They spend no energy. They only open a path through the oil that was not there before. This crossing through a protein, down the gradient and for free, is **facilitated diffusion**. The third kind goes against the gradient and must be paid for. @fig:c1-06-three-ways puts the three side by side.

::: figure fig:c1-06-three-ways {fig=c1-06-three-ways width=1 alt="Three membrane proteins in a row. Left, a channel: an open pore with ions streaming through in a long smooth line, down an arrow from the crowded side to the sparse side. Middle, a carrier: a protein cupping one molecule, drawn twice, open to one side then to the other, moving the molecule down the gradient. Right, a pump: a protein moving an ion from the sparse side to the crowded side, with an ATP splitting into ADP beside it, inside the cell, against the gradient."}
Three ways across. A channel is an open pipe for one kind of ion. A carrier cups a molecule and turns it to the other side. A pump pushes against the gradient and pays with ATP. The channel and the carrier run downhill; only the pump runs uphill.
:::

## A channel is an open pipe

An **ion channel** is a protein with a narrow pore through the middle. When the channel is open, ions of one chosen kind stream through, down their gradient, as fast as they can line up. Nothing binds and nothing turns. Because there is no slow step, a channel is fast: an open channel passes about \qty{1e7}{} ions each second, which is roughly one millionth of a millionth of an ampere of current [@milo2015]. Most channels are not open all the time. A gate opens and shuts them, in answer to a voltage, a pull, or a molecule that binds, and that gating is how a nerve or a muscle works. Volume N builds on it.

The pore is choosy. A potassium channel passes potassium ions about a thousand times better than the smaller sodium ion, by holding each potassium ion for an instant in a cage of the right size that a sodium ion fits too loosely. So a channel can be both fast and selective.

## A carrier turns a molecule across

A **carrier protein** does not leave a pipe open. It binds its substance on one side, folds around it, and opens on the other side to let it go, like a revolving door. The glucose carrier GLUT1, met in Chapter 4, works this way, as in @mech:carrier.

::: mechanism mech:carrier (How a carrier moves glucose into a cell)
1. The carrier opens to the outside, where glucose is more crowded. A glucose molecule drifts in and binds.
2. With glucose bound, the protein changes shape. The opening to the outside closes.
3. The protein opens to the inside. Glucose is less crowded there, so it drifts off into the cytoplasm.
4. Empty, the protein changes back to face the outside, ready again. Nothing was spent: glucose went from crowded to sparse, which it wanted to do.

::: figure fig:c1-06-carrier {fig=c1-06-carrier width=1 alt="Four panels of one carrier protein in the membrane, numbered. Panel 1: open to the outside, a glucose molecule entering and binding. Panel 2: closed, glucose held inside the protein. Panel 3: open to the inside, glucose leaving into the cytoplasm. Panel 4: empty, open to the outside again. A curved arrow joins panel 4 back to panel 1."}
The number of each panel is the number of the step. The carrier faces out, then in, then out again. Glucose always moves from the crowded side to the sparse side. Not to scale.
:::
:::

Because it must bind and turn for each molecule, a carrier is far slower than a channel: hundreds to thousands of molecules each second, not millions [@alberts2023]. It has one more trait that a channel lacks. When every carrier is busy, more substance outside cannot go faster, because there is no free carrier to bind it. The flow reaches a ceiling. A simple hole never does. This ceiling is one way to tell a carrier from a channel in an experiment.

Both the channel and the carrier run downhill. Neither can make the inside of a cell differ from the outside. They can only let the two even out faster. To hold a difference, a cell needs the third kind of protein.

## A pump builds a difference

A pump moves a substance across the membrane against its gradient, from the sparse side to the crowded side, uphill. Water does not run uphill on its own, and nor does an ion. So a pump must spend energy, usually by splitting the cell's fuel molecule ATP. The moving of a substance against its gradient, paid for with energy, is **active transport**.

A pump is what makes the inside of a cell unlike the sea. Open the data set `ion-gradients` and look at the four main ions.

| Ion | Inside (mM) | Outside (mM) | Kept | How many times |
| --- | --- | --- | --- | --- |
| Sodium | 12 | 140 | out | about 12 |
| Potassium | 140 | 4.5 | in | about 31 |
| Chloride | 10 | 110 | out | about 11 |
| Calcium (free) | 0.0001 | 1.2 | out | about 12,000 |

Each number is the amount for a typical mammalian cell, gathered in a review [@kontopidis2025]. None of these gradients would last a day on its own. Left to themselves, sodium would leak in through channels and potassium would leak out, until the two sides matched. The gradients last because pumps run all the time to rebuild them. The next section follows the pump that holds the first two rows of the table, the sodium-potassium pump, and puts a real rate and a real cost on it.

::: compare cmp:three-ways (Channel against carrier against pump)
| | Channel | Carrier | Pump |
| --- | --- | --- | --- |
| Opens a path | A pore that stays open when gated | Binds and turns for each molecule | Binds and turns, and spends fuel |
| Direction | Downhill only | Downhill only | Uphill |
| Energy | None | None | ATP or another gradient |
| Speed (each second) | About \qty{1e7}{} | Hundreds to thousands | Tens to hundreds |
| Reaches a ceiling | No | Yes | Yes |
| What it is for | Fast signals, fast flow | Steady feeding, as glucose | Building and holding a gradient |
:::

::: check chk:c1-06-channel-or-carrier
You measure the flow of a sugar into cells as you raise the sugar outside. The flow climbs, then levels off and climbs no more. Is a channel or a carrier at work? Why?
:::

::: check chk:c1-06-downhill-only
Why can neither a channel nor a carrier, on its own, make the potassium inside a cell higher than the potassium outside?
:::

::: check chk:c1-06-leak-back
If the pumps of a cell stopped, the table above would slowly even out. Through what kind of protein would the sodium and potassium leak back, and would that leak need energy?
:::
