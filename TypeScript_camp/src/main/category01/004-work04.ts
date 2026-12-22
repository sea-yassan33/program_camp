/**
 * work04
 * 数値配列の合計を返す
 * 数値配列の最大値を返す（空配列なら undefined）
 * 文字列を反転する `reverse(s)`
 * 数値が偶数かどうかを判定
 * FizzBuzz
 */

// 数値配列の合計を返す
export function work04sum(nums: number[]): number {
  return nums.reduce((acc, n) => acc + n, 0);
}

// 数値配列の最大値を返す（空配列なら undefined）
export function work04max(nums: number[]): number | undefined {
  if (nums.length === 0) return undefined;
  return nums.reduce((m, n) => (n > m ? n : m));
}

// 文字列を反転する `reverse(s)`
export function work04Reverse(str: string): string {
  return [...str].reverse().join("");
}

// 数値が偶数かどうかを判定
export function work04IsEven(num: number): boolean {
  if (num % 2 == 0) {
    return true;
  } else {
    return false;
  }
}

// FizzBuzz
export function work04FizzBuzz(num: number): string[] {
  const result: string[] = [];
  for (let i = 1; i <= num; i++) {
    if (i % 15 === 0) {
      result.push("FizzBuzz");
    } else if (i % 3 === 0) {
      result.push("Fizz");
    } else if (i % 5 === 0) {
      result.push("Buzz");
    } else {
      result.push(String(i));
    }
  }
  return result;
}
