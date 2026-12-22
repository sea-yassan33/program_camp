import { test, expect } from "vitest";
import {
  work07GetHexColorCode,
  work07SameUser,
} from "../../main/category01/007-work07.js";

type User = {
  id: number;
  name: string;
  age: number;
  email: string;
};

test("007", () => {
  expect(work07GetHexColorCode("red")).toBe("#FF0000");
});

test("007-02", () => {
  const user1: User = { id: 1, name: "田中", age: 30, email: "a@example.com" };
  const user2: User = { id: 1, name: "田中", age: 30, email: "b@example.com" };
  const user3: User = { id: 1, name: "田中", age: 31, email: "a@example.com" };

  expect(work07SameUser(user1, user2)).toEqual(true);
  expect(work07SameUser(user1, user3)).toEqual(false);
});
