package main

import (
	"bytes"
	"math"
	"testing"
)

// The merge separation sits near the Abbe distance d = lambda / (2 na) for
// every wavelength and aperture. The Sparrow limit for two equal incoherent
// Airy discs is about 0.47 lambda / na, which is about 0.95 of d, so the ratio
// is within a tenth of one.
func TestMergeIsNearAbbe(t *testing.T) {
	for _, lambda := range []float64{400, 500, 550, 650, 700} {
		for _, na := range []float64{0.25, 0.65, 1.0, 1.4} {
			d := abbe(lambda, na)
			s := sparrow(lambda, na)
			if r := s / d; math.Abs(r-1) > 0.1 {
				t.Errorf("lambda %.0f, na %.2f: merge %.1f nm, Abbe %.1f nm, ratio %.3f not within 0.1 of 1", lambda, na, s, d, r)
			}
		}
	}
}

// The merge separation scales with lambda / na, so the ratio to the Abbe
// distance is the same number whatever the wavelength and aperture. This is the
// Sparrow constant for the Airy disc.
func TestMergeRatioIsConstant(t *testing.T) {
	first := sparrow(550, 1.4) / abbe(550, 1.4)
	for _, lambda := range []float64{400, 500, 650, 700} {
		for _, na := range []float64{0.25, 0.65, 1.4} {
			r := sparrow(lambda, na) / abbe(lambda, na)
			if math.Abs(r-first) > 1e-3 {
				t.Errorf("lambda %.0f, na %.2f: ratio %.4f not equal to %.4f", lambda, na, r, first)
			}
		}
	}
}

// Points wider apart than the merge separation are resolved, and points closer
// are merged. This is what the curvature at the midpoint means.
func TestWideResolvedCloseMerged(t *testing.T) {
	const lambda, na = 550.0, 1.4
	s := sparrow(lambda, na)
	if !resolved(s*1.2, lambda, na, 1) {
		t.Errorf("points at 1.2 times the merge separation should be resolved")
	}
	if resolved(s*0.8, lambda, na, 1) {
		t.Errorf("points at 0.8 times the merge separation should be merged")
	}
}

// Magnification is cosmetic. At a separation just below the merge the points
// are not resolved, and turning the magnification up to a thousand does not
// resolve them. At a separation just above, they stay resolved at every
// magnification.
func TestMagnificationDoesNotResolve(t *testing.T) {
	const lambda, na = 550.0, 1.4
	s := sparrow(lambda, na)
	for _, mag := range []float64{1, 10, 100, 1000, 5000} {
		if resolved(s*0.9, lambda, na, mag) {
			t.Errorf("mag %.0f: points at 0.9 of the merge separation should stay merged", mag)
		}
		if !resolved(s*1.1, lambda, na, mag) {
			t.Errorf("mag %.0f: points at 1.1 of the merge separation should stay resolved", mag)
		}
	}
}

// Shorter waves resolve finer detail. Blue light merges at a smaller separation
// than red light through the same objective.
func TestShorterWaveResolvesFiner(t *testing.T) {
	const na = 1.4
	if sparrow(450, na) >= sparrow(650, na) {
		t.Errorf("blue light should merge at a smaller separation than red light")
	}
}

// The Airy disc has its first dark ring at the radius 0.61 lambda / na, where
// the intensity falls to zero. This fixes the shape of the single disc that the
// rest of the program adds.
func TestAiryFirstZero(t *testing.T) {
	const lambda, na = 550.0, 1.4
	r := 0.61 * lambda / na
	if v := airy(r, lambda, na); v > 1e-3 {
		t.Errorf("Airy disc at the first dark ring is %.4f, not near zero", v)
	}
	if v := airy(0, lambda, na); math.Abs(v-1) > 1e-12 {
		t.Errorf("Airy disc at the centre is %.6f, not one", v)
	}
}

// The green light case of the text: Abbe d is about 196 nm at 550 nm and
// NA 1.4, and the merge separation is near it.
func TestGreenLightCase(t *testing.T) {
	d := abbe(550, 1.4)
	if math.Abs(d-196.4) > 1 {
		t.Errorf("Abbe distance %.1f nm is not about 196 nm", d)
	}
}

// The command runs and prints a summary when it is given no output folder.
func TestRunPrintsSummary(t *testing.T) {
	var b bytes.Buffer
	if err := run([]string{"-lambda", "550", "-na", "1.4"}, &b); err != nil {
		t.Fatalf("run: %v", err)
	}
	if b.Len() == 0 {
		t.Errorf("run printed nothing")
	}
}

// A wavelength or aperture of zero or less is refused.
func TestRunRejectsBadInput(t *testing.T) {
	var b bytes.Buffer
	if err := run([]string{"-na", "0"}, &b); err == nil {
		t.Errorf("run accepted na = 0")
	}
}
