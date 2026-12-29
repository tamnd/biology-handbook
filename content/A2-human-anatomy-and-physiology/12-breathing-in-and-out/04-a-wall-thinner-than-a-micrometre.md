---
title: A wall thinner than a micrometre
---

Breathe on a cold window. A grey spot appears, and its water was in your body a second ago. If water can leave so easily, the wall of the lung must be thin. How thin is it, and how large?

## Half a tennis court in a chest

Follow the forks of the windpipe. After about 23 of them the way ends [@hsia2016]. Each fork doubles the number of tubes, so 23 forks make $2^{23}$, about 8.4 million ends. Around them hang the alveoli. Matthias Ochs and co-workers counted them in thin slices of six human lungs and found 480 million on average for one person, with a range from 274 to 790 million [@ochs2004].

Why so many small ones? Cut a potato into cubes, and you get more surface with each cut.

::: estimate est:a2-12-area-of-the-lung (How large is the inside of the lung?)
Take 480 million round sacs, \qty{0.2}{mm} wide. One of them has the surface $3.14 \times 0.2^2 = 0.126$ square millimetres. All of them have $480 \times 10^6 \times 0.126 = 60 \times 10^6$ square millimetres. A square metre is a million square millimetres, so this is about \qty{60}{m^2}.

Measurements with the electron microscope give about \qty{130}{m^2} for an adult [@hsia2016]. That is half a tennis court. The sum gave half of it, for an alveolus is no smooth ball. The capillaries bulge into it and fold its wall.

All these sacs together hold about two litres of air. One single round sac with \qty{2}{L} would have a wall of only \qty{0.077}{m^2}, little more than one sheet of office paper.
:::

On the other side of the wall the capillaries run so close together that the blood lies there almost like a sheet. The whole sheet holds about \qty{200}{mL} [@hsia2016]. That is a glass of blood, spread over half a tennis court.

## The wall to scale

Now go through the wall. Oxygen passes a film of water with surfactant, a flat cell, a thin layer of fibres and the flat cell of the capillary. Then come a little plasma and the skin of a red blood cell.

@fig:a2-12-wall-to-scale shows all layers with their true proportions.

::: figure fig:a2-12-wall-to-scale {fig=a2-12-wall-to-scale width=1 alt="Panel a: one alveolus, two hundred micrometres wide, with its neighbours and red cells in capillaries in the thin walls. Panel b: a small piece of the wall at a much larger scale, with a bar of one micrometre. From top to bottom: air, a thin film, a flat cell, a thin layer of fibres, the flat cell of the capillary, plasma, and the edge of a red blood cell. The red cell fills the lower part and is far thicker than all the layers of the wall together."}
(a) An alveolus and its walls. The bar is 50 micrometres. (b) A piece of the wall. The bar is one micrometre. The tissue is about \qty{0.6}{\micro m} thick and the whole way to the red cell \qty{1.1}{\micro m}, as an average for adults [@hsia2016]. The thicknesses are to scale. The shares of the single layers are drawn roughly.
:::

At its thinnest places the tissue has only \qty{0.3}{\micro m} [@hsia2016]. Make the alveolus as large as a room of four metres. That is an enlargement by 20,000. The tissue between the room and the blood is then \qty{12}{mm} thick, like a wooden board. In your real body, 100 such ways on top of each other are as thick as a sheet of paper.

## Is there time enough?

The heart sends all its blood through the lung, about \qty{5}{L} in a minute at rest. If the capillaries hold \qty{200}{mL}, a red cell stays in them for about $0.2/5 = 0.04$ minutes, or 2.4 seconds. In a hard run the heart may pump \qty{20}{L} in a minute, and then only 0.6 seconds are left. Is this enough?

Oxygen crosses by [[diffusion]]. For a distance $x$ it needs a time of about $x^2/(2D)$, as you learned in Volume C1.

::: example ex:a2-12-time-to-cross (The way in is short)
Take $x = \qty{1.1}{\micro m}$, or $1.1 \times 10^{-6}$ metres. For oxygen in water $D$ is $2 \times 10^{-9}$ square metres a second. Then
$$ \frac{x^2}{2D} = \frac{1.21 \times 10^{-12}}{4 \times 10^{-9}} = 0.0003\ \text{seconds}. $$
The blood stays for 2.4 seconds, which is 8,000 times as long. Now make the wall ten times as thick. The time grows by a factor of 100, to 0.03 seconds.
:::

To fill a whole red cell takes longer, for the oxygen has to come in crowds and find a place on the haemoglobin. But there is time to spare at rest. That is why a person with a thickened wall may feel well in a chair and be short of breath on the stairs.

A large area and a short way: this is what diffusion needs. No pump sits in this wall. That was not always believed.

## A teacher and his students

Around 1900 Christian Bohr in Copenhagen measured the oxygen in blood and in the air of the alveoli. In some of his animals the blood had *more* than the air. So he held that the wall of the lung pushes oxygen into the blood, as a gland pushes out its juice.

August Krogh was his assistant. He set out to support his teacher and built better apparatus for it. The doctor Marie Krogh, his wife since 1905, worked with him. The better their numbers became, the worse they fitted [@schmidtnielsen1984krogh].

::: evidence ev:a2-12-seven-papers (Does the lung push oxygen into the blood?)
*Question.* Does oxygen cross the wall by diffusion, or does the wall secrete it?

*Method.* August Krogh let a tiny bubble of gas, of a few microlitres, float in a stream of blood that came from an artery of an animal. The gas in the bubble comes to the same pressures as the gas in the blood. Then the bubble is drawn into a fine glass tube and measured. At the same time air from the alveoli is taken [@bindslev2025].

*Control.* A small bubble reaches the balance fast, before the blood has time to use its own oxygen.

<!-- bhb:allow W002 a word in a quotation -->
*Result.* The pressure of oxygen in the blood did not lie above that in the alveoli. In 1910 the Kroghs published seven papers on this. August Krogh called them "the seven little devils". The last one says that the exchange "takes place by diffusion and by diffusion alone" [@bindslev2025].

*Rules out.* The need for a pump. If the pressure in the blood is never above that in the air, nothing has to be pushed uphill.

*Open.* What about hard work, or thin air on a mountain? Haldane still held that the lung secretes oxygen there. Marie Krogh found a way to measure how much gas the wall of a human lung lets through, with a trace of carbon monoxide. Later work found no secretion there either.
:::

Marie Krogh's test was forgotten and found again 35 years later. Hospitals use it to this day [@schmidtnielsen1984krogh].

## Why 100 and not 160

One number is still missing. How high is the pressure of oxygen on the air side? In dry air at sea level 21 of 100 particles are oxygen. So the oxygen has the [[partial-pressure>]] $0.21 \times 760 = 160$ mmHg, about \qty{21}{kPa}. In the alveoli only about 100 are left. Why?

First, water. On its way the air gets warm and wet. Water vapour at body temperature has \qty{47}{mmHg}, and it takes its place in the total. Second, carbon dioxide. It comes out of the blood into the alveoli, and there it has about \qty{40}{mmHg}. Oxygen has gone into the blood in exchange. A body on mixed food gives off about 0.8 particles of carbon dioxide for each one of oxygen. So for 40 mmHg of carbon dioxide, $40/0.8 = 50$ mmHg of oxygen are gone.

::: example ex:a2-12-alveolar-rule (From the street to the alveolus)
In the windpipe, warm and wet: $0.21 \times (760 - 47) = 149.7$ mmHg.

In the alveoli: $149.7 - 40/0.8 = 99.7$ mmHg, about 100.
:::

This is a rule of thumb for a mean over many breaths. It shows what your breath does for you. If you breathe more, the carbon dioxide in the alveoli falls, and more room is left for oxygen. Keep this in mind for the mountains in @sec:who-sets-the-pace-of-breath.

The blood that leaves the lung has a little less, about \qty{95}{mmHg} in a young person. Some of it has passed alveoli that got little air. With age the value falls slowly; it did so in 339 healthy people between 18 and 81 years [@crapo1999].

::: check chk:a2-12-thick-wall
In an illness of the lung the wall gets five times as thick. By what factor does the time of diffusion grow? Why does the person notice it first on the stairs?
:::
