---
title: A better test
---

In the garden of his house near Cambridge, Michael Majerus climbed a tree and looked for moths. He did it again and again, and from 2001 to 2006 he wrote down where each wild moth was resting. He found 135 [@cook2012]. Seventy sat on side branches, 48 on trunks and 17 on twigs. Dark and pale moths did not differ in their places. So the critics were right that trunks are not the usual place, and wrong if they meant that moths never rest there: more than a third did.

That count was the start of a design. Majerus had read every criticism of the older work, and he built his experiment around them [@cook2012]. The table puts them side by side.

| Criticism of the older work | What Majerus did |
| --- | --- |
| Moths were put on trunks | Each moth chose its own place at night, inside a net sleeve around a branch |
| Too many moths in one place | On average fewer than ten moths on a hectare in one night |
| Moths that behave unlike wild ones | Living moths that settled by themselves, with the dark share close to that of the wild moths nearby in the year before |
| Dead moths were pinned to the bark | No dead moths at all |
| Too few data | 4,864 moths over six years |

Follow one night. At dusk he puts one moth into each of twelve net sleeves. The sleeves hang around branches, drawn by lot from about a hundred. In the dark the moth walks and flies inside its sleeve, and before dawn it settles where it likes. Then he takes the sleeve away, together with any moth that sits on the net. The moth now sits on the bark in a place of its own choice, with no net around it. Four hours after sunrise he comes back. A moth that is still there has survived the morning. A moth that is gone was probably eaten, for this moth rarely flies by day [@cook2012].

::: evidence ev:e1-05-majerus (Do birds take more of the dark moths in clean country?)
*Question.* The dark form was becoming rare near Cambridge. Do birds eat more of the dark moths than of the pale ones, when the moths rest where they choose and in natural numbers?

*Method.* From 2002 to 2007 Majerus released 4,864 moths, in a rural garden of one hectare, by the method of the net sleeves. He counted which moths were gone four hours after sunrise. With binoculars he watched as many as he could [@cook2012].

*Control.* The pale moths are the control for the dark ones. Both forms went out on the same nights, on the same kinds of branches, in the same sleeves. Any fault that works on both alike cannot make a difference between them.

*Result.* Of the 4,522 pale moths 963 were gone, which is 21 percent. Of the 342 dark moths 100 were gone, which is 29 percent. The authors allowed for the differences between the years. They estimated that a dark moth had 0.91 times the chance of a pale one to live through a day. The 95 percent confidence interval runs from 0.84 to 0.97. Birds of nine species were seen to eat moths, among them robins and blackbirds [@cook2012].

*Rules out.* It rules out that the old result came only from moths on trunks or from crowds of moths. A test at three sites with bats, which also eat moths, found no difference between the forms [@majerus2008], so bats do not explain the decline.

*Open.* About a quarter of the missing moths were seen as they were eaten. For the others it is an inference. Moths also fly in from other places, and other effects of the allele have not been excluded [@cook2013].
:::

Majerus showed these results at a meeting in 2007 and died in 2009, before he had published them in full. Four colleagues took his numbers, analysed them again, and published the paper in 2012 [@cook2012]. @fig:e1-05-majerus shows the shares for each year.

::: figure fig:e1-05-majerus {fig=e1-05-majerus width=0.9 alt="A bar chart with a pair of bars for each year from 2002 to 2007 and a pair for all years together. Up: the share of moths gone after the morning, from 0 to 0.4. Pale moths against dark moths: 2002, 0.23 and 0.31; 2003, 0.28 and 0.29; 2004, 0.17 and 0.32; 2005, 0.22 and 0.31; 2006, 0.19 and 0.18; 2007, 0.20 and 0.29; all years, 0.21 and 0.29. The number of dark moths stands under each pair and falls from 101 in 2002 to 14 in 2007."}
The share of moths gone four hours after sunrise, in each year and in all six years together. In five of the six years a larger share of the dark moths was gone. The number of dark moths, printed below the years, became small towards the end, because the dark form had become rare in the wild too. The counts are from @cook2012.
:::

::: example ex:e1-05-relative-survival (From counts to a relative fitness)
Take all years together. Of 4,522 pale moths, $4522 - 963 = 3559$ lived through the morning, a share of $3559/4522 = 0.787$. Of 342 dark moths, 242 lived, a share of $242/342 = 0.708$. The relative survival of the dark form is $0.708/0.787 = 0.90$.

The authors found 0.91. They used a model that lets the risk differ from year to year, and this is the better way. The simple sum gives almost the same number, which is a good sign.

What does 0.91 for one day mean for a life? If a moth met the same risk on five days, the factor would be used five times: $0.91^5 = 0.62$. A small difference per day becomes a large one in a few days, as it did for the clones over generations.
:::

Is the difference large enough to explain the fall of the dark moths? The authors compared the two. The decline over the decades suggests that the dark form had 10 to 20 percent lower fitness per generation, and predation of the size that was measured can produce that [@cook2012]. So the picture holds together. But note what kind of statement this is. Birds are a sufficient cause, as far as the numbers go. That does not make them the only one.

One link still needed a test. A person sees a dark moth on lichen at once, but does a bird? Birds see ultraviolet light, and their eyes sort colours in another way. In 2018 Olivia Walton and Martin Stevens measured the moths and the bark as a bird sees them. The pale form matched the lichens closely, and the dark form was a poorer match. Then they put 500 model moths with bodies of pastry on tree trunks with lichens. After 48 hours 64 percent of the pale models were left, and 43 percent of the dark ones [@walton2018]. Dead models on trunks have the faults of the old tests. The two studies together are stronger than each by itself, because their weaknesses are different.

::: lab lab:e1-05-peppered-moths (Count the moths again) {kind=data data=peppered-moths minutes=45}
*Question.* Did more dark moths than pale moths disappear in the garden, and how sure can you be in a single year?

*Your prediction.* In how many of the six years do you expect the dark form to do worse? What would you expect if colour made no difference?

*Work.* Use the table below, which holds the counts of the paper [@cook2012].

1. For each year, divide the moths gone by the moths released, for the pale form and for the dark form.
2. For each year, work out the share that survived in each form, and divide the dark share by the pale share. This is the relative survival of the dark form in that year.
3. In how many years is it below 1? If colour made no difference, each year would fall on either side with a chance of one half. What is the chance that at least five of six years fall on the same named side?
4. Take 2007. Change the number of dark moths gone from 4 to 2, and work out the relative survival again. How far does it move?
5. Add up all years and work out the relative survival once more. Compare it with the published 0.91 and its interval from 0.84 to 0.97.

*What could be wrong.* The numbers of dark moths in 2006 and 2007 are so small that two moths change the answer. The sum over years hides differences between years: birds took 28 percent of the pale moths in 2003 and 17 percent in 2004. A year with many dark moths and a high risk could pull the sum to one side.

*Next.* Look up how the authors dealt with the years, and write down what their model lets vary and what it holds fixed.
:::

| Year | Pale released | Pale gone | Dark released | Dark gone |
| --- | --- | --- | --- | --- |
| 2002 | 706 | 162 | 101 | 31 |
| 2003 | 731 | 204 | 82 | 24 |
| 2004 | 751 | 128 | 53 | 17 |
| 2005 | 763 | 166 | 58 | 18 |
| 2006 | 774 | 145 | 34 | 6 |
| 2007 | 797 | 158 | 14 | 4 |

::: check chk:e1-05-lab-years
Give your six values from step 2 of @lab:e1-05-peppered-moths, to two decimal places. Which year stands against the rest, and how many dark moths does it rest on?
:::

::: check chk:e1-05-why-both-forms
Suppose that Majerus had released only dark moths and found that 29 percent disappeared. What could he have concluded? What do the pale moths add?
:::

::: check chk:e1-05-still-open
Name two things that the experiment does not show, even though its result is clear.
:::
