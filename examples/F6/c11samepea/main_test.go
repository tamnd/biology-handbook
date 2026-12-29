package main

import (
	"strings"
	"testing"
)

// The fault: all peas of a pod are alike, for each seed.
func TestAllPeasAlike(t *testing.T) {
	for seed := range uint64(100) {
		row := pod(seed, 8)
		if row != strings.Repeat(row[:1], 8) {
			t.Errorf("seed %d gave the mixed pod %s", seed, row)
		}
	}
}
