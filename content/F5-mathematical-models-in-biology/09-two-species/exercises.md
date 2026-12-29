---
title: Exercises
---

"The hares of the example" have $a = 0.8$, $b = 0.04$, $c = 0.5$ and $d = 0.01$, with $x$ in hares per square kilometre, $y$ in lynx per 100 square kilometres and time in years. A pocket calculator is enough for all problems.

::: exercise exr:f5-09-aphids-in-words {level=1 kind=context}
Ladybirds eat aphids on a bean plant. Somebody writes $dx/dt = 0.3 x - 0.1 x y$ and $dy/dt = 0.002 x y - 0.1 y$ for $x$ aphids and $y$ ladybirds on a plant, with time in days.

1. Say each of the four terms in words.
2. Draw the boxes and arrows, with the signs of the dashed arrows.
3. Name two things about a bean plant that the equations leave out.
:::

::: exercise exr:f5-09-two-steps {level=1 kind=computation}
Start the hares of the example at 60 hares and 25 lynx. Follow both by hand for one year, in two steps of half a year.
:::

::: exercise exr:f5-09-aphid-rest {level=1 kind=computation}
Use the equations of the aphids and ladybirds from the first problem.

1. At which two numbers do they rest?
2. How long is one turn of a small loop?
:::

::: exercise exr:f5-09-read-the-plane {level=1 kind=context}
The hares of the example rest at 50 hares and 20 lynx. Say for each state which numbers rise and which fall: (a) 80 hares, 10 lynx; (b) 80 hares, 30 lynx; (c) 20 hares, 30 lynx; (d) 50 hares, 30 lynx.
:::

::: exercise exr:f5-09-fiume-means {level=1 kind=data}
In Fiume the share of sharks and rays was 21.4, 22.1, 21.2 and 36.4 percent in 1915 to 1918. In 1920 to 1923 it was 16.0, 15.9, 14.8 and 10.7 percent.

1. Find both means and their ratio.
2. One year weighs heavily in the first mean. What is the mean without it?
3. Give one cause for a change of the share that has nothing to do with the number of sharks in the sea.
:::

::: exercise exr:f5-09-lynx-peaks {level=1 kind=data}
The lynx furs peaked in 1847, 1856, 1867, 1876, 1886, 1895, 1905, 1914 and 1926.

1. Find the eight distances, their mean, the shortest and the longest.
2. Which feature of these numbers can the simplest model not have?
:::

::: exercise exr:f5-09-spray {level=2 kind=context}
A gardener sprays the bean plants of the first problem. The spray kills aphids and ladybirds at the same rate per head, 0.1 per day.

1. Predict in words what happens to the two averages.
2. Work out both, before and with the spray.
3. The gardener sees few aphids on the day after the spray and is content. Why does this not contradict you?
:::

::: exercise exr:f5-09-same-loop {level=2 kind=computation}
For the hares of the example, work out $V$ at (100, 20), at (50, 35.1), at (50, 15) and at (20.3, 20), to three decimals. Which three states can lie on one loop? Does the fourth lie on a larger or a smaller loop?
:::

::: exercise exr:f5-09-one-species {level=2 kind=derivation}
1. Put $y = 0$ into @eq:f5-09-prey and $x = 0$ into @eq:f5-09-hunter. Solve both, with the start $x_0$ or $y_0$.
2. How long does it take until half of the lynx of the example are dead, with no hares?
3. Why does @prop:f5-09-conserved leave out these two cases?
:::

::: exercise exr:f5-09-long-lived {level=2 kind=derivation}
In one forest the lynx live twice as long as in the example, so $c$ is 0.25 per year.

1. By what factor does the time of a small turn change?
2. What happens to the two resting numbers?
3. Say in words why hunters that live longer leave fewer prey.
:::

::: exercise exr:f5-09-taps {level=2 kind=computation}
For a person who taps for discs, let $b = 0.1$ and let each disc that is found cost $h = 0.02$ minutes.

1. How many discs are found in a minute with 10, 100 and 1,000 discs on the table?
2. What is the ceiling?
3. From these three numbers of finds, how could you tell that the person was not searching blindly for the same share each time?
:::

::: exercise exr:f5-09-design-a-push {level=2 kind=context}
You have twelve tanks with plankton hunters and their algae. They swing. Plan an experiment that decides between a neutral ring and a limit cycle. Say what you change, what the control is, what you measure, for how long, and what result would refute each idea.
:::

::: exercise exr:f5-09-full-rest {level=3 kind=derivation}
In @eq:f5-09-both the hunters get full.

1. Show that the prey rest at $x^* = c/(d - c b h)$, and that such a point exists only for $d > c b h$. What does the condition say about a hunter?
2. Find $y^*$ in terms of $x^*$ and $K$.
3. Work out both for the hares of the example with $h = 0.25$ and $K = 200$.
:::

::: exercise exr:f5-09-mean-meals {level=3 kind=derivation}
For the simplest pair, let a bar stand for the mean over one turn.

1. Add up @eq:f5-09-prey over one turn and show that $a \bar{x} = b \, \overline{x y}$.
2. Conclude that $\overline{x y} = \bar{x} \, \bar{y}$. Is that true for any two numbers that change?
3. Do the hunters eat more per year on a large loop than on a small one?
:::

::: exercise exr:f5-09-a-tie {level=3 kind=computation}
In a second experiment Gause gave half as much food and measured volume in place of number. The levels were $K_1 = 105$ for *P. aurelia* and $K_2 = 64$ for *P. caudatum*, and the rates 1.124 and 0.794 per day. Gause took $\alpha = 1.64$ and $\beta = 0.61$ [@gause1934].

1. Compare $\alpha K_2$ with $K_1$, and $\beta K_1$ with $K_2$. What do the equations say?
2. In the tubes *P. aurelia* won. Each day a tenth of the liquid was taken away. Add a loss $m = 0.1$ per day to both equations, and show that each $K$ becomes $K(1 - m/r)$.
3. Compare again. Why does the loss help the kind that grows faster?
:::
