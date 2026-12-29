// A logarithmic axis: equal steps on the paper are equal factors.
package main

import (
	"fmt"
	"math"
)

// region place-log
func placeLog(v, lo, hi, from, to float64) float64 {
	share := math.Log(v/lo) / math.Log(hi/lo)
	return from + share*(to-from)
}

// endregion

func main() {
	for _, cells := range []float64{100, 1000, 10000, 100000} {
		y := placeLog(cells, 100, 100000, 200, 50)
		fmt.Printf("%6.0f cells: y = %.0f\n", cells, y)
	}
}
