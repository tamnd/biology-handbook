---
title: Where copying begins
---

Take the oldest picture of this chapter once more: a loop of grains that is split in two for a part of its way. There are two places where the tracks meet. Is one of them the start, standing still, and the other a moving fork? Or do both move?

Cairns thought of one fork that runs all the way round [@cairns1963b]. The picture of a single moment cannot tell. A photograph of two people on a road does not say who is walking.

## Two forks, not one

David Prescott and Peter Kuempel found a way to put time into the picture. They let *E. coli* begin its copying in weakly radioactive food and then gave it strongly radioactive food for a few minutes. DNA that is made first gives thin rows of grains, and DNA that is made last gives dense rows. If one fork moves, a track has *one* dense end. If both move, it has dense ends on *both* sides. They saw dense grains at both ends [@prescott1972]. Both forks move, away from each other.

::: definition def:g2-03-origin-of-replication (Origin of replication) {lean="none: a place on a chromosome, found by experiment"}
An **origin of replication** is a place on a chromosome where the double helix is opened and copying begins. Two forks leave it, one in each direction.
:::

The ring of *E. coli* has one origin (@fig:g2-03-origins, left). It is about 250 pairs long. Certain proteins know its letters. They bind there, bend the DNA and open a stretch that is rich in A and T. You know from Chapter 2, The double helix, why such a stretch comes apart more easily. Then two helicases go on, and two forks set out.

::: figure fig:g2-03-origins {fig=g2-03-origins width=1 alt="Left: the ring of DNA of E. coli, open at the top, with two forks that move away from one origin in the two directions and will meet at the bottom. It has 4.64 million base pairs. Right: a stretch of a human chromosome at three times. First two short bubbles are open, later four bubbles of different sizes, and at the end the bubbles have met and the stretch is two double helices."}
Left: one origin and two forks on the ring of *E. coli*. Right: a stretch of a human chromosome with many origins, at three times. Bubbles that meet become one.
:::

## The time for a bacterium

Now you can turn a length into a time. Think of two teams that paint a fence round a field. They start at the same gate, go opposite ways, and are done when they meet. Each team paints half of the fence. So

$$ t = \frac{L}{2 v}, $$

where $L$ is the length of the ring in pairs, $v$ the speed of one fork in pairs per second, and 2 the number of forks.

::: estimate est:g2-03-time-ecoli (How long does *E. coli* need?)
The ring has $L = 4639221$ pairs [@blattner1997]. In good food at 37 °C a fork covers about 1,000 pairs in a second [@okazaki2017]. So
$$ \frac{4639221}{2 \times 1000} = 2320 $$
seconds, and $2320/60 = 38.7$ minutes.

Stephen Cooper and Charles Helmstetter measured this time in growing cells and found about 40 minutes [@cooper1968]. If you put 40 minutes in and ask for the speed, you get $4639221/(2 \times 2400) = 966$ pairs per second.
:::

Now comes a riddle. In rich broth *E. coli* divides every 20 minutes. Copying takes 40, and the cell needs about 20 more to divide. How can a cell be born faster than its DNA is copied?

Cooper and Helmstetter solved it. The cell does not wait. It starts the next round while the last one is still running. So a cell in rich broth is born with DNA that is already half copied, and the copies are being copied too. The time for *one* round stays 40 minutes. The time *between* two starts is 20. A baker does the same with bread that needs 40 minutes: put in a loaf every 20 minutes, and every 20 minutes a loaf comes out.

## The time for a human

Joel Huberman and Arthur Riggs stretched DNA from cells of a hamster and of a human on slides, after a short time in radioactive food. They did not see one long track. They saw many short tracks in a row on the same thread, like stitches [@huberman1968]. A chromosome of an animal is copied from many origins, and two forks leave each.

::: estimate est:g2-03-time-human (How long does a human chromosome need?)
Vadim Chagin and co-workers measured forks in a line of human cells, HeLa. A fork made 1.65 thousand pairs in a minute, that is $1650/60 = 27.5$ pairs in a second [@chagin2016]. This is 35 times slower than in *E. coli*.

*One origin.* Chromosome 1 has about 248 million pairs [@nurk2022]. With one origin in the middle, each fork has 124 million to go:
$$ \frac{124000}{1.65} = 75200 $$
minutes, or $75200/1440 = 52$ days. The cells copied all their DNA in 570 minutes, nine and a half hours.

*How many at least?* In 570 minutes a pair of forks covers $2 \times 1.65 \times 570 = 1880$ thousand pairs. So chromosome 1 needs at least $248000/1880 = 132$ origins, if all start in the first minute.

*How many are there?* The study found one origin every 189 thousand pairs, on average. That gives $248000/189 = 1310$ on chromosome 1. If all of them started together, the forks would meet after $189/(2 \times 1.65) = 57$ minutes.
:::

So the cell has ten times more origins than it needs at least, and yet it takes ten times longer than it could. Both numbers say the same thing: the origins do not start together. At any moment about one in ten is at work. Some parts of a chromosome are always copied early and others late. Why the cell does it in this order is a question that is still open in part.

Each origin may start only once in one round. If it started twice, a stretch would be copied twice, and the daughter cells would get different amounts of DNA. Cells of animals and plants prepare all origins before copying begins and cannot prepare a new one until they have divided. Volume G9 tells how.

::: check chk:g2-03-three-origins
A made-up ring of 6 million pairs has fork speeds of 1,000 pairs per second. How long does copying take with one origin? And with three origins, spaced evenly?
:::

::: check chk:g2-03-stuck-fork
In a cell of *E. coli* one of the two forks gets stuck soon after the start. The other goes on. How long does the round take now? Why does a stuck fork do less harm on a human chromosome?
:::
