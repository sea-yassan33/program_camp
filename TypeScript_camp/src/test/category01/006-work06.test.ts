import { test, expect } from "vitest";
import { work06Greet, work06Names } from "../../main/category01/006-work06.js";
import { User } from "../../main/category01/005-work05.js";

test("006", () => {
  expect(work06Greet("taro")).toBe("Hi, taro!");
  expect(work06Greet("taro", "Hello")).toBe("Hello, taro!");

  const users: User[] = [
    { id: 1, name: "Taro", email: "taro@example.com" },
    { id: 2, name: "Hanako" },
  ];
  const expectUsers: string[] = ["Taro", "Hanako"];
  expect(work06Names(users)).toEqual(expectUsers);
});
