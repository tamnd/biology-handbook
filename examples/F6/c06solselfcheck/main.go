// A test that cannot fail. The warmth that a maize plant gets from one day.
package main

import "fmt"

// region first
// degreeDays gives the warmth of one day above base, in °C
// times days, from the temperatures of the night and the day.
func degreeDays(night, day, base float64) float64 {
	return (night+day)/2 - base
}

// endregion

func main() {
	fmt.Println(degreeDays(4, 20, 10))
}
