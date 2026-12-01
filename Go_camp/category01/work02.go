package category01

import (
	"fmt"
	"math"
	"strconv"
	"strings"
)

func Work02Run() {
	// 演算
	a := 437326 / 9085
	b := 437326 % 9085
	res := fmt.Sprintf("%d %d", a, b)
	fmt.Println(res)

	// 累乗
	c := (202 + 134) * 107
	d := math.Pow(float64(c), float64(2))
	fmt.Println(int(d))

	// スライス(リスト)
	nums := []int{3, 1, 4, 1, 5}
	for _, v := range nums {
		fmt.Println(v)
	}

	// 数値を文字列にして一列に表示
	strs := make([]string, len(nums))
	for i, v := range nums {
		strs[i] = strconv.Itoa(v) // int → string
	}
	result := strings.Join(strs, " ")
	fmt.Println(result)
	// スライスの中で合計
	sum := 0
	for _, v := range nums {
		sum += v
	}
	fmt.Println(sum)
}
