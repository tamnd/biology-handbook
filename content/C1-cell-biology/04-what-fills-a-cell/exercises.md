---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Write the numbers with their units, and ask of each result: can this be true of a living cell? Take a cell of *E. coli* as \qty{1}{\micro m^3} and \qty{1}{pg}, 70 percent water, unless a problem says otherwise. Use $N_A = \qty{6.0e23}{1/mol}$.

::: exercise exr:soup {level=1 kind=context}
A friend says: "A cell is just weak soup, mostly water with a little stuff floating in it." Answer in three sentences. Say what is right, say what is wrong, and give one number that settles it.
:::

::: exercise exr:count-water {level=1 kind=computation}
A cell has a volume of \qty{1}{\micro m^3} and is 70 percent water by mass, with a wet mass of \qty{1}{pg}.

1. What is the mass of water in the cell, in grams?
2. One mole of water is \qty{18}{g}. How many water molecules are in the cell?
3. Is this closer to the number of people on Earth, or to the number of stars in the Milky Way?
:::

::: exercise exr:read-chart {level=1 kind=data}
Use the dry-mass chart of @fig:c1-04-dry-mass-shares.

1. Which single part is more than half of the dry mass?
2. Add the shares of protein, RNA and DNA. What fraction of the dry mass is these three?
3. A friend expects DNA to be the largest part, because it holds the plan. What is its share, and what does this tell you about the link between importance and mass?
:::

::: exercise exr:dry-a-fruit {level=1 kind=context}
You want to know whether an apple has more water than a potato. Plan the measurement with the method of @lab:potato-water. Say what you keep the same, how you know when each is dry, and why you need more than one apple and one potato to answer the question well.
:::

::: exercise exr:count-potassium {level=2 kind=computation}
Potassium inside a cell is about \qty{0.2}{mol/L}.

1. How many potassium ions are in a cell of \qty{1e-15}{L}?
2. A sea water sample of the same volume has sodium at about \qty{0.5}{mol/L}. How many sodium ions is that? What does the cell do to keep its own sodium far below this?
3. Why is the count of ions so much larger than the count of proteins, when the ions are a smaller share of the dry mass?
:::

::: exercise exr:count-protein {level=2 kind=computation}
The dry mass of the cell is \qty{0.3}{pg}, and protein is 55 percent of it. Take a mean protein mass of \qty{30000}{g/mol}.

1. What is the mass of protein in the cell?
2. How many protein molecules is this?
3. The cell makes about 4,000 different kinds of protein. On average, how many copies of each kind are there? Name one reason the true spread is wide.
:::

::: exercise exr:spacing {level=2 kind=estimation}
A cell of \qty{1}{\micro m^3} holds about 3 million proteins.

1. What volume does each protein have to itself, on average?
2. Take the cube root to find the spacing from one protein to the next, in nanometres.
3. A middling protein is about \qty{5}{nm} across. Compare the spacing with the size. What does this say about how crowded the cell is?
:::

::: exercise exr:charge-books {level=2 kind=context}
Inside a cell the positive charge is mostly potassium, and chloride is low.

1. The cell as a whole is not charged. What must be true of the positive and negative charge inside?
2. Chloride does not balance the potassium here. Name the two things that do.
3. A student says that this breaks the rule that charge must balance. Put the student right in one sentence.
:::

::: exercise exr:crowding-plan {level=2 kind=context}
A reaction joins two proteins into a pair. In a clean test tube it is slow. You think crowding would speed it up.

1. From @prin:crowding, why might crowding help a reaction that joins two things into one?
2. Plan a test in the tube: what do you add, what do you keep the same, and what is your control?
3. What result would make you give up the idea that crowding helps?
:::

::: exercise exr:drying-curves {level=2 kind=data}
@fig:c1-04-exr-drying shows the mass of a potato slice and an apple slice as they dry, each as a share of its own fresh mass. The numbers are made up for this problem.

1. Read the flat value that each curve reaches. What is the water share of each food?
2. Which food has more water? By how many points of a percent?
3. The potato curve flattens on day 3 and the apple curve on day 4. Give one reason an apple might take longer to dry.
4. A third curve falls below its flat value on day 5 and keeps going. What has gone wrong, and how would the control of @lab:potato-water catch it?
:::

::: figure fig:c1-04-exr-drying {fig=c1-04-exr-drying width=0.65 alt="A graph with time in days across and mass as a share of fresh mass, from 0 to 100 percent, up. Two curves fall from 100 percent and flatten. The potato curve flattens at about 21 percent on day 3. The apple curve flattens lower, at about 15 percent, on day 4."}
Mass against time for a drying potato slice and apple slice, each as a share of its own fresh mass, in @exr:drying-curves.
:::

::: exercise exr:by-mass-by-count {level=3 kind=derivation}
A cell holds water molecules of mass \qty{18}{g/mol} and proteins of mass \qty{30000}{g/mol}. Let there be $N_w$ water molecules and $N_p$ proteins.

1. Write the ratio of the water mass to the protein mass in terms of the counts and the two molar masses.
2. In a real cell the water is about 70 percent of the wet mass and protein about 17 percent. Use this to find the ratio $N_w / N_p$.
3. Explain in words why the water can win on count by this factor while losing on mass.
:::

::: exercise exr:census-from-data {level=3 kind=data}
Open the data set `ecoli-contents`.

1. For each row that gives a concentration, work out the count in a cell of \qty{1e-15}{L}. Do your potassium and glutamate counts match @sec:counting-the-molecules?
2. Draw the counts on a scale that climbs by factors of ten. Which three kinds are most common by count?
3. Draw the dry-mass shares as a bar. Which three kinds are largest by mass? Compare the two lists and say why they differ.
:::

::: exercise exr:excluded-room {level=3 kind=estimation}
Macromolecules fill about 25 percent of the volume of the cytosol. Think of a small molecule that must find a partner somewhere in the free space.

1. If a quarter of the room is blocked, the free space is three quarters of the volume. By about what factor does blocking a quarter of the room raise the concentration of everything in the space that is left?
2. A real cell raises reaction rates by more than this simple factor. From @prin:crowding, name the effect that the simple picture leaves out.
3. Why can a biologist mimic the crowd in a tube by adding a large, inert molecule that takes no part in the reaction?
:::

::: exercise exr:ribosome-range {level=3 kind=computation}
A slow-growing cell holds about 8,000 ribosomes and a fast one about 72,000. A ribosome adds about 20 amino acids to a protein each second.

1. How many amino acids can all the ribosomes of a fast cell add in one second?
2. A cell has about 3 million proteins of about 300 amino acids each. How many amino acids is that in all?
3. Using your two answers, about how long would the fast cell take to build a full set of proteins from nothing? Why does this help explain why a fast cell needs so many ribosomes?
:::
