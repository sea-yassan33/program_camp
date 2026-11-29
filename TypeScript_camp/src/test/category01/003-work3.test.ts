import { test, expect, expectTypeOf } from "vitest";
import { work03 } from "../../main/category01/003-work3.js";

test("003", () => {
  expect(work03([5, 6, 7])).toBe(18);
  expectTypeOf(work03).returns.toEqualTypeOf<number>();
});
