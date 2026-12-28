---
title: The ratchet
---

Copy a page by hand, give the copy to a friend who copies it again, and go on like this fifty times. Mistakes come in. Suppose that nobody may look at an older page. A line that is once wrong stays wrong, and new mistakes are added to the old ones. Now change the rule. At each step two copies that were made by different people lie on the table, and the next page may take each line from either of them. Pages without mistakes can appear again, because two bad pages are seldom bad in the same line.

Harmful mutations are such mistakes, and they are more common than helpful ones. In 1964 Hermann Muller described what follows for a population without sex [@muller1964]. A ratchet is the toothed wheel of a jack or a bicycle hub: it turns one way and a catch stops it from turning back. @fig:e1-10-ratchet-strip shows the wheel with living things.

::: mechanism mech:e1-10-ratchet (How a population without sex loses its best class)
1. Sort the individuals by the number of harmful mutations that they carry: none, one, two, three and so on. Selection keeps the classes with many mutations small. New mutations move some of the young one class to the right in each generation.
2. The class with no harmful mutation is often small. By bad luck, in some generation none of its members leaves a young without a new mutation. Now the class is empty. This step needs only chance.
3. A daughter has all the mutations of her mother, and a mutation that turns back exactly is rare. So the empty class stays empty. The class with one mutation is now the best that there is. Later it is lost in the same way, and the whole group has moved another step to the right.
4. With sex two parents of the class with one mutation can have a young with none, if their mutations lie in different places. The lost class is made again.

::: figure fig:e1-10-ratchet-strip {fig=e1-10-ratchet-strip width=1 alt="Four small bar charts, all with the number of harmful mutations from 0 to 6 along the bottom and the number of individuals as the height. Panel a, all classes: a hill of bars with a short coloured bar at 0. Panel b, the best is lost: the place at 0 is empty and marked with a cross, and the hill begins at 1. Panel c, one step more: the places at 0 and 1 are empty, and the hill has moved to the right. Panel d, with sex: the hill begins at 1, and a curved arrow leads from bar 1 back to a short coloured bar at 0."}
The ratchet in four pictures, as a drawing. Each bar is a class of individuals with the same number of harmful mutations. (a) The class with none is small. (b) It is lost by chance. (c) Without sex the next class is lost too, and there is no way back. (d) With sex, parents with different mutations can have young with fewer.
:::
:::

::: definition def:e1-10-mullers-ratchet (Muller's ratchet) {lean="none: a definition of life science with no formal content"}
**Muller's ratchet** is the loss, by chance and one after another, of the classes with the fewest harmful mutations from a population without sex. A class that is lost does not come back.
:::

The force that turns the wheel is chance, which Chapter 7 describes as [[genetic-drift>]]. You may think that chance matters only in small populations. The British mathematician John Haigh showed in 1978 that the best class can be small even in a large one [@haigh1978].

::: example ex:e1-10-five-in-a-hundred-thousand (Five in a hundred thousand)
Take a population of $N = 100\,000$ without sex. Each young has on average $U = 0.2$ new harmful mutations, and each mutation lowers the chance to breed by $s = 0.02$, so by 2 in 100. When mutation and selection are in balance, the class with none holds about
$$ N\, e^{-U/s} = 100\,000 \times e^{-10} \approx 5 $$
individuals. This is the example that Curtis Lively gives in his book [@lively2024]. In words: the more mutations come in, and the weaker selection is against each, the smaller is the best class. Five individuals can all fail in one bad year. So the wheel can turn in a population as large as a city.

With mutations that harm more, say $s = 0.1$, the same formula gives $100\,000 \times e^{-2} \approx 13\,500$, and the wheel stands almost still. The weak mutations are the dangerous ones here, because selection hardly sees them.
:::

## Has anybody seen the wheel turn?

Dan Andersson and Diarmaid Hughes let the bacterium *Salmonella enterica*, of the type called Typhimurium, pass through single cells again and again. A single cell is the smallest possible population, so chance decides almost everything. They followed 444 lines for about 1,700 generations. In the end five lines grew more slowly than the parent, and none grew faster [@andersson1996]. Bacteria have no meiosis, and in this experiment they had no partner to exchange genes with.

In nature the wheel turns slowly, so you compare relatives. The water flea *Daphnia pulex* has females that can breed with sex and lines that have lost it. In the DNA of the mitochondria, the lines without sex had gathered harmful changes in proteins at four times the rate of the others [@paland2006]. In five pairs of stick insects of western North America, *Timema*, one partner of each pair has sex and the other does not. In the species without sex the ratio of changes that alter a protein to changes that do not was about twice as large, from 1.1 to 2.4 times in the single pairs [@bast2018].

::: evidence ev:e1-10-pairs (Do lines without sex carry more harmful changes?)
*Question.* Does life without sex, by itself, go together with more harmful mutations?

*Method.* Compare each asexual line with a sexual relative that lives in much the same way. Read many genes in both, and count two kinds of change: those that alter a protein and those that do not [@paland2006; @bast2018].

*Observation.* Nobody can take a species, remove its sex and wait a million years, so this is a comparison and not an experiment. The sexual partner stands in for the control. Five separate pairs of stick insects make it unlikely that one odd line gives the result.

*Result.* In the water fleas and in the stick insects, changes that alter proteins were more common without sex, by a factor of about four and about two.

*Rules out.* It rules out that sex makes no difference to how well selection removes harmful changes in these animals.

*Open.* The authors of the work on stick insects found no sign yet that the females without sex have fewer young [@bast2018]. More harmful letters in the DNA are seen. That they bring a line to its end is inferred, and it is hard to test.
:::

The ratchet gives a good reason why lines without sex may not last. It gives a poor reason why a new clone should fail this year. The wheel turns slowly, over hundreds or thousands of generations, and @ex:e1-10-one-in-half-a-million needed 19. Selection does not look ahead, so a distant loss does not hold back a clone that doubles now. Something faster is needed, and for that we go back to the lake.

::: lab lab:e1-10-dice-ratchet (Turn the ratchet with dice) {kind=activity kit=kitchen hazard=0 minutes=60 days=1 replicates=3 people=none control="the same game with two parents for each young, so that sex is the only difference between the two sheets"}
*Question.* Does the smallest number of harmful mutations in a small population ever go down, without sex and with sex?

*Your prediction.* Six individuals start with no mutation, and the game runs for 12 generations. Write down the smallest and the largest number that you expect at the end, once without sex and once with sex.

*You need.* Kit 0, the kitchen: a die, a coin, two sheets of paper and a pen. Draw six squares in a row on each sheet, with room for 12 more rows below.

*Steps.*

1. Number the six squares from 1 to 6. A square is an individual. It is empty at the start, because nobody carries a mutation.
2. Selection: strike out the square with the most mutations. If several have the most, choose one of them by the die. If all are equal, strike out none.
3. Without sex: for each of the six new squares throw the die to choose a mother. Throw again if she is struck out. Copy all her letters.
4. Mutation: throw the die once for each new square. For 1, 2 or 3 write a new letter in it that nobody has used before. For 4, 5 or 6 write nothing.
5. Note the smallest and the largest number of letters in the row. Go back to step 2 until you have 12 new rows.
6. *Control.* On the second sheet play with sex. Throw for a mother and for a different father. A letter that both have goes to the young. For each letter that only one of them has toss the coin: heads, it goes to the young. Steps 2, 4 and 5 stay the same.

*From counts to a graph.* Plot the smallest number of letters against the generation, one line for each sheet. Repeat the game or join your sheets with those of two friends. In 6,000 games played by a computer with these rules, the smallest number after 12 generations was 3.3 on average without sex and 2.1 with it. Without sex the line never went down. With sex it went down at least once in about 8 of each 10 games.

*What could be wrong.* Six individuals are few, and three of six young with a new mutation are many. Both make the wheel turn fast enough for one evening. A single game can also go the other way, because chance is what the game is about. So one pair of sheets shows how the wheel turns, and many pairs show the difference.

*Next.* Change step 4 so that only a 1 gives a new letter. Does the wheel still turn in 12 generations? Then play with 12 individuals.
:::

::: check chk:e1-10-why-not-back
Explain in two sentences why the line of the smallest number can never go down on the sheet without sex, and by which event it goes down on the other sheet.
:::

::: check chk:e1-10-fast-and-slow
A colony of clones doubles its ratio in each generation, and the ratchet turns once in 2,000 generations. Can the ratchet protect the sexual population that lives beside the colony now? What can it explain instead?
:::
