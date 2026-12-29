// How many signs of a short score line are poor?
package main

import "fmt"

func main() {
	// region poor
	poor := 0
	for i, sign := range "3>AB-FF/" {
		score := int(sign) - 33
		if score < 20 {
			poor++
			fmt.Println("letter", i+1, "has the score", score)
		}
	}
	fmt.Println(poor, "poor letters")
	// endregion
}
