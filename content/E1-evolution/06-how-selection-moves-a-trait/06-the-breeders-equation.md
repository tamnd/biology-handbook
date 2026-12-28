---
title: The breeder's equation
---

You now have two numbers. The selection differential $S$ says how far the parents stand from the mean. The heritability $h^2$ says what part of such a gap the young keep. Multiply them, and you have a prediction.

::: definition def:e1-06-response (Response to selection) {lean="none: a name for a difference of two means, used in prop:e1-06-breeders-equation"}
The **response to selection** $R$ is the mean of the trait among the young of the chosen parents, minus the mean of the trait among all individuals of the parents' generation before selection.
:::

::: proposition prop:e1-06-breeders-equation (The breeder's equation)
Let the mean of the trait before selection be $\bar{z}$. Suppose that the young of parents with the value $z$ have on average the value $\bar{z} + h^2 (z - \bar{z})$, and that the surroundings do not change from the parents to the young. Then the response is
$$ R = h^2 S. $$ {#eq:e1-06-breeders}
:::

This is the **breeder's equation**. In words: the young keep the fraction $h^2$ of the lead of their parents.

::: proof
Take the average of $\bar{z} + h^2(z - \bar{z})$ over the chosen parents. The numbers $\bar{z}$ and $h^2$ are the same for all of them, so only $z$ is averaged. The average of $z - \bar{z}$ over the chosen parents is their mean minus the old mean, and that is $S$ by definition. So the mean of the young is $\bar{z} + h^2 S$, and it lies $h^2 S$ above the old mean.
:::

::: lean prop:e1-06-breeders-equation
:::

::: example ex:e1-06-bean-crop (The next crop of beans)
The bean plants had the mean 10 cm. The chosen two had the mean 12.5 cm, so $S = 2.5$. Suppose that the slope of young on parents is $h^2 = 0.4$. Then
$$ R = 0.4 \times 2.5 = 1.0, $$
in centimetres. The next crop should have the mean 11 cm, and not 10 cm and not 12.5 cm.
:::

That answers the second question of your prediction. The young lie between the old mean and their parents, and the heritability says where. It also says what a breeder can do to gain more: choose harder, so that $S$ grows, or make the field more even, so that $h^2$ grows.

You can turn the equation round. When you know how hard you selected and how far the mean moved, then $h^2 = R/S$. Breeders often find the heritability in this way.

## A test with bumblebees

Does this work when no breeder is there? The sky pilot *Polemonium viscosum* is a blue flower of the high Rocky Mountains. Where bumblebees are its only pollinators, its flowers are broader than elsewhere, by 12 percent. Candace Galen asked whether the bees could cause such a difference, and how fast [@galen1996].

::: evidence ev:e1-06-bumblebees (Can bees move the width of a flower in one generation?)
*Question.* When bumblebees pollinate the plants, do broad flowers leave more young, and are those young broader too?

*Method.* Galen let bumblebees pollinate plants whose flower width she had measured. She counted the seeds and later the young plants that took hold, raised young plants, and measured their flowers when they opened [@galen1996].

*Control.* Other plants were pollinated by hand, without regard to the flower, or by a mixture of other insects. Any change caused by the garden or the year would show in the young of these plants as well.

*Result.* Under bumblebees, plants with broad flowers set more seed. Under the other two treatments they did not. After one round of selection by bumblebees, the young had flowers about 9 percent broader than the young of the unselected controls. The slope of young on mothers put the heritability somewhere between 0.22 and 1.

*Rules out.* It rules out that the flowers of the control plants would have grown broader anyway, and that the choice by bees leaves no trace in the next generation.

*Open.* The range for the heritability is wide, so this is a test of the direction and the rough size of the response, not a sharp test of $R = h^2 S$.
:::

## A test with a program

A program can make the sharp test, because in a program the heritability is known. @fig:e1-06-response shows the outcome.

::: simulation sim:e1-06-breeder (One generation of a breeder) {sim=breeder}
The program `breeder` makes 500 animals. The value of an animal is a part from its genes plus a part from its surroundings, with the mean 0 and the standard deviation 1. The best 100 become parents. Each young takes the mean of the gene parts of its two parents, plus a random part for the shuffle of alleles, plus new surroundings. The program repeats this 2,000 times for each heritability from 0 to 1 and writes the mean $S$ and the mean $R$ to `sims/E1/breeder/out/response.csv`. For the heritability 0.5 the mean $S$ is 1.397 and the mean $R$ is 0.697, and $h^2 S$ is 0.699.

*What it leaves out.* No allele is dominant, no gene has a large effect, and the surroundings stay the same. Only one generation is made.

*What to change.* In the folder `sims`, run `go run ./E1/breeder -h2 0`. The parents still stand far from the mean, but the mean of the young does not move. With `-keep 0.5`, half of the animals become parents, $S$ falls to 0.80, and the response falls with it.
:::

::: figure fig:e1-06-response {fig=e1-06-response width=0.9 alt="A graph of the response against the heritability from 0 to 1. Eleven points lie on a straight dashed line that rises from 0 at heritability 0 to 1.4 at heritability 1. A single hollow point at heritability 0.5 lies a little below the line, at 0.61."}
Simulated responses. Each filled point is the mean of 2,000 runs, and the dashed line is $h^2 S$ with the $S$ of the same runs. The hollow point is a single generation, the one in @fig:e1-06-parents-and-young.
:::

## Where the prediction stops

The equation predicts *one* generation. Over many, both of its numbers can change.

::: estimate est:e1-06-maize-rate (How fast did the maize move?)
The mean oil of the high line went from 4.69 to 20.37 in 100 generations. That is a rise of about
$$ \frac{20.37 - 4.69}{100} = 0.16 $$
grams in each hundred for each generation. A step that is too small to notice in one harvest makes more than a factor of four in a century.
:::

The low line of the same field shows a limit. Its oil fell from 4.69 to 0.05 in 85 generations, and grains with so little oil sprouted badly [@li2019]. A plant cannot have less than no oil. In other lines the limit is that selection has used up the useful alleles, until mutation brings new ones.

And there are populations where the equation fails in its first step. On the Scottish island of Rum, red deer stags with larger antlers leave more young, and the heritability of antler mass is about 0.33. So antlers should have grown. In nearly 30 years they did not [@kruuk2002]. The authors see the reason in food: a well-fed stag has large antlers *and* wins more fights. Then the antlers go with success, but the alleles for large antlers do not. The condition "the young of parents with the value $z$ have on average the value $\bar{z} + h^2(z - \bar{z})$" is broken for the parents that succeed.

So the equation says what follows when its conditions hold. When the measured response is different, look for the condition that failed.

::: check chk:e1-06-lambs
Lambs of a flock have a mean mass of 30 kg at weaning. The chosen parents had a mean of 34 kg at the same age. The heritability is 0.25. Predict the mean of the next lambs.
:::
