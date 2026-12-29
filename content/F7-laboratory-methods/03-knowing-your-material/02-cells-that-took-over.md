---
title: Cells that took over
---

Two kinds of seed fall into one flower pot. One grows a little faster. By the end of summer, you see one kind. A dish of cells is such a pot, with one difference: every few days somebody throws nine tenths of it away and puts the rest in a fresh pot.

## Every sixty hours the lead doubles

Take a slow line whose number of cells doubles in \qty{30}{h}, and a fast one that needs \qty{20}{h}. (Volume F1, Growth, tells more of the doubling time.) Now let one fast cell fall among a million slow ones.

Watch both for \qty{60}{h}. The slow cells double twice, so there are 4 for each one of before. The fast cells double three times, so there are 8. Compared with the slow cells, the fast ones have gained a factor of $8/4 = 2$. The lead doubles every two and a half days.

::: example ex:f7-03-takeover (One cell in a million)
How long until the fast cells are as many as the slow ones? Their share must grow by a factor of a million. Count how many doublings of the lead this takes:
$$ 2^{10} = 1024, \qquad 2^{20} = 1024 \times 1024 = 1048576. $$
So 20 doublings of the lead make a factor of about a million. Each one takes \qty{60}{h}, and together they take $20 \times 60 = 1200$ hours, or 50 days. That is about seven weeks.

For any two lines, take $1/20 - 1/30 = 1/60$, with the doubling times in hours. One divided by this difference, \qty{60}{h}, is the time in which the lead doubles.
:::

@fig:f7-03-takeover draws the share of the fast cells from week to week. Look at how long nothing seems to happen. After four weeks, two cells in a thousand are guests. After six weeks it is one in ten, after eight weeks 85 in a hundred. On the last day all looks healthy, as on the first. The dish is full of other cells.

::: figure fig:f7-03-takeover {fig=f7-03-takeover width=1 alt="The share of fast cells from week 0 to week 12. The curve lies near zero until week 4 and crosses the dashed line at 50 percent a little after week 7. Above it are three dishes with 100 cells: at week 4 all are pale, at week 6 ten are dark, at week 8 eighty-five."}
One fast cell among a million slow ones, calculated with doubling times of \qty{20}{h} and \qty{30}{h}. The dishes show 100 cells each. This is a model, and no measurement.
:::

::: model mod:f7-03-takeover (A race of two lines) {lean="none: a model with made-up speeds"}
*Assumptions.* The cells are well mixed. Each kind keeps its doubling time, as if the other were not there. Each time the dish is thinned, both kinds lose the same share.

*Equation.* Let $r$ be the number of fast cells for each slow one. It becomes twice as large every \qty{60}{h}. The share of the fast cells is $r/(1 + r)$.

*Where it fails.* At the start there is one guest cell. When nine tenths of the dish go into the waste, this one cell goes with them nine times in ten. So most guests are lost in the first week. The few that are not lost follow the curve.
:::

So one spilled drop may come to nothing. But a busy room gets many drops.

## A woman, and a line that travelled

The line that most often did the taking over is called HeLa. The cells come from Henrietta Lacks, who was treated for cancer in Baltimore in 1951 and died in that year, and nobody asked her whether her cells could be grown, sent out or sold. Volume F9 tells her life, and Volume C1 tells what her cells taught about growth.

Her cells were the first human line [@lucey2009]. From the laboratory of George Gey in Baltimore they went to researchers around the world. In the next years many other human lines were named, from one tissue after another.

## One form, in line after line

Stanley Gartler studied the enzymes of human blood in Seattle. One of them, glucose-6-phosphate dehydrogenase, comes in two common forms, A and B. They do the same work, but the form A moves a little faster in a gel with an electric field. (Chapter 7, Gels, shows how.) Which form a cell makes is written in its DNA.

In the United States of that time, about three in ten African Americans had the form A, and in families from Europe it was seldom found [@sivb2007].

Gartler tested 18 human lines that had been reported as lines of their own, each from another person. If the names were right, you would expect a mixture of A and B.

::: evidence ev:f7-03-gartler (Eighteen lines with one enzyme form)
*Question.* Do 18 human lines with different names come from 18 different people?

*Method.* Draw the enzymes of each line through a gel, stain the place where the enzyme works, and note the form: A or B. Do the same with a second enzyme that also has several forms [@gartler1968].

*Control.* The two forms were known from the blood of people. You would ask to see one sample of each on the same gel, for only a gel that can show both can show a difference.

*Result.* All 18 lines had the form A. They also shared one form of the second enzyme. HeLa has these two forms.

*Rules out.* It rules out that the lines were a chance sample of people, as the next example calculates.

*Open.* One line at a time, the result says "it may be HeLa", for many people have the form A.
:::

We could not open the paper of 1968. The result is told from a report of 2007 [@sivb2007]. A review of 2009 gives 19 lines [@lucey2009].

::: example ex:f7-03-eighteen-times-a (How likely is it by chance?)
Help the other explanation as much as you can. Suppose that each of the 18 donors came from the group in which A is most common, with three people in ten. The chance that all 18 have it is
$$ 0.3 \times 0.3 \times \dots \times 0.3 = 0.3^{18} = 3.9 \times 10^{-10}, $$
which is one in 2.6 billion. With a mixture of donors it is smaller still.

For one line it is three in ten. One mark with two forms says little about one bottle. Eighteen bottles together say much.
:::

Think of a fair objection. Could cells change their enzymes in the dish, and turn into the form A one after the other? You can grow cells of a person with the form B for a long time, and see whether they ever turn. You can also read more marks. In 1980 Walter Nelson-Rees and co-workers read eight enzymes at the same time, and five suspected lines had all eight forms of HeLa. Such a set is found in about one person in 600 [@nelsonrees1980].

One enzyme with two forms: three in ten. Eight enzymes: one in 600. What if there were marks with ten or fifteen forms each?

::: check chk:f7-03-guest-in-weeks
A slow line doubles in \qty{40}{h} and a guest in \qty{24}{h}. In how many hours does the lead of the guest double? How many days does one guest in a million need to reach half of the dish?
:::
