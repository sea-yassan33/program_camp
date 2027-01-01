package main

import (
	"errors"
	"fmt"
	"slices"
	"strconv"
	"testing"
)

// go test -v ./algorithm/algo003
func TestSimulation(t *testing.T) {
	tests := []struct {
		name      string
		level     int
		opponents []int
		want      int
	}{
		{"複数の相手と対戦", 10, []int{5, 11, 20, 8, 7}, 11},
		{"勝利_相手の半分だけ上昇(切り捨て)", 10, []int{5}, 12},
		{"勝利_相手がレベル1なら上昇なし", 10, []int{1}, 10},
		{"敗北_半分になる", 10, []int{11}, 5},
		{"敗北_半分になる(切り捨て)", 5, []int{10}, 2},
		{"敗北_レベル1は0になる", 1, []int{2}, 0},
		{"引き分け_変化なし", 10, []int{10}, 10},
		{"相手なし_変化なし", 10, nil, 10},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			got := simulation(tt.level, tt.opponents)
			if got != tt.want {
				t.Errorf("simulation(%d, %v) = %d, want %d", tt.level, tt.opponents, got, tt.want)
			}
		})
	}
}

func TestStrToInt(t *testing.T) {
	tests := []struct {
		name    string
		input   string
		want    []int
		wantErr error
	}{
		{"複数の数値", "5 11 20", []int{5, 11, 20}, nil},
		{"数値が1つ", "5", []int{5}, nil},
		{"連続した空白", " 5   11 ", []int{5, 11}, nil},
		{"空文字", "", []int{}, nil},
		{"数値以外を含む", "5 abc 20", nil, strconv.ErrSyntax},
		{"小数を含む", "5 1.5", nil, strconv.ErrSyntax},
		{"intの範囲外", "99999999999999999999", nil, strconv.ErrRange},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			got, err := strToInt(tt.input)
			if !errors.Is(err, tt.wantErr) {
				t.Fatalf("strToInt(%q) error = %v, want %v", tt.input, err, tt.wantErr)
			}
			if !slices.Equal(got, tt.want) {
				t.Errorf("strToInt(%q) = %v, want %v", tt.input, got, tt.want)
			}
		})
	}
}

// run が不正な入力でエラーを返すか確認する
func TestRun_Error(t *testing.T) {
	tests := []struct {
		name      string
		request01 string
		request02 string
	}{
		{"request01が数値以外", "abc", "5 11"},
		{"request01が空文字", "", "5 11"},
		{"request02が数値以外を含む", "10", "5 abc"},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			if err := run(tt.request01, tt.request02); err == nil {
				t.Errorf("run(%q, %q) = nil, want error", tt.request01, tt.request02)
			}
		})
	}
}

// run の標準出力を確認する
func Example_run() {
	if err := run("10", "5 11 20 8 7"); err != nil {
		fmt.Println(err)
	}
}
