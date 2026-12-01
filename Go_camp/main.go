package main

import (
	"fmt"

	"go_camp.com/go_camp/category01"
)

func main() {
	fmt.Println("Let's, Go Camp!")
	// category01
	category01.Run()
	u := category01.User{Name: "ゴー", Age: 30}
	fmt.Println(u.Greet())
	// category02
	category01.Work02Run()
}
