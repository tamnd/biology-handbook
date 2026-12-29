---
title: Why the last finds stop too early
---

The hills round the Hell Creek in Montana are grey and bare, cut by rain into gullies. High on the slopes runs a thin dark line. Below it lie the bones of *Triceratops* and *Tyrannosaurus*. For years people climbed up from the bones to the line and found the same: near the top the bones stop. Two or three metres of rock below the line held none.

William Clemens had collected there for many seasons, and this gap was a good argument against the asteroid. If the dinosaurs had been gone before the line was laid, no asteroid could have killed them.

Luis Alvarez looked at the same numbers with other eyes. The 17 highest skeletons lay about one metre from each other, going up. How close to the line should you then expect the last one? Not on it, he said, but about one metre below. Clemens's highest one was two metres below the iridium [@alvarez1987].

Who was right? You can find out with a bowl and some slips of paper.

## The gap that must be there

Think of a wall of rock of 12 metres, and of a kind of animal that lived all through the time of the wall until its upper edge. Its finds lie at random levels. We throw them in with closed eyes. How far is the highest find from the edge?

With one find the answer is easy: it lies anywhere, so on average in the middle, 6 metres from the edge. With two finds the wall falls into three pieces: below the lower find, between the two, and above the upper find. Does any piece have a reason to be longer than the others, on average? No. Then each has 4 metres.

| Finds in 12 metres | Pieces of the wall | Mean length of the top piece |
| --- | --- | --- |
| 1 | 2 | 6 m |
| 2 | 3 | 4 m |
| 3 | 4 | 3 m |
| 5 | 6 | your answer |
| 11 | 12 | your answer |

The last two are 2 metres and 1 metre. Now write $n$ for the number of finds and $L$ for the length of the wall.

::: proposition prop:e4-14-mean-gap (The mean gap above the last find)
Of $n$ points placed evenly at random and independently on a stretch of length $L$, the mean distance from the last point to the end is
$$ \frac{L}{n+1}. $$
Here $n$ is at least 1 and $L$ is above 0.
:::

::: proof
Take a circle whose circumference is $L$. Put $n+1$ points on it, evenly at random and independently. They cut the circle into $n+1$ arcs. Nothing sets one arc apart from another, so all arcs have the same mean length. Together they are always the whole circle, $L$. So the mean length of each arc is $L/(n+1)$.

Now cut the circle at the first of the points and unroll it. You get a straight stretch of length $L$. The other $n$ points lie on it evenly at random and independently, for the place of the first point tells nothing about theirs (@fig:e4-14-gap). The arc that ends at the cut has become the stretch from the last point to the end. Its mean length is still $L/(n+1)$.
:::

::: figure fig:e4-14-gap {fig=e4-14-gap width=1 alt="Two panels. Panel a: a circle with six points, one of them hollow and marked cut here. The arc before it is drawn thick. Panel b: a level line with five filled points. The thick piece now reaches from the last point to the right end and is marked gap. Below it stands: five finds, six pieces."}
The step of the proof with five finds. The hollow point on the circle is where we cut. On the line it has become the two ends. The thick arc and the thick piece are the same.
:::

The proposition holds for finds that lie evenly at random. Rock is not so kind: a river bed keeps bones, and a layer of soil may dissolve them. So use the number as a first guess.

::: example ex:e4-14-hell-creek-gap (Seventeen finds and a gap of two metres)
Let 17 finds lie evenly at random in the 18 metres below the line. The mean gap is $18 / (17+1) = 1$ metre. Is a gap of 2 metres then strange? The highest find is 2 metres or more below the line only if all 17 lie in the lower 16 metres. The chance is
$$ \left( \frac{16}{18} \right)^{17} = 0.135. $$
That is about one wall in seven. That is no proof that the dinosaurs had gone.
:::

So the gap in Montana was no argument against the asteroid, and none for it. It was what you find when large bones are rare.

## Many species, one line

Now take many species at once. Some are common and leave forty finds in the wall, and some leave one. In @fig:e4-14-last-finds all of them live until the same day.

::: figure fig:e4-14-last-finds {fig=e4-14-last-finds width=1 alt="Ten columns of dots, one for each made-up species, in a wall of 20 metres. A line at the top is the day on which all end. The first species has 40 finds and its highest lies 0.2 metres below the line. The last three have 4, 3 and 1 finds, and their highest lie 6.2, 9.1 and 12.4 metres below it. The highest dots together look like a slope."}
Ten species with made-up finds. A computer threw the finds evenly at random into 20 metres of rock. All ten species live until the line. The orange dot in each column is the last find.
:::

Cover the line at the top with your hand. What do you see? Species drop out one after the other, over more than 12 metres of rock. It looks like a slow decline. In truth all ended together. The rare ones only seem to go first.

In 1982 Philip Signor and Jere Lipps put this into words: if finds are few, a sudden loss looks gradual in the record [@signor1982].

::: definition def:e4-14-signor-lipps-effect (Signor-Lipps effect) {concept=signor-lipps-effect lean="none: a name for a pattern in the finds"}
The **Signor-Lipps effect** is this: the last find of a species lies, as a rule, below its true end, and the rarer the finds are, the further below. So a group whose species all end at one moment looks in the rock as if it had faded away.
:::

The same holds at the other end: the oldest find so far of a group is younger than its true beginning.

::: simulation sim:e4-14-last-fossil (Fifty species that end on one day) {sim=last-fossil}
The program `last-fossil` lets 50 species live for 10 million years, and then all of them end on the same day. Each species leaves 9 finds, and each find is equally likely at each moment of its life. All the numbers are made up. The program writes the finds to `sims/E4/last-fossil/out/`. Now read them as a person in the field would, from the last find of each species. Two million years before the end, 42 of the 50 species still have a later find. One million years before the end it is 30 species, and 100,000 years before the end it is 2. The species seem to go one by one, but all 50 were alive until the last day. The mean gap between the last find and the true end is 1.01 million years. The exact value is $L/(n + 1) = 10/10 = 1$ million years. The shortest gap is 0.05 and the longest 4.03 million years.

*What it leaves out.* Real finds lie in the beds that keep fossils, and one gap in the rock cuts off many species at once. Some species leave many fossils and others few. The program does not show that a real loss took one day. It shows that last finds that fade out do not speak against it.

*What to change.* In the folder `sims`, run `go run ./E4/last-fossil -finds 99`. One million years before the end all 50 species still have a later find, and the mean gap is 0.10 million years. Then run it with `-finds 2`, for species that are rare as fossils. Before you look, say how many of the 50 will still have a find in the last million years.
:::

::: lab lab:e4-14-slips-in-a-bowl (The last slip in the bowl) {kind=home kit=kitchen hazard=0 minutes=40 days=1 replicates=10 people=none organisms="none" control="the exact mean gap for each number of draws, from the proposition"}
*Question.* How far from the end is the last find, when you know that the end is at 100?

*Your prediction.* You draw 4 numbers from 1 to 100. How far below 100 is the largest, on average? And with 9 numbers?

::: safety
Cut with the scissors pointing away from you. Nothing else here can hurt you.
:::

*You need.* A bowl and 100 paper slips of the same size with the numbers from 1 to 100. A slip is a level in a wall of 100 centimetres.

*Steps.*

1. Draw a slip, write its number, put it back and stir. Do this 4 times. That is one species with 4 finds.
2. Subtract the largest number from 100.5, the upper edge of the wall.
3. Do this for 10 species with 4 finds, and then for 10 species with 9.
4. Take the mean gap of each ten.

*From counts to an answer.* The proposition gives $100/5 = 20$ for 4 finds and $100/10 = 10$ for 9. Look whether your second mean is near half the first.

*What could be wrong.* Slips that stick together. Then the draws are not independent.

*Next.* Take the slips 81 to 100 out and draw again. This is a group that ended early. How many draws do you need before you would notice?
:::

## Were the dinosaurs fading?

Had the dinosaurs been getting fewer for a long time before the end?

::: evidence ev:e4-14-highest-horn (A horn right under the line)
*Question.* Is there a zone of three metres below the boundary in which no dinosaur lived?

*Method.* Tyler Lyson and co-workers searched the rock close to the boundary in the Hell Creek hills of Montana. They set the boundary by the change in pollen, layer by layer, at the place of the find itself [@lyson2011].

*Control.* The pollen of the same trench. Without it, one would only know the distance to a dark line that may not be the boundary.

*Result.* The brow horn of a horned dinosaur lay in place, at most 13 centimetres below the boundary.

*Rules out.* An empty zone of three metres at that place. At least some dinosaurs lived there shortly before the end.

*Open.* How many. One horn tells that a group was there and not how common it was.
:::

Christopher Dean and co-workers asked the same of North America as a whole. In the last part of the Cretaceous the share of places with dinosaurs stayed about even. What fell was the chance to find them, for less rock of the right kind is open to us [@dean2025]. In New Mexico, Andrew Flynn and co-workers dated a rich dinosaur fauna to the last few hundred thousand years [@flynn2025].

The other view has its data too. Manabu Sakamoto and co-workers worked with family trees of dinosaurs. In their result new kinds came more slowly than old ones were lost, for tens of millions of years before the end; only the duck-billed and the horned dinosaurs did better [@sakamoto2016]. How far such trees suffer from missing finds is still argued. Most of what we know comes from western North America, and good rock from other continents would settle it.

In the sea there are far more finds, and there the test is sharper. In sea floor rock of western Europe, Charles Marshall and Peter Ward worked out how far up the ammonites may have lived, given the gaps between finds. Some kinds, up to nine, may have ended or grown rare a little earlier, when the sea fell. Still there is a large loss at or near the boundary itself [@marshall1996]. On Seymour Island the ammonites go up to the last metres below the boundary [@witts2016].

So before you ask why the species went one by one, ask how many finds you have of each.

::: check chk:e4-14-slope
In a wall the common species end near the boundary and the rare ones lower down. In a second wall some of the most common species end lower down too, with dozens of finds. In which wall is there a sign of a true early loss?
:::
