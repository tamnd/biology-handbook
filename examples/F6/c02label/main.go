package main

import "fmt"

// region program
func main() {
	nest := "N1"
	adult := "A2"
	code := nest + adult
	fmt.Println(code, len(code))
	name := "Adélie"
	fmt.Println(name, len(name))
	typed := "N1A2 "
	fmt.Println(code, typed, code == typed)
	fmt.Printf("%q %q\n", code, typed)
}

// endregion
