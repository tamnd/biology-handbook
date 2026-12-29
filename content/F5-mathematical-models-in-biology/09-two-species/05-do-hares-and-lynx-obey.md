---
title: Do hares and lynx obey?
---

A lynx pelt lies on the counter of a trading post. The clerk writes one stroke into the book. Behind the stroke stand a lynx, a trapper, a trap in the snow and a price. Keep all four in mind when you see the famous graph.

The graph at the start of the chapter covers 1845 to 1935. Its numbers are thousands of pelts, read from a printed curve and joined from more than one record [@maclulich1937]. They say how many animals were caught and sold. If trappers go out more when hares are many, or when lynx pay well, the books show that too.

Even so, some things stand out. In 80 years, from the peak of 1853 to that of 1933, the hares made eight turns, so ten years each. A longer record of lynx, from 1821 to 1910, gives 9.6 years [@elton1942].

::: lab lab:f5-09-hare-and-lynx (Hare and lynx against the simplest model) {kind=data data=hare-lynx-furs minutes=75}
*Question.* Which parts of the model of Lotka and Volterra do the fur records support, and which do they deny?

*Your prediction.* Before you plot, write down what the model says about four things. Which way does the loop turn? Which species peaks first? Is each peak as high as the last one? Does each turn last as long? A run of the model repeats itself.

*Take.* Squared paper, a pencil and a pocket calculator. The table has two turns of the record, in thousands of pelts. The whole set is in the data folder of the book.

| Year | Hare | Lynx | Year | Hare | Lynx |
| --- | --- | --- | --- | --- | --- |
| 1918 | 4.5 | 6.8 | 1881 | 7.7 | 12.6 |
| 1919 | 11.2 | 3.2 | 1882 | 9.7 | 18.3 |
| 1920 | 56.6 | 3.5 | 1883 | 43.1 | 35.1 |
| 1921 | 69.6 | 9.9 | 1884 | 52.2 | 43.8 |
| 1922 | 77.7 | 20.3 | 1885 | 134.9 | 65.7 |
| 1923 | 80.5 | 32.0 | 1886 | 134.9 | 79.3 |
| 1924 | 73.4 | 42.4 | 1887 | 103.8 | 51.6 |
| 1925 | 36.9 | 49.1 | 1888 | 46.1 | 32.6 |
| 1926 | 4.6 | 54.0 | 1889 | 15.0 | 22.4 |
| 1927 | 2.5 | 52.2 | | | |
| 1928 | 1.8 | 37.7 | | | |

*Steps.*

1. Draw axes with hares across, 0 to 140, and lynx up, 0 to 80.
2. Plot 1918 to 1928 as dots and write the year beside each. Go from year to year with a finger. Which way does the finger turn?
3. Do the same with 1881 to 1889 on a second sheet.
4. In each turn find the year of the hare peak and of the lynx peak.
5. The hare peaks of the whole record are 1853, 1863, 1875, 1886, 1895, 1904, 1912, 1923 and 1933. Work out the eight distances and their mean.
6. The heights of these nine peaks are 88, 153, 101, 135, 86, 70, 76, 81 and 90. Divide the largest by the smallest.

*Analysis.* Make a table with the four predictions in rows, and the columns "model", "1918 to 1928", "1881 to 1889" and "whole record". Write "yes", "no" or "cannot tell" into each cell.

*What could be wrong.* A pelt is not an animal. The year in the book may be the year of sale. The numbers were read from a graph, so the last digit means nothing. And two turns picked by an author are a poor sample: the first one was picked because it is handsome.

*Next.* Take another turn from the data set, one that you choose before you have seen it. Does it change your table?
:::

## What the loops say

@fig:f5-09-fur-loops has the answer to steps 2 and 3. The loop of the 1920s could stand in a textbook, and it does. The loop of the 1880s goes the wrong way round, as if the lynx rose first and the hares followed.

::: figure fig:f5-09-fur-loops {fig=f5-09-fur-loops width=1 alt="Hare pelts across and lynx pelts up, one dot a year. Panel a: 1918 to 1928 go right along the bottom to 1923, up, and back left along the top, anticlockwise. Panel b: 1881 to 1889 rise to the upper right in 1886 and come back a little below, a thin clockwise loop."}
Two turns of the fur records, in thousands of pelts. (a) 1918 to 1928 turns as the model says. (b) 1881 to 1889 turns the other way. Data from [@maclulich1937].
:::

In 1973 Michael Gilpin looked at the turns between 1875 and 1904, found such loops, and gave the paper the title "Do Hares Eat Lynx?" [@gilpin1973].

They do not. So something else must be at work: a sickness of the hares, trappers who followed the prices, or gaps between the counts. A preprint of 2014 lists these and adds that counts taken too seldom can turn a loop round [@cabella2014]. No one can go back and check.

## Fences in the forest

A record cannot tell you what would happen if there were no lynx. For that, somebody has to change something. A group in the Yukon did it on whole pieces of forest.

::: evidence ev:f5-09-fences (Do hunters or food make the hares fall?)
*Question.* Snowshoe hares collapse about every ten years. Is it the hunters, the winter food, or both?

*Method.* Charles Krebs and co-workers marked out areas of one square kilometre in the forest. Some had an electric fence that kept out hunters on four legs. Some got extra food all year, and one had both. They counted hares for eight years, through a peak and a decline [@krebs1995].

*Control.* Other areas of the same size had no fence and no extra food. But the fence, and the fence with food, stood on one area each [@krebs2001].

*Result.* In the peak and the decline, the fence doubled the number of hares and food tripled it. Both together gave eleven times as many, more than the two effects added. Of the hares that wore a radio and died, 95 percent were killed by hunters and about 3 percent starved [@krebs2001].

*Rules out.* A model with hares and lynx and nothing else. Food matters, and so do coyotes, goshawks and great horned owls.

*Open.* Why the number stays low for two to four years after the crash, and what keeps wide parts of Canada in step [@krebs2001].
:::

The clearest blow comes from an island. Anticosti, in the mouth of the Saint Lawrence River, has no lynx. Its hares go up and down as elsewhere, and other hunters take the place of the lynx [@krebs2001]. So the cycle is not made by the pair on the graph.

## What survives of the model?

| Statement of the simplest model | What was found |
| --- | --- |
| Hunters and hunted can swing with no push from outside | possible, and the fences support a large part for the hunters |
| Hunters peak after the prey | in most turns of the record, not in all |
| Each start has its own loop for ever | no: the hare peaks run from 70 to 153 thousand, and yet the ten years return |
| Two species are enough | no: other hunters and the winter food belong to it |

The third line deserves a thought. A neutral cycle has no memory of a right size. Each hard winter would move the hares to another ring for good, and after a hundred winters the swing could have any size. Real hares do not behave so. They come back to a swing of about ten years, over and over. That calls for a model that pulls the runs to a loop of its own. The next section builds one.

The model does get one thing right, and it is a large one. The delay lies inside the pair: hunters are born late and die late. For hares, Krebs and co-workers still judge that Lotka and Volterra were partly right [@krebs2001]. A review of 2018 lists five questions that are open [@krebs2018].

::: check chk:f5-09-what-a-pelt-counts
A price for lynx fur doubles in one year, and the number of lynx in the forest stays the same. What do the books of the company show, and which way does it move the dots in the plane of hares and lynx?
:::

::: check chk:f5-09-why-an-island
Why does an island with hares and no lynx tell you more about the cause of the cycle than another hundred years of fur records?
:::
