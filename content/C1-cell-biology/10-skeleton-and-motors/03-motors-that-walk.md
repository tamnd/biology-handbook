---
title: Motors that walk
---

A thread is a road, and a road needs traffic. On two of the three threads walk tiny machines called [[motor-protein>|motor proteins]]. A motor protein is a single protein, or a small set of them, that takes a step along a thread, holds on, takes another step, and so walks from one end towards the other. It does not drift and it does not slide. It walks, foot over foot, and it drags a load behind it.

Where does a walker get the force? From the cell's fuel, ATP. Each step burns a few molecules of ATP, the same fuel that drives the work of Chapter 9. The motor binds ATP, the ATP gives up a phosphate, and the shape of the motor changes; that change of shape is the step. So a motor turns the energy of a chemical reaction straight into a step along a thread. This is the thing a drop of water cannot do: it has no parts that change shape on command.

There are three kinds of motor, and each stays on its own thread and walks its own way.

- Myosin walks on actin filaments. One kind of myosin, in rows, pulls actin filaments past each other and so makes your muscles shorten. Other kinds walk along single actin filaments and carry small sacs of cargo.
- [[kinesin>|Kinesin]] walks on microtubules, towards the plus end, which in most cells points out towards the edge.
- [[dynein>|Dynein]] walks on microtubules the other way, towards the minus end, which points in towards the centre.

So the two microtubule motors are a matched pair. Kinesin carries cargo out to the edge, and dynein brings it back to the middle. The cell chooses which motor to put on a sac, and so chooses which way the sac goes.

## How large is a step?

A step is tiny, and the first task is to measure it. The thread sets a natural ruler. Along a microtubule the tubulin pairs repeat every \qty{8}{nm}, and kinesin steps from one pair to the next. Along an actin filament the beads set the spacing. But how do you watch a single protein take an \qty{8}{nm} step, when \qty{8}{nm} is a hundred times smaller than the wavelength of light?

::: evidence ev:kinesin-step (How far does a motor step?)
*Question.* Does kinesin walk in steps of a fixed size, and how large is a step?

*Method.* A single kinesin was stuck to a small glass bead. The bead was held in a trap made of laser light, which pulls a bead back to the centre of the beam like a soft spring. The motor pulled the bead along a microtubule, and the tiny shift of the bead was read from the light. The shift could be measured to a few nanometres.

*Control.* With no ATP the motor did not step, and the bead stayed in the trap. The steps appeared only when fuel was present, and their size did not depend on how hard the trap pulled back.

*Result.* The bead moved in a staircase of equal steps of about \qty{8}{nm} [@svoboda1993], the spacing of the tubulin pairs along the microtubule.

*Rules out.* It rules out that the motor slides along smoothly, or is swept along by the water. It takes fixed steps, set by the thread.

*Open.* The trap holds the motor back, so the test is of a motor under load. It was done with one kind of kinesin on a microtubule in a dish, not in a living cell.
:::

@fig:c1-10-step-trace shows the staircase. Each flat tread is a pause, and each rise is one \qty{8}{nm} step.

::: figure fig:c1-10-step-trace {fig=c1-10-step-trace width=0.75 alt="A graph of the position of a bead pulled by one kinesin, against time. The line climbs in a staircase: flat treads joined by sharp rises, each rise about 8 nanometres tall. A double arrow marks one rise as 8 nanometres. The treads have no fixed length, so the pauses between steps vary."}
The staircase of a single kinesin, after the kind of record in @ev:kinesin-step. Each rise is one step of about \qty{8}{nm}. The pauses vary in length, because the motor waits for its fuel.
:::

Myosin V, a myosin that carries cargo along actin, takes a much larger step: about \qty{36}{nm} [@yildiz2003]. It has two heads, and it walks hand over hand, as you would climb a rope. @fig:c1-10-kinesin-walk shows the walk for a two-headed motor.

::: mechanism mech:motor-walk (How a two-headed motor walks hand over hand)
1. The motor has two heads on one stalk. The back head holds the thread. The front head is free, and the stalk carries the load.
2. The free head binds ATP. The ATP gives up a phosphate, and the head swings forward past the one that holds on. It reaches the next binding place along the thread and grips it. The old front head is now the back one.
3. The new back head lets go of the thread. The load has moved forward by one step.
4. The motor repeats the cycle. Because the two heads take turns and one always holds on, the motor does not fall off. It can take many steps without letting go.

::: figure fig:c1-10-kinesin-walk {fig=c1-10-kinesin-walk width=0.85 alt="A four-panel strip of a two-headed motor on a thread drawn as a row of binding sites. Panel 1: both heads down, a load on the stalk above. Panel 2: the rear head lifts and swings forward over the front head. Panel 3: the swung head binds the next site ahead. Panel 4: the new rear head lifts, ready to swing. An arrow shows the load has advanced by one step from panel 1 to panel 4."}
A motor with two heads walks hand over hand. One head always holds the thread, so the motor stays on. The number of each panel is the number of the step.
:::
:::

## How hard can a motor pull, and how fast?

A single motor is strong for its size. The same laser trap that measured the step can be turned up until the motor can no longer win against it. A single kinesin stalls at a pull of about \qty{5.5}{pN} [@svoboda1994]. A piconewton is a tiny force, but the motor is tiny too, and a few of them together move a large sac with ease. As the load grows, the motor slows: it waits longer at each tread before it finds the strength for the next step.

Under a light load a motor is quick. Kinesin carries cargo along a nerve cell at about \qty{0.5}{} to \qty{1}{\micro m/s} [@maday2014]. That does not sound fast, but at \qty{8}{nm} a step it means the motor takes of the order of a hundred steps every second, all day, without falling off. What such a speed is good for, over the length of a whole cell, is the question of the next section.

::: check chk:c1-10-step-count
Kinesin steps \qty{8}{nm} and moves at about \qty{1}{\micro m/s}. About how many steps does it take in one second?
:::

::: check chk:c1-10-wrong-way
A sac must travel from the edge of a cell back in towards the nucleus. Which motor does the cell put on it, kinesin or dynein, and why not the other one?
:::
