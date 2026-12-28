# coil

The simulation of A1, Chapter 7. A shell is a tube that grows as it turns. Three numbers give a flat coil, a snail, a tower or a clam. Which numbers, and what does each one do?

## The model

The tube turns around a straight axis. Its opening is a circle in a plane that holds the axis. The outer margin of the last opening is at the distance 1 from the axis, so all lengths are shares of this distance.

- **W, the expansion.** All lengths are multiplied by W in one full turn: the distance from the axis, the height and the radius of the tube. W is above 1.
- **D, the distance of the tube from the axis.** The distance of the inner margin of the tube from the axis, divided by the distance of the outer margin. With D = 0 the tube touches the axis.
- **T, the translation along the axis.** The height of the centre of the tube, measured from the tip, divided by its distance from the axis. With T = 0 the shell is flat.

After t turns the centre of the tube is at the distance (1 + D)/2 times W^t from the axis. Its height is T times this distance, and the radius of the tube is (1 - D)/2 times W^t. The last opening has t = 0, and older parts of the shell have t below 0.

There is no chance in the model, so there is no seed.

## The eight shells

The shells are shapes of the model. Their numbers were chosen for this program, so that each one looks like the thing in its name. **None is a measured shell**, and a caption must say so.

| Shell | W | D | T | Turns in the files | One turn and the turn before |
| --- | --- | --- | --- | --- | --- |
| flat coil | 2 | 0.4 | 0 | 5 | overlap |
| open flat coil | 2 | 0.7 | 0 | 5 | gap |
| nautilus-like | 3 | 0.05 | 0 | 4 | overlap |
| garden-snail-like | 2 | 0.1 | 1.5 | 5 | overlap |
| tower | 1.25 | 0.05 | 6 | 12 | overlap |
| loose corkscrew | 1.3 | 0.6 | 6 | 9 | gap |
| ear-shell-like | 20 | 0.05 | 0.5 | 2 | gap |
| clam-like | 10,000 | 0 | 0.3 | 1 | gap |

The clam-like shape is one valve. It grows from 1 mm to 16 mm in 0.3 of a turn, so nobody sees a coil. The garden-snail-like shape needs 4 turns for the same growth, and the tower needs 12.4.

## Run

```sh
cd sims
go run ./A1/coil -out A1/coil/out
```

Flags: `-w` (2), `-d` (0.1), `-t` (1.5) and `-turns` (4) for one shell of your own; `-steps` (36), the number of points in one turn of `centre.csv`; and `-out`. With no `-out`, the program prints in one line how the distance from the axis of your shell grows. The files hold the eight shells and do not use the flags of the one shell.

## Output

Angles are in degrees. Lengths have no unit, because the shell ends at the distance 1.

- `shells.csv`: the numbers of the eight shells, with the radius of the last opening, the height of its centre above the tip, and `turns_next_to_each_other` (overlap, touch or gap).
- `centre.csv`: the centre line of the tube. `turn` counts from the first point drawn, and `angle_deg` is 0 at the last opening and negative before it, with one row for each 10 degrees. `x`, `y` and `z` give the point, with z along the axis from the tip. `distance` is the distance of the centre from the axis, and `inner_margin` and `outer_margin` are the distances of the two sides of the tube.
- `section.csv`: the shell cut by a plane through the axis. Each row is a circle with the centre (`x`, `z`) and the radius `tube_radius`, one for each half turn. Draw the circles for the section of the shell.
- `summary.json`: the turns that three shells need to grow from 1 mm to 16 mm, and the distances of the garden-snail-like shell after 0 to 4 turns: 1, 2, 4, 8 and 16.

For a flat shell seen from the side, draw `x` and `y` of the centre line, or the two margins at the angle of each row. For a surface in space, draw a ring at each row: for an angle a around the ring, the point is at the distance `distance` + `tube_radius` cos a from the axis and at the height `z` + `tube_radius` sin a. The tip of a real snail points up, so turn z upside down for a picture.

## Tests

The tests have no chance in them, so each case has one run. A number in Go has about 16 digits, and a result may be off by the rounding of a few steps, 1e-12 of its value. Where a limit is larger, the reason stands with it.

- With W, the distance from the axis is multiplied by W in each full turn, at each angle. The test compares 34,560 pairs of points: 96 shapes, 5 turns and 72 angles. The limit is 1e-12. The radius of the tube and the height follow the same rule.
- When the shell grows by the same factor in each of 3,600 small steps, it has grown by W after one turn, from three starting points on each of the eight shells. The rounding of the steps adds up, so the limit is 1e-11.
- D and T come back when they are measured on the shell, at three places on each of the eight shells. The limit is 1e-12 for D, and a little more for T, which is a ratio of two differences.
- The turns of a flat shell touch when D is 1/W. They overlap when D is 0.001 smaller, and there is a gap when D is 0.001 larger, for 60 values of W from 1.05 to 4.
- The length of one turn, added up from 3,600 straight pieces, agrees with the exact length within 1e-6. A straight piece is shorter than its curve by about one part in ten million.
- In `centre.csv` the ratio of the distances is W within 1e-5, for each pair of rows that are one turn apart. The file has six digits, and the test compares 1,268 pairs of rows.

## Things to change

- Run `-w 3` and read the distances: 1, 3, 9, 27 and 81.
- Keep `-w 2 -t 0` and move `-d` from 0.4 to 0.6. The turns lose contact at 0.5, which is 1/W.
- Keep `-d 0.1 -t 1.5` and set `-w 1000`. The coil becomes a shell with a wide opening.

## What the model leaves out

The opening of a real shell is often not a circle, and it can lean against the axis. Many shells change W, D or T as the animal grows, and the model keeps them constant. A real new turn does not run through the old turn: where the circles of the model overlap, the shell uses the wall of the old turn. The model has no thickness of the wall, no ribs and no spines. It tells how a shape can be made. It does not tell why an animal has it, and it does not show that molluscs with alike numbers are close relatives.

## Sources

The model is from Raup, D. M. (1966), "Geometric analysis of shell coiling: general problems", Journal of Paleontology 40, 1178 to 1190. That paper is not open, and we did not read it. We checked the three definitions in two open papers that cite it, opened on 2026-12-28:

- Okabe, T. and Yoshimura, J. (2017), "Optimal designs of mollusk shells from bivalves to snails", Scientific Reports 7, 42445, doi 10.1038/srep42445. It has a circular opening of radius 1 with its centre at y0 from the axis and at x0 along the axis. It states that Raup's T is x0/y0 and that Raup's D is (y0 - 1)/(y0 + 1), which is the inner margin over the outer margin.
- Tendler, A., Mayo, A. and Alon, U. (2015), "Evolutionary tradeoffs, Pareto optimality and the morphology of ammonite shells", BMC Systems Biology 9, 12, doi 10.1186/s12918-015-0149-z. It defines W as the factor by which the radius of the outer shell grows in each whorl, and D as the ratio of the inner to the outer radius. It gives W = 1/D as the line beyond which the whorls do not overlap.

Other authors use the letters in other ways. An author who cites values of W, D or T from a paper must read how the paper measures them.
