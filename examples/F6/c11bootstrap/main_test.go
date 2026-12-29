package main

import (
	"math"
	"math/rand/v2"
	"testing"
)

// The mean of the resampled means and their variance are known from
// the proposition of the chapter: 3 and s^2/n = 3.5/4.
func TestBootstrapMeans(t *testing.T) {
	const rounds = 100000
	dice := rand.New(rand.NewPCG(1, 1))
	means, err := bootstrapMeans(dice, []float64{1, 2, 3, 6}, rounds)
	if err != nil {
		t.Fatal(err)
	}
	centre, err := mean(means)
	if err != nil {
		t.Fatal(err)
	}
	variance := deviation(means) * deviation(means)
	if math.Abs(centre-3) > 0.015 {
		t.Errorf("mean of the means %g, want near 3", centre)
	}
	if math.Abs(variance-3.5/4) > 0.02 {
		t.Errorf("variance of the means %g, want near 0.875", variance)
	}
}

func TestNoValues(t *testing.T) {
	dice := rand.New(rand.NewPCG(1, 1))
	if _, err := bootstrapMeans(dice, nil, 10); err == nil {
		t.Error("a sample with no values gave no error")
	}
}
