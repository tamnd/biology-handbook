// The warmth that a maize plant gets from one day.
package main

import "fmt"

// region floor
// degreeDays gives the warmth of one day above base, in °C
// times days. The plant stands still below base, so a night or
// a day that is colder counts as base.
func degreeDays(night, day, base float64) float64 {
	if night < base {
		night = base
	}
	if day < base {
		day = base
	}
	return (night+day)/2 - base
}

// endregion

func main() {
	fmt.Println(degreeDays(4, 20, 10))
}
