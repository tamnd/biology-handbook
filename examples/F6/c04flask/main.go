package main

import (
	"fmt"
	"math"
)

// cellsPerMl is the function of Section 3.
func cellsPerMl(count int, dilution float64) float64 {
	return float64(count) * dilution / 0.0001
}

// region functions
// doublings says how many times a culture doubled while it grew
// from start to end. It gives an error when it did not grow.
func doublings(start, end float64) (float64, error) {
	if start <= 0 || end <= start {
		return 0, fmt.Errorf("no growth from %.0f to %.0f",
			start, end)
	}
	return math.Log2(end / start), nil
}

// doublingMinutes gives the time of one doubling in minutes.
func doublingMinutes(start, end, minutes float64) (float64, error) {
	n, err := doublings(start, end)
	if err != nil {
		return 0, fmt.Errorf("doubling time: %v", err)
	}
	return minutes / n, nil
}

// endregion
// report prints the doubling time, or why there is none.
func report(start, end, minutes float64) {
	time, err := doublingMinutes(start, end, minutes)
	if err != nil {
		fmt.Println("no answer:", err)
		return
	}
	fmt.Printf("one doubling in %.0f min\n", time)
}

func main() {
	morning := cellsPerMl(52, 1)
	noon := cellsPerMl(21, 10)
	report(morning, noon, 180)
	report(noon, morning, 180)
}
