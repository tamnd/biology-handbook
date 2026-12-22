package walk

import (
	"math"
	"math/rand/v2"
	"testing"
)

// The seed is fixed, so a test that passes once passes each time. The limit of
// 4 standard errors says how the seed was judged: with a new seed, a correct
// program fails one check with a chance of about 1 in 16,000.
const limit = 4

func source(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 1)) }

// After s steps the mean of the square of the distance is s, and its variance
// is 2s(s-1)/n in n dimensions. Both are exact results for this walk.
func TestMeanSquareIsTheNumberOfSteps(t *testing.T) {
	const walkers = 20000
	for dim := 1; dim <= 3; dim++ {
		msd := MeanSquare(source(20270101), dim, 400, walkers)
		if msd[0] != 0 || msd[1] != 1 {
			t.Errorf("dim %d: %g and %g after 0 and 1 steps, want 0 and 1", dim, msd[0], msd[1])
		}
		for _, s := range []int{10, 50, 100, 400} {
			n := float64(s)
			se := math.Sqrt(2 * n * (n - 1) / float64(dim) / walkers)
			if z := (msd[s] - n) / se; math.Abs(z) > limit {
				t.Errorf("dim %d, %d steps: mean square %g, %.1f standard errors away", dim, s, msd[s], z)
			}
		}
	}
}

// In units of length and time the same result is MSD = 2nDt. For a = 0.1 µm and
// D = 10 µm²/s, the mean square after 1 s must be 2n*10 µm².
func TestLawOfDiffusion(t *testing.T) {
	const a, d, walkers = 0.1, 10.0, 2000
	for dim := 1; dim <= 3; dim++ {
		steps := int(math.Round(1 / StepTime(dim, a, d)))
		msd := MeanSquare(source(2), dim, steps, walkers)[steps] * a * a
		want := 2 * float64(dim) * d
		se := want * math.Sqrt(2/float64(dim)/walkers)
		if math.Abs(msd-want) > limit*se {
			t.Errorf("dim %d: MSD %g after 1 s, want %g with standard error %g", dim, msd, want, se)
		}
	}
}

// Many seeds: over 400 seeds the errors, counted in standard errors, must have
// the mean 0 and the spread 1. A bug that shifts the mean a little, or walkers
// that depend on each other, shows here and not in one run. The limits are 4
// standard errors again: 4/sqrt(400) for the mean and about 4/sqrt(800) for
// the spread. The spread has a wider limit, 0.2, because the square of a
// distance is not quite normal.
func TestManySeeds(t *testing.T) {
	const seeds, steps, walkers = 400, 30, 400
	for dim := 1; dim <= 3; dim++ {
		se := math.Sqrt(2 * steps * (steps - 1) / float64(dim) / walkers)
		z := make([]float64, seeds)
		for i := range z {
			z[i] = (MeanSquare(source(uint64(i)), dim, steps, walkers)[steps] - steps) / se
		}
		mean, meanSE := Mean(z)
		if spread := meanSE * math.Sqrt(seeds); math.Abs(mean) > 0.2 || math.Abs(spread-1) > 0.2 {
			t.Errorf("dim %d: the errors have mean %.3f and spread %.3f, want 0 and 1", dim, mean, spread)
		}
	}
}

// In 1 dimension the steps that a walker needs to reach the distance r have the
// mean r*r and the variance (2/3) r*r (r*r - 1), both exact.
func TestEscapeIn1D(t *testing.T) {
	const walkers = 20000
	rng := source(3)
	for _, r := range []int{1, 5, 20} {
		x := make([]float64, walkers)
		for i := range x {
			steps, _ := Escape(rng, 1, r)
			x[i] = float64(steps)
		}
		mean, _ := Mean(x)
		r2 := float64(r * r)
		se := math.Sqrt(2 * r2 * (r2 - 1) / 3 / walkers)
		if math.Abs(mean-r2) > limit*se {
			t.Errorf("r = %d: mean %g steps, want %g with standard error %g", r, mean, r2, se)
		}
	}
}

// In 2 and 3 dimensions the mean number of steps equals the mean of the square
// of the last distance. The test looks at the difference, walker by walker.
func TestEscapeIn2DAnd3D(t *testing.T) {
	const walkers, r = 20000, 12
	for dim := 2; dim <= 3; dim++ {
		rng := source(uint64(dim))
		diff := make([]float64, walkers)
		mean := 0.0
		for i := range diff {
			steps, square := Escape(rng, dim, r)
			diff[i] = float64(steps - square)
			mean += float64(steps) / walkers
		}
		d, se := Mean(diff)
		if math.Abs(d) > limit*se {
			t.Errorf("dim %d: steps minus square is %g, with standard error %g", dim, d, se)
		}
		if mean < r*r-limit*se || mean > (r+1)*(r+1)+limit*se {
			t.Errorf("dim %d: mean %g steps, want between %d and %d", dim, mean, r*r, (r+1)*(r+1))
		}
	}
}

func TestTimes(t *testing.T) {
	// A length of 40 steps takes 1600 times the time of one step.
	if got := CrossTime(3, 40, 10) / StepTime(3, 1, 10); math.Abs(got-1600) > 1e-9 {
		t.Errorf("ratio %g, want 1600", got)
	}
	// A protein with D = 10 µm²/s leaves a cell of radius 5 µm in 0.417 s.
	if got := CrossTime(3, 5, 10); math.Abs(got-25.0/60) > 1e-12 {
		t.Errorf("%g s, want 0.4167", got)
	}
}
