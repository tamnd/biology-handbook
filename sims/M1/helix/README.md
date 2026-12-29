# helix

The simulation of M1, Chapter 4. Each residue of an alpha helix is turned and moved in the same way from the one before. Where do the atoms stand, and which atoms come close enough for a hydrogen bond?

## The model

A regular helix needs two numbers, the residues in one full turn and the rise of each residue along the axis. For the alpha helix they are 3.6 and 1.5 Å. So each residue is turned by 100 degrees and moved by 1.5 Å. The pitch, the way along the axis in one full turn, is 3.6 times 1.5 Å = 5.4 Å.

The program has the places of five atoms of one residue: N, CA, C and O of the backbone, and CB, the first carbon of the side chain. It makes all other residues from this one. The helix is right-handed, and it climbs along the z axis from the amino end to the carboxyl end.

| Atom | Distance from the axis (Å) | Angle from CA (degrees) | Height above CA (Å) |
| --- | --- | --- | --- |
| N | 1.53 | -26.1 | -0.94 |
| CA | 2.26 | 0 | 0 |
| CB | 3.37 | 15.2 | -0.76 |
| C | 1.68 | 28.6 | 1.03 |
| O | 2.00 | 24.4 | 2.21 |

These places were measured on a real helix: helix G of the myoglobin of the sperm whale, residues 102 to 116 of the entry 1A6M of the Protein Data Bank (CC0; `vojtechovsky1999`), seen at a resolution of 1.0 Å. We looked for the turn and the rise that carry the atoms N, CA, C and O of each residue best onto those of the next one, by least squares. This gave the axis, 3.60 residues in a turn and a rise of 1.53 Å. The table has the means over the 15 residues. They differ from residue to residue by about 0.1 Å.

There is no chance in the model, so there is no seed.

## Run

```sh
cd sims
go run ./M1/helix -out M1/helix/out
```

Flags: `-perturn` (3.6), `-rise` (1.5, in Å), `-residues` (19) and `-out`. With no `-out`, the program prints one line.

## Output

Lengths are in Å (1 Å = 0.1 nm) and angles in degrees.

- `atoms.csv`: the place of each atom, with its distance from the axis and its angle. For a wheel seen along the axis, draw `angle_deg` of the CA or CB atoms.
- `distances.csv`: the distance from the O of a residue to the N of the residue 1 to 8 further on, and the same from CA to CA.
- `summary.json`: the pitch, the length, the bond from C to N and the hydrogen bond.

With the default numbers, 19 residues are 5 full turns and 27 Å long. The O of residue i is 2.91 Å from the N of residue i + 4, as in a hydrogen bond. No other N further on than the next residue is closer. The bond from C to the N of the next residue is 1.33 Å long.

## Tests

The tests have no chance in them. A result may be off by the rounding of a few steps, 1e-12.

- 3.6 residues of 1.5 Å give a pitch of 5.4 Å. The test also follows 100 steps from CA to CA, adds up the turn and the climb, and finds the pitch from the atoms.
- Worked by hand: 18 residues further on is 18/3.6 = 5 full turns and 27 Å. Each atom stands exactly above its first one.
- Distances that were not put in agree with the means of helix G in 1A6M. The limits are 0.05 Å for the five kinds of bonds, and 0.1 Å for the way from CA to CA and for the hydrogen bond.
- The partner of the hydrogen bond is the residue i + 4.
- The amino acids are L amino acids: seen with the hydrogen of CA in front, C, CB and N follow each other with the clock.

## Things to change

- Run `-perturn 4`. The pitch is 6 Å, the hydrogen bond becomes 3.25 Å long, and the bond from C to N shrinks to 1.09 Å. A chain cannot do this without other changes, because a chemical bond hardly changes its length.
- Run `-residues 101`. A helix of 101 residues is 150 Å long.
- Run `-rise 1.8`. The O and the N of a hydrogen bond are then 4.09 Å from each other, and the bond is lost.

## What the model leaves out

The five atoms of a residue keep their places when you change the turn or the rise. In a real chain the two angles of the backbone change, and all bonds keep their lengths. So the program is right for the alpha helix, and it shows only what goes wrong for other shapes. Side chains end at CB, there are no hydrogens and no water, and the ends of the helix are like its middle. A real helix bends a little. The program places atoms: it does not calculate an energy, and it does not say why a chain takes this shape.
