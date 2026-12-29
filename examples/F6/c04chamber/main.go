package main

import "fmt"

// region density
// cellsPerMl gives the cells in 1 mL of a culture from a count
// in the middle square of a counting chamber, which holds
// 0.0001 mL. dilution is 10 when 1 part of the culture was made
// up to 10 parts, and 1 when nothing was added.
func cellsPerMl(count int, dilution float64) float64 {
	return float64(count) * dilution / 0.0001
}

// endregion

func main() {
	// region main
	morning := cellsPerMl(52, 1)
	noon := cellsPerMl(21, 10)
	fmt.Printf("09:00  %.0f cells per mL\n", morning)
	fmt.Printf("12:00  %.0f cells per mL\n", noon)
	fmt.Printf("noon over morning: %.2f\n", noon/morning)
	// endregion
}
