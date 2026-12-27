/**
 * Keeps a link from being read at a glance. Three symbols picked by chance go
 * first. Then each has the scrambled one before it and the one three before
 * added, and goes round at n. It is not a lock: whoever has the link can open
 * it. The Atari 2600 cartridge does the same sum.
 */
export function scramble(plain: Iterable<number>, n: number, key = pickKey()): number[] {
  const out = key.map((k) => k % n);
  for (const v of plain) out.push((v + out[out.length - 1]! + out[out.length - 3]!) % n);
  return out;
}

export function unscramble(scrambled: ArrayLike<number>, n: number): number[] {
  const out: number[] = [];
  for (let i = 3; i < scrambled.length; i++)
    out.push((scrambled[i]! - scrambled[i - 1]! - scrambled[i - 3]! + 2 * n) % n);
  return out;
}

function pickKey(): number[] {
  return Array.from({ length: 3 }, () => Math.floor(Math.random() * 256));
}
