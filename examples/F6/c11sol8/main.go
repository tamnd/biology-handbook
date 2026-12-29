// The middle-square rule with two digits: where does each start end?
package main

import "fmt"

// next squares the number, writes it with four digits, and keeps the
// two in the middle.
func next(number int) int {
	return number * number / 10 % 100
}

func main() {
	number := 44
	fmt.Print(number)
	for number != 0 {
		number = next(number)
		fmt.Print(" ", number)
	}
	fmt.Println()

	endAtZero := 0
	for start := range 100 {
		number := start
		// 100 steps are enough: there are only 100 numbers.
		for range 100 {
			number = next(number)
		}
		if number == 0 {
			endAtZero++
		}
	}
	fmt.Println(endAtZero, "of 100 starts end at 0")
}
