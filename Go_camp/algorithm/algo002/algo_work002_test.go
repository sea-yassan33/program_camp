package main

import "testing"

// go test -v ./algorithm/algo002
func TestWordDiff(t *testing.T) {
	tests := []struct {
		name    string
		words   []string
		want    int
		wantErr bool
	}{
		{name: "長さの異なる単語", words: []string{"book", "pen", "car", "ticket"}, want: 3},
		{name: "先頭が最長", words: []string{"ticket", "book", "pen"}, want: 3},
		{name: "すべて同じ長さ", words: []string{"pen", "car"}, want: 0},
		{name: "単語が1つ", words: []string{"book"}, want: 0},
		{name: "日本語は文字数で数える", words: []string{"りんご", "柿"}, want: 2},
		{name: "空のスライス", words: []string{}, wantErr: true},
		{name: "nil", words: nil, wantErr: true},
	}

	for _, tt := range tests {
		t.Run(tt.name, func(t *testing.T) {
			got, err := wordDiff(tt.words)
			if (err != nil) != tt.wantErr {
				t.Fatalf("wordDiff(%q) error = %v, wantErr %v", tt.words, err, tt.wantErr)
			}
			if got != tt.want {
				t.Errorf("wordDiff(%q) = %d, want %d", tt.words, got, tt.want)
			}
		})
	}
}
