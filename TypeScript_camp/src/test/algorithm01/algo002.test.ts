import { test, expect, describe } from "vitest";
import {
  algo002splitWords,
  algo002wordDiff,
} from "../../main/algorithm01/algo-work002.js";
// npm run t -- algo002
describe("algo002-1", () => {
  test.each([
    { words: ["book", "pen", "car", "ticket"], expected: 3 },
    { words: ["pen", "car"], expected: 0 },
    { words: ["apple"], expected: 0 },
    { words: ["😀", "abc"], expected: 2 },
  ])("$words → $expected", ({ words, expected }) => {
    expect(algo002wordDiff(words)).toBe(expected);
  });

  test("空配列ならエラーになる", () => {
    expect(() => algo002wordDiff([])).toThrow("単語が1つもありません");
  });
});

describe("algo002-2", () => {
  test("連続する空白や前後の空白を無視する", () => {
    expect(algo002splitWords("  book   pen ")).toEqual(["book", "pen"]);
  });

  test("空文字なら空配列を返す", () => {
    expect(algo002splitWords("")).toEqual([]);
  });
});
