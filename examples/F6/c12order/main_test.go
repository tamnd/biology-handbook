package main

import (
	"math"
	"testing"
)

// The order of the slice favours the first snails; a new order in
// each hour does not.
func TestOrder(t *testing.T) {
	fixed, fair := mealsByPlace(200, false, 7), mealsByPlace(200, true, 7)
	if fixed[0]/fixed[4] < 1.05 {
		t.Errorf("fixed order: %.2f and %.2f meals", fixed[0], fixed[4])
	}
	if math.Abs(fair[0]/fair[4]-1) > 0.03 {
		t.Errorf("new order: %.2f and %.2f meals", fair[0], fair[4])
	}
}
