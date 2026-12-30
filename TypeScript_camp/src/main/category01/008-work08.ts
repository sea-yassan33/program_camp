/**
 * work08:
 * `Record<string, number>` の値をすべて合計する `sumValues(obj)`関数
 */

export function work08SumValues(obj: Record<string, number>): number {
  return Object.values(obj).reduce((sum, value) => sum + value, 0);
}
