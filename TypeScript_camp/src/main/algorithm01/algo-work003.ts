// ───────────────────────────────
// アルゴリズム03
// 互いのレベルを比較
// 勝利した側は相手のレベルの半分 (小数点以下切り捨て) だけレベルが上昇
// 敗北した側はレベルが半分 (小数点以下切り捨て)
// ───────────────────────────────

/** String型を整数に変換 */
export function algo003ParseInt(value: string): number {
  if (!/^[+-]?\d+$/.test(value)) {
    throw new Error(`整数に変換できません: "${value}"`);
  }
  return Number(value);
}

/** 互いのレベルを比較 */
export function algo003LevelDiff(
  initLevel: number,
  opponents: readonly number[],
): number {
  let level = initLevel;

  for (const opponentLv of opponents) {
    if (level > opponentLv) {
      level += Math.floor(opponentLv / 2);
    } else if (level < opponentLv) {
      level = Math.floor(level / 2);
    }
    // 同じ場合は何もしない
  }

  return level;
}
