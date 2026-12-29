package main

import "fmt"

func lay(birds int) int {
	return birds * 5
}

func hatch(eggs int) int {
	return eggs / 2
}

func main() {
	fmt.Println(hatch(lay(7)))
	fmt.Println(lay(hatch(7)))
}
