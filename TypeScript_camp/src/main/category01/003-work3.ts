/**
 * work03:
 * 数値配列の合計を返す
 */
export function work03(nums: number[]): number {
  let total = 0;
  for (const num of nums) {
    total += num;
  }
  return total;
}
