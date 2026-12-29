// Beans from the drawer until a tray of 100 is full.
package main

import "fmt"

func main() {
	// region loop
	sown, pickedUp := 0, 0
	for seed := range 10000 {
		pickedUp++
		if seed%9 == 4 { // made up: a beetle has eaten into it
			continue
		}
		if 200+seed*93%301 > 350 {
			sown++
		}
		if sown == 100 { // the tray is full
			break
		}
	}
	fmt.Println(sown, "beans sown,", pickedUp, "picked up")
	// endregion
}
