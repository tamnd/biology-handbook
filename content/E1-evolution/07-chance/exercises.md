---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Say first how many *copies* of the gene there are, because an animal has two. Then ask whether the question is about one population or about the mean of many.

::: exercise exr:e1-07-three-children {level=1 kind=computation}
A man carries a neutral variant on one of his two copies of a chromosome. He has three children.

1. What is the chance that no child gets the variant?
2. What is the chance that all three get it?
3. The population is large, and most carriers have three children. Does the variant become rarer because of the answer to question 1? Explain in one sentence.
:::

::: exercise exr:e1-07-variety-by-hand {level=1 kind=computation}
1. Work out $2p(1-p)$ for a share of 0.5, of 0.1 and of 0.01. What does each number tell you about two random copies?
2. A population has $N = 50$ copies in each generation. What part of the expected variety is left after one generation, and after ten?
3. A variant with $p = 0.99$ and one with $p = 0.01$ give the same variety. Why must this be so?
:::

::: exercise exr:e1-07-three-of-a-hundred {level=1 kind=computation}
In a population of 100 copies of a gene, 3 copies are of a neutral variant.

1. What is the chance that the variant is fixed in the end?
2. What is the chance that it is missing already in the next generation?
3. A second population has 10,000 copies, and again 3 are of the variant. Which of your two answers changes much, and which hardly at all?
:::

::: exercise exr:e1-07-black-cows {level=1 kind=context}
A farm keeps 12 cows and bulls. Forty years ago some were black and some were brown. Today all are brown. The farmer says, "Black must have been a weakness, or it would still be here."

1. Which explanation has the farmer left out?
2. Name one fact about the farm that makes this explanation likely.
3. What would you want to know about other farms with the same breed?
:::

::: exercise exr:e1-07-read-generation-ten {level=1 kind=data}
Look at the second graph of @fig:e1-07-buri-bottles, for generation 10.

1. How many bottles had only one allele, and how many had both?
2. A friend says, "The graph is flat, so nothing has happened since generation 1." What has happened?
3. Which feature of the graph would look different if the orange allele had been better?
:::

::: exercise exr:e1-07-bottles-left {level=2 kind=data}
The table gives the number of Buri's bottles that still had both alleles [@buri1956].

| Generation | 0 | 5 | 10 | 14 | 19 |
| --- | --- | --- | --- | --- | --- |
| Bottles with both alleles | 107 | 105 | 92 | 71 | 49 |

1. Why did almost no bottle lose an allele in the first five generations?
2. From generation 10 to 19, by which mean factor was the number of bottles multiplied in each generation?
3. Theory says that late in the process this factor is $1 - 1/N$. Which $N$ do you get, and how many flies is this? Compare it with the 16 flies in a bottle.
:::

::: exercise exr:e1-07-two-necks {level=2 kind=computation}
Species A falls to 2 animals for one generation and then grows fast. Species B falls to 20 animals and stays there for 30 generations.

1. Write down a guess: which one loses more of its expected variety?
2. Work out the part that is left in each case. Remember that each animal has two copies.
3. For both species find the chance that a variant with a share of 0.05 comes through the first generation of the neck.
4. A manager can protect a species in one of two ways: make the neck wider or make it shorter. What do your numbers say?
:::

::: exercise exr:e1-07-start-at-a-fifth {level=2 kind=context}
You want to test the rule that the chance of fixation equals the share, with a start share that is not one half. You have 100 bottles, flies with orange and white alleles as Buri had them, and food for 16 flies in each bottle.

1. How many orange copies do you put into each bottle to come close to a share of 0.2, and in which kind of flies?
2. If the rule holds, how many of the bottles should end all orange?
3. After 19 generations some bottles still have both alleles. How do you use them?
4. Name one check that shows whether the orange allele has an advantage in your bottles.
:::

::: exercise exr:e1-07-zoo-news {level=2 kind=context}
A news page writes: "The deer are saved. In 1985 only 6 animals were left. Now there are 900 in twelve parks, and the danger for the species is over." This is a made-up example.

1. What has been saved, and what has not?
2. Work out the part of the expected variety that one generation with 6 deer leaves. Is the loss as bad as it sounds?
3. The 900 animals live in twelve parks with no exchange. What will chance do in each park, and what could the managers do about it?
:::

::: exercise exr:e1-07-when-it-counts {level=2 kind=computation}
A helpful variant arises as one new copy.

1. Use @eq:e1-07-advantage to find the chance of fixation for $s = 0.001$ and for $s = 0.05$ in a population of $N = 40$ copies. Compare each with a neutral copy.
2. Do the same for $N = 4{,}000$ copies.
3. In which of the four cases would you say that the variant is "as good as neutral"? How does $Ns$ tell you this without the formula?
:::

::: exercise exr:e1-07-seal-gap {level=3 kind=data}
A study of the genomes puts the effective size of the northern elephant seal in the bottleneck at 6 animals for six generations [@hoffman2024]. The two copies of the DNA in an animal differ at about 1.8 of 10,000 places today [@hoffman2024], and at a mean of 14.2 in five old genomes [@hoelzel2024].

1. What part of the expected variety does the rule leave after six generations with an effective size of 6?
2. What part do the genomes say is left?
3. How many generations with an effective size of 6 would give the measured part?
4. The two numbers do not agree. Give at least three possible reasons, from the biology and from the measurement, and say what data could decide between them.
:::

::: exercise exr:e1-07-half-time {level=3 kind=derivation}
1. Show from @eq:e1-07-variety-falls that the expected variety falls to one half after about $0.7\,N$ generations when $N$ is large. You may use that $\ln(1 - x)$ is close to $-x$ for a small $x$.
2. The chance that two copies of today have *not* yet met in one ancestor when you go back $t$ generations is $(1 - 1/N)^t$, for two different copies. Explain why, with the lines of @fig:e1-07-lines-of-descent.
3. Use this to explain in words why variety and shared ancestors are two sides of the same thing.
:::

::: exercise exr:e1-07-many-islands {level=3 kind=computation}
A species has 200 copies of a gene and a neutral variant with a share of 0.2. In plan A all animals live in one reserve. In plan B they live in ten separate reserves with 20 copies each, and nobody moves between them. Wait until drift has finished everywhere.

1. What is the variety inside each reserve in both plans?
2. In plan A, what is the chance that the species as a whole still has both variants?
3. Find the same chance for plan B.
4. Which plan would you choose, and what do you lose with it? Can you think of a plan C?
:::

::: exercise exr:e1-07-earlobes {level=3 kind=context}
In a mountain village 60 percent of the people have a rare shape of the ear, and in the towns below it is 5 percent. The shape runs in families. A newspaper says that the shape must help people to hear in the wind. This is a made-up example.

Write a plan of half a page to test the claim against chance. Say which facts about the history of the village you would look for, what you would measure in people with and without the shape, and what other villages and other genes could tell you. Say which result would make you give up the explanation by chance.
:::

::: exercise exr:e1-07-run-the-beads {level=3 kind=data sim=drift-beads}
Run the simulation `drift-beads` with your own settings.

1. Before you run it, predict in how many of 10,000 runs the red variant is fixed for a start share of 0.5 and of 0.05. Then use `-start` to test both.
2. Run it with `-large 100`. After how many generations does the first of the 20 larger populations lose one variant? Compare this with the population of 20.
3. Change the seed five times and note each time how many of the 20 small populations end all red. Why do the counts differ from 4 so often?
4. Write two sentences on what this says about a biologist who has data from a single population.
:::
