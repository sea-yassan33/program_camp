import { User } from "./005-work05.js";

/**
 * 010：任意の引数 `greeting` を持ち、省略時は `"Hi"` を使う `greet(name, greeting?)`
 *
 * 014：`User[]` から名前の配列を取り出す `names(users)`
 */
export function work06Greet(name: string, greeting: string = "Hi"): string {
  return `${greeting}, ${name}!`;
}

// User[]から名前の配列を返す
export function work06Names(users: User[]): string[] {
  return users.map((user) => user.name);
}
