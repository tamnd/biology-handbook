---
title: Room and time
---

Lay a square frame on a lawn, one hand wide, and count the kinds of plant inside. Perhaps you find grass and clover. Double the frame, and a daisy comes in. Double it again, and there is moss. Each time you add as much ground as you had before. Do you add as many new kinds as you had before?

The plot on Barro Colorado answers with trees. It is made of 50 squares of one hectare, and @fig:l1-13-area-doubling shows how blocks of them lie inside each other. For each size we took the mean over blocks that cover the plot. Fill in the last column before you read on.

| Block, hectares | Species, mean | New with this doubling |
| --- | --- | --- |
| 1 | 91 | |
| 2 | 118 | 27 |
| 4 | 144 | ? |
| 8 | 169 | ? |
| 16 | 193 | ? |
| 32 | 216 | ? |

::: figure fig:l1-13-area-doubling {fig=l1-13-area-doubling width=1 alt="Panel a: a rectangle of ten by five squares, each square one hectare. In its lower left corner a block of 1 square lies inside a block of 2, this inside 4, then 8, 16 and 32. Panel b: a graph with the number of doublings from 0 to 5 and the number of species from 0 to 250. Six dots, at 91, 118, 144, 169, 193 and 216 species, lie close to a straight dashed line."}
Double the area and count again. (a) One set of blocks in the plot. (b) Mean number of species of trees thicker than 10 cm for each size of block. The dashed line is the rule of the text. Our own count from the open data [@condit2002].
:::

The new kinds are 27, 26, 25, 24 and 23. The ground doubles, and yet each doubling adds about 25 species, never 91. The first hectare already holds the common trees. The second one brings them again, and only the rare ones are new. So the rule for this forest is

$$ S \approx 91 + 25\,k $$ {#eq:l1-13-doublings}

where $k$ counts how many times you doubled one hectare.

::: example ex:l1-13-fifty-hectares (Does the rule hold for the whole plot?)
The whole plot has 50 hectares. Five doublings give 32 and six give 64, so 50 lies in between, at $k = 5.64$. The rule gives $S = 91 + 25 \times 5.64 = 232$. The census has 225. The error is 7 species, or 3 percent.

Now go the other way. One square metre is about 13.3 halvings below one hectare, so $k = -13.3$. The rule gives $S = 91 + 25 \times (-13.3) = -242$. No square metre holds minus 242 species. The rule describes this plot from 1 to 50 hectares, and it breaks far outside.
:::

Every region has such a [[species-area-relationship>]], with other numbers and often another form of curve. Volume L8 has them.

## Two reasons in one curve

Why does a larger square hold more? Two reasons mix. The first is a matter of the count: more ground holds more individuals, and more individuals include more of the rare kinds. This would work even if the forest were the same everywhere. The second is that a larger square takes in other kinds of place, such as a stream or a dry slope. @sec:many-places-in-one-forest goes after those places.

Area matters for loss too. A species with a large range has many trees, and one storm does not reach them all. Chapter 14, Patches on a map, takes the thought to small fragments.

## The same climate, another past

Now time. Europe, eastern North America and eastern Asia have regions with much the same warmth and rain. Do forests there hold the same number of kinds? A study compared 47 forest plots and took out the effects of climate and of the number of stems. At equal climate, the plots in Europe had about one fifth of the species of those in temperate Asia. Those in North America had about two fifths [@ricklefs2016]. These shares are our arithmetic from the printed table of the study.

Today's climate cannot be the cause of a difference that remains when climate is equal. The past is a good suspect. Europe once had many genera of trees that it has no more, and some of them grow in Asia and America to this day. In the cold ages of the last few million years they were lost from Europe. The genera that came through tolerate more cold than those that did not [@svenning2003].

But three continents are only three cases. They also differ in size, in the shape of their mountains and in how split up they are. The authors of the comparison name these causes together with the ice, and three cases cannot separate them.

## Do it: double the square

::: lab lab:l1-13-double-the-square (How many kinds does a doubled square add?) {kind=home kit=kitchen hazard=1 minutes=60 replicates=3 people=none control="a second and a third corner of the same lawn, counted in the same way"}
*Question.* How many new kinds of plant come with each doubling of the area on a lawn, a roadside or a yard?

*Your prediction.* Write down the number of kinds that you expect on a quarter of a square metre and on 4 square metres.

::: safety
Work on a lawn or in a yard where you may be, away from cars and out of the midday heat. Go inside when you hear thunder. Look before you put your hand down: ants, snakes, broken glass and the droppings of dogs lie in grass. Check your skin for ticks afterwards. Eat nothing that you find.
:::

*Work.*
1. Lay out a square of 50 cm by 50 cm with string and four sticks. Count the kinds of plant in it. You need no names: write "round leaf, hairy" or draw the leaf.
2. Double it to 50 cm by 100 cm and write down only the kinds that are new.
3. Double again to 1, 2 and 4 square metres.
4. Do the same from two other corners, and take the mean of the three counts for each size.
5. Draw the mean number of kinds against the number of doublings.
6. Pull no plant out. Take the string and the sticks with you when you leave.

*What could be wrong.* Two kinds may look the same when they are young, and one kind can have two leaf shapes. Then your count is too low or too high, but the shape of the curve suffers less.

*Next.* Count a mown lawn and an edge that nobody mows. Compare the first square and the kinds added for each doubling: do both change?
:::

::: check chk:l1-13-next-doubling
Suppose that the plot on the island had 64 hectares. What does the rule predict for $S$? Name one reason why the true number could lie below it and one why it could lie above.
:::

::: check chk:l1-13-europe-and-asia
Why is it important that the comparison of Europe and Asia took out the effect of climate first?
:::
