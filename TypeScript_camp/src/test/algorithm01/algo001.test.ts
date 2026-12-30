import { test, expect } from "vitest";
import { algo001CountCoins } from "../../main/algorithm01/algo-work001.js";
// npm run t -- algo001
test("algo001-1", () => {
  expect(algo001CountCoins(1000)).toBe(2);
});
