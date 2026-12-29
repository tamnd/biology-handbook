package main

import (
	"strings"
	"testing"
)

// The fault: the workers lose counts, at least once in 20 tries.
func TestCountWrongLosesCounts(t *testing.T) {
	const try = 20
	genome := strings.Repeat("GATC", 10000000)
	for range try {
		if n := countWrong(genome); n < 20000000 {
			return
		} else if n > 20000000 {
			t.Fatalf("%d is more than all letters", n)
		}
	}
	t.Error("no count was lost: the program is not wrong enough")
}
