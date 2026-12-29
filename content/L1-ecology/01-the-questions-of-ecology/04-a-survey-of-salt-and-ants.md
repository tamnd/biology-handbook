---
title: A survey of salt and ants
---

A plastic tube lies on the floor of a rain forest in Peru. It is half filled with cotton wool, and the cotton is soaked with salt water. One metre farther lies a tube with sugar water, then one with plain water, and so on in a line. After an hour a researcher picks up the tubes and counts how many hold ants.

Why should an ant care about salt? An animal needs sodium to keep its cells filled with the right amount of water and to run its nerves. Plants hold little of it, so an animal that lives on plants, or a decomposer that lives on dead leaves, can run short [@kaspari2008]. Carnivores eat animals, which hold more. On much of the land the sodium comes from the sea. Drops of spray dry in the wind, and rain carries the salt down, less and less the farther inland you go.

This gives a chain of ideas that ends in something you can see. Far from the sea there is less sodium. So ants inland should be shorter of it. So they should come to salt more often. If they do not, one link of the chain is wrong.

## Seventeen communities

In 2008 Michael Kaspari, Stephen Yanoviak and Robert Dudley published a survey of 17 ant communities, from the coast of Florida to the forests of Peru [@kaspari2008]. The nearest was 4 km from the sea and the farthest 2,757 km. At each they laid tubes with plain water, with sugar at several strengths and with salt at several strengths, one metre apart in random order. The use of a bait is the percentage of its tubes that held ants, less the percentage for plain water.

That last step is the control. Ants also come to water when they are thirsty. Only what goes beyond water counts for salt.

@fig:l1-01-salt-survey shows the result. The authors drew a line through the highest use of salt in each community:
$$ y = 3.8\, x^{0.25} $$ {#eq:l1-01-salt-line}
Here $x$ is the distance from the sea in kilometres, and $y$ is the highest use of salt, in percent of the tubes. A power of 0.25 is a square root of a square root, so you can fill in the table with any calculator.

| Distance $x$ | Square root | Square root again | Times 3.8 |
| --- | --- | --- | --- |
| 1 km | 1 | 1 | 3.8 percent |
| 16 km | 4 | 2 | 7.6 percent |
| 256 km | 16 | 4 | 15 percent |
| 2,757 km | 52.5 | 7.25 | 28 percent |

Each time the distance is 16 times as large, the use of salt doubles. From the nearest place to the farthest it rises about five times. So the second question of your prediction has the answer "inland".

::: figure fig:l1-01-salt-survey {fig=l1-01-salt-survey width=1 alt="A graph with the distance from the sea along the bottom, from 1 to 5,000 kilometres, and the highest use of salt up the side, from 0 to 30 percent. One curve rises from about 5 percent at 4 kilometres to about 28 percent at 2,757 kilometres. Below the curve, small marks show the distances of the 17 communities: two at 4 kilometres, four between 30 and 76, seven between 389 and 676, and four between 1,920 and 2,757, marked Peru."}
Salt baits and the distance from the sea. The line is the one that the authors fitted to 17 communities. The marks below show the distances of the communities: the filled ones are the four in Peru, and the two nearest to the sea are in Florida. The paper prints the use of salt in each only as a graph, so it is not drawn here. Each step along the bottom multiplies the distance. Distances from @kaspari2008.
:::

One more fact fits the idea. Ants that live on plants and on many foods used salt far more often, compared with sugar, than ants that hunt. The ratio of salt to sugar was 8.7 for the first group and 1.5 for the second.

## What the line does not say

The line explains 35 percent of the differences between the places: that is what $r^2 = 0.35$ says [@kaspari2008]. The other 65 percent come from something else. The authors name some of it: soil, groundwater, the kinds of ants, few tubes in some places.

There is a harder problem. Look at the marks in the figure. All four places that are more than 1,000 km inland lie in the rain forest of Peru. Both places nearer than 10 km lie in Florida. So "far from the sea" and "in Peru" are almost the same thing in this survey. Peru differs from Florida in rain, in warmth through the year, in the kinds of ants and in a hundred other ways. Distance has a [[lurking-variable]], and the survey cannot take it away.

This is the nature of a survey. You see a pattern over a large extent, in real places, and no other study can show you that. But you did not choose which place is far from the sea. The places brought all their other differences with them. So a survey shows that a cause may be at work, and it cannot say which of the things that differ together it is.

A later survey shows how much this matters. In 2020 Kaspari, Ellen Welti and Kirsten de Beurs reported on 53 grasslands of North America over 16 degrees of latitude [@kaspari2020]. Ants used more salt where the *plants* held less sodium. But the use of salt did not follow the sodium in the *soil*. The first half agrees with the idea of 2008. The second half warns you: a map of salt in the ground is not a map of salt in the food. What you want now is a place where the salt changes and nothing else does.

::: check chk:l1-01-why-water
Why did the researchers subtract the use of plain water? Think of a dry week at one place and a wet week at another.
:::
