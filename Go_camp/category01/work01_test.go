package category01

import (
	"fmt"
	"testing"
)

// User.Greet() のテスト
func TestGreet(t *testing.T) {
	u := User{ID: 1, Name: "テスト", Age: 25}
	fmt.Println("─── 期待値 ───")
	fmt.Println(u.Greet())
	fmt.Println("─── 検証 ───")
	got := u.Greet()
	want := "こんにちは、テストさん（25歳）"

	if got != want {
		t.Errorf("Greet() = %q; want %q", got, want)
	}
}
