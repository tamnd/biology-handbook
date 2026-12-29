// Zero shows what happens to a mean when "NA" counts as 0.
package main

import (
	"fmt"
	"strconv"
)

// region means

// twoMeans adds up the same cells once. Then it divides by the
// number of cells, and by the number of measured birds.
func twoMeans(cells []string) (naIsZero, naLeftOut float64) {
	sum, measured := 0.0, 0
	for _, cell := range cells {
		mass, err := strconv.ParseFloat(cell, 64)
		fmt.Println(mass, err)
		sum += mass
		if err == nil {
			measured++
		}
	}
	return sum / float64(len(cells)), sum / float64(measured)
}

// endregion

func main() {
	fmt.Println(twoMeans([]string{"3750", "3800", "3250", "NA"}))
}
