---
title: An eye in small steps
---

A limpet sits on a rock by the sea, under its shell like a small tent. A gull flies over, and its shadow falls on the limpet. The limpet pulls its shell down. It has seen the shadow, with eyes that have no lens and make no picture.

People have long used the eye as an argument against evolution. What use, they ask, is half an eye? Darwin saw the difficulty himself. He answered with a condition that can be tested. If a row of small steps leads from a plain eye to a perfect one, and each step is useful to its owner, then selection can walk along the row [@darwin1859]. So the task is to find the steps, and to test the use of each.

## Five eyes of living molluscs

Molluscs are the snails, mussels, squids and their relatives. No other group shows so many kinds of eye [@serb2008]. @fig:e1-14-mollusc-eyes puts five of them side by side.

::: figure fig:e1-14-mollusc-eyes {fig=e1-14-mollusc-eyes width=1 alt="Five eyes cut through the middle, side by side, all drawn at the same size. In each, a coloured layer of light-sensitive cells lies on a dark layer. Limpet: a nearly flat patch. Abalone: a pit with a narrower mouth. Nautilus: a large round chamber with a small hole and no lens. Sea snail: a closed chamber with a round lens inside. Octopus: a round eye with a lens, an iris in front of it, and the layer of cells at the back. Words below say what each one can do: light or dark, rough direction, a dim picture, a rough picture, and a sharp picture."}
Eyes of five living molluscs, cut through the middle. They are sketches and not to the same scale. The layer of light-sensitive cells is drawn in colour. The five animals are neighbours in time and not a row of ancestors.
:::

- *A limpet* has a nearly flat patch of cells that feel light, with dark pigment behind them. It tells light from dark.
- *An abalone* has a pit. In the ones that were measured the pit is \qty{1}{mm} long and its opening \qty{0.2}{mm} wide [@land1992]. Light from the left falls on the right wall. So the animal can tell where light comes from.
- *Nautilus*, a relative of the octopus with a coiled shell, has a large eye with a small hole. The hole can change from \qty{0.4}{mm} to \qty{2.8}{mm} in width. It makes a dim picture, as a box with a pinhole does [@land1992].
- *Some sea snails* have a closed eye with a round lens. The picture is brighter, and it is a little sharper.
- *An octopus* has a lens that focuses, and an iris that sets the opening. Its picture is sharp and bright.

Every one of these animals lives with its eye today. So each stage works.

Now read the warning in the caption again. These five are cousins, and none descends from another. The row shows which eyes *can* work. It does not show which eyes the ancestors of the octopus had. *Nautilus* makes the point. Its genome suggests that its ancestors lost some of the genes for a more complex eye [@zhang2021]. If that is right, its plain eye is a later form and not an old one.

## Why each step helps

Take the pit. Its opening has a width, and the cells lie at some distance behind it. A point of light makes a patch of light on the cells. The angle that this patch covers is the blur of the eye. For small angles, the blur is the width divided by the distance.

::: example ex:e1-14-blur (How sharp is an eye without a lens?)
*Step 1. The abalone.* Width \qty{0.2}{mm}, distance \qty{1}{mm}: $0.2 / 1 = 0.2$. This is an angle in radians. One radian is about 57.3 degrees, so the blur is $0.2 \times 57.3 \approx 11$ degrees. Your fist at the end of your arm covers about that angle.

*Step 2. Nautilus with a small hole.* Its eye is almost \qty{10}{mm} across. With a hole of \qty{0.4}{mm} the blur is $0.4 / 10 = 0.04$, which is $0.04 \times 57.3 \approx 2.3$ degrees.

*Step 3. Nautilus with a wide hole.* With \qty{2.8}{mm} it is $2.8 / 10 = 0.28$, or $0.28 \times 57.3 \approx 16$ degrees.

*Step 4. The price.* The wide hole lets in $(2.8 / 0.4)^2 = 49$ times as much light.

*Conclusion.* A smaller hole gives a sharper picture and a darker one. An eye without a lens cannot have both.
:::

So each small step from the patch to a deeper pit, or to a narrower opening, gains a little sharpness. But the narrow hole wastes light. Now even a weak lens helps, because it gathers light from a wide opening into a small spot.

You can test this with a shoe box.

::: lab lab:e1-14-box-eye (An eye from a shoe box) {kind=home kit=kitchen hazard=1 adult=true minutes=60 days=1 replicates=5 people=self control="the box with its front fully open, which stands for a flat patch of cells"}
*Question.* How does the size of the opening change the picture inside an eye without a lens?

*Your prediction.* Two small lamps stand side by side. You bring them closer until their two spots of light on the screen melt into one. For which opening can the lamps be closest: \qty{3}{cm}, \qty{1}{cm} or \qty{3}{mm}? Write down your order.

::: safety
Never point the box at the Sun, and never use a laser. Use two small lamps with batteries, such as bicycle lamps, and do not stare into them. An adult cuts the box. Clear the floor before you make the room dark.
:::

*What you need.* A shoe box about \qty{30}{cm} long, baking paper, dark card, tape, scissors, a ruler, two equal small lamps.

*Steps.*

1. Cut a window in one short side and tape baking paper over it. This is the screen. Cut the other short side out.
2. Make three cards for the open side, with round holes of \qty{3}{cm}, \qty{1}{cm} and \qty{3}{mm}.
3. Put the two lamps on a table, \qty{50}{cm} apart. Make the room dark. Stand the box \qty{150}{cm} away, with its open side to the lamps.
4. *Control.* Look at the screen with no card. Can you see two spots?
5. Put in the first card. A helper moves the lamps together until you no longer see two spots. Measure the distance between the lamps.
6. Do this five times for each card, in a mixed order. The helper does not say which card is in.
7. Note also how bright the screen is: bright, dim or hardly visible.

*What to write down.* Five distances and one word for each card, and the mean of the five.

*What it can and cannot show.* It can show that a smaller opening separates the lamps better and gives less light. It says nothing about how any real eye arose. No one has yet done this lab with exactly this kit, so tell us if a step fails.
:::

## How long would it take?

In 1994 Dan-Eric Nilsson and Susanne Pelger asked whether there was enough time. They built a model on paper and made each choice so that the answer came out too long and not too short [@nilsson1994].

::: model mod:e1-14-eye-steps (From a flat patch to an eye with a lens) {lean="none: a chain of assumptions about eyes, with numbers from its source"}
*Assumptions.* The start is a flat patch: a clear layer, a layer of light-sensitive cells and a dark layer. The patch keeps its width. In each step one length, or the light-bending strength of the lens, changes by 1 percent. Every step must make the picture sharper. The steps come one after the other and never at the same time.

*Result.* First the patch sinks in until the pit is as far down as it is wide. Then its opening narrows, and a lens forms in it. The whole way takes 1829 steps of 1 percent.

*Where it fails.* The model says nothing about the origin of the light-sensitive cells. It leaves out the nerves and the brain. It shows that a path exists, and not that any animal took it.
:::

So the answer to the third question of your prediction is about 2000 steps. That may seem few. But steps multiply, and the product $1.01^{1829}$ is about 80 million.

How many generations do these steps take? The authors used a rule that you know from Chapter 6: the response to selection is the inherited part of the difference between the selected parents and all others.

::: example ex:e1-14-eye-time (The time for 1829 steps)
*Step 1. The change in one generation.* Nilsson and Pelger took small numbers. One half of the variation is inherited, 0.50. The strength of selection is 0.01. The spread of the trait is 1 percent of its mean, 0.01. The change in a generation is the product:

$$ 0.50 \times 0.01 \times 0.01 = 0.00005. $$

*Step 2. The total change.* It is $1.01^{1829}$, about 80 million.

*Step 3. The number of generations.* We look for how often we must multiply by 1.00005 to get the same product. Logarithms give

$$ \frac{1829 \times \log 1.01}{\log 1.00005} \approx 364{,}000. $$

*Conclusion.* With one generation in a year, this is less than 400,000 years. The first eyes in the fossil record are more than 500 million years old, so there was time for it many times over.
:::

Be careful with this number. It is often quoted as "an eye takes 400,000 years". The paper does not say that. It says: *if* these assumptions hold, time is not the obstacle. And the number depends on the numbers that went in. With a selection ten times weaker the time is ten times longer, and it is still short beside 500 million years.

What have we seen, then? *Seen:* living animals with eyes of many kinds, each in use. *Calculated:* a path of small steps on which each step gives a sharper picture. *Inferred:* that such steps led to the eyes of today. *Open:* which steps were taken in which line, and what genes changed.

::: check chk:e1-14-half-an-eye
Someone asks: "What use is half an eye?" Answer with two of the five molluscs.
:::

::: check chk:e1-14-ten-times-weaker
In the example, let only one tenth of the variation be inherited, and not one half. How many generations does the model then need?
:::

::: check chk:e1-14-what-is-left-out
Name two things that the model of Nilsson and Pelger leaves out. Does each of them make the real time longer or shorter, or can you not tell?
:::
