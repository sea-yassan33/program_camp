/** 最大文字数と最小文字数の差を返す */
export function algo002wordDiff(words: readonly string[]): number {
  if (words.length === 0) {
    throw new Error("単語が1つもありません");
  }
  const lengths = words.map((w) => [...w].length);
  return Math.max(...lengths) - Math.min(...lengths);
}

/** 空白区切りの文字列を単語の配列にする */
export function algo002splitWords(text: string): string[] {
  return text.split(/\s+/).filter((w) => w !== "");
}
