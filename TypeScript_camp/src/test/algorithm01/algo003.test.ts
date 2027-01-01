import { test, expect, describe } from "vitest";
import {
  algo003LevelDiff,
  algo003ParseInt,
} from "../../main/algorithm01/algo-work003.js";
// npm run t -- algo003
/** [test] String型を整数に変換 */
describe("algo003-1", () => {
  // 正常系
  describe("正常系：整数に変換できる", () => {
    test.each([
      { input: "10", expected: 10 },
      { input: "0", expected: 0 },
      { input: "+5", expected: 5 },
      { input: "-5", expected: -5 },
      { input: "007", expected: 7 },
    ])("$input → $expected", ({ input, expected }) => {
      expect(algo003ParseInt(input)).toBe(expected);
    });
  });
  // 異常系
  describe("異常系: 例外を投げる", () => {
    test.each([
      { name: "空文字", input: "" },
      { name: "空白のみ", input: " " },
      { name: "前後に空白", input: " 10 " },
      { name: "文字列", input: "abc" },
      { name: "数字と文字の混在", input: "12abc" },
      { name: "小数", input: "1.5" },
      { name: "符号のみ", input: "-" },
      { name: "指数表記", input: "1e3" },
      { name: "全角数字", input: "１０" },
    ])("$name", ({ input }) => {
      expect(() => algo003ParseInt(input)).toThrow(
        `整数に変換できません: "${input}"`,
      );
    });
  });
});

/** [test] 互いのレベルを比較 */
describe("algo003-2", () => {
  describe("1戦のみ", () => {
    test.each([
      {
        name: "勝ち: 相手の半分だけ上昇する",
        level: 10,
        opponent: 8,
        expected: 14,
      },
      {
        name: "勝ち: 上昇分の小数点以下を切り捨てる",
        level: 10,
        opponent: 9,
        expected: 14,
      },
      {
        name: "勝ち: 相手がレベル1なら上昇しない",
        level: 10,
        opponent: 1,
        expected: 10,
      },
      { name: "引き分け: 変化しない", level: 10, opponent: 10, expected: 10 },
      { name: "負け: 半分になる", level: 10, opponent: 11, expected: 5 },
      {
        name: "負け: 小数点以下を切り捨てる",
        level: 7,
        opponent: 10,
        expected: 3,
      },
      { name: "負け: レベル1は0になる", level: 1, opponent: 2, expected: 0 },
    ])("$name", ({ level, opponent, expected }) => {
      expect(algo003LevelDiff(level, [opponent])).toBe(expected);
    });
  });
  describe("複数戦", () => {
    test.each([
      { name: "相手がいなければ初期レベルのまま", opponents: [], expected: 10 },
      {
        name: "更新後のレベルで次の相手と比較する",
        opponents: [5, 11],
        expected: 17,
      },
      { name: "勝ち→負けの順", opponents: [5, 20], expected: 6 },
      { name: "負け→引き分けの順", opponents: [20, 5], expected: 5 },
      {
        name: "勝ち・負け・引き分けが混在する",
        opponents: [5, 11, 20, 8, 7],
        expected: 11,
      },
    ])("$name", ({ opponents, expected }) => {
      expect(algo003LevelDiff(10, opponents)).toBe(expected);
    });
  });
});
