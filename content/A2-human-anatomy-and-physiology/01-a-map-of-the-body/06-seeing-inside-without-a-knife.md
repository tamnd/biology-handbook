---
title: Seeing inside without a knife
---

Hold a torch against your palm in a dark room. The light comes through your fingers red, and you see no bone. Light spreads in all directions in the flesh, and the picture is lost. To see inside a body you need something that goes in, comes out again, and brings news with it.

People have found several such things. @fig:a2-01-four-methods shows one slice of a belly as four of them see it. Go round the four pictures and ask each time: what was measured?

::: figure fig:a2-01-four-methods {fig=a2-01-four-methods width=1 alt="The same slice of the belly four times. X-ray, shadows on a film: beams go from the front through the slice, and a strip below shows one row of shadows, light under bone and dark under gas. CT, the shadow of each point: the slice with white bone, grey organs, darker fat and black gas. MRI, signals of hydrogen: the slice with bright fat, grey organs and dark hard bone. Ultrasound, echoes from borders: a fan from the right side of the body shows bright borders, and it is dark behind gas and behind bone."}
One slice, four questions. These are schemes that we drew from the outlines of one man, and not pictures from a machine. The gas in the bowel was added by hand. For the X-ray strip and the CT the greys come from tables for each material.
:::

## X-rays: how much gets through?

In late 1895 Wilhelm Röntgen found rays that go through paper, wood and flesh. On 22 December the hand of Anna Bertha Röntgen lay on a photographic plate, and the bones and the ring appeared on it [@sen2021]. Röntgen took no patent.

An X-ray picture is a shadow. Rays start at one point, go through the body and reach a plate. Each point of the plate tells how much was left. Bone lets less through than muscle, because calcium has more electrons in each atom than carbon and oxygen have, and because bone is denser. Air lets nearly all of it through.

::: example ex:a2-01-shadow-of-bone (Twenty centimetres of water)
In each centimetre of water a beam loses the same share. For X-rays of 60 kiloelectronvolts the table gives $\mu = \qty{0.206}{cm^{-1}}$ [@nistxray]. Behind $d = \qty{20}{cm}$ of water, about the thickness of a belly, this share is left:
$$ \mathrm{e}^{-\mu d} = \qty{0.0162}{}. $$
So 98 of 100 rays do not arrive in a straight line. Now put \qty{2}{cm} of bone in the place of \qty{2}{cm} of muscle. The part that is left falls to a bit less than half. You can see that easily. Put \qty{2}{cm} of liver in the place of the muscle, and hardly anything changes. This is why a plain X-ray picture shows bones and lungs well, and tells little about the soft organs.
:::

The picture has a second weakness. All that lies on one line falls on one point. A rib in front and a rib at the back give one shadow. You see how much was in the way and not where.

## CT: many shadows make a slice

Can you get the *where* back from shadows? Yes, if you take them from many sides. It works like a number puzzle. Here is a slice with four squares. You may not look in. You know only the sums along lines.

| | | sum of the row |
| --- | --- | --- |
| ? | ? | 5 |
| ? | ? | 9 |
| **sum of the column:** 6 | 8 | |

Try it. You can find several answers: 3, 2 above 3, 6 fits, and 2, 3 above 4, 5 fits too. Two directions are not enough. Now a third direction gives the sum of the first and the last square: 9. Only 3, 2, 3, 6 is left. Each new direction throws out wrong slices. A machine for *computed tomography*, or CT, does this with hundreds of thousands of squares and about a thousand directions.

@fig:a2-01-shadows shows the four steps.

::: mechanism mech:a2-01-slice-from-shadows (A slice from shadows)
1. *One beam.* A thin beam goes through the body in the plane of the slice. A detector on the other side measures what is left. This gives one number: how much stood in the way on this line.
2. *One shadow.* Many beams side by side give one row of numbers, the shadow of the slice from this direction. Under a dense part it is high, and under gas it is low.
3. *Many shadows.* The tube turns round the person, and a new shadow is taken from each direction.
4. *The slice.* A computer looks for the one slice that fits all shadows, and gives each small square its grey.

::: figure fig:a2-01-shadows {fig=a2-01-shadows width=1 alt="Four panels. Panel 1: one beam goes from above through an oval object with one dense and one empty circle to a detector. Panel 2: many beams side by side give one shadow, drawn as a curve below the object that is high under the dense circle and low under the empty one. Panel 3: three shadows are taken from three directions round the object. Panel 4: a grid of squares in shades of grey shows the slice that a computer finds, with a dark and a white patch at the two places."}
From one beam to a slice. The object is made up. In panel 3 only three of the many directions are drawn.
:::
:::

Godfrey Hounsfield described the first such machine for patients in 1973, and James Ambrose showed with it what the inside of a living head looks like [@hounsfield1973; @ambrose1973]. The greys of a CT are named after the inventor. In *Hounsfield units* water has 0 and air has minus 1,000. From the tables for 60 kiloelectronvolts you get about minus 90 for fat, plus 44 for muscle and plus 1,900 for hard bone. Fat and muscle are far enough apart to see the border. A real scanner uses a mixture of energies, so its values differ a little.

The price is radiation. A single X-ray picture gives between 0.01 and 10 millisieverts, depending on the part of the body, and many CTs give 2 to 20 [@mettler2008]. Doctors weigh this against what they need to know. It is a question for the doctor who orders the picture, and a fair one to ask.

## MRI: where is hydrogen, and how does it relax?

*Magnetic resonance imaging*, or MRI, uses no X-rays. The person lies in a strong magnet, often of 1.5 tesla, which is about 30,000 times the field of the Earth. The nuclei of hydrogen atoms act like tiny magnets themselves. A radio pulse tips them. They swing back, and in doing so they send a faint radio signal. Paul Lauterbur showed in 1973 how to tell from the signal where it came from, by a field that is a little stronger at one end than at the other [@lauterbur1973].

The signal comes from hydrogen in water and in fat. How bright a tissue is depends on how much there is, and on how fast its nuclei swing back and get out of step [@berger2002]. These times differ much between tissues with nearly the same amount of water. So MRI parts one soft tissue from another where CT sees one grey. Hard bone and gas send almost nothing and stay dark.

One warning belongs here. The magnet is always on. It pulls iron, and it can harm a person with certain metal clips or a pacemaker [@berger2002]. So everybody is asked about metal before entering the room.

## Ultrasound: how long does the echo take?

Clap your hands before a wall, and the echo tells you how far the wall is. An ultrasound probe claps some thousand times a second, at a pitch far above what you hear. It listens for echoes from each border between two tissues.

::: example ex:a2-01-echo (How far away is the border?)
Machines take $v = \qty{1540}{m/s}$ for the speed of sound in soft tissue [@quarato2023]. An echo comes back after $t = \qty{1.3e-4}{s}$. The sound went in and out, so the border lies at the depth
$$ d = \frac{v\,t}{2} = \qty{0.1}{m}. $$
That is ten centimetres. A whole line of the picture is ready in less than a thousandth of a second. This is why ultrasound can show a heart while it beats.
:::

How strong is an echo? That depends on how different the two sides are. Between fat and liver about 1 percent of the sound comes back, and 99 percent goes on to deeper borders. Between muscle and hard bone it can be 39 percent. Between muscle and air it is 99.9 percent [@quarato2023]. Behind gas and behind bone the picture is therefore dark. This is why the probe looks at the heart from between two ribs, and why gel goes on the skin: it pushes the air away.

## Four answers side by side

::: compare cmp:a2-01-four-methods (What each method measures)
| | X-ray | CT | MRI | Ultrasound |
| --- | --- | --- | --- | --- |
| what is measured | rays that get through | rays that get through, from many sides | radio signals of hydrogen | the time and strength of echoes |
| what you see | a shadow | a slice | a slice | a slice |
| shows well | bone, lungs | bone, gas, blood, fresh injuries | soft tissues, brain, joints | moving organs, fluid, an unborn child |
| is weak at | soft organs | borders between like tissues | hard bone; needs time and stillness | all that lies behind gas or bone |
| X-rays | yes, few | yes, more | none | none |
:::

No column wins. A picture is an answer to one question, asked with one kind of ray, field or sound.

## How right are the pictures?

You can test this only if somebody opens the body afterwards. One British group did it with people who had died, and whose deaths had been reported to a coroner.

::: evidence ev:a2-01-scan-against-autopsy (Can a scan take the place of an autopsy?)
*Question.* How often does a scan of a dead person give another cause of death than the opened body?

*Method.* Ian Roberts and co-workers scanned 182 adults in Manchester and Oxford between 2006 and 2008, each with CT and with MRI. Then each had a full autopsy [@roberts2012autopsy].

*Control.* The doctors who read the scans did not know the result of the autopsy. This is blinding (Volume F4, Chapter 3). Two of them read the CT and two others the MRI.

*Result.* The cause of death from CT was wrong in a major way in 32 percent of the cases, and from MRI in 43 percent. When the doctors said that they were sure of the scan, the errors were 16 and 21 percent.

*Rules out.* That one of the two scans could replace the autopsy in these years. It also rules out that scans tell nothing without a knife, for most were right.

*Open.* A dead body has no moving blood, and scanners have become better since. An autopsy can be wrong too, and here it was taken as the truth.
:::

Two things stay with us. A picture has an error rate, like every measurement. And the doctors knew something about their own errors: when they felt sure, they were wrong half as often.

::: check chk:a2-01-which-method
Which of the four methods would you choose to see (a) a heart valve that moves, (b) a crack in a bone of the hand, (c) the border between two soft tissues in the brain? Say what is measured each time.
:::

::: check chk:a2-01-dark-behind-the-rib
In an ultrasound picture a dark stripe runs away from the probe behind a rib. A student says: "There is nothing there." What do you answer?
:::
