package main

import (
	"math/rand/v2"
	"slices"
	"testing"
)

func TestResample(t *testing.T) {
	xs := []float64{1, 2, 3, 4, 5}
	dice := rand.New(rand.NewPCG(1, 1))
	twice := 0
	for range 1000 {
		again := resample(dice, xs)
		if len(again) != len(xs) {
			t.Fatalf("%d values, want %d", len(again), len(xs))
		}
		for _, x := range again {
			if !slices.Contains(xs, x) {
				t.Fatalf("%g is not in the sample", x)
			}
		}
		slices.Sort(again)
		if len(slices.Compact(again)) < len(xs) {
			twice++
		}
	}
	// All five values differ in 5!/5^5 = 3.8 percent of the
	// resamples, so about 962 of 1,000 hold a value twice. The
	// standard deviation is 6.1, and five of them are 30.
	if twice < 962-30 || twice > 962+30 {
		t.Errorf("%d of 1000 resamples hold a value twice", twice)
	}
}

func TestMean(t *testing.T) {
	if got, err := mean([]float64{2, 4, 9}); err != nil || got != 5 {
		t.Errorf("mean = %g, %v; want 5", got, err)
	}
	if _, err := mean(nil); err == nil {
		t.Error("the mean of no values gave no error")
	}
}
