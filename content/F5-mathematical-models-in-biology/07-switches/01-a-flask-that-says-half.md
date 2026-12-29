---
title: A flask that says half
---

Think of a flask of cloudy water. The cloud is *Escherichia coli*, up to a billion bacteria in each millilitre. They can live on lactose, the sugar of milk. For this they need an enzyme that splits it, beta-galactosidase, and a carrier in their skin that lets it in, the permease. A bacterium that has met no lactose has almost none of either. When lactose or a molecule like it comes, the genes for both start to work. Such a molecule is called an inducer.

In the 1950s Aaron Novick and Milton Weiner wanted to see this start in slow motion [@novick1957]. Lactose is a poor signal for that, because the bacteria eat it. So they used a molecule called TMG. It looks enough like lactose to start the genes, but the enzyme cannot split it. A signal that is not used up can be held at one strength for weeks. For food the bacteria had something else.

With much TMG, the enzyme rose to its full level within a few generations. With little TMG it rose slowly, over many days. Suppose that you take a sample on the day when the flask has 30 percent of the full amount. What does one bacterium look like?

## Two stories, one number

Here are two answers. In the first, each bacterium has 30 percent of the full amount. In the second, 30 of 100 bacteria have the full amount and 70 have almost nothing. Fill in the sums for ten bacteria.

| Story | Units in each of the ten bacteria | Sum | Mean |
| --- | --- | --- | --- |
| all alike | 30, 30, 30, 30, 30, 30, 30, 30, 30, 30 | 300 | 30 |
| full or empty | 100, 100, 100, 0, 0, 0, 0, 0, 0, 0 | 300 | 30 |

The sums are equal. A test tube with an extract of the whole flask adds up all the cells, so it gives the same reading in both cases. To tell the stories apart, you must look at one bacterium at a time.

## One bacterium in each tube

Novick and Weiner found a way to ask single bacteria. It rests on a second discovery. There is a low strength of TMG, about 5 millionths of a mole per litre, at which nothing changes: a flask of full bacteria stays full, and a flask of empty ones stays empty. They called it the maintenance concentration. In this liquid a whole family of bacteria keeps the state of its mother. So let one bacterium grow into a million and measure the million.

::: evidence ev:f5-07-one-by-one (Is each bacterium half on, or is half of the flask on?)
*Question.* A flask has 30 percent of the full amount of enzyme. Are its bacteria all alike, or are some full and some empty?

*Method.* The flask was thinned out until there was about one bacterium in ten tubes, and the tubes had TMG at the maintenance concentration. Growth appeared in about a tenth of the tubes. In most of these the whole family came from one bacterium. The enzyme of each family was then measured [@novick1957].

*Control.* The same was done with bacteria from a full flask and from an empty flask. All families from the full flask were full, and all from the empty one had less than 1 percent. So the liquid itself does not change the state.

*Result.* From the flask at 30 percent, about 30 percent of the families were full and the other 70 percent had almost nothing. A flask at 10 percent gave 10 percent of full families and 90 percent of empty ones.

*Rules out.* Families that are all alike at 30 percent. The first story is wrong for this flask.

*Open.* What sets the moment at which a single bacterium goes from empty to full? The authors took it as a matter of chance.
:::

So the slow rise of the flask was not a slow rise in any bacterium. One bacterium after another jumped, and the share of those that had jumped grew.

## A state that outlives its molecules

The maintenance liquid holds a second surprise. Two flasks have the same bacteria, the same food and the same 5 millionths of a mole of TMG. One has been in strong TMG before, and one has not. The first stays full and the second stays below half a percent. The only difference is the past. In one run the full flask stayed full for 180 generations.

::: example ex:f5-07-old-molecules (Could the first molecules still be there?)
In that apparatus fresh liquid came in as fast as old liquid ran out. A generation there is the time in which one volume passes. That is $1/\ln 2 = 1.44$ doublings of the bacteria.

*Doublings.* In 180 generations there are $180 \times 1.44 = 259$ doublings.

*What is left of the first molecules.* At each division the proteins of a cell are shared between two daughters. After 20 doublings the share in one cell is $\frac{1}{2^{20}}$, about one millionth. A cell with 10,000 copies at the start would leave one hundredth of a copy to each descendant.

So after 20 of the 259 doublings the first molecules have gone from nearly all the cells. The state has been handed on more than ten times as long. It is not kept in lasting molecules.
:::

Could it be a change in a gene, a [[mutation>]]? No. When the TMG is taken away altogether, making stops at once in all the bacteria, and the enzyme is thinned out by growth. After that the family is like any empty one. A change in the genes would not go away with the signal.

So something in these cells is renewed all the time and yet stays as it is. Which chain of causes can do this?

::: check chk:f5-07-two-stories
A class of 20 has a mean of 5 points of 10 in a test. Give two different sets of marks with this mean, one with no mark between 1 and 9. Which further measurement tells the two apart?
:::

::: check chk:f5-07-why-one-in-ten
Why did the authors thin the flask until most tubes stayed clear? What goes wrong when a tube gets one full and one empty bacterium?
:::
