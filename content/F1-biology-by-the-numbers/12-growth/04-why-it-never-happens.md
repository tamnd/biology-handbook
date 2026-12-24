---
title: Why it never happens
---

No bacterium has ever grown to the mass of the Earth, and none ever will. The arithmetic of @sec:the-132-doublings is right, and yet the world never lets it run. The reason is not one reason but a wall of them, and they all arrive long before the 132nd doubling. This section names them and puts numbers on the one that bites first.

The first limit is food. To make a kilogram of bacteria you need about a kilogram of food, carbon and nitrogen and the rest, built into new cells. To make $6 \times 10^{24}$ kilograms of bacteria, the mass of the Earth, you would need about that mass of food. There is nowhere near that much. All the living matter on Earth together holds about $5 \times 10^{14}$ kilograms of carbon, and even the whole ocean and air and crust could not be turned into food for cells. The growing clump eats its surroundings bare within the first day and then cannot add another cell, because there is nothing left to build one from.

::: estimate est:f1-12-flask (How many doublings before a flask runs out?)
A dense culture of *E. coli* holds about $10^{9}$ cells in each millilitre before it stops growing. A one-litre flask is $\qty{1000}{mL}$, so it holds about

$$ 10^{9} \text{ cells/mL} \times \qty{1000}{mL} = 10^{12} \text{ cells} $$

when it is full. Starting from one cell, the number of doublings to reach $10^{12}$ is $n = \log_2 10^{12} \approx 40$, because $2^{40} \approx 10^{12}$. So a flask of rich food carries a single cell through only about 40 doublings, not 132, and then the food runs out and growth stops. Forty doublings is about 13 hours at 20 minutes each, a single overnight.
:::

The second limit is waste. A growing culture does not only take food in, it puts waste out: acids, carbon dioxide, and heat. The acids lower the pH until the cells can no longer work, the carbon dioxide and other products build up, and in a packed culture the heat of all that chemistry has nowhere to go. A cell in a crowd is poisoned by its neighbours and by itself. Long before the food is gone, the broth has turned sour enough to halt growth.

The third limit is space and supply. Chapter 7 showed that a cell lives by its surface, taking in food and passing out waste across it, and Chapter 8 showed that diffusion carries molecules fast only across tiny distances. Pack cells densely and each one sits in a shell of stale, stripped liquid that fresh food cannot reach fast enough. The clump may have food at its edge and starve at its centre. A ball of cells the size of a pea is already too thick for diffusion to feed its middle, which is why real colonies stay thin or hollow.

So the true curve of growth is not the runaway rise of the opening question. It has three acts. First a free rise, when food is plentiful and the cells double on their fastest schedule, which on a logarithmic axis is the straight climb of @sec:what-doubling-means. Then a bend, as food thins and waste gathers and the doublings come slower and slower. Then a flat top, when births balance deaths and the number holds steady at the most the flask can carry. This number, the ceiling set by food and room, is the carrying capacity. Growth that rises freely and then levels off at a ceiling is [[logistic-growth>]], and its S-shaped curve is one of the most common shapes in all of biology.

::: figure fig:f1-12-logistic-vs-exponential {fig=f1-12-logistic-vs-exponential width=0.85 alt="A chart of number of cells against time, with two curves from the same start at the bottom left. One curve, labelled exponential, the paper answer, rises ever more steeply and runs off the top of the chart. The other curve, labelled logistic, the real culture, follows the first closely at the start, then bends over and flattens into a level line near the top, marked carrying capacity with a dashed horizontal line. An arrow marks where the two curves part, labelled food runs short, waste builds up. The picture shows that real growth tracks the runaway curve only at the start and then levels off at a ceiling set by food and room."}
Two curves from one start. The steep one is the exponential answer of the opening question, which runs off the chart. The S-shaped one is a real culture: it tracks the exponential rise at first, while food is plentiful, then bends and flattens at the carrying capacity, the ceiling set by food, waste and room. Real growth is logistic, not exponential, once the limits bite.
:::

Verhulst drew this curve in 1838 as an answer to Malthus [@verhulst1838]. Malthus saw only the free rise and the hunger it must bring; Verhulst added the ceiling, the point where a population stops growing because its world is full. Both were right about their half. The free rise is real and fast, as @sec:the-132-doublings showed. The ceiling is real too, and it always comes. The lesson for reading any growth, of cells, of people, of anything that multiplies, is to ask which half you are looking at: the early rise, where doubling rules and the future looks limitless, or the later bend, where the limit has begun to bite.

::: check chk:f1-12-why-not
Name the three limits that stop a bacterium growing to the mass of the Earth. Which one can you put a clear number on, and at about how many doublings does a one-litre flask run out?
:::

::: check chk:f1-12-logistic
Describe the three acts of real growth in a flask. What is the carrying capacity, and how does the logistic curve differ from the exponential curve of the opening question?
:::
