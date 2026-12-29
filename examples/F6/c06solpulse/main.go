// The heart rate of a water flea from a count and a time.
package main

import "fmt"

// region pulse
// beatsPerMinute turns a count of beats in some seconds into beats
// in one minute. It gives an error when no time has passed.
func beatsPerMinute(beats, seconds float64) (float64, error) {
	if seconds <= 0 {
		return 0, fmt.Errorf("no time to count in: %g s", seconds)
	}
	return beats / seconds * 60, nil
}

// endregion

func main() {
	rate, err := beatsPerMinute(45, 15)
	if err != nil {
		fmt.Println("no answer:", err)
		return
	}
	fmt.Println(rate)
}
