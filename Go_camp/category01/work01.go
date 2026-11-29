package category01

import "fmt"

type User struct {
	ID   int
	Name string
	Age  int
}

func (u User) Greet() string {
	return fmt.Sprintf("こんにちは、%sさん（%d歳）", u.Name, u.Age)
}

func Run() {
	u := User{ID: 1, Name: "カテゴリ01", Age: 25}
	fmt.Println(u.Greet())
}
