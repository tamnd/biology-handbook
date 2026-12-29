package main

import "fmt"

// region report
func report(count int, dilution float64) {
	fmt.Println(float64(count) * dilution / 0.0001)
}

// endregion

func main() {
	// region call
	fmt.Println(report(21, 10) / report(52, 1))
	// endregion
}
