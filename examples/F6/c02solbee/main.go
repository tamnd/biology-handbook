package main

import "fmt"

// region program
func main() {
	const secondsPerMinute = 60.0
	distanceMetres := 600.0
	timeMinutes := 2.0
	timeSeconds := timeMinutes * secondsPerMinute
	speedMetresPerSecond := distanceMetres / timeSeconds
	fmt.Printf("%.1f m/s\n", speedMetresPerSecond)
}

// endregion
