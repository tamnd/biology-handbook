---
title: Osmosis
---

Follow the water out of the cucumber. The water crosses the membrane, which it can, towards the salt, which it cannot reach. Why towards the salt, and not the other way?

## Why water moves to the salt

Picture a tank split by a membrane that passes water but not salt, as in @fig:c1-06-osmosis-why. On the left is pure water. On the right is salt water. The water molecules on both sides wander at random and knock against the membrane. Some that hit a gap go through. The question is which way more of them go.

::: figure fig:c1-06-osmosis-why {fig=c1-06-osmosis-why width=0.85 alt="A tank split by a vertical membrane drawn as a row of narrow gaps. On the left, pure water, drawn as many small water molecules. On the right, salt water, with fewer water molecules because large salt ions take up room. Thin crooked arrows show water crossing both ways, more from left to right. The salt ions stay on the right. Later the level on the right has risen, and the difference in height is marked h."}
Pure water on the left, salt water on the right. The salt ions take up room, so a spoonful on the right holds slightly fewer water molecules. More water crosses from left to right than back, until something stops it.
:::

On the left every bit of the liquid is water, so the water molecules are as crowded as water can be. On the right the salt ions take up some of the room, so each spoonful holds slightly fewer water molecules. Water is more crowded on the left than on the right. By the same counting as for ink in Chapter 2, more water molecules cross from left to right than from right to left. Water flows to the salt. Not because it is pulled, and not because the salt calls it, but because there is more of it on the side with no salt, so more of it leaves that side.

This flow of water across a selectively permeable membrane, from the side with more water to the side with less, is **osmosis**. The water moves down its own difference in concentration, exactly like any other substance in diffusion. Osmosis is not a new force. It is diffusion, seen from the water's side.

## How hard does the water push?

Water keeps crossing to the salty side, so that side gains volume and its level rises, as in @fig:c1-06-osmosis-u-tube. The rising column is heavier and presses back. Water stops crossing, on balance, when the push of the extra height just matches the osmotic flow. The pressure that must be put on the salty side to stop the net flow of water is the osmotic pressure, written $\Pi$.

::: figure fig:c1-06-osmosis-u-tube {fig=c1-06-osmosis-u-tube width=0.8 alt="A U-shaped tube with a membrane across the bottom bend. The right arm holds salt water and its level has risen; the left arm holds pure water and its level has fallen. A bracket marks the height difference as the osmotic pressure. A thin crooked arrow shows water still crossing to the right at the membrane."}
An osmometer. Water crosses to the salty right arm, and its column rises until the weight of the extra height stops the net flow. The height measures the osmotic pressure of the salt water.
:::

How large is $\Pi$? The surprising answer is that it depends only on how many particles are dissolved, not on what they are. A dissolved particle behaves like a molecule of a gas in a box: the more of them, and the hotter it is, the harder they push. This gives the law of van't Hoff.

::: law law:vant-hoff (The osmotic pressure of a dilute solution)
For a dilute solution the osmotic pressure is
$$ \Pi = c\,\const{R}\,T, $$ {#eq:vant-hoff}
where $c$ is the amount of dissolved particles for each volume, $\const{R}$ is the molar gas constant and $T$ is the temperature. A salt that splits into two ions, such as common salt into a sodium ion and a chloride ion, counts as two particles.
:::

::: example ex:plasma-pressure (The osmotic pressure of your blood)
Blood plasma holds about \qty{285}{mol/m^3} of dissolved particles, counting each ion on its own: this is the normal range of 275 to 295 milliosmoles for each kilogram of water, measured by freezing-point depression [@statpearls2024]. At body temperature, $T = \qty{310}{K}$,
$$ \Pi = c\,\const{R}\,T = \qty{285}{mol/m^3} \times \const{R} \times \qty{310}{K} = \qty{7.3e5}{Pa}. $$
That is \qty{0.73}{MPa}, or about 7 times the pressure of the air, \qty{7.2}{atm}. A cell sits inside this pressure. If one side of its membrane lost its dissolved matter, water would cross with the force of a car tyre. This is why the difference across the membrane must be kept small, and why a drip into a vein must match the blood.
:::

Plant scientists fold the osmotic pull and the pressure of the cell wall into one number, the water potential, and ask which way water moves by comparing it on the two sides. Volume P takes that up. For a cell with a wall it is the right tool, as @sec:tonicity shows.

## The membrane has water gates

Water crosses the oil of the membrane on its own, but slowly. Many cells that must move a lot of water fast, such as those of the kidney and the red blood cell, carry a protein that is a dedicated hole for water, the water channel aquaporin-1. The hole is so narrow that water molecules go through in single file, as in @fig:c1-06-aquaporin, and nothing with charge fits. How do we know such a protein exists, and that it carries water and not ions?

::: evidence ev:aquaporin (Is there a protein that is a water channel?)
*Question.* A protein of unknown job, called CHIP28, sits in the membrane of the red blood cell in great numbers. Is it a channel for water?

*Method.* Peter Agre and his co-workers put the gene for CHIP28 into frog egg cells, which normally take up water slowly. The eggs then made the protein in their membranes. The workers moved the eggs into water with less salt than the egg, and filmed them.

*Control.* Eggs given a harmless other RNA, or no RNA, were treated the same way and filmed in the same water.

*Result.* The eggs with CHIP28 swelled fast and burst within minutes. Their permeability to water was about twenty times that of the control eggs, which barely swelled. A trace of mercury, which blocks water channels, stopped the swelling, and it started again when the mercury was washed off [@preston1992].

*Rules out.* The fast water flow was not a property of a frog egg, because the control eggs lacked it. It was the added protein. The protein moved water: it was the first known water channel.

*Open.* The experiment did not show the single-file path through the pore. That came later, from the shape of the protein.
:::

::: figure fig:c1-06-aquaporin {fig=c1-06-aquaporin width=0.75 alt="A cut through the aquaporin protein in the membrane, drawn as a narrow hourglass channel. A single row of water molecules passes through the narrowest part, each turned a little from the next. A sodium ion with its shell of water sits at the mouth, too wide to enter. Labels mark the narrow neck and the single file of water."}
The water channel aquaporin-1, cut open. Water goes through the narrow neck one molecule at a time. An ion with its coat of water is too wide for the neck, so the channel passes water and stops salt. Drawn after the known shape; not to scale.
:::

So the membrane can be made more open to water where a cell needs it, without ever opening to salt. The amount of water that crosses still obeys osmosis: it goes to the saltier side. The channel only sets how fast.

::: check chk:c1-06-which-way-water
A cell with salty inside sits in pure water. Which way does water cross the membrane, and what happens to the volume of the cell?
:::

::: check chk:c1-06-two-sugars
One litre of water holds \qty{0.1}{mol} of glucose. A second litre holds \qty{0.1}{mol} of common salt, which splits into two ions. Which has the higher osmotic pressure, and by what factor?
:::

::: check chk:c1-06-aquaporin-ions
Why does it matter that aquaporin passes water but not ions? What would go wrong for the cell if the water channel also let sodium through?
:::
