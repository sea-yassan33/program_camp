/**
 * 005-work05
 * 008: `id: number`、`name: string`、`email?: string` を持つ `User` 型を定義
 */

// interfaceで定義
export interface User {
  id: number;
  name: string;
  email?: string;
}

function work05GetEmailDomain(user: User): string | undefined {
  // emailがなければundefinedを返す
  return user.email?.split("@")[1];
}

function work05DisplayEmail(user: User): string {
  // emailがなければデフォルト値を返す
  return user.email ?? "(未登録)";
}

export function work05Name(user: User): string {
  return `【名前】${user.name}`;
}
