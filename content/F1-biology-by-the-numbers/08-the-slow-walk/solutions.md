---
title: Solutions
---

## Are you ready?

::: answer chk:f1-08-ready
1. Two numbers differ by an order of magnitude when one is about ten times the other. Two orders of magnitude is about a hundredfold, three about a thousandfold.
2. The square grows a hundredfold. Ten times the quantity gives $10^2 = 100$ times the square.
3. The square root of 100 is 10, and the square root of 10000 is 100.
4. Give it as an honest range, such as "about \qty{1}{} to \qty{3}{}", or as a single figure with a stated factor either way, rather than as one exact value with many digits.
5. A bacterium such as *E. coli* is about \qty{1}{} to \qty{2}{\micro m} across; one of your body cells is about \qty{10}{} to \qty{20}{\micro m} across, ten to twenty times wider.
:::

## Check yourself

::: answer chk:f1-08-coin-walk
No. Ending three steps to the right after one round is ordinary chance; a fair coin does this often. To call the coin biased you would watch many rounds and look at the average end place. A fair coin keeps that average near zero, swinging to both sides. A biased coin drifts the same way round after round, so the average sits well off zero.
:::

::: answer chk:f1-08-why-square
Because a square is never negative. The plain distances are positive to the right and negative to the left, and they cancel, so their mean is zero. Squaring turns every distance positive, so the leftward and rightward walkers no longer cancel. The mean of the squares then grows with the spread of the crowd, which is what you want to measure.
:::

::: answer chk:f1-08-double-time
After two seconds the mean square displacement is twice its one-second value; after four seconds it is four times, because the mean square grows in step with the time. The typical distance is the square root, so from one second to four seconds it grows by $\sqrt{4} = 2$, a factor of two.
:::

::: answer chk:f1-08-straight-and-bent
The mean square displacement grows in step with the time, so its graph is a straight line through the start. The typical distance is the square root of the mean square, and the square root of a straight line is a curve that bends over. One walk, two measures: the mean square is straight, and its root bends.
:::

::: answer chk:f1-08-what-sets-d
A small molecule gives a larger $D$, and a large one a smaller $D$. A warm medium gives a larger $D$, and a cold one a smaller $D$. A thin, watery medium gives a larger $D$, and a thick, syrupy one a smaller $D$. A clear medium gives a larger $D$, and a crowded one a smaller $D$.
:::

::: answer chk:f1-08-protein-vs-small
Two reasons stack up. The molecule: a protein is far larger and heavier than a small molecule, so it moves more slowly through water on its own. The medium: the inside of a cell is crowded, and the crowd slows a large molecule about tenfold while barely slowing a small one. Together the two give about a hundredfold difference.
:::

::: answer chk:f1-08-five-times-wider
Five times the width gives $5^2 = 25$ times the time. So the molecule needs about $25 \times \qty{0.2}{s} = \qty{5}{s}$ to cross the wider cell.
:::

::: answer chk:f1-08-same-law
Because the distance enters as a square. The bacterium is only a micrometre across, and a micrometre squared is tiny, so the time is tiny. The nerve is a metre long, and a metre squared is enormous next to a micrometre squared, so the time is enormous. The same rule gives half a millisecond at one size and sixteen years at the other.
:::

::: answer chk:f1-08-why-small
A cell is served through its surface, and the supply must reach the inside by diffusion. As the cell grows, the path across it grows, and the diffusion time grows as the square of the path. So the middle of a large cell waits far longer than its surface, and it starves while the edge is well fed. The surface-to-volume ratio falls as the cell grows as well, so both effects limit how large a cell that lives by diffusion can be.
:::

::: answer chk:f1-08-motor-vs-diffusion
A motor carries its cargo in a straight line, so its time grows in step with the distance, $x/v$. Diffusion treads old ground, so its time grows with the square of the distance, $x^2/(2D)$. Over a short distance the square is small and diffusion wins. Over a metre the square is crushing, millions of times larger than the straight-line time, so the motor wins by a wide margin.
:::

::: answer chk:f1-08-recall
1. A random walk is a chain of short steps, each in a direction set by chance, with no memory of the step before. The reach grows as the square root of the number of steps because the walk doubles back on itself and treads old ground, so most steps add no new distance.
2. $\langle x^2\rangle = 2Dt$. The left side is the mean square of the distance from the start, an area. The right side is twice the diffusion coefficient times the time. The mean square grows in step with the time.
3. $D$ measures how fast the walk spreads, in an area for each second. A small molecule in water has $D \approx \qty{1000}{\micro m^2/s}$; a protein in a cell has $D \approx \qty{10}{\micro m^2/s}$, about a hundred times slower.
4. $t \approx x^2/(2D)$. Ten times the distance gives a hundred times the time.
5. About half a millisecond to cross a bacterium, about a fifth of a second to cross a body cell, and about sixteen years to travel the length of a nerve.
6. The bacterium is about a micrometre across, so the walk is quick, under a millisecond. The nerve is a metre long, and because the time grows as the square of the distance, the walk would take years. Diffusion suits the short distance, not the long one.
7. It pumps: it carries cargo on motor proteins along tracks, or it pushes a flow such as blood. The time of a motor or a flow grows in step with the distance, not with its square, so over a long distance it beats diffusion by a wide margin.
8. The square root of \qty{2500}{} is \qty{50}{}, and the square root of \qty{1e6}{} is \qty{1000}{}.
9. Because the inputs are each good to only about one figure, so the answer is a rough size with a factor of two or three either way. A single exact figure would claim a certainty the estimate does not have; a range is honest about what it can and cannot tell you.
10. A cell feeds and signals by diffusion across its width, and the diffusion time grows as the square of the width, so a cell must stay small to be served fast enough. A large cell, such as a nerve or an egg, must be thin, or must stir its contents and run motors, so that nothing waits on the slow walk.
:::

## Problems

::: answer exr:f1-08-square-factors
1. \qty{0.2}{s}. 2. \qty{0.45}{s}. 3. \qty{5}{s}.
:::

::: solution exr:f1-08-square-factors
The time grows as the square of the width.
1. Twice the width gives $2^2 = 4$ times the time: $4 \times \qty{0.05}{s} = \qty{0.2}{s}$.
2. Three times gives $3^2 = 9$ times: $9 \times \qty{0.05}{s} = \qty{0.45}{s}$.
3. Ten times gives $10^2 = 100$ times: $100 \times \qty{0.05}{s} = \qty{5}{s}$.
:::

::: answer exr:f1-08-true-false
1. False. 2. True. 3. False. 4. True.
:::

::: solution exr:f1-08-true-false
1. False: twice the distance takes four times the time, because the diffusion time grows as the square of the distance.
2. True: $D$ has units of an area for each second, from $\langle x^2\rangle = 2Dt$.
3. False: a molecule has no sense of where it is needed; it walks at random, and a net flow appears only because a place that takes molecules up is refilled from the richer surroundings.
4. True: a small molecule crosses a \qty{1}{\micro m} bacterium in about \qty{5e-4}{s}, half a thousandth of a second.
:::

::: answer exr:f1-08-crossing-time
1. \qty{0.05}{s}. 2. A hundred times longer than across a bacterium.
:::

::: solution exr:f1-08-crossing-time
1. $t = x^2/(2D) = (\qty{10}{\micro m})^2 / (2 \times \qty{1000}{\micro m^2/s}) = \qty{100}{\micro m^2} / \qty{2000}{\micro m^2/s} = \qty{0.05}{s}$.
2. The bacterium, \qty{1}{\micro m} wide, takes $\qty{1}{\micro m^2}/\qty{2000}{\micro m^2/s} = \qty{5e-4}{s}$. The ratio is $0.05/0.0005 = 100$. Ten times the width, a hundred times the time.
:::

::: answer exr:f1-08-what-is-d
1. A smaller molecule and a warmer medium (also a thinner or less crowded medium). 2. A larger molecule and a colder medium (also a thicker or more crowded medium). 3. Because the walk's reach is an area that grows with time, so $D$ is an area over a time.
:::

::: solution exr:f1-08-what-is-d
1. $D$ is larger for a small, light molecule, and for a warm medium, because heat is motion. A thin, watery medium and a clear, uncrowded one also raise it.
2. $D$ is smaller for a large, heavy molecule, and for a cold medium. A thick medium and a crowded one also lower it.
3. From $\langle x^2\rangle = 2Dt$, the left side is an area and the time is on the right, so $D$ must be an area divided by a time. It is not a speed, because the walk's reach grows as an area with time, not as a distance with time.
:::

::: answer exr:f1-08-name-the-walk
1. The left and right steps cancel. 2. The squared distances do not cancel. 3. $\langle x^2\rangle = 2Dt$.
:::

::: solution exr:f1-08-name-the-walk
1. Each walker is as likely to step left as right, so across the crowd the positions are spread evenly to both sides and their plain average stays at the start.
2. Squaring each distance makes it positive, so left and right no longer cancel. The mean of the squares grows as the crowd spreads, in step with the number of steps and so with the time.
3. The mean square displacement grows in step with the time, $\langle x^2\rangle = 2Dt$.
:::

::: answer exr:f1-08-root-table
1. About \qty{1.4}{\micro m}, \qty{45}{\micro m}, and \qty{450}{\micro m}. 2. About 300 times. 3. The distance grows as the square root of the time.
:::

::: solution exr:f1-08-root-table
1. The typical distance is $\sqrt{2Dt}$ with $D = \qty{1000}{\micro m^2/s}$. At \qty{1}{ms} it is $\sqrt{2000 \times 0.001} = \sqrt{2} \approx \qty{1.4}{\micro m}$. At \qty{1}{s} it is $\sqrt{2000} \approx \qty{45}{\micro m}$. At \qty{100}{s} it is $\sqrt{200000} \approx \qty{450}{\micro m}$.
2. The time grew by \qty{1e5}{} from first to last, and the distance by $450/1.4 \approx 320$, which is about $\sqrt{\qty{1e5}{}} \approx 300$.
3. Because the distance is the square root of the time, so its factor is the square root of the time's factor.
:::

::: answer exr:f1-08-protein-in-cell
1. \qty{20}{s}. 2. \qty{0.2}{s}. 3. The protein is about 100 times slower, because its $D$ is 100 times smaller.
:::

::: solution exr:f1-08-protein-in-cell
1. $t = (\qty{20}{\micro m})^2 / (2 \times \qty{10}{\micro m^2/s}) = \qty{400}{\micro m^2} / \qty{20}{\micro m^2/s} = \qty{20}{s}$.
2. $t = (\qty{20}{\micro m})^2 / (2 \times \qty{1000}{\micro m^2/s}) = \qty{400}{\micro m^2} / \qty{2000}{\micro m^2/s} = \qty{0.2}{s}$.
3. The ratio is $20/0.2 = 100$. The protein is slower because its diffusion coefficient is a hundred times smaller: it is larger than a small molecule, and the crowd of the cell holds it up.
:::

::: answer exr:f1-08-oxygen-tissue
1. About \qty{0.6}{s}. 2. Yes, well under a second. 3. Because the time grows as the square of the spacing, so the vessels must stay close.
:::

::: solution exr:f1-08-oxygen-tissue
1. $t = (\qty{50}{\micro m})^2 / (2 \times \qty{2000}{\micro m^2/s}) = \qty{2500}{\micro m^2} / \qty{4000}{\micro m^2/s} \approx \qty{0.6}{s}$.
2. Under a second is quick enough to keep the cells supplied moment to moment.
3. Double the spacing and the time grows fourfold, so beyond about \qty{100}{\micro m} the cells in the middle would run short of oxygen. The square law sets how far apart the vessels can be.
:::

::: answer exr:f1-08-derive-rule
1. An area equals twice $D$ times a time. 2. $t = x^2/(2D)$. 3. $k^2$ times.
:::

::: solution exr:f1-08-derive-rule
1. The left side is the mean square of the distance a walker has gone, an area. The right side is twice the diffusion coefficient times the time elapsed.
2. Put $x^2$ for $\langle x^2\rangle$: $x^2 = 2Dt$. Divide by $2D$: $t = x^2/(2D)$.
3. Replace $x$ by $kx$: the time becomes $(kx)^2/(2D) = k^2 x^2/(2D)$, which is $k^2$ times the original. Ten times the distance, a hundred times the time.
:::

::: answer exr:f1-08-crossover
1. \qty{20}{\micro m}. 2. Below it diffusion is quicker; above it the motor is quicker. 3. Diffusion's time grows as the square, the motor's in step with the distance.
:::

::: solution exr:f1-08-crossover
1. Set $x^2/(2D) = x/v$. Divide both sides by $x$: $x/(2D) = 1/v$, so $x = 2D/v = 2 \times \qty{10}{\micro m^2/s} / \qty{1}{\micro m/s} = \qty{20}{\micro m}$.
2. Below \qty{20}{\micro m} the diffusion time is the smaller, so diffusion is quicker. Above it the motor time is the smaller, so the motor is quicker.
3. Diffusion's time grows with the square of the distance and the motor's only in step with the distance, so the short distance favours diffusion and the long one favours the motor.
:::

::: answer exr:f1-08-knows-nothing
1. A molecule cannot sense a need or a direction. 2. "Oxygen is used up inside the cell, so fewer oxygen molecules walk out than walk in, and the random walk gives a net move inward." 3. The cell lowers the inside count by using the oxygen, so the walk refills it from the richer outside.
:::

::: solution exr:f1-08-knows-nothing
1. The sentence gives the molecule a purpose it cannot have. Oxygen cannot sense that the cell needs it, nor which way the cell lies. It only walks at random.
2. A true version: "Oxygen is used up inside the cell, so there are more oxygen molecules outside than in. The random walk then carries more molecules in across the membrane than out, so oxygen moves in." No molecule aims; the net move is a sum of aimless walks.
3. Because the cell keeps the inside count low by using the oxygen, each random walk is more likely to start from the richer outside than the poorer inside, so the sum of all the walks is a steady flow inward, down the difference in count.
:::

::: hint exr:f1-08-nerve
For part 1 keep everything in metres and seconds: $D = \qty{10}{\micro m^2/s} = \qty{1e-11}{m^2/s}$, and a year is about \qty{3e7}{s}. For part 2 a motor at \qty{1}{\micro m/s} covers \qty{1}{m} in $\qty{1}{m}/\qty{1e-6}{m/s}$ seconds; turn that into days.
:::

::: answer exr:f1-08-nerve
1. About \qty{5e10}{s}, roughly 1600 years. 2. About \qty{1e6}{s}, roughly 12 days. 3. The motor's time grows in step with the distance, the diffusion time with its square, so the motor wins hugely over a metre but is not worth it over a micrometre.
:::

::: solution exr:f1-08-nerve
1. $t = x^2/(2D) = (\qty{1}{m})^2 / (2 \times \qty{1e-11}{m^2/s}) = \qty{5e10}{s}$. Dividing by \qty{3e7}{s} for a year gives about 1600 years, longer than any cell lives.
2. The motor covers \qty{1}{m} at \qty{1e-6}{m/s}, so $t = \qty{1}{m}/\qty{1e-6}{m/s} = \qty{1e6}{s}$, which is about 12 days.
3. Over a metre the square law makes diffusion's time ruinous, millions of times the motor's, so the motor is far better. Over a micrometre the diffusion time is already tiny, smaller than the motor's straight-line time, so the motor would be the slower choice and is not worth the energy.
:::

::: hint exr:f1-08-max-cell
For part 1 you want the width $x$ whose diffusion time is \qty{1}{s}. Either set $x^2/(2D) = \qty{1}{s}$ and solve for $x$, or use the typical distance $\sqrt{2Dt}$ for \qty{1}{s}. They give the same width.
:::

::: answer exr:f1-08-max-cell
1. About \qty{45}{\micro m}. 2. Body cells, about \qty{20}{\micro m}, are well under this, so they cross in under a second. 3. A giant cell must be thin, or stir its contents and run motors, rather than wait for diffusion.
:::

::: solution exr:f1-08-max-cell
1. Set $x^2/(2D) = \qty{1}{s}$, so $x = \sqrt{2D \times \qty{1}{s}} = \sqrt{2 \times \qty{1000}{\micro m^2/s} \times \qty{1}{s}} = \sqrt{\qty{2000}{\micro m^2}} \approx \qty{45}{\micro m}$.
2. Your body cells, about \qty{20}{\micro m} across, are below \qty{45}{\micro m}, so a small molecule crosses them in well under a second. This fits a cell that relies on diffusion.
3. A giant cell cannot be served across its full width by diffusion in a useful time. It must keep a thin shape, so no part is far from the surface, or it must stir its cytoplasm and run motors along tracks to carry things the long way.
:::

::: hint exr:f1-08-food-colour-lab
Keep all three times for each glass, not only the mean: the spread is the real result. Add the same size drop to both glasses, and look for the slow, even creep of the colour's edge, not the fast swirls, which are currents. Do not touch the table once the drop is in.
:::

::: answer exr:f1-08-food-colour-lab
A sample result: in \qty{4}{cm} of water, one drop each. The sharp edge crept about a centimetre in the cold glass in 9, 11 and \qty{12}{min}, and in the warm glass in 4, 5 and \qty{6}{min}, so the warm glass spread about twice as fast, somewhere between 1.5 and 3 times. The current hardest to stop came from the drop falling and from the warm water being warmer at the bottom; the slow even creep of the edge was the diffusion, while the fast streamers that shot across in seconds were the flow.
:::
