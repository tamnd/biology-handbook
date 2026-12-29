package main

import (
	"fmt"
	"math"
)

// region function
// doublingMinutes gives the doubling time of a culture that
// grew from start to end (cells per mL) in the given minutes.
func doublingMinutes(start, end, minutes float64) float64 {
	return minutes / math.Log2(end/start)
}

// endregion

func main() {
	// region calls
	fmt.Printf("%.0f\n", doublingMinutes(520000, 2100000, 180))
	fmt.Printf("%.0f\n", doublingMinutes(2100000, 520000, 180))
	// endregion
}
