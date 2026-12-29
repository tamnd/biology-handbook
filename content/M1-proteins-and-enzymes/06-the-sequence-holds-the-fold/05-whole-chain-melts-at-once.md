---
title: The whole chain melts at once
---

Take a bar of chocolate and a block of ice, and warm both slowly. The chocolate gets soft, then softer, then runs. The ice stays hard at one degree below zero and is water at one degree above. Which of the two is a protein like?

You can watch it with light. Ribonuclease has six side chains of tyrosine, and each has a ring that takes up ultraviolet light. How much depends a little on whether the ring lies in the protein or in water. So warm the solution slowly in a beam of ultraviolet light and write down how much comes through. From 20 to 50 degrees hardly anything happens. Then, within some ten degrees, the signal moves to another level, and after that it is quiet again.

Turn the signal into the share of open chains, and you have the solid curve in @fig:m1-06-melting. Its middle, where half of the chains are open, is the *melting temperature* of the protein. For ribonuclease A at pH 6 it is \qty{62}{°C} [@klink2000].

::: figure fig:m1-06-melting {fig=m1-06-melting width=1 alt="Left: a plot of the share of open chains in percent against temperature from 0 to 80 degrees Celsius. Three S-shaped curves rise from 0 to 100. The dash-dotted one passes 50 percent at about 27 degrees, the dashed one at about 43 and the solid one at 62. Right: two boxes. The upper one, found at 62 °C, holds two compact chains and two open ones. The lower one, not found, holds four chains that are each half folded and half open."}
Melting curves of ribonuclease A, worked out from the measured middle temperature and heat of opening [@klink2000]. Solid: all four bridges. Dashed: without the bridge from 65 to 72. Dash-dotted: without the bridge from 26 to 84. Right: what a drop holds in the middle of the solid curve, and what it does not hold. The chains are made up.
:::

## Half open means half of the chains

At \qty{62}{°C} half of the protein is open. That sentence can mean two things. Perhaps each chain is half open, like a jacket with half of its buttons undone. Or perhaps half of the chains are open altogether and the others still folded. The light sees only the sum. How could you find out?

::: evidence ev:m1-06-two-heats (Does the whole chain melt as one piece?)
*Question.* Does a small protein open bit by bit, or as a single unit?

*Idea.* The heat of opening can be found in two ways. One way is to *weigh* it: warm the solution next to pure buffer and measure how much more heat it takes up in all. Divide by the number of chains, and you have the heat for each mole of chains. The other way is to read it off the *steepness* of the curve. The more heat one unit needs to open, the steeper it melts. This second number is the heat for each mole of whatever opens together.

*Prediction.* If the chain opened in, say, four pieces that know nothing of each other, the second heat would be only a quarter of the first. If the whole chain opens at once, the two are equal.

*Method.* Peter Privalov and co-workers built instruments fine enough for this and measured five small proteins, ribonuclease among them [@privalov1974]. Klink and co-workers did it again later for ribonuclease A and for the four proteins with a missing bridge.

*Control.* Pure buffer in a twin cell. And after cooling, more than 99 percent of the ribonuclease took part again, so nothing was lost by clumping.

*Result.* For ribonuclease A the heat was \qty{476}{kJ/mol}. The heat from the steepness, divided by the heat that was weighed, gave 1.00. For the four proteins without a bridge the ratio lay between 0.96 and 1.05 [@klink2000].

*Rules out.* That the parts of ribonuclease open one after another over a range of temperature. Half-open chains, if there are any, are too few to be seen in this measurement.

*Open.* The method sees what is common, not what is rare. On its way a chain must be half open for a short moment.
:::

A change between two states with hardly anything between them is called a [[two-state-transition>|two-state transition]]. Many small proteins behave like this. In a large protein each folded part may melt by itself.

::: example ex:m1-06-steep-curve (How steep must the curve be?) {}
Ribonuclease A takes up \qty{476}{kJ/mol} when it opens, and its middle lies at \qty{62.1}{°C}. What share is open 5 degrees below the middle?

*Known.* $\Delta H = \qty{476}{kJ/mol}$, $T_\text{half} = \qty{335.2}{K}$. In the middle $\Delta G = 0$. Near the middle, treat $\Delta H$ and $\Delta S$ as constant.

*Step 1.* From $0 = \Delta H - T_\text{half}\,\Delta S$ you get $\Delta S = \Delta H/T_\text{half}$. With $476/335.2 = 1.42$ this is \qty{1.42}{kJ/(mol K)}.

*Step 2.* Five degrees below, $T = \qty{330.2}{K}$, and $476 - 330.2 \times 1.42 = 7.1$. So $\Delta G = \qty{7.1}{kJ/mol}$.

*Step 3.* There $RT = \qty{2.75}{kJ/mol}$, so $K = e^{-7.1/2.75} = 0.076$. The open share is $0.076/1.076 = 0.07$.

*Answer.* 7 percent. The same sum 5 degrees above the middle gives 93 percent.

*Is it sensible?* A unit that takes up only \qty{20}{kJ/mol}, about one hydrogen bond, would go from 47 to 53 percent over the same ten degrees.
:::

So the curve is steep because several hundred kilojoules come as *one* packet: the contacts open together.

## Why the parts hold each other

Why do they open together? Think of a stone arch. While all stones are in place, it is firm. Take one out, and the rest has nothing to lean on. In a protein it goes like this.

1. *One part leaves.* Suppose that a helix swings out. All its contacts with the core are lost, and both oily faces are now wet. The cost is high.
2. *Little is won.* Only this one part has gained its freedom. High cost, small gain: such a state is rare.
3. *The rest follows.* The next part has fewer contacts to lose, and it gains as much freedom as the first. Each further step costs less.
4. *Open.* When all parts are loose, the whole gain in freedom pays for the whole heat. The two ends of the way are good states. The middle is a bad one.

Changes in which many parts go together are called *cooperative*. Chapter 9, Haemoglobin takes turns, uses the same idea for four chains that take up oxygen.

The steepness has a consequence for a warm body. Of a protein that melts at \qty{62}{°C}, more than 99.9 percent of the chains are folded at 45 degrees. One that melts at \qty{43}{°C} has 6 percent of its chains open at 37 degrees. And of one that melts at 27, 98 percent are open. What a small shift of the middle does depends on whether body heat lies on the flat part of the curve or on the steep one.

## Other temperatures of life

Some microbes live in hot springs near the boiling point of water. Abbas Razvi and Martin Scholtz compared many pairs of related proteins, one from an organism of the heat and one from an organism of mild places. In most pairs the protein from the heat had a larger free energy of opening at *all* temperatures [@razvi2006]. No special bond is needed for this. A few contacts more will do, because the margin is small.

And the cold? A protein gets firmer the colder it is only down to a point. The push of water on oil gets weaker in the cold. A nuclease from a staphylococcus, a bacterium, is firmest at about \qty{20}{°C}. It opens when it is warmed. It opens also when it is cooled towards \qty{-7}{°C}, and in both cases as one unit [@griko1988]. For most proteins the cold end lies far below the freezing point of water.

::: check chk:m1-06-half-and-half
At \qty{62}{°C} you take ten molecules of ribonuclease A out of the drop, one after the other. What do you expect to find? What would you find if each chain were half open?
:::

::: check chk:m1-06-fever
A made-up protein has the melting curve of the dashed line in @fig:m1-06-melting. A person has a fever of \qty{40}{°C}. Read off roughly how the open share changes from 37 to 40 degrees.
:::
