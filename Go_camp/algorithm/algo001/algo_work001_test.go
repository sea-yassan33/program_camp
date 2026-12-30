package main

import "testing"

// go test -v ./algorithm/algo001
func TestCountCoins(t *testing.T) {
	tests := []struct {
		name string
		x    int
		want int
	}{
		{"0円", 0, 0},
		{"最小の硬貨1枚", 1, 1},
		{"5円の直前", 4, 4},
		{"5円ちょうど", 5, 1},
		{"全硬貨を1枚ずつ", 666, 6},
		{"同じ硬貨を複数枚", 620, 4},
		{"各硬貨を最大枚数", 999, 15},
		{"500円を複数枚", 1000, 2},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			got := countCoins(tt.x)
			if got != tt.want {
				t.Errorf("countCoins(%d) = %d, want %d", tt.x, got, tt.want)
			}
		})
	}
}
