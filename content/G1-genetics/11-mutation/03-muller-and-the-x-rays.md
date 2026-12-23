---
title: Muller and the X-rays
---

For a long time mutation seemed beyond reach. It happened, rarely, for no reason anyone could name, and there was no way to make it happen on purpose and so to study it. Hermann Muller changed that in 1927. He showed that a dose of X-rays raises the mutation rate of the fruit fly many times over [@muller1927]. For the first time a mutation could be made to order, counted, and tied to a measured physical cause. A mutation with such a cause is an induced mutation.

::: definition def:g1-11-induced-mutation (Induced mutation)
An **induced mutation** is a mutation caused on purpose, or by a known outside agent, over and above the spontaneous background. Muller's X-rays made induced mutations in flies. The number of induced mutations is the count with the agent present, minus the spontaneous count that would have happened anyway.
:::

The thing that does the inducing has its own name.

::: definition def:g1-11-mutagen (Mutagen)
A **mutagen** is any agent that raises the mutation rate above the spontaneous background. X-rays are a mutagen; so are ultraviolet light, certain chemicals, and some kinds of radiation from the ground and the sky. A mutagen adds induced mutations to the spontaneous ones. It does not choose which gene to change, as @prin:g1-11-undirected says: it raises the rate across the genes alike.
:::

Muller's problem was how to count mutations at all. A new recessive mutation is hidden in the first generation, because the other allele covers it. His answer was a clever fly stock. He bred male flies whose X chromosome had been exposed to X-rays to special females. The females carried a marked X chromosome built so that, in one more cross, any new mutation on the father's X that killed its carrier would show up as a whole missing class of sons. By counting families with no sons of that class, Muller could count new lethal mutations on the X chromosome directly, without having to spot each one by eye. The method turned a rare, hidden event into a clean count.

::: evidence ev:g1-11-muller (Do X-rays raise the mutation rate?)
*Question.* Does a dose of X-rays make more mutations than happen on their own?

*Method.* Muller exposed male fruit flies to X-rays and bred them to females of his marked stock. He counted the families that showed a new lethal mutation on the X chromosome the father passed on, and compared the count with that from unexposed males [@muller1927].

*Control.* Unexposed males of the same stock, bred and counted the same way, gave the spontaneous rate of lethal mutations.

*Result.* The exposed males produced lethal mutations many times more often than the unexposed, a rise of roughly a hundredfold at the high doses he used. The effect was large and plain, not a borderline difference.

*Rules out.* The size of the rise rules out chance and rules out any hidden difference in the stocks. Only the X-rays differed between the two groups, so the X-rays caused the extra mutations.

*Open.* The count shows that X-rays make mutations but not how. The physical path, a ray breaking or altering the DNA, was worked out later.
:::

Muller's result did two things at once. It opened mutation to experiment, and it carried a warning about radiation that reached far outside genetics. He was given the Nobel Prize in 1946, as the harm of radiation to heredity became a public matter. The warning rests on the exact shape of the dose-response, which is the line you must learn to read. @fig:g1-11-muller-dose draws that line.

::: figure fig:g1-11-muller-dose {fig=g1-11-muller-dose width=0.85 alt="A line chart. The horizontal axis is the dose of X-rays, from zero to the right, with no numbers but an arrow and the word dose. The vertical axis is the mutation rate, with an arrow and the words mutation rate. A straight line rises from the lower left to the upper right. It does not start at zero on the vertical axis: it starts a little above zero, at a short tick marked spontaneous rate, which is where the line meets the axis at zero dose. Three dots sit on the line at doses marked one, two and three units, at heights roughly one, two and three steps above the spontaneous start, showing that double the dose gives double the induced rate. A dashed guide shows the line passing straight through, with no flat stretch near the origin, and a label reads no threshold: even a small dose adds some mutations."}
The dose-response line for X-rays, after Muller and his co-workers [@muller1927]. The rate rises in proportion to the dose: double the dose, double the induced rate. The line meets the vertical axis above zero, at the spontaneous rate, because mutations happen even with no X-rays. It has no flat stretch near the origin, so there is no safe threshold. The axis numbers here are a worked illustration of this linear, thresholdless shape.
:::

Three things on that line matter, and each is a skill. First, the line is straight and goes up in proportion: twice the dose gives twice the induced mutations. Second, the line does not start at zero on the rate axis. At zero dose there is still the spontaneous rate, so the line meets the axis above the origin. The induced rate is the height above that start, not the whole height. Third, and most important for public health, the line has no flat part near the origin. There is no threshold dose below which the rate stays at the spontaneous level. Even a small dose adds a small number of mutations. This is why there is no dose of radiation to the whole body that is known to be free of risk to heredity.

::: example ex:g1-11-read-the-line (Reading the dose-response line)
Suppose the line of @fig:g1-11-muller-dose adds $0.2$ per cent to the mutant frequency for each unit of dose, on top of a spontaneous rate of $0.1$ per cent with no X-rays. The total frequency is the spontaneous rate plus the dose times the slope. At 3 units of dose the total is
$$ 0.1 + 0.2 \times 3 = 0.7, $$
so $0.7$ per cent in all, of which the induced part is $0.2 \times 3 = 0.6$ per cent. Double the dose to 6 units and the induced part doubles,
$$ 0.2 \times 6 = 1.2, $$
to $1.2$ per cent, while the spontaneous part stays at $0.1$ per cent. The numbers are a worked illustration; the shape, a straight line that meets the axis above zero, is Muller's result.
:::

::: check chk:g1-11-what-is-mutagen
What is a mutagen, and what is the difference between an induced mutation and a spontaneous one? Can a mutagen choose which gene it changes?
:::

::: check chk:g1-11-double-dose
On a dose-response line like Muller's, you double the dose of X-rays. What happens to the induced part of the mutation rate? What happens to the spontaneous part?
:::

::: check chk:g1-11-no-threshold
The dose-response line meets the rate axis above zero and has no flat stretch near the origin. Explain, from these two facts, why biologists say there is no safe threshold dose and yet mutations still happen with no X-rays at all.
:::
