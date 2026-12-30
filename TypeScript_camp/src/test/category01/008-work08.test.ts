import { test, expect } from "vitest";
import { work08SumValues } from "../../main/category01/008-work08.js";

test("008", () => {
  expect(work08SumValues({ apple: 100, banana: 200, orange: 300 })).toBe(600);
});
