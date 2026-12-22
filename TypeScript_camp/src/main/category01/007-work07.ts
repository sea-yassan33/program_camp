/**
 * work07:
 * `"red" \| "green" \| "blue"` 型の `Color` を定義し、各色のHEXコードを返す関数
 * 2つの `User` オブジェクトを `email` 以外で比較する `sameUser(a, b)`
 */

type Color = "red" | "green" | "blue";

const COLOR_HEX: Record<Color, string> = {
  red: "#FF0000",
  green: "#00FF00",
  blue: "#0000FF",
};

export function work07GetHexColorCode(color: Color): string {
  return COLOR_HEX[color];
}

// 2つの `User` オブジェクトを `email` 以外で比較する `sameUser(a, b)`

type User = {
  id: number;
  name: string;
  age: number;
  email: string;
};

// User から email を除いた型
type UserWithoutEmail = Omit<User, "email">;

export function work07SameUser(
  a: UserWithoutEmail,
  b: UserWithoutEmail,
): boolean {
  if (a.id === b.id && a.name === b.name && a.age === b.age) {
    return true;
  } else {
    return false;
  }
}
