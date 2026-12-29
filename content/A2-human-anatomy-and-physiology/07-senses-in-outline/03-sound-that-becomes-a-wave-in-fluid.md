---
title: Sound that becomes a wave in fluid
---

You swim under water in a pool. At the edge a friend stands and calls you. You see the mouth move, and you hear almost nothing. You come up, and the voice is loud.

Sound is a small, fast change of pressure that travels. When it meets water from the air, most of it is thrown back at the surface, because water is much harder to move than air. That is a problem for every animal that hears on land. The cells that hear sit in a fluid inside the bone of the skull. A sound from outside has to get from air into fluid.

## Three bones and two sizes of window

Follow the sound in @fig:a2-07-ear. The numbers of the steps stand in the figure.

::: mechanism mech:a2-07-sound-path (From air to fluid)
1. The outer ear catches the sound and leads it down a short canal to the *eardrum*, a thin skin that shuts the canal.
2. The eardrum moves in and out with the changes of pressure.
3. Behind it lies a small space with air. Three small bones cross it as a chain: the *hammer*, the *anvil* and the *stirrup*. The hammer is fixed to the eardrum.
4. The foot of the stirrup sits in a small window in the bone, the *oval window*. It pushes on the fluid behind it.
5. The fluid lies in the *cochlea* (snail in Latin), a narrow tube rolled up in the bone. A soft partition runs along the tube, and the [[hair-cell>|hair cells]] stand on it. Where the partition moves, hairs bend, channels open, and the nerve fires.

::: figure fig:a2-07-ear {fig=a2-07-ear width=1 alt="A cut through an ear from the outside at the left to the inside at the right. A canal leads from the outer ear to the eardrum, a thin slanted line. Behind it three small bones form a chain across a space with air. The last one, the stirrup, stands in a small window of the inner ear. The inner ear has a rolled tube like a snail, the cochlea, and three rings, the canals of balance. A nerve leaves to the right. Sound waves come from the left."}
A cut through an ear. Air is white, bone is grey, and fluid is coloured. This is a drawing. The three bones and the inner ear are drawn about twice as large as they should be beside the outer ear.
:::
:::

What do the three bones do? They carry the force from a large skin to a small window. The same force on a smaller area gives a higher pressure, as a thumb on a drawing pin shows. The head of the pin does not hurt the thumb, and the point goes into the wood.

::: example ex:a2-07-pressure-gain (How much pressure do the bones win?)
The human eardrum has an area of about \qty{0.68}{cm^2}, and the foot of the stirrup \qty{0.030}{cm^2} [@hemila1995; @bowers2019]. If the whole force arrives at the small window, the pressure grows by

$$ \frac{0.68}{0.030} = 23 \text{ times.} $$

*Compare with a measurement.* Ryuichi Aibara and co-workers measured the pressure in front of the eardrum and behind the window in twelve ears of people who had died. At the best pitch, near \qty{1200}{Hz}, the mean gain was about 23.5 decibels [@aibara2001]. An increase of 20 decibels means ten times the pressure. So 23.5 decibels are $10^{23.5/20} = 15$ times.

*Why less?* The eardrum does not move as one stiff plate, and some force is lost in the joints and the ligaments. Our first number is an upper estimate from two areas. The measured gain also gets smaller towards low and high tones.
:::

## A place for each tone

The kettle whistles high, and the refrigerator hums low. Both make the same eardrum shake. How do you tell them apart?

Unroll the cochlea in your thoughts, and you have a tube with a partition along its middle. Near the window the partition is narrow and stiff. At the far end it is wide and soft. A sound at the window starts a wave that runs along the partition, as a wave runs along a rope that you shake. The wave grows, reaches its largest height at one place, and dies out quickly beyond. A high tone has its peak near the window. A low tone travels almost to the end. @fig:a2-07-tone-map shows three tones and the map.

::: figure fig:a2-07-tone-map {fig=a2-07-tone-map width=1 alt="Three rows show the partition of the unrolled cochlea with the window at the left and the far end at the right. In each row a wave grows, peaks and dies. The peak for 8000 hertz lies near the window, at 19 parts in 100 of the length. The peak for 1000 hertz lies at 60 parts, and the peak for 125 hertz at 90 parts. Below, a ruler shows the place of the tones 16000, 8000, 4000, 2000, 1000, 500, 250 and 125 hertz, at nearly equal steps."}
The cochlea unrolled. Each tone makes the partition move most at its own place. The ruler below follows the formula of Greenwood for people. The height of the waves is drawn a million times too large and more.
:::

So the ear turns a pitch into a place, and the place is a line to the brain. This is the rule of Section 1 again. The fibres at the front say "high", and those at the back say "low".

::: example ex:a2-07-greenwood (Where on the map is a tone?)
Donald Greenwood fitted one formula to measurements in several species [@greenwood1990]. For people it reads, with $x$ as the share of the length counted from the *far* end [@stakhovskaya2007]:

$$ F = 165.4 \times \left( 10^{2.1x} - 0.88 \right) \text{ hertz.} $$

*Both ends.* At $x = 0$ you get $165.4 \times 0.12 = 20$ hertz. At $x = 1$ you get $165.4 \times (125.9 - 0.88) = 20700$ hertz. These are about the limits of what young people hear.

*In the middle.* At $x = 0.5$ you have $10^{1.05} = 11.22$, so $F = 165.4 \times (11.22 - 0.88) = 1710$ hertz. Half of the length is used for all tones above \qty{1700}{Hz}.

*Equal steps.* On the piano each octave doubles the frequency. When $F$ is large, the 0.88 hardly counts, and to double $F$ you add $\log_{10} 2/2.1 = 0.143$ to $x$. So above about \qty{1000}{Hz} each octave has nearly the same length, about one seventh of the cochlea. The keyboard of a piano is laid out by the same rule.
:::

## How do we know? A wave in a dead ear and in a living one

::: evidence ev:a2-07-travelling-wave (What moves in the cochlea?)
*Question.* Does each tone have its own place? One idea said yes, with fibres that swing like the strings of a harp. Another said no: the whole partition shakes like the plate of a telephone, and the brain counts the beats.

*Method.* From the 1920s on Georg von Békésy opened the cochlea of ears from people and animals that had died. He sent strong tones in at the window. He looked through a microscope with a lamp that flashed in step with the tone, so that the motion seemed to stand still [@olson2012].

*Control.* He changed the tone and kept the ear. So a shift of the peak came from the tone.

*Result.* He saw neither strings nor a plate. A wave ran from the window along the partition, and its peak lay at another place for another tone. For this he received the Nobel Prize in 1961.

*Rules out.* That the whole partition moves in step.

*What did not fit.* His peaks were broad. Two tones that people tell apart with ease gave almost the same wave.

*Open.* How can the brain tell such tones apart? With these ears the question could not be answered.
:::

The answer came from living ears. In 1971 William Rhode measured the partition in living squirrel monkeys and found that a weak sound moves it far more than expected from a strong one [@rhode1971]. In 1982 Peter Sellick, Robert Patuzzi and Brian Johnstone measured in living guinea pigs. The peak was sharp as long as the ear was in good state. It got lower and broader as the ear got worse, and after death the sharpness was gone [@sellick1982]. Von Békésy had seen a true wave. But he had seen it in ears in which something had stopped.

What had stopped was a kind of motor. William Brownell and co-workers saw in 1985 that one kind of hair cell, the *outer* one, gets shorter and longer when its voltage changes [@brownell1985]. These cells push in step with the sound and make the wave larger at its peak [@ashmore2008]. In a living ear, soft sounds move the partition about a thousand times more than they would in a dead one [@olson2012]. So the ear does not only receive. It adds energy to what comes in.

Hair cells do not grow again in grown mammals [@rai2021]. Loud sound can destroy them, and what is lost stays lost. If your hearing changes, or if a tone in your ear stays after a loud evening, ask a doctor or a nurse.

::: check chk:a2-07-high-goes-first
The hair cells at the front of the cochlea, near the window, are often the first to be lost with age. Which sounds does a person then hear worse: a bass drum, or the chirp of a small bird?
:::

::: check chk:a2-07-dead-or-alive
Somebody builds an exact copy of the cochlea from plastic. It shows a wave with a peak for each tone. What will be missing beside a living ear, and why?
:::
