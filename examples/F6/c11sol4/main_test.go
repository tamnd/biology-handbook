package main

import (
	"math/rand/v2"
	"testing"
)

func TestTray(t *testing.T) {
	share, err := mean(tray(17, 20))
	if err != nil || share != 0.85 {
		t.Errorf("share %g, %v; want 0.85", share, err)
	}
}

// A tray in which all seeds sprouted gives resamples with no spread.
func TestFullTray(t *testing.T) {
	dice := rand.New(rand.NewPCG(1, 1))
	for range 100 {
		share, err := mean(resample(dice, tray(20, 20)))
		if err != nil || share != 1 {
			t.Fatalf("share %g, %v; want 1", share, err)
		}
	}
}
