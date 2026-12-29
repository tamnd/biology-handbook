---
title: Testing the front
---

The formula gives 11 for the muskrats. This is no triumph yet. We *chose* $D$ so that 11 would come out. A fair test goes the other way round. Somebody measures $r$ in one place, $D$ in another, works out the speed, and only then looks at the front.

## A front in a channel

*Tetrahymena* is a single cell, shaped like a pear and covered with beating hairs. It wanders and it divides, as our model asks. In 2014 Andrea Giometto and co-workers let it run a race [@giometto2014].

::: evidence ev:f5-13-ciliate-front (Can the speed be known before the race?)
*Question.* Does a front run at $2\sqrt{rD}$ when both numbers are measured in other experiments?

*Method.* In five channels cells were put in evenly, so that no front could form. Their number over three days gave the growth, $r = 4.9 \pm 0.5$ per day. Videos of 12 minutes in four other channels gave the paths of single cells, and so the wandering, $D = 140 \pm 10$ square centimetres per day. For the race, cells were set down at one end of channels 2 metres long [@giometto2014].

*Observation.* Six channels ran the race, all filled in the same way, and the density along each was measured for four days.

*Result.* The formula says $2\sqrt{4.9 \times 140} = 52$ centimetres per day. The six fronts ran at 46 to 58 centimetres per day, and their mean was 52.

*Rules out.* That the formula only repeats what was put into it. No speed of a front was used to find $r$ or $D$.

*Open.* The six fronts differed from each other, and the equation has no place for that. A model in which each cell divides and dies by chance gives such differences. How much they matter for wild animals is not settled by a channel.
:::

## Back to the muskrat

For the muskrat nobody could make six Europes. The growth rate was estimated in several countries, from 0.2 to 1.1 per year. Two estimates of $D$ are 51 square kilometres per year from the Netherlands and 230 from Finland [@shanafelt2023]. A third pair, $r = 1.39$ and $D = 22.97$, gives 11.3 kilometres a year, the pace of the front to the last digit. We could not find out whether this $D$ was itself worked out from the front, so we leave the pair aside.

::: example ex:f5-13-muskrat-range (A wide prediction)
Take the slow corner and the fast corner. With $r = \qty{0.2}{1/yr}$ and $D = \qty{51.2}{km^2/yr}$:
$$ v = 2\sqrt{\qty{0.2}{1/yr} \times \qty{51.2}{km^2/yr}} = \qty{6.4}{km/yr}. $$
With $r = \qty{1.1}{1/yr}$ and $D = \qty{230}{km^2/yr}$:
$$ v = 2\sqrt{\qty{1.1}{1/yr} \times \qty{230}{km^2/yr}} = \qty{31.8}{km/yr}. $$
The line of @fig:f5-13-radius climbs by 11.3 a year, which is inside.
:::

Compare the two tests. The one with the cells could easily have failed, and it did not. The one with the muskrats is weaker, for a wide range is hard to miss. The model *can* explain the steady march. It has not shown why the pace was 11 and not 20.

## When the formula fails

The most famous failure is an oak. After the last ice age the oaks came back to the north of Britain. In 1899 Clement Reid pointed out that an oak "probably had to travel fully six hundred miles and this, without external aid, would take something like a million years" [@lewisspread]. The ice had been gone for far less than that. The riddle has the name *Reid's paradox*.

::: estimate est:f5-13-oak-steps (How far must an acorn go?)
An oak wood must move 1,000 kilometres in 300 generations, so 3.33 kilometres per generation. Suppose that each oak leaves 1,000 grown oaks in empty land. This is a generous guess. The growth rate is then $\ln 1000 = 6.9$ per generation. Turn $v = 2\sqrt{rD}$ round:
<!-- bhb:allow U003 the numbers are per generation, in kilometres -->
$$ D = \frac{v^2}{4r} = \frac{3.33^2}{4 \times 6.9} = 0.40. $$
This is in square kilometres per generation, so the usual step in one generation is $\sqrt{2 \times 0.40} = 0.9$ kilometres. So the *typical* acorn would have to grow up almost a kilometre from its mother. Acorns fall under the tree.
:::

What went wrong is the word *typical*. Diffusion counts on many small steps. A jay carries an acorn a long way and forgets it, or a flood does. This happens to one acorn in thousands, and that one starts a new wood far ahead of the front. James Clark and co-workers showed that a few long steps can solve the riddle [@clark1998]. The mean step hardly changes, and the front goes much faster.

So look at the assumptions one by one.

| If in truth | then the front | because |
| --- | --- | --- |
| a few individuals make long jumps | runs faster, and may speed up | new colonies start far ahead |
| a small group dies out (the Allee effect of Chapter 5) | runs slower, or stands still | the few in front do not grow |
| whole animals are counted, and chance plays its part (Chapter 12, Small numbers) | runs a little slower | there is no tenth of a muskrat far ahead |

A front that is faster than $2\sqrt{rD}$, with well-measured numbers, therefore tells you something: look for the one who carries.

::: check chk:f5-13-was-it-a-test
A team fits $r$ and $D$ to the map of a spreading beetle until the front has the right speed. Then they write that the model predicts the spread well. What is wrong with this sentence, and what would you ask them to measure?
:::

::: check chk:f5-13-faster-front
A water plant spreads along rivers three times as fast as $2\sqrt{rD}$ says. Name two explanations and one observation that could tell them apart.
:::
