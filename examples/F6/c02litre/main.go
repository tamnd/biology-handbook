package main

import "fmt"

// region program
func main() {
	const millilitresPerLitre = 1000.0
	sugarGramsPerLitre := 20.0
	volumeMillilitres := 250.0
	volumeLitres := volumeMillilitres / millilitresPerLitre
	sugarGrams := sugarGramsPerLitre * volumeLitres
	fmt.Printf("weigh %.1f g of sugar\n", sugarGrams)
}

// endregion
