// ───────────────────────────────
// 定数
// ───────────────────────────────
const COINS = [500, 100, 50, 10, 5, 1] as const;
// ───────────────────────────────
// 関数
// ───────────────────────────────
/** 最小の硬貨の枚数を返す */
export function algo001CountCoins(amount: number): number {
  let count = 0;
  let rest = amount;

  for (const coin of COINS) {
    count += Math.floor(rest / coin);
    rest %= coin;
  }
  return count;
}
