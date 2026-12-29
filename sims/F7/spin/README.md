# spin

The simulation of F7, Chapter 5. Particles of three sizes are spread through the liquid of a tube, and the tube turns. Which share of each size lies in the pellet after a time, and what does twice the speed change?

## The model

A point at the distance r from the axis needs the acceleration w²r to stay on its circle, with w the angular speed. This number divided by the gravity of the Earth, 9.80665 m/s², is the relative force. With r in cm and the speed in turns per minute it is 1.118 × 10⁻⁵ times r times the square of the speed.

A small ball in a liquid soon moves at the speed at which the friction balances the push. By the law of Stokes this gives

    dr/dt = s w² r,   s = d² (density of the ball - density of the liquid)/(18 viscosity)

with d the diameter. So a particle moves faster the farther out it is. The program solves the equation with the rule of Runge and Kutta in `lib/ode`. At the start the particles are spread evenly. For each moment the program follows a path back from the bottom of the tube. All particles that started farther out than the end of this path are in the pellet.

The numbers are made up for teaching. The large, the middle and the small ball have diameters of 5, 1 and 0.1 µm. Each is 70 kg/m³ denser than the liquid, and the liquid has a viscosity of 2 mPa s, twice that of water at 20 °C. The way from the surface of the liquid to the bottom is 2 cm, and the middle of the liquid is 8 cm from the axis. There is no chance in the model, so there is no seed.

## Run

```sh
cd sims
go run ./F7/spin -out F7/spin/out
```

Flags: `-radius` (8, in cm, from the axis to the middle of the liquid), `-rpm` (3000 turns per minute), `-minutes` (10), `-depth` (2, in cm), `-heavier` (70, in kg/m³), `-viscosity` (2, in mPa s) and `-out`. The program always shows the speed `-rpm` and twice this speed. With no `-out` it only prints.

## Output

- The table on the screen: the relative force at the surface, in the middle and at the bottom of the liquid. For each size it gives the share in the pellet after the time of `-minutes`, and the time until all particles are down.
- `course.csv`: the share in the pellet at 121 times, from one second to the moment when the last small particle is down. The names of the columns hold the size and the speed. The times grow by the same factor each time, so draw them on a logarithmic axis.
- `summary.json`: the main numbers, with the sedimentation coefficient of each ball in svedberg.

At 3,000 turns per minute the relative force is 805 in the middle of the liquid, 704 at its surface and 906 at the bottom. After 10 minutes all large balls, 48.9 percent of the middle ones and 0.5 percent of the small ones are in the pellet. The last middle ball is down after 21.8 minutes. At 6,000 turns per minute the relative force is 3,221, and the last middle ball is down after 5.46 minutes.

## Tests

The tests have no chance in them.

- The relative force agrees with 1.118 × 10⁻⁵ times the radius in cm times the square of the turns per minute, for 12 cases, within the rounding of this factor (4.5 × 10⁻⁴).
- Worked by hand: the ball of 1 µm falls 1.65 mm in a day under gravity.
- Twice the speed gives four times the force. Each share is reached in a quarter of the time, within 1e-12.
- The numerical solution agrees with the exact one, r = start × exp(s w² t), within 1e-7 for four tubes.
- A tenth of the diameter needs a hundred times the time.
- A share never falls with time, and a larger ball is never behind a smaller one.

## Things to change

- Run `-radius 16`. The same 3,000 turns per minute now give a relative force of 1,610, and 92.4 percent of the middle balls are down after 10 minutes in place of 48.9. So turns per minute with no radius say too little.
- Run `-minutes 0.25`. After 15 seconds the pellet has 31.2 percent of the large balls and 1.3 percent of the middle ones at the lower speed.
- Run `-heavier 700`. A particle with ten times the difference of density needs a tenth of the time.

## What the model leaves out

A real rotor needs time to reach its speed and to stop. In many rotors the tube is tilted, so that a particle meets the wall first and slides down. Real particles are not balls of one size: each kind has a spread of sizes, and a flat or a folded one moves more slowly. In a thick mixture the particles get in the way of each other, large ones drag small ones along, and the pellet can stick or come loose. The small balls also spread by diffusion, which works against a pellet. The program shows one more thing that holds for a real tube: a pellet of the large balls also holds the smaller ones that started near the bottom. So a pellet is richer in one kind, and it is not pure.
