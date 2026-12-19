import { test, expect, expectTypeOf } from "vitest";
import {
  work04FizzBuzz,
  work04IsEven,
  work04max,
  work04Reverse,
  work04sum,
} from "../../main/category01/004-work04.js";

test("004Sum", () => {
  expect(work04sum([1, 2, 3])).toBe(6);
  expect(work04max([6, 2, 5])).toBe(6);
  expect(work04Reverse("hello")).toBe("olleh");
  expect(work04IsEven(1)).toBe(false);
  expect(work04IsEven(8)).toBe(true);
  expect(work04FizzBuzz(15).at(-1)).toBe("FizzBuzz");
  expect(work04FizzBuzz(7).at(-1)).toBe("7");
});
