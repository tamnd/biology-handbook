---
title: Turgor holds the leaf
---

Hold a stalk of fresh celery at one end. It stands out straight like a ruler. Hold a stalk that has lain on the table for two days, and it bends down. It has the same cells, the same strings and the same walls, and less water.

A flat bicycle tyre gives way to your thumb, and a full one does not. Its rubber is no stronger. It is *stretched*. A plant cell is stretched in the same way, by water.

## The pressure and where it comes from

::: definition def:p1-02-turgor-pressure (Turgor pressure) {lean="none: names a quantity that is measured in cells, there is nothing to prove"}
The **turgor pressure** of a cell, $P$, is the pressure of the fluid inside the cell minus the pressure of the fluid or air outside. The content presses on the wall with it, and the wall presses back.
:::

The pressure begins with [[osmosis]]. A cell holds more dissolved particles than the water in the walls round it. So water comes in. An animal cell would swell until it bursts. A plant cell swells until its wall is tight. The wall then squeezes the content, and this pressure pushes water out. The cell takes up less and less, until as much water leaves as enters.

C1 gave the size of the pull on the water a name, the osmotic pressure $\Pi$. At rest the turgor pressure makes up the difference of the osmotic pressures inside and outside:
$$ P = \Pi_{\mathrm{in}} - \Pi_{\mathrm{out}}. $$ {#eq:p1-02-turgor}

In words: the wall has to push as hard as the salts pull. In pure water, where $\Pi_{\mathrm{out}} = 0$, the turgor is as great as it can get.

::: example ex:p1-02-cell-in-three-glasses (One cell in three glasses)
A cell has an osmotic pressure of \qty{0.6}{MPa} inside, a round value chosen for this example. Say that it hardly changes when a little water goes in or out.

In pure water, $P = \qty{0.6}{MPa} - 0 = \qty{0.6}{MPa}$.

In a thin sugar solution with \qty{0.2}{MPa}, $P = \qty{0.6}{MPa} - \qty{0.2}{MPa} = \qty{0.4}{MPa}$. The cell is softer.

In a solution with \qty{0.6}{MPa}, $P = 0$. The wall is slack. In a stronger one the cell shrinks away from the wall.
:::

A megapascal is the pressure of ten times the air at sea level. How does a leaf compare with a tyre? The tyre of a car is filled to something like \qty{0.22}{MPa} above the air; look at the label inside the door of a car for the right value. Léna Beauzamy and co-workers collected measurements for plants, and @fig:p1-02-probe shows how the best of them are made. They range up to \qty{2}{MPa} [@beauzamy2014].

| Cells | Turgor pressure in MPa |
| --- | --- |
| leaf of *Arabidopsis thaliana* | 0.18 |
| pollen tube of a lily | about 0.21 |
| skin of the root of *Arabidopsis thaliana* | 0.3 to 0.6 |
| stem of a soybean seedling | 0.4 to 0.46 |
| onion | 0.8 to 0.9 |

So a soft leaf can have about the pressure of a tyre, and an onion has about four times as much. That answers your first prediction. Each value belongs to one plant in one state. A leaf at noon has less than the same leaf at dawn.

## The wall has to hold it

If the pressure is so high, why does the cell not burst? A thin skin holds a high pressure when the thing that it wraps is small. Look at a long cell as a pipe with radius $r$, filled with fluid at the pressure $P$, with a wall of thickness $t$.

::: derivation der:p1-02-hoops (How hard the wall is pulled) {lean="none: a balance of two forces on a cut, with the shape taken as an assumption"}
Cut the pipe in two along its length, in your mind. The fluid pushes the halves apart. It pushes on a strip as wide as the pipe, $2r$. For a piece of length $L$ the force is pressure times area, $P \times 2rL$.

Two cut edges of the wall hold the halves together. Each has the area $tL$. Call the pull on each square metre of cut wall $\sigma$. Then the wall holds with $\sigma \times 2tL$. The two forces are equal, so
$$ \sigma_{\mathrm{round}} = \frac{P r}{t}. $$ {#eq:p1-02-round}

Now cut the pipe across. The fluid pushes on a disc with the area $\pi r^2$. The wall holds with a ring of length $2 \pi r$ and thickness $t$. So $P \pi r^2 = \sigma \times 2 \pi r t$, and
$$ \sigma_{\mathrm{along}} = \frac{P r}{2t}. $$ {#eq:p1-02-along}

The wall is pulled twice as hard round the cell as along it.
:::

You have seen the result on a plate. A sausage that is boiled too hot splits along its length and not across. The skin gives way where it is pulled hardest.

::: example ex:p1-02-pull-in-the-wall (The pull in the wall of one cell)
Take $P = \qty{0.5}{MPa}$, $r = \qty{20}{\micro m}$ and $t = \qty{0.2}{\micro m}$. Round the cell the wall is pulled with
$$ \sigma_{\mathrm{round}} = \frac{P r}{t} = \qty{50}{MPa}, $$
and along the cell with 25. What are 50 megapascals? They are 50 newtons on each square millimetre: a bag of \qty{5}{kg} on a thread with a cut of one square millimetre. Cellulose holds that. A soap-thin membrane does not.

A cell with half the radius, the same wall and the same pressure would be pulled half as hard. So small cells get along with thin walls.
:::

Remember the factor of two. It asks an awkward question: if the wall is pulled hardest round the cell, why does a stem grow long and not fat? @sec:growing-by-taking-up-water answers it.

## What happens when a leaf wilts

A leaf hangs, and a glass of water brings it back. @fig:p1-02-wilting-strip shows the four steps.

::: mechanism mech:p1-02-wilting (How a leaf wilts and stands up again)
1. The cells are full. Each is tight and presses on its neighbours. The leaf resists the pull of its own weight.
2. The leaf loses water to dry air faster than it gets water through the stalk. Each cell shrinks a little. The walls slacken, and the pressure falls steeply.
3. The pressure is near zero. The walls no longer push against each other. Rows of cells give way, and the leaf hangs.
4. Water comes again through the stalk. The cells still hold their salts, so water goes in by osmosis. The walls get tight, and the leaf stands.

::: figure fig:p1-02-wilting-strip {fig=p1-02-wilting-strip width=1 alt="Four panels, each with a small leaf at the left and three of its cells at the right. Panel a: the leaf stands, and short arrows in the plump cells push on the walls. Panel b: the leaf bends, and thin blue arrows leave the cells. Panel c: the leaf hangs, and the walls of the cells are wavy. Panel d: the leaf stands again, and thin blue arrows go into the plump cells."}
A leaf loses its stand and gets it back. Left, the leaf. Right, three of its cells. Blue arrows are water, and black arrows are pressure on the wall. This is a drawing, and the shrinking of the cells is drawn too large.
:::
:::

Step 4 has a condition. The membranes must be whole. If a leaf dries too far or freezes, they tear, and the salts run out. Then no water comes back by osmosis. So a hanging leaf may be alive or dead, and a glass of water tells which.

## A small loss, a large fall

The leaf of our first section lost a tenth of its water and all of its stand. A model shows why so little is enough, and @fig:p1-02-pressure-curve draws it.

::: model mod:p1-02-slack (Water lost and pressure left) {lean="none: a straight line taken as an assumption"}
*Assumptions.* The cell starts full, with the turgor $P_0$. Its wall behaves like a spring, so the pressure falls in a straight line as water is lost. It reaches zero when the cell has lost the share $w_0$ of its water. No dissolved substance gets in or out.

*Result.* When the cell has lost the share $w$ of its water, the pressure is
$$ P(w) = P_0 \left( 1 - \frac{w}{w_0} \right) \qquad \text{for } w \le w_0. $$ {#eq:p1-02-slack}
The salts are now in less water, so the osmotic pressure inside rises to
$$ \Pi_{\mathrm{in}}(w) = \frac{\Pi_0}{1 - w}. $$ {#eq:p1-02-crowded}

*Where it fails.* A real wall gets stiffer the tighter it is, so the true line is bent. The share $w_0$ differs between plants and between leaves of one plant. Cells of one leaf do not all lose water at the same rate.
:::

::: figure fig:p1-02-pressure-curve {fig=p1-02-pressure-curve width=0.9 alt="A graph of pressure in megapascals against the share of water lost, from 0 to 10 percent. A line labelled turgor pressure falls straight from 0.6 to 0. A dashed line labelled osmotic pressure inside rises slowly from 0.6 to 0.67."}
The model of @mod:p1-02-slack with chosen values: turgor \qty{0.6}{MPa} when full, and slack after a loss of 10 percent. The turgor falls to nothing while the osmotic pressure hardly changes.
:::

Take a turgor and an osmotic pressure of \qty{0.6}{MPa} in the full cell, and $w_0 = 0.10$, as in the figure. After a loss of 5 percent the bracket in @eq:p1-02-slack is $1 - 0.05/0.10 = 0.5$. So half the pressure is gone with a twentieth of the water, and \qty{0.30}{MPa} are left. At 10 percent nothing is left, while the osmotic pressure has risen only to $0.60/0.90 = 0.67$ megapascals. The stand of a leaf hangs on the stretch of its walls and hardly on the strength of its juice.

## How do we know? A needle in a cell

::: evidence ev:p1-02-probe (Is the pressure there, or is it only calculated?)
*Question.* @eq:p1-02-turgor gives a pressure from salts. Does a living cell have this pressure?

*Method.* Dieter Hüsken, Ernst Steudle and Ulrich Zimmermann drew a glass tube out to a fine open tip, filled it with oil and joined it to a pressure gauge. They pushed the tip into one cell of the fruit of a pepper. The sap of the cell drove the oil back. They then raised the pressure in the oil until the border of oil and sap was back at the tip, and they read the gauge [@husken1978].

*Control.* With the border held at the tip, the cell loses no sap to the tube, so the needle does not let the pressure down. An independent check came later. Hiroshi Nonami and Ernst-Detlef Schulze measured the pressure and the salts in single cells of *Tradescantia virginiana*. The sum agreed with a method that needs no needle [@nonami1989].

*Result.* The pressure is there. The gauge read it to better than \qty{0.005}{MPa}, and it followed when water went in or out.

*Rules out.* That a leaf is stiff only because its walls are stiff, as a dry reed is.

*Open.* The tip is a few micrometres wide, so the smallest cells cannot be measured in this way. And any needle wounds the cell. For pollen tubes of a lily two methods gave 0.21 and \qty{0.79}{MPa} [@beauzamy2014]. The exercises ask why.
:::

::: figure fig:p1-02-probe {fig=p1-02-probe width=1 alt="Two panels. In each the tip of a fine glass tube is inside a plant cell. Panel a: the border between the yellow oil and the blue sap lies far back in the tube. Panel b: a piston has pushed the border back to the tip, and a gauge shows the pressure."}
The pressure probe. (a) The sap of the cell pushes the oil back into the tube. (b) The piston brings the border back to the tip. Now the pressure in the oil equals the pressure in the cell, and the gauge shows it. A drawing, not to scale.
:::

A plant has other means to stand: wood, strings and hollow tubes, which come in Chapters 3 and 6. Without them turgor holds up lettuce, seedlings, petals and the soft tips of shoots. Volume P2 puts salts and pressure into one quantity, the [[water-potential>]].

## Try it: the droop of a strip

::: lab lab:p1-02-droop-of-a-strip (The droop of a strip of celery) {kind=home kit=kitchen hazard=1 minutes=120 days=1 replicates=5 people=none organisms="apium-graveolens" control="five strips from the same stalks in plain water for the same time"}
*Question.* Does a stalk lose its stiffness when salt water draws water out of it, and does it get it back?

*Your prediction.* Write down by how many centimetres the tip of a strip will hang after an hour in salt water, and after an hour in plain water.

::: safety
Cut on a board, away from your fingers, and let nobody run about in the kitchen. Children cut with an adult beside them. Wipe up spilled water at once. Nothing from this lab is eaten.
:::

*You need.* Three fresh stalks of celery, a knife and a board, a ruler, two flat dishes, kitchen salt, a teaspoon, a heavy book, tape, and a clock.

*Steps.*

1. Cut ten strips along the stalks, each \qty{12}{cm} long, \qty{1}{cm} wide and as thick as the stalk gives. Make them as alike as you can.
2. Mark a line at \qty{4}{cm} on each strip. Number the strips 1 to 10 with bits of tape.
3. Lay strip 1 on the table with the mark at the edge, so that \qty{8}{cm} stand out. Put the book on the short end. Measure how far the tip hangs below the table top. Do this with all ten.
4. Draw lots: five strips go into dish A and five into dish B.
5. Fill dish A with half a litre of tap water in which you have dissolved \qty{15}{g} of salt, two and a half level teaspoons.
6. *The control.* Fill dish B with half a litre of the same tap water without salt.
7. Wait for an hour. Dry the strips with a cloth and measure the droop of all ten again. Let a friend measure who does not know which dish a strip comes from.
8. Put the five salted strips into fresh plain water for another hour and measure once more.

*From droop to an answer.* For each strip take the droop after minus the droop before. Write the five changes of A and the five of B in two columns, and mark them on one line of numbers. Do the two groups overlap? Then see how much of the droop went away in step 8.

*What could be wrong.* A strip with many strings is stiffer than one with few, and the lots spread this over both dishes. Lay each strip with the same side up. The salt may also have harmed the membranes. Then the strips stay limp in step 8.

*Afterwards.* The strips go to the compost or into the bin for kitchen waste, and not onto a plate. Pour the salt water down the sink and not on a flower bed.
:::

::: check chk:p1-02-half-and-half
A cell with $\Pi_{\mathrm{in}} = \qty{0.9}{MPa}$ lies in a solution with \qty{0.35}{MPa} and has come to rest. How great is its turgor pressure?
:::

::: check chk:p1-02-frozen-lettuce
A lettuce leaf was frozen and thawed. It hangs, and it does not stand up in water. What has it lost: the walls, the salts or the water?
:::
