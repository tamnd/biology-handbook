package main

import "fmt"

// region noreturn
func ballVolume(widthMicro float64) float64 {
	volume := 0.52 * widthMicro * widthMicro * widthMicro
	fmt.Println(volume)
}

// endregion

func main() {
	fmt.Println(ballVolume(5))
}
