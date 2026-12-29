---
title: The answers to Fisher
---

Page 132 of Fisher's paper of 1936 holds one hard sentence. He names it as possible that Mendel was deceived by an assistant who knew too well what was expected. Then he says that there is evidence "that the data of most, if not all, of the experiments have been falsified so as to agree closely with Mendel's expectations" [@fisher1936, p. 132]. Falsified by whom, he left open.

Fisher also held that Mendel did the experiments as he tells them, and this is quoted less often. He had asked year by year whether the garden could hold the plants, and it could.

For thirty years few people took notice. Then a talk of 1964, near the hundredth birthday of the paper, drew attention to the charge. From then until 2007 at least fifty papers took part in the dispute [@pires2010]. Here are the main answers.

## Answer 1: the ratio 2 to 1 was not the right one

This was Fisher's sharpest point. Mendel wanted to know which plants with the dominant form were $AA$ and which were $Aa$. Two of three should be $Aa$. To test a plant he sowed ten of its seeds. If at least one of the ten showed the recessive form, the parent was $Aa$. If none did, he took it for $AA$.

::: example ex:f9-07-ten-seeds (The plants that ten seeds miss)
Each seed of an $Aa$ plant shows the dominant form with the chance $\frac34$. All ten do so with the chance $0.75^{10} = 0.0563$. So about 6 of 100 $Aa$ plants pass for $AA$. Mendel tested 600 plants in this way. In 600 there are 400 $Aa$ in the mean, and about 23 of them are missed. He should have found about 377 $Aa$ and 223 that look like $AA$. He reports 399 and 201.
:::

So the counts fit the rule 2 to 1 almost perfectly ($\chi^2 = 0.0075$), and they fit the rule that his method should have given less well ($\chi^2 = 3.31$). The difference has a chance of about 7 in 100, so it is a hint and not more. Hartl and Fairbanks look for a way out. Mendel may have sown more seeds than ten. Or he may have judged seedlings: plants with coloured seed coats also have a coloured spot at the base of the leaves, which shows early [@hartl2007]. The spot helps for one of the six tests. For the pods and stems nobody has a like answer that all accept.

## Answer 2: the eye helps the theory

Is a pea that is a little yellow and a little green yellow or green? Mendel writes that in some plants the green seeds lost part of their colour. With practice, he says, one avoids mistakes [@mendel1866]. A person who expects 3 to 1 will, with no bad will, put the doubtful seed where it is missing. This can bring counts of seeds too near to the ratio. It can hardly do so for long and short stems, which nobody can confuse. The cure is known today as blind scoring: whoever sorts the seeds does not know which count is wanted.

## Answer 3: he stopped or he repeated

Read Mendel again. About the fifth of his tests he says that the ratio 60 to 40 was the largest deviation, so he repeated the test and got 65 to 35 [@mendel1866]. He printed both. That is honest. But notice the rule behind it: a poor fit is a reason to do it again, and a good fit is not.

Now let a gardener use this rule each time. She counts until the ratio looks right and stops there, or she repeats a poor trial and prints the better one. This is **stopping at the wished result**. No number is false. The choice of the moment is what bends the result.

::: example ex:f9-07-stopping (A gardener who stops when it looks right)
A gardener sows 40 seeds of a hybrid at a time and adds up the counts. After each sowing she calculates $\chi^2$ for 3 to 1. She stops as soon as it is 0.2 or less, and in any case after five sowings. With a fixed number of seeds the mean of $\chi^2$ is 1. With her rule the mean is 0.57 (our own calculation, by a short Python program that adds up all cases).
:::

::: simulation sim:f9-07-toogood (Gardeners who stop when it looks right) {sim=toogood}
The program `toogood` has two kinds of gardeners, 10,000 of each. The true ratio is 3 to 1 for all of them, and each makes seven crosses. The first kind counts 200 seeds for each cross. The second kind sows 40 seeds at a time and adds up the counts. She stops as soon as $\chi^2$ is 0.2 or less, and after five sowings in any case. For the fixed number the mean of $\chi^2$ is 1.00, as the proposition says. For the gardeners who stop it is 0.56, and the exact value is 0.57. Now add the seven crosses. Mendel's seven give 2.14 [@mendel1866]. Of 100 gardeners with a fixed number, 4.7 have a sum as small as this. Of 100 who stop, 36.8 have one. Nobody wrote a false number. The program writes the sums to `sims/F9/toogood/out/`.

So a fit that is too good can show that something other than honest chance was at work. It cannot show what. A choice of the moment is enough, and other causes are possible. The numbers do not say what happened in Mendel's garden, and they do not say that he cheated. They also say nothing against the ratio: over all seeds the gardeners who stop have 74.96 percent of the first class.

*What it leaves out.* Each seed is sorted without a mistake, and each cross is printed. The rule for stopping is made up, and no document gives Mendel such a rule.

*What to change.* In the folder `sims`, run `go run ./F9/toogood -most 1`. With one sowing nobody can choose the moment, and both means are close to 1. Then run it with `-most 20`, so that there are more chances to stop. Before you look, say if the mean for the gardeners who stop goes up or down.
:::

Ana Pires and João Branco gave this answer a form that can be tested. They calculated the [[p-value>]] of each of the 84 single comparisons in Mendel's paper. For honest counts these values should spread evenly from 0 to 1. They do not: low values are too rare. The authors then supposed that Mendel repeated an experiment when its p-value was below some limit $\alpha$ and reported the better of the two. The whole set fits best with $\alpha = 0.2$ [@pires2010]. In plain words: suppose that he did the worst fifth of his trials again and printed the better run. Then nothing in the numbers is strange.

Volume F4 treats the relatives of this habit under [[p-hacking>]]. The authors do not claim that this is what happened. Their model shows that a story without fraud fits the numbers.

## What is left

::: compare cmp:f9-07-answers
| | What it explains | What speaks against it |
| --- | --- | --- |
| Somebody made up or changed counts | all groups at once | no witness and no notebook; Mendel prints bad fits too |
| The eye helps the theory | seeds and seed coats | long and short stems leave no doubt |
| Poor trials were repeated or carried on | all groups, with one simple rule | he says it of one test only |
| Chance | nothing needs explaining | about 3 in 100,000 |
:::

Mendel's notebooks are lost, so no document can settle it. Several geneticists and statisticians now say that there is no good ground to call Mendel a cheat [@franklin2008; @hartl2007]. The size of the misfit is not in dispute. What is still argued is which of the answers, or which mixture, carries the weight.

Two things follow for your own work. Fix the number of seeds before you sow, and write it down. And print the run that you did not like. Mendel did so at least once, and because of it we can see his rule.

::: check chk:f9-07-too-good-for-what
Fisher's calculation gives a chance of a few in 100,000. A newspaper writes: "There is a chance of 99.99 percent that Mendel cheated." What is wrong with the sentence?
:::
