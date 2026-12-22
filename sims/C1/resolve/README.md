# resolve

Why do two points of light closer than about 0.2 micrometres merge into one under a light microscope, and why does more magnification not pull them apart? The program spreads each point into its diffraction disc, adds the two discs, and finds the separation at which the two peaks just merge. That separation sits near the Abbe distance d = lambda / (2 NA). It is the simulation of C1, Chapter 1.

## The model

A perfect lens turns one point of light into the Airy pattern, a bright central disc with faint rings around it. The intensity at the radius r is [2 J1(v)/v]², with v = 2 pi NA r / lambda, where J1 is the Bessel function of the first kind of order one. The first dark ring sits at r = 0.61 lambda / NA.

Two points of light do not share a phase, so the eye sees the sum of the two intensities, not the sum of the two amplitudes. The program adds the two Airy discs a distance apart and looks at the midpoint between them. When the midpoint is a dip the eye sees two peaks, so the points are resolved. When the midpoint is the top of one blob the points have merged. The separation where the midpoint turns from a dip into a peak, where its curvature is zero, is the merge separation. This is the Sparrow limit, and for two equal Airy discs it is about 0.47 lambda / NA, close to the Abbe distance 0.5 lambda / NA.

Magnification is cosmetic. It scales every distance in the image by the same factor, so it cannot turn one blob into two. The program carries a magnification flag only to show that the answer does not depend on it.

**What the model leaves out.** The lens is perfect, with no aberration. The light is one wavelength. The program keeps the faint outer rings but treats only two equal points. A real cheap lens resolves a little worse than this.

## Run

```sh
cd sims
go run ./C1/resolve -out C1/resolve/out
```

Flags: `-lambda` (550 nm), `-na` (1.4), `-sep` (the separation for profile.csv in nanometres, 0 means the merge separation), `-mag` (1, cosmetic) and `-out` (the output folder). With no `-out`, the program prints a one line summary.

## Output

- `profile.csv`: for the chosen separation, the point x in nanometres across the image, the total brightness, and the share from each of the two discs. The brightness is a fraction of the peak of one disc.
- `limit.csv`: for the wavelengths 400 to 700 nm and the apertures 0.25, 0.65 and 1.4, the Abbe distance, the merge separation, and the ratio of the two. The ratio stays near 0.95.
- `summary.json`: the green light case of the text (550 nm, NA 1.4), the Abbe distance near 196 nm, the merge separation, and the check that magnification does not change the result.
