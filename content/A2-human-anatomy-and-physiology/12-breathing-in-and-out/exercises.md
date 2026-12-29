---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:a2-12-broken-models {level=1 kind=context}
Three groups build the bottle of @sec:what-pulls-the-air-in, and each has one fault: (1) a hole in the wall, (2) a cork in the neck, (3) a sheet so stiff that it does not move. Say what the inner balloon does each time, and which part of a real chest the fault stands for.
:::

::: exercise exr:a2-12-one-night {level=1 kind=estimation}
The reference woman sleeps for eight hours with 12 breaths of \qty{0.44}{L} in a minute. How many breaths does she take? How many bathtubs of \qty{150}{L} could she fill with this air?
:::

::: exercise exr:a2-12-another-trace {level=1 kind=computation}
Made-up numbers. On the trace of a seated person the quiet waves go from \qty{2.4}{L} to \qty{2.9}{L}. After the fullest breath in the lung holds \qty{5.2}{L}, and after the fullest breath out \qty{1.3}{L}. Give the quiet breath, both reserves, the largest breath and the air that stays. Which of these can a spirometer not show?
:::

::: exercise exr:a2-12-two-films {level=1 kind=computation}
Take an alveolus of a baby as a round sac with the radius \qty{0.050}{mm}. Use @eq:a2-12-laplace to find the pressure of its lining with \qty{30}{mN/m} and with \qty{8}{mN/m}, in pascals and in mmHg (\qty{1}{mmHg} is \qty{133}{Pa}).
:::

::: exercise exr:a2-12-find-the-place {level=1 kind=context}
Give each pressure of oxygen its place: 160, 150, 100, 95, 40 and \qty{20}{mmHg}. The places: a hard-working muscle, the windpipe, the open air by the sea, an artery, the alveoli, the blood that comes back to the heart at rest.
:::

::: exercise exr:a2-12-snorkel {level=2 kind=computation}
A snorkel adds \qty{0.16}{L} of dead space. The reference woman floats quietly and breathes 14 times a minute, \qty{0.46}{L} each time. Her own dead space is \qty{0.12}{L}.

1. How much air reaches her air sacs in a minute without the snorkel, and how much with it?
2. How large must each breath be with the snorkel, so that the sacs get as much as before?
3. A metre below the surface the water presses on the chest with about \qty{74}{mmHg}. Compare this with a quiet breath. Why does no one make snorkels a metre long?
:::

::: exercise exr:a2-12-share-of-pressure {level=2 kind=derivation}
Take the formula of Hill, @eq:a2-12-hill.

1. Show from step 4 of the proof that $p \times dS/dp = n\,S\,(1 - S)$.
2. For which $S$ is the product $S(1 - S)$ largest? Give a reason that does not need a derivative.
3. The pressure falls by one tenth, starting at $P_{50}$, with $n = 2.7$. By about how much does the saturation fall?
:::

::: exercise exr:a2-12-without-teamwork {level=2 kind=computation}
Suppose that the binding places did not help each other, so $n = 1$.

1. Calculate the saturation at 95 and at \qty{20}{mmHg} for $P_{50} = \qty{26.8}{mmHg}$. How many of 100 places are unloaded?
2. Which $P_{50}$ would be needed for a saturation of 0.968 at \qty{95}{mmHg}? How much would then be unloaded at \qty{20}{mmHg}?
:::

::: exercise exr:a2-12-oxygen-store {level=2 kind=estimation}
After a quiet breath out the lungs of the reference man hold \qty{3.3}{L} of air, with oxygen at \qty{100}{mmHg} of 760 in all.

1. How much oxygen is this in millilitres?
2. He uses \qty{250}{mL} in a minute. What share of the store does he use in the \qty{5}{s} of one breath?
:::

::: exercise exr:a2-12-up-the-mountain {level=2 kind=computation}
At 5,000 metres the air has about \qty{420}{mmHg} [@west1996].

1. Calculate the oxygen in the alveoli for a visitor with \qty{40}{mmHg} of carbon dioxide, and some days later with \qty{25}{mmHg}.
2. What are the two saturations by the formula of Hill with $n = 2.7$ and $P_{50} = \qty{26.8}{mmHg}$? Take the pressure in the blood as equal to that in the alveoli, which is a little too good.
:::

::: exercise exr:a2-12-grams-and-millilitres {level=2 kind=data}
Use the men in @cmp:a2-12-three-homes. One gram of haemoglobin binds \qty{1.34}{mL} of oxygen when it is full. For Tibet and the Andes take a saturation of 0.90, which is made up, and for Ethiopia 0.95.

1. Calculate the oxygen in a litre of arterial blood for each group. A man at sea level has 165 grams in a litre and a saturation of 0.97. Which group lies above him?
2. A friend concludes: "So the Tibetan men get less oxygen." Which row of the table speaks against this?
:::

::: exercise exr:a2-12-chance-decides {level=2 kind=data}
Made-up numbers for a trial. By lot, 200 babies with the disease are put into two groups of 100. In the group with surfactant 20 die, and in the other 35.

1. What is the ratio of the two risks? How many babies must be treated so that one more lives, on average?
2. Why was it fair to treat by lot, when many doctors already hoped that the treatment worked?
:::

::: exercise exr:a2-12-count-in-secret {level=3 kind=data}
How many breaths do people at home take in a minute while they sit and read? Ask them first whether you may count at some moment in the next days, and do not say when. Compare with counts of the same people when they know that you are counting. What does the difference tell about measurements of breath?
:::

::: exercise exr:a2-12-no-lung-at-all {level=3 kind=derivation}
How thick can a flat animal be that has no lung and no blood? Its tissue uses oxygen at the rate $m$ in each unit of volume. Oxygen comes in through one side, where its concentration is $c_0$. At the depth $L$ it has run out.

1. Show that $L = \sqrt{2 D c_0/m}$.
2. Take $2 \times 10^{-9}$ square metres a second for $D$, 0.2 moles in a cubic metre for $c_0$, and for $m$ the use of your own body at rest. Calculate $L$.
3. Look up how thick flatworms are, and compare.
:::

::: exercise exr:a2-12-best-blood {level=3 kind=computation}
Which blood is best at which height? Take $n = 2.7$ and the three values 20, 27 and \qty{35}{mmHg} for $P_{50}$. By the sea the lung loads at \qty{95}{mmHg} and the muscle unloads at \qty{20}{mmHg}. On a high mountain it is 35 and \qty{12}{mmHg}. Which $P_{50}$ unloads most in each case? Look up the $P_{50}$ of bar-headed geese, which fly over high mountains. Does it fit?
:::
