import { test, expect } from "vitest";
import { User, work05Name } from "../../main/category01/005-work05.js";

test("work05", () => {
  const user: User = { id: 1, name: "Taro" };
  expect(user.email).toBeUndefined();
  expect(work05Name(user)).toBe("【名前】Taro");
});
