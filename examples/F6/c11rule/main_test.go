package main

import "testing"

// The first four steps were worked out with a pencil.
func TestNextByHand(t *testing.T) {
	number := 7
	for _, want := range []int{6, 1, 8, 11} {
		number = next(number)
		if number != want {
			t.Fatalf("got %d, want %d", number, want)
		}
	}
}

// From each start the rule visits all 16 numbers before it returns.
func TestWholeRound(t *testing.T) {
	for start := range 16 {
		number, steps := next(start), 1
		for number != start {
			number = next(number)
			steps++
		}
		if steps != 16 {
			t.Errorf("start %d: back after %d steps", start, steps)
		}
	}
}

// Even and odd take turns, so they are no use as heads and tails.
func TestEvenAndOddTakeTurns(t *testing.T) {
	for number := range 16 {
		if next(number)%2 == number%2 {
			t.Errorf("%d and %d are both even or both odd", number, next(number))
		}
	}
}
