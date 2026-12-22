---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Write the numbers with their units, and ask of each result: can this be true of a living cell?

::: exercise exr:three-widths {level=1 kind=computation}
The three threads are about \qty{7}{nm}, \qty{10}{nm} and \qty{25}{nm} wide.

1. Write each width in micrometres.
2. A light microscope cannot tell apart two things closer than about \qty{0.2}{\micro m}. Can it show the width of any of the three threads? Say why the cytoskeleton was not drawn until the electron microscope.
3. Which thread is the hollow one, and how many rows of tubulin make its wall?
:::

::: exercise exr:match-the-thread {level=1 kind=context}
Match each thread to its job, and give the reason from how it is built.

1. It is a stiff hollow tube that runs across the whole cell as a straight rail.
2. It is a thin cord that is built and torn down in seconds and drives movement at the edge.
3. It is a bendable rope that is almost impossible to tear and holds a skin cell together.
:::

::: exercise exr:kinesin-steps {level=1 kind=computation}
Kinesin steps \qty{8}{nm} and moves at about \qty{1}{\micro m/s}.

1. How many steps does it take in one second?
2. How far is \qty{20}{\micro m}, the width of an ordinary cell, in kinesin steps?
3. The motor must burn a few molecules of ATP for each step. Roughly how many steps, and so how much fuel, does one trip across the cell cost?
:::

::: exercise exr:read-steps {level=1 kind=data}
@fig:c1-10-exr-step-trace shows the position of a bead pulled by a single motor, against time. The numbers are made up for this problem.

1. Read the height of one rise. How large is the step?
2. Count the steps in the first 2 seconds. What is the mean speed over that time?
3. The treads between the rises are not all the same length. What is the motor waiting for?
:::

::: figure fig:c1-10-exr-step-trace {fig=c1-10-exr-step-trace width=0.65 alt="A graph of position in nanometres against time in seconds. The line climbs in a staircase of equal rises of 8 nanometres, joined by flat treads of different lengths. In the first 2 seconds there are 6 rises."}
The staircase of a single motor, for @exr:read-steps. Each rise is one step.
:::

::: exercise exr:tracks-cut {level=1 kind=context}
A drug takes apart the microtubules of a nerve cell. It does not touch diffusion, and it reaches every nerve cell. The axon to the foot is about a metre long; a nerve cell in the brain has arms a fraction of a millimetre long. Which cells get into trouble first, and which part of each cell? Give your reason.
:::

::: exercise exr:crossover {level=2 kind=derivation}
A motor beats diffusion beyond the distance $L = 2D/v$, from @eq:crossover. Take a motor at $v = \qty{1}{\micro m/s}$.

1. Find $L$ for a loose protein with $D = \qty{10}{\micro m^2/s}$.
2. Find $L$ for a large sac with $D = \qty{0.01}{\micro m^2/s}$.
3. An ordinary cell is \qty{20}{\micro m} wide. For which of the two does the cell need a motor, and for which is diffusion enough? Say why a heavy sac has such a small $D$.
:::

::: exercise exr:two-steps {level=2 kind=computation}
Kinesin steps \qty{8}{nm} on a microtubule. Myosin V steps \qty{36}{nm} on actin.

1. To move a cargo \qty{1}{\micro m}, how many steps does each motor take?
2. Myosin V has two heads and walks hand over hand. Explain why this lets it take many steps without falling off.
3. Why can a motor not simply take one giant step of \qty{1}{\micro m} instead of many small ones? Think of what sets the size of a step.
:::

::: exercise exr:how-many-motors {level=2 kind=estimation}
A single kinesin stalls at a pull of about \qty{5.5}{pN}. Suppose a large sac needs a steady pull of \qty{20}{pN} to move through the crowded cytoplasm.

1. At least how many kinesins must share the load?
2. In life a cell often puts more motors on than this least number. Give one reason why a safety margin helps.
3. As the load on one motor grows, its speed falls. What does this say about how fast a sac moves when it is pulled by just enough motors?
:::

::: exercise exr:warm-stream {level=2 kind=context}
"Is the stream faster when the cell is warm?" Plan the test with the waterweed of @lab:streaming. Say what you change, what you keep the same, how many cells and leaves you measure, and what your control is. Say what you would see if the answer is yes, and what if the answer is no.
:::

::: exercise exr:marked-line {level=2 kind=data}
In @ev:keratocyte-treadmill a line of marked actin is switched on across a crawling cell.

1. The line stays almost still over the ground while the cell edge moves away from it. What does this tell you about where new actin is added?
2. Draw what the line would do over three seconds if, instead, the cell carried its whole actin net along with it like a raft.
3. The rate at which the front advances matches the rate at which new actin is added there. Why does this link the speed of the crawl to the building of the thread?
:::

::: exercise exr:whole-axon {level=3 kind=computation}
A protein is made in the body of a nerve cell and is needed at the tip of its axon, \qty{1}{m} away. Its diffusion coefficient is \qty{10}{\micro m^2/s}.

1. How long would diffusion take? Give the answer in years.
2. A motor carries it at \qty{1}{\micro m/s}. How long does that take, in days?
3. Fast transport is often quoted as up to \qty{400}{mm} per day. What speed in micrometres each second is that? Compare it with the \qty{1}{\micro m/s} above, and say why the two numbers differ.
:::

::: exercise exr:which-way {level=3 kind=context}
You have purified one kind of motor, and you want to find which way it walks along a microtubule. You can grow microtubules in a dish and mark their fast-growing plus end with a bright tag. You can watch single motors move.

1. Design the experiment. Say what you would watch, and which result would tell you the motor walks towards the plus end, and which towards the minus end.
2. Kinesin walks one way and dynein the other. Why is it useful to a cell to own a motor for each direction?
3. What control tells you that what you see is a walk and not a drift in the fluid?
:::

::: exercise exr:gradient-not-pull {level=3 kind=context}
A friend holds that the bacterium's gradient pulls the white blood cell in, the way a magnet pulls a pin.

1. Give two reasons from the chapter why a pull cannot be the answer.
2. Design an experiment with a made gradient in a dish that would tell a pull from a cell that pushes itself. Say what each idea predicts, for example when you switch the gradient off, or add a drug that takes apart actin.
3. Which result would make you give up the pull idea?
:::
