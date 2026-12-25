package main

import (
	"math"
	"math/rand/v2"
	"testing"
)

// newRNG returns a fresh generator with a fixed seed so every test is
// repeatable.
func newRNG() *rand.Rand { return rand.New(rand.NewPCG(20270101, 1)) }

// TestFactorMatchesText checks the factor of the chapter: 100 cells at a
// correlation of 0.1 give 1 + 99*0.1 = 10.9.
func TestFactorMatchesText(t *testing.T) {
	if got := factor(100, 0.1); math.Abs(got-10.9) > 1e-9 {
		t.Fatalf("factor(100, 0.1) = %v, want 10.9", got)
	}
}

// TestFactorIsOneWithoutCorrelation checks that with r of 0 the factor is 1 for
// any number of cells, so independent looks earn the full 1/m fall.
func TestFactorIsOneWithoutCorrelation(t *testing.T) {
	for _, m := range []int{1, 10, 100} {
		if got := factor(m, 0); math.Abs(got-1) > 1e-9 {
			t.Fatalf("factor(%d, 0) = %v, want 1", m, got)
		}
	}
}

// TestFactorIsCellsWhenPerfect checks that with r of 1 the factor is m, so a
// hundred identical looks are worth one.
func TestFactorIsCellsWhenPerfect(t *testing.T) {
	if got := factor(100, 1); math.Abs(got-100) > 1e-9 {
		t.Fatalf("factor(100, 1) = %v, want 100", got)
	}
}

// TestMeasuredVarianceTracksFactor checks that the measured variance of the
// animal mean matches (1 + (m-1)r)/m across a range of m and r, within the
// error of a large draw.
func TestMeasuredVarianceTracksFactor(t *testing.T) {
	rng := newRNG()
	cases := []struct {
		m int
		r float64
	}{{1, 0.1}, {10, 0}, {10, 0.1}, {50, 0.2}, {100, 0.1}}
	for _, c := range cases {
		want := factor(c.m, c.r) / float64(c.m)
		got := measureVariance(rng, c.m, c.r, 200000)
		if math.Abs(got-want)/want > 0.05 {
			t.Fatalf("measureVariance(m=%d, r=%g) = %v, want near %v", c.m, c.r, got, want)
		}
	}
}

// TestMoreCellsStopHelping checks the chapter's point that past a handful of
// cells the honest variance barely falls when r is above 0. The drop from 10 to
// 100 cells is small beside the drop from 1 to 10.
func TestMoreCellsStopHelping(t *testing.T) {
	rng := newRNG()
	r := 0.1
	v1 := measureVariance(rng, 1, r, 200000)
	v10 := measureVariance(rng, 10, r, 200000)
	v100 := measureVariance(rng, 100, r, 200000)
	if !(v1 > v10 && v10 > v100) {
		t.Fatalf("variance should fall with cells: v1=%v v10=%v v100=%v", v1, v10, v100)
	}
	if (v10 - v100) >= (v1 - v10) {
		t.Fatalf("the fall from 10 to 100 cells should be smaller than from 1 to 10: v1=%v v10=%v v100=%v", v1, v10, v100)
	}
}
